#!/usr/bin/env python3
"""Read the owner's parallel 'kept' shells — one per lane — and turn them into the taste anchor.

RETIRED 2026-11-30 — he deleted both shells (Velvet Hours / Deep, Cold Current / Broken): "i got rid
of the 2 spotify playlists … i realized that i need new music everyday and not much of a fan of
relistening to records i have already listened to unless a good while has passed on, like a month or
so". A favourites shell asks him to relisten, which is the one thing he says he does not do, so the
channel is gone and the taste model reads likes + dwell + plays again. Keep this file working (it is
still the reader if he ever brings a shell back, and `kept_playlist_id` is still honoured), but no
brief may present itself as 'kept-anchored' any more.

The original reasoning, kept because it is still true when a shell exists:

WHY THIS EXISTS (Soheil, 2026-11-18): "i will add the songs i really like to another parallel
shell for each line like a second deep shell for really liked songs in that taste area and this way
you will have a better understanding of my taste in the long run and also have more confidence in
presenting to me new songs so i can widen my ear experience."

Until now every taste signal was inference: a play is ambiguous (a set that plays from the top says
nothing about preference), a skip is a guess about intent, and reach is other people's taste. A
playlist he fills by hand is the only place he says "this one" without ambiguity — so it outranks
every other signal:

  * a kept record is never banned for its lane (it may return, in the lane or in a set built
    around it) — `--unban` enforces that retroactively;
  * the designer is given the kept profile and must propose neighbours of it, not more of the
    register the referee happens to allow;
  * a kept record that is not yet in any pool gets pulled in, so the next cycle can use it.

The shells are read-only here. Hermes never writes to them — if a write ever seems necessary, the
answer is a plan file, not his playlist.

usage:
  python3 keeps.py                 # sync every lane's kept shell into taste.db + the feature cache
  python3 keeps.py --discover      # list the account's playlists and which lane each would match
  python3 keeps.py --unban         # drop kept ids from the lane ban lists (registry_sync can re-add)
  python3 keeps.py --lane Deep     # one lane only
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json
import os
import re
import sqlite3
import sys

sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute                                   # noqa: E402
LANES = {k: v for k, v in json.load(open(os.path.join(ROOT, 'tools/lanes.json'))).items()
         if not k.startswith('_') and isinstance(v, dict)}
FEAT_PATH = os.path.join(ROOT, 'features_cache.json')
SERVED_PATH = os.path.join(ROOT, 'lanes/_served.json')
DB = os.path.join(ROOT, 'taste.db')

# name shapes he may reasonably use by hand; matched case-insensitively against the lane name
KEEP_TOKENS = ('kept', 'keep', 'keeps', 'liked', 'loves', 'loved', 'faves', 'favourites', 'favorites')


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', str(s or '').lower()).strip()


def playlists():
    out, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_CURRENT_USER_S_PLAYLISTS', {'limit': 50, 'offset': off})
        b = (d or {}).get('items') or []
        out += b
        if len(b) < 50:
            return out
        off += 50


def detect(lane, pls):
    """A kept shell for `lane`: explicit id first, then a name that carries both the lane and a
    keep-ish word. Falls back to a bare '<lane> 2' shape, which is the other obvious way to name it."""
    cfg = LANES.get(lane) or {}
    pid = cfg.get('kept_playlist_id')
    if pid:
        # A pin can outlive its shell: a deleted playlist answers 404 on every read and the shell
        # reads as an empty one. Only trust a pin the account still lists.
        if pid not in {p.get('id') for p in pls}:
            print(f'  ! {lane}: kept_playlist_id {pid} is not in the account — shell gone, ignored')
            return None, None
        return pid, 'lanes.json'
    ln = norm(lane)
    for p in pls:
        n = norm(p.get('name'))
        if ln in n and any(t in n.split() for t in KEEP_TOKENS):
            return p.get('id'), f"name match: {p.get('name')}"
    for p in pls:
        n = norm(p.get('name'))
        if n in (f'{ln} 2', f'{ln} ii', f'{ln} two'):
            return p.get('id'), f"name match: {p.get('name')}"
    return None, None


def items(pid):
    out, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        b = (d or {}).get('items') or []
        out += b
        if len(b) < 50 or off >= 400:
            break
        off += 50
    rows = []
    for r in out:
        t = r.get('item') or {}
        if not t.get('id'):
            continue
        rows.append({'id': t['id'], 'name': t.get('name'),
                     'artists': ', '.join(a.get('name', '') for a in (t.get('artists') or [])),
                     'added_at': r.get('added_at')})
    return rows


def sync(only=None):
    pls = playlists()
    feat = json.load(open(FEAT_PATH))
    db = sqlite3.connect(DB)
    db.execute('CREATE TABLE IF NOT EXISTS keeps (lane TEXT, track_id TEXT, added_at TEXT, '
               'name TEXT, artists TEXT, PRIMARY KEY (lane, track_id))')
    found, missing = {}, []
    for lane in LANES:
        if only and lane != only:
            continue
        pid, why = detect(lane, pls)
        if not pid:
            missing.append(lane)
            continue
        rows = items(pid)
        found[lane] = {'playlist_id': pid, 'reason': why, 'count': len(rows)}
        db.execute('DELETE FROM keeps WHERE lane=?', (lane,))
        db.executemany('INSERT OR REPLACE INTO keeps VALUES (?,?,?,?,?)',
                       [(lane, r['id'], r['added_at'], r['name'], r['artists']) for r in rows])
        for r in rows:
            f = feat.setdefault(r['id'], {})
            kl = set(f.get('kept_lanes') or [])
            kl.add(lane)
            f['kept_lanes'] = sorted(kl)
            if not f.get('name'):
                f['name'] = r['name']
            if not f.get('artists'):
                f['artists'] = r['artists']
    db.commit()
    json.dump(feat, open(FEAT_PATH, 'w'))

    if found:
        print('kept shells:')
        for lane, info in found.items():
            print(f"  {lane:10s} {info['count']:3d} records  ({info['reason']})  {info['playlist_id']}")
        print('\nprofile of what he keeps:')
        for lane in found:
            ids = [r[0] for r in db.execute('select track_id from keeps where lane=?', (lane,))]
            rows = [feat.get(i) or {} for i in ids]
            def med(k):
                v = sorted(x[k] for x in rows if isinstance(x.get(k), (int, float)))
                return v[len(v) // 2] if v else None
            if not rows:
                print(f'  {lane:10s} (empty)')
                continue
            print(f"  {lane:10s} n={len(rows):2d}  median tempo {med('tempo')}  energy {med('energy')}"
                  f"  valence {med('valence')}  dB {med('loudness')}  reach {med('pop')}")
    if missing:
        print(f"\nno kept shell found for: {', '.join(missing)}")
        print("  name one '<Lane> kept' (private is fine) and it is picked up by name, or put its id in"
              " tools/lanes.json as kept_playlist_id")
    return found


def discover():
    pls = playlists()
    print(f'{len(pls)} playlists on the account:')
    for p in sorted(pls, key=lambda x: norm(x.get('name'))):
        hits = [lane for lane in LANES if detect(lane, [p])[0] == p.get('id')]
        mark = f'  -> {hits[0]} kept' if hits else ''
        print(f"  {p.get('id')}  {str(p.get('name'))[:40]:42s} {((p.get('tracks') or {}).get('total'))}{mark}")


def unban():
    served = json.load(open(SERVED_PATH))
    db = sqlite3.connect(DB)
    changed = 0
    for lane, tid in db.execute('select lane, track_id from keeps'):
        cur = served.get('lanes', {}).get(lane) or []
        if tid in cur:
            cur = [x for x in cur if x != tid]
            served['lanes'][lane] = cur
            changed += 1
            print(f'  unbanned {tid} from {lane}')
    if changed:
        json.dump(served, open(SERVED_PATH, 'w'), indent=1)
    print(f'{changed} kept record(s) removed from lane ban lists')


if __name__ == '__main__':
    if '--discover' in sys.argv:
        discover()
    elif '--unban' in sys.argv:
        unban()
    else:
        lane = sys.argv[sys.argv.index('--lane') + 1] if '--lane' in sys.argv else None
        sync(lane)
