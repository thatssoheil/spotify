#!/usr/bin/env python3
"""Refresh liked-songs snapshot for Soheil's Spotify and diff against previous.

Standing curation loop (requested 2026-10-06): before generating ANY new
recommendation batch, run this to see what the user saved since last snapshot.
New likes are the ground-truth vote on delivered batches.

Data path (Oct 12, 2026): COMPOSIO platform REST (the local Spotify plugin is
retired/disabled — Composio covers the same API and more). Uses
COMPOSIO_API_KEY from ~/.hermes/.env and auto-resolves the ACTIVE Spotify
connected account, so rotated account IDs/TBD don't break it.

Usage:
    python ~/Music/spotify/skill/scripts/refresh_likes.py [--plays]

Snapshot file: ~/Music/spotify/likes_snapshot.json (overwritten on success).
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tools'))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, collections, urllib.request, urllib.error, datetime

SNAP = os.path.join(ROOT, 'likes_snapshot.json')
ENV = ENV_FILE
BASE = 'https://backend.composio.dev/api/v3.1'

# --- QUOTA METER (Soheil, 2026-11-23: daily re-curation of every lane needs a budget) -----------
# Spotify's 429 QUOTA_EXCEEDED is a DEVELOPMENT-MODE quota shared across every request made
# through Composio's single app - not a rolling rate limit. It is spent per call and it does not
# clear in 30 seconds, so the only defence is to know how many calls a day cost and stop before
# the ceiling. Every tool in ~/Music/spotify goes through execute() below, which makes this the
# one place to count. Budget file: .state/api_budget.json. Cooldown: .state/quota_cooldown.json.
_STATE = os.path.join(ROOT, '.state')
_BUDGET = os.path.join(_STATE, 'api_budget.json')
_CALLS = os.path.join(_STATE, 'api_calls.log')
_COOLDOWN = os.path.join(_STATE, 'quota_cooldown.json')
DEFAULT_CAP = int(os.environ.get('SPOTIFY_DAILY_CAP', '75'))
# 75 since 2026-12-09 (Gilt made daily; Soheil asked for all four lanes daily). Baseline daily cost
# once both designed lanes rotate: 12 play polls + 1 likes refresh + 4 verdict scans (one per
# rotation lane) + 4 for Deep and Broken (replace + read-back) + 3 for Trip's apply + 3 for Gilt's
# apply = 27. A discovery day adds a harvest (2026-12-09 spent 31 calls on 19 searches and 12 track
# reads to refill Trip's pool) and lands near 58, and a re-cut day needs room above that. 55 bound
# before Gilt was daily and refused Trip's write on 2026-12-09 with the set fully designed.
# (Was 30, then 40, then 50, then 55.)
#
# CAP OVERRIDE (Soheil, 2026-12-13): "always ignore the budget cap when i directly command you to
# rotate or update a playlist". The cap binds SCHEDULED work (the 08:00 deck job, the daily cycle);
# a direct command from Soheil in chat bypasses it. `SPOTIFY_CAP_OVERRIDE=1` is the switch: the
# meter still counts every call (used keeps climbing past cap, nothing is hidden), the 429
# cooldown still binds — only the courtesy ceiling is lifted. bin/deck.sh sets it when invoked
# with DECK_FORCE=1 (a manually commanded round); the 08:00 wrapper never does.


class QuotaStop(RuntimeError):
    """Raised instead of calling Spotify: the daily budget or a 429 cooldown says stop."""


def _today():
    return datetime.date.today().isoformat()


def budget_state():
    try:
        b = json.load(open(_BUDGET))
    except Exception:
        b = {}
    if b.get('date') != _today():
        b = {'date': _today(), 'used': 0, 'cap': DEFAULT_CAP}
    b.setdefault('cap', DEFAULT_CAP)
    return b


def _save_budget(b):
    os.makedirs(_STATE, exist_ok=True)
    json.dump(b, open(_BUDGET, 'w'), indent=1)


def cooldown_state():
    try:
        c = json.load(open(_COOLDOWN))
    except Exception:
        return None
    if c.get('until', '') > datetime.datetime.now().isoformat():
        return c
    return None


CAP_OVERRIDE = os.environ.get('SPOTIFY_CAP_OVERRIDE') == '1'


def _meter(slug):
    cd = cooldown_state()
    if cd:
        raise QuotaStop(f'quota cooldown until {cd["until"]} ({cd.get("why","429")}) - no call made')
    b = budget_state()
    if b['used'] >= b['cap'] and not CAP_OVERRIDE:
        raise QuotaStop(f'daily budget spent: {b["used"]}/{b["cap"]} calls today - no call made')
    b['used'] += 1
    _save_budget(b)
    try:
        os.makedirs(_STATE, exist_ok=True)
        with open(_CALLS, 'a') as f:
            f.write(f'{datetime.datetime.now().isoformat(timespec="seconds")}\t{slug}\t{b["used"]}\n')
    except Exception:
        pass
    return b


def _trip_cooldown(why, hours=6):
    os.makedirs(_STATE, exist_ok=True)
    until = (datetime.datetime.now() + datetime.timedelta(hours=hours)).isoformat(timespec='seconds')
    json.dump({'until': until, 'why': str(why)[:160]}, open(_COOLDOWN, 'w'), indent=1)
_ACCOUNT = None  # (user_id, connected_account_id), resolved lazily


def _key():
    for line in open(ENV):
        if line.startswith('COMPOSIO_API_KEY='):
            return line.split('=', 1)[1].strip()
    raise RuntimeError('COMPOSIO_API_KEY missing from ~/.hermes/.env')


def _api(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        BASE + path, method=method, data=data,
        headers={'x-api-key': _key(), 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{path} -> HTTP {e.code}: {e.read()[:200].decode("utf-8", "replace")}')


SPOTIFY_USER_ID = os.environ.get('SPOTIFY_USER_ID', '31zmu23yjq72nc6x5whnraarzufy')


def _account():
    """(user_id, connected_account_id) for the ACTIVE Spotify connection."""
    global _ACCOUNT
    if _ACCOUNT:
        return _ACCOUNT
    accs = (_api('GET', '/connected_accounts') or {}).get('items', [])
    spot = [a for a in accs if 'spotify' in json.dumps(a).lower()]
    act = next((a for a in spot if str(a.get('status', '')).upper() == 'ACTIVE'), None)
    if not act:
        raise RuntimeError('no ACTIVE spotify connected account in Composio')
    _ACCOUNT = (act.get('user_id'), act.get('id'))
    return _ACCOUNT


def create_playlist(name, description='', public=True):
    """Create a playlist on the connected account and return its id.

    The `user_id` ARGUMENT must be the SPOTIFY user id, not Composio's — passing the
    placeholder that `_account()` returns is what made this call answer 403 for months
    (see skill/SKILL.md, corrected 2026-12-09).
    """
    d = execute('SPOTIFY_CREATE_PLAYLIST',
                {'name': name, 'description': description, 'public': public,
                 'user_id': SPOTIFY_USER_ID})
    pid = (d or {}).get('id') if isinstance(d, dict) else None
    if not pid:
        raise RuntimeError(f'create returned no playlist id: {str(d)[:200]}')
    return pid


def execute(slug, arguments):
    """Run one Composio Spotify tool and return the raw Spotify payload.

    Metered: every call passes the daily budget and the 429 cooldown first (see QUOTA METER above).
    """
    _meter(slug)
    uid, acc = _account()
    b = _api('POST', f'/tools/execute/{slug}',
             {'user_id': uid, 'connected_account_id': acc, 'arguments': arguments})
    if not b.get('successful'):
        err = str(b.get('error'))
        if '429' in err or 'QUOTA' in err.upper():
            _trip_cooldown(err)
        raise RuntimeError(f'{slug} failed: {err[:200]}')
    d = b.get('data') or {}
    return d.get('data', d) if isinstance(d, dict) else d


def get_all_saved(cap=5000):
    items, offset, limit = [], 0, 50
    while True:
        d = execute('SPOTIFY_GET_USER_S_SAVED_TRACKS', {'limit': limit, 'offset': offset})
        batch = d.get('items', [])
        items.extend(batch)
        total = d.get('total') or 0
        if offset + limit >= total or not batch or len(items) >= cap:
            break
        offset += limit
    return items


def main():
    saved = get_all_saved()
    rows = []
    for it in saved:
        t = it.get('track') or {}
        rows.append({
            'added': (it.get('added_at') or '')[:10],
            'name': t.get('name', ''),
            'artists': ', '.join(a.get('name', '') for a in (t.get('artists') or [])),
            'album': (t.get('album') or {}).get('name', ''),
            'uri': t.get('uri', ''),
        })

    old = []
    if os.path.exists(SNAP):
        try:
            data = json.load(open(SNAP))
            old = data.get('all', data if isinstance(data, list) else [])
        except Exception:
            old = []

    old_uris = {r.get('uri') for r in old if r.get('uri')}
    old_keys = {(r.get('name'), r.get('artists')) for r in old}
    new_uris = {r['uri'] for r in rows if r['uri']}
    new_keys = {(r['name'], r['artists']) for r in rows}

    new = [r for r in rows
           if not (r['uri'] in old_uris or (r['name'], r['artists']) in old_keys)]
    removed = [r for r in old
               if not (r.get('uri') in new_uris or (r.get('name'), r.get('artists')) in new_keys)]

    # Persist the diff before the snapshot is overwritten. It was printed and thrown away until
    # 2026-12-12: a run that died later (the model call) lost the day's only record of what he
    # saved, and the ledger the designer reads never saw it. tools/like_leads.py reads this file
    # by a cursor, measures each new like against the lanes, and appends to feedback/like-leads.jsonl.
    if old:
        try:
            prev_at = json.load(open(SNAP)).get('fetched_at')
        except Exception:
            prev_at = None
        row = {'at': datetime.datetime.now().isoformat(timespec='seconds'),
               'prev_fetched_at': prev_at, 'prev_total': len(old), 'total': len(rows),
               'new': new, 'removed': removed, 'source': 'refresh_likes'}
        try:
            os.makedirs(os.path.join(ROOT, 'feedback'), exist_ok=True)
            with open(os.path.join(ROOT, 'feedback', 'like-deltas.jsonl'), 'a') as fh:
                fh.write(json.dumps(row, ensure_ascii=False) + '\n')
        except Exception as e:
            print('!! could not persist the likes diff:', str(e)[:120])

    print(f"TOTAL LIKES: {len(rows)} (was {len(old) if old else 'no snapshot'})")
    if old:
        print(f"NEW LIKES ({len(new)}):")
        for r in new:
            print(f"  + {r['added']}  {r['name']} — {r['artists']} [{r['album']}]  {r['uri']}")
        print(f"REMOVED ({len(removed)}):")
        for r in removed:
            print(f"  - {r.get('added','')}  {r.get('name')} — {r.get('artists')}")
    else:
        print('baseline saved (no previous snapshot to diff).')

    years = collections.Counter(r['added'][:4] for r in rows)
    print('BY-YEAR:', dict(sorted(years.items())))

    if '--plays' in sys.argv:
        try:
            rp = execute('SPOTIFY_GET_RECENTLY_PLAYED_TRACKS', {'limit': 50})
            items = rp.get('items', [])
            seq = []
            for it in items:
                tr = it.get('track') or {}
                seq.append((it.get('played_at', '')[5:16].replace('T', ' '),
                            tr.get('name', ''),
                            ', '.join(a.get('name', '') for a in (tr.get('artists') or []))))
            out = []
            for ts, nm, ar in seq:
                if out and out[-1][1] == nm and out[-1][2] == ar:
                    out[-1] = (out[-1][0], nm, ar, out[-1][3] + 1)
                else:
                    out.append((ts, nm, ar, 1))
            print(f'--- RECENT PLAYS (last {len(items)}, consecutive dupes collapsed) ---')
            for ts, nm, ar, n in out[:25]:
                print(f"  {ts}  {nm} — {ar}" + (f'  (x{n})' if n > 1 else ''))
        except Exception as e:
            print('plays fetch failed:', str(e)[:120])

    os.makedirs(os.path.dirname(SNAP), exist_ok=True)
    json.dump({'fetched_at': __import__('datetime').datetime.now().isoformat(),
               'total': len(rows), 'all': rows},
              open(SNAP, 'w'), ensure_ascii=False, indent=1)
    print(f'snapshot updated: {SNAP}')


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('FAILED:', str(e)[:300])
        sys.exit(1)
