#!/usr/bin/env python3
"""Apply a no-tempo, feel-sequenced lane plan (Trip = Colombian quiet luxury).

The referee in apply_plan.py is built for beat-matched electronic lanes: it demands a tempo
per track and a legal BPM step. This lane has neither (allow_untempoed + no reach floor), so
this applier enforces the rules that actually apply here:

  - exactly the requested count, ids unique, every id present in the curated candidate pool
  - one track per lead artist, no duplicate songs
  - ids resolve on this account (SPOTIFY_GET_SEVERAL_TRACKS) and are not unavailable
  - total runtime inside the lane's max_minutes
  - the previous contents are backed up, emptied, and the new order read back position by position

usage:  python3 trip_colombia_apply.py plans/<plan>.json [--dry]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, os, re, sys, time, datetime
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
# The pool is the lane's current candidate table, not a name baked into the applier: Trip was
# re-identified on 2026-11-29 from Colombian songbook to the night-drive dark-pop pool, and the
# applier must follow the lane rather than the identity it was written for.
POOL_PATH = os.path.join(ROOT, 'lanes', 'trip_candidates.txt.json')
if '--pool' in sys.argv:
    POOL_PATH = sys.argv[sys.argv.index('--pool') + 1]
POOL = json.load(open(POOL_PATH))
SERVED_PATH = os.path.join(ROOT, 'lanes', '_served.json')


def fail(msg):
    print('REFUSED —', msg)
    sys.exit(1)


def norm(s):
    return re.sub(r'[^a-z0-9]', '', str(s or '').lower())


def lead(artists):
    return str(artists or '').split(',')[0].strip()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry' in sys.argv
    if not args:
        fail('no plan file given')
    plan = json.load(open(args[0]))
    lane = plan.get('lane', 'Trip')
    cfg = LANES[lane]
    pid = cfg['playlist_id']
    tracks = plan.get('tracks') or []

    want = cfg.get('min_len', 12)
    if len(tracks) != want:
        fail(f'plan has {len(tracks)} tracks, lane wants exactly {want}')

    pool_ids = {c['id']: c for c in POOL}

    # Served-registry check. The referee used to enforce only "inside the curated pool", so a
    # plan could quietly hand back a record this lane already played and banned — the registry
    # is what makes a refresh a refresh. Live ids are allowed: a hold is not a repeat.
    served = json.load(open(SERVED_PATH))
    banned = set(served.get('archive') or []) | set(served.get('never_again') or [])
    for ln, ids in (served.get('lanes') or {}).items():
        banned |= set(ids)
    live_ids = set()
    off = 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        items = d.get('items') or []
        for it in items:
            t = it.get('item') or it.get('track') or {}
            if t.get('id'):
                live_ids.add(t['id'])
        if len(items) < 50:
            break
        off += 50

    total_ms = 0
    artists, titles = {}, set()
    for i, t in enumerate(tracks):
        tid = t.get('id')
        if tid not in pool_ids:
            fail(f'track {i} ({t.get("name")}) id {tid} is not in the curated pool')
        if tid in banned and tid not in live_ids:
            fail(f'track {i} ({pool_ids[tid]["name"]}) has already been served and is banned by the '
                 f'registry — a refresh cannot re-serve it')
        a, nm = lead(pool_ids[tid]['artists']), pool_ids[tid]['name']
        if norm(a) in artists:
            fail(f'track {i} repeats lead artist {a} (already at position {artists[norm(a)]})')
        artists[norm(a)] = i
        key = norm(nm)
        if key in titles:
            fail(f'track {i} repeats the song {nm}')
        titles.add(key)
        # pools do not agree on units: the Colombian table stores seconds, the night-drive table
        # stores duration_ms. Anything above 10,000 is milliseconds.
        _d = pool_ids[tid]['dur']
        total_ms += (_d if _d > 10000 else _d * 1000)

    if total_ms / 60000 > cfg.get('max_minutes', 65):
        fail(f'plan runs {total_ms/60000:.1f} min, lane caps at {cfg["max_minutes"]}')

    # resolve every id on this account, in order.
    # GET_SEVERAL_TRACKS 403s on this account (retired path); GET_TRACK with `id` works, one call each.
    # Resolution cache: a metered GET_TRACK per id, and a budget stop in the middle of a plan
    # used to re-spend every id on the retry. Cache the ids that already resolved on this account
    # (.state/trip_resolve_cache.json) so a retry only pays for the ones still unknown.
    CACHE_PATH = os.path.join(ROOT, '.state', 'trip_resolve_cache.json')
    try:
        rcache = json.load(open(CACHE_PATH))
    except Exception:
        rcache = {}
    names = {}
    for t in tracks:
        if (rcache.get(t['id']) or {}).get('ok') and (rcache.get(t['id']) or {}).get('date') == datetime.date.today().isoformat():
            names[t['id']] = {'id': t['id'], 'is_playable': True}
            continue
        try:
            got = execute('SPOTIFY_GET_TRACK', {'id': t['id']})
        except Exception as e:
            # a dropped connection is not an unavailable track; one retry, then fail.
            time.sleep(1.5)
            try:
                got = execute('SPOTIFY_GET_TRACK', {'id': t['id']})
            except Exception as e2:
                fail(f'{t["name"]} ({t["id"]}) did not resolve: {str(e2)[:120]}')
        if got and got.get('id'):
            names[got['id']] = got
            rcache[t['id']] = {'ok': True, 'name': got.get('name'), 'date': datetime.date.today().isoformat()}
            try:
                json.dump(rcache, open(CACHE_PATH, 'w'), indent=1)
            except Exception:
                pass
    for t in tracks:
        got = names.get(t['id'])
        if not got:
            fail(f'{t["name"]} ({t["id"]}) does not resolve on this account — unavailable in market')
        if not got.get('is_playable', True):
            fail(f'{t["name"]} is marked not playable')

    print(f'plan OK — {len(tracks)} tracks, {total_ms/60000:.1f} min, {len(artists)} distinct artists')
    for i, t in enumerate(tracks):
        c = pool_ids[t['id']]
        _s = c['dur'] // 1000 if c['dur'] > 10000 else c['dur']
        print(f'  {i:>2}. {c["name"]} — {c["artists"]} ({_s//60}:{_s%60:02d})')
    if dry:
        print('DRY — nothing written')
        return

    # ---- backup current contents ----
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    bdir = os.path.join(ROOT, 'backups', f'trip-before-colombia-{stamp}')
    os.makedirs(bdir, exist_ok=True)
    cur, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        items = (d.get('items') or [])
        cur.extend(items)
        if len(items) < 50:
            break
        off += 50
    backup = []
    for it in cur:
        t = it.get('item') or it.get('track') or {}
        backup.append({'name': t.get('name'), 'artists': ', '.join(a.get('name', '') for a in (t.get('artists') or [])),
                       'id': t.get('id'), 'uri': t.get('uri'), 'added_at': it.get('added_at')})
    json.dump(backup, open(os.path.join(bdir, 'trip.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'backed up {len(backup)} current tracks -> {bdir}')

    # ---- empty ----
    if backup:
        for i in range(0, len(backup), 100):
            uris = [{'uri': b['uri']} for b in backup[i:i + 100] if b.get('uri')]
            execute('SPOTIFY_REMOVE_PLAYLIST_ITEMS', {'playlist_id': pid, 'tracks': uris})
            time.sleep(0.6)
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
        left = len(d.get('items') or [])
        if left:
            fail(f'playlist still holds {left} items after emptying — not writing into a dirty shell')
    print('playlist emptied and verified 0')

    # ---- add in order ----
    uris = [f'spotify:track:{t["id"]}' for t in tracks]
    execute('SPOTIFY_ADD_ITEMS_TO_PLAYLIST', {'playlist_id': pid, 'uris': uris})
    time.sleep(1)

    # ---- sleeve note ----
    note = plan.get('sleeve_note')
    if note:
        execute('SPOTIFY_CHANGE_PLAYLIST_DETAILS', {'playlist_id': pid, 'description': note})
        time.sleep(0.5)

    # ---- read back ----
    d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    live = []
    for it in (d.get('items') or []):
        t = it.get('item') or it.get('track') or {}
        live.append(t.get('id'))
    if live != [t['id'] for t in tracks]:
        print('MISMATCH — live order differs from plan')
        print(' live:', live)
        print(' plan:', [t['id'] for t in tracks])
        sys.exit(2)
    print(f'VERIFY — {len(live)} tracks, order matches the plan position by position')

    # ---- registry ----
    # served.record stamps the per-id dates AND clocks[lane]; hand-rolling only lanes[]
    # (the old block) left the rotation clock on the previous set's date, so the lane read
    # DUE the next morning and the job re-cut a set written hours earlier (2026-12-12).
    import served as _served
    _served.record(lane, [t['id'] for t in tracks])
    reg = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))
    print(f'registry — {lane} now carries {len(reg["lanes"][lane])} ids, clock stamped {reg["clocks"][lane]}')

    # ---- description read-back ----
    p = execute('SPOTIFY_GET_PLAYLIST', {'playlist_id': pid})
    got = (p.get('description') or '')
    import html
    if note and html.unescape(got).strip() != note.strip():
        print('NOTE — description read-back differs:', repr(got)[:200])


if __name__ == '__main__':
    main()
