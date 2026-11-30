#!/usr/bin/env python3
"""Harvest artist discographies without Spotify SEARCH (which is quota-blocked).

Search returns 429 QUOTA_EXCEEDED, but artist -> albums -> album tracks does not.
So: take the artist ids already present in a lane's playlist plus his liked songs,
walk each artist's albums and singles, and cache every track. Nothing is chosen
here — the pool is only widened, and popularity.py decides what is worth keeping.

Usage: dig.py <Lane> [--max-albums 15]
Writes lanes/<lane>_dig.txt (new track ids), appends to features_cache.json.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, os, sys

sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

HOME = ROOT
FEAT = os.path.join(HOME, 'features_cache.json')
LANES = os.path.join(HOME, 'tools', 'lanes.json')


def collect_artist_ids(L):
    ids, names = set(), {}
    for lane, cfg in L.items():
        try:
            d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': cfg['playlist_id'], 'limit': 50, 'offset': 0})
        except Exception:
            continue
        for r in d.get('items') or []:
            for a in ((r.get('item') or {}).get('artists') or []):
                if a.get('id'):
                    ids.add(a['id']); names[a['id']] = a.get('name')
    off = 0
    while True:
        d = execute('SPOTIFY_GET_USER_S_SAVED_TRACKS', {'limit': 50, 'offset': off})
        items = d.get('items') or []
        if not items:
            break
        for r in items:
            t = r.get('track') or r.get('item') or {}
            for a in (t.get('artists') or []):
                if a.get('id'):
                    ids.add(a['id']); names[a['id']] = a.get('name')
        off += 50
        if len(items) < 50 or off >= 400:
            break
    return ids, names


def main():
    lane = sys.argv[1]
    max_albums = 15
    if '--max-albums' in sys.argv:
        max_albums = int(sys.argv[sys.argv.index('--max-albums') + 1])

    L = json.load(open(LANES))
    FEAT_D = json.load(open(FEAT))

    lane_ids, names = collect_artist_ids(L)
    # only artists the lane actually names: walking every liked artist would pull in Drake
    roster = {a.lower() for a in L[lane]['artists']}
    ordered = sorted((i for i in lane_ids if (names.get(i) or '').lower() in roster),
                     key=lambda i: names[i])
    print(f'{lane}: {len(lane_ids)} known artists, {len(ordered)} on the roster', flush=True)
    print('  walking: ' + ', '.join(names[a] for a in ordered), flush=True)

    new_ids, albums_seen, errs = [], 0, 0
    for n, aid in enumerate(ordered, 1):
        try:
            al = execute('SPOTIFY_GET_ARTIST_S_ALBUMS',
                         {'id': aid, 'limit': max_albums, 'include_groups': 'album,single'})
        except Exception as e:
            errs += 1
            continue
        for alb in (al.get('items') or [])[:max_albums]:
            aid_alb = alb.get('id')
            if not aid_alb:
                continue
            albums_seen += 1
            try:
                tr = execute('SPOTIFY_GET_ALBUM_TRACKS', {'id': aid_alb, 'limit': 50})
            except Exception:
                errs += 1
                continue
            for t in tr.get('items') or []:
                tid = t.get('id')
                if not tid or tid in FEAT_D:
                    continue
                FEAT_D[tid] = {
                    'name': t.get('name'),
                    'artists': [a.get('name') for a in (t.get('artists') or [])],
                    'duration_ms': t.get('duration_ms'),
                    'tempo': None,
                }
                new_ids.append(tid)
        if n % 10 == 0:
            json.dump(FEAT_D, open(FEAT, 'w'), indent=1)
            print(f'  {n}/{len(ordered)} artists, {albums_seen} albums, {len(new_ids)} new tracks', flush=True)

    json.dump(FEAT_D, open(FEAT, 'w'), indent=1)
    out = os.path.join(HOME, 'lanes', f'{lane.lower()}_dig.txt')
    open(out, 'w').write('\n'.join(new_ids))
    print(f'done: {len(new_ids)} new tracks from {albums_seen} albums ({errs} errors) -> {out}')


if __name__ == '__main__':
    main()
