#!/usr/bin/env python3
"""Harvest candidate track ids from public playlists — the discovery channel for vibe lanes.

Why this exists: lane notes give artist names, and `harvest.py` spends one metered Spotify call per
artist. A vibe lane (Trip) needs a dozen *different* artists per set, so artist harvest costs ~12-24
calls and starves the write. A playlist search answers dozens of artists in one call, and the read is
one more call per playlist — 3-6 calls for ~150 candidates from 60+ artists.

  python3 tools/playlist_harvest.py --queries "dark pop,late night pop" --reads 3
  python3 tools/playlist_harvest.py --probe            # one search call, prints what the shape looks like

Output: lanes/<lane>_playlist_harvest.txt — one `id\tname\tartists\tplaylist` line per candidate, with
every served / banned / currently-live id removed. Features are NOT fetched here; feed the ids to
`tools/tf_fetch.py` (free, trackify) and filter on measured values afterwards.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import argparse
import json
import os
import sys
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute  # noqa: E402


def banned_ids():
    served = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))
    out = set(served.get('archive', []))
    for v in served.get('lanes', {}).values():
        out |= set(v)
    return out


def search_playlists(query, limit=10):
    d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': query, 'type': ['playlist'], 'limit': limit})
    key = 'playlists' if 'playlists' in (d or {}) else 'items'
    block = (d or {}).get(key) or {}
    items = block.get('items') if isinstance(block, dict) else block
    out = []
    for it in items or []:
        p = it.get('item') if 'item' in it else it
        if not p or not p.get('id'):
            continue
        out.append({'id': p['id'], 'name': p.get('name'), 'owner': (p.get('owner') or {}).get('display_name'),
                    'total': (p.get('tracks') or {}).get('total') if isinstance(p.get('tracks'), dict) else None})
    return out


def read_playlist(pid, pages=2):
    got, off = [], 0
    for _ in range(pages):
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        items = (d or {}).get('items') or []
        for row in items:
            t = row.get('item') or row.get('track') or {}
            if not t.get('id') or t.get('type') not in (None, 'track'):
                continue
            got.append({'id': t['id'], 'name': t.get('name'),
                        'artists': [a.get('name') for a in (t.get('artists') or []) if a.get('name')]})
        if len(items) < 50:
            break
        off += 50
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queries', default='')
    ap.add_argument('--lane', default='Trip')
    ap.add_argument('--reads', type=int, default=3, help='how many playlists to actually read')
    ap.add_argument('--min-tracks', type=int, default=30, help='skip playlists smaller than this')
    ap.add_argument('--pages', type=int, default=2, help='pages of 100 per playlist')
    ap.add_argument('--probe', action='store_true')
    args = ap.parse_args()

    if args.probe:
        for p in search_playlists('late night dark pop', limit=5):
            print(json.dumps(p, ensure_ascii=False))
        return

    banned = banned_ids()
    seen, cands = set(), []
    picks = []
    for q in [x.strip() for x in args.queries.split(',') if x.strip()]:
        found = search_playlists(q)
        print(f'[{q}] {len(found)} playlists')
        for p in found[:4]:
            print(f"   {p['id']}  {str(p['name'])[:54]:54s} by {str(p['owner'])[:22]:22s} {p['total']} tracks")
        for p in found:
            if p['id'] in seen:
                continue
            if p['total'] is not None and p['total'] < args.min_tracks:
                continue
            picks.append(p)
            seen.add(p['id'])
            if len(picks) >= args.reads:
                break

    seen_ids = set()
    for p in picks:
        rows = read_playlist(p['id'], args.pages)
        new = 0
        for r in rows:
            if r['id'] in banned or r['id'] in seen_ids:
                continue
            seen_ids.add(r['id'])
            cands.append({**r, 'playlist': p['name']})
            new += 1
        print(f"   read {str(p['name'])[:44]:44s} {len(rows):3d} rows -> {new:3d} new")

    out = os.path.join(ROOT, 'lanes', f'{args.lane.lower()}_playlist_harvest.txt')
    with open(out, 'w') as f:
        for c in cands:
            f.write(f"{c['id']}\t{c['name']}\t{', '.join(c['artists'])}\t{c['playlist']}\n")
    print(f'{len(cands)} candidates from {len({a for c in cands for a in c["artists"]})} artists -> {out}')


if __name__ == '__main__':
    main()
