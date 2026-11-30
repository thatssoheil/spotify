#!/usr/bin/env python3
"""Walk an artist's catalogue (albums + singles) and collect every track id.

WHY: `harvest.py` searches `artist:"<name>"` and takes the top 10 — which is the streaming head of a
catalogue, not the catalogue. For a lane whose material sits on B-sides and EPs (Broken's quiet electro)
that head is exactly the loud, famous end, so the pool fills with records the register gate rejects.

This walks albums instead: artist search -> their albums/singles -> every track on each. Album and
artist reads are not the metered SEARCH_FOR_ITEM quota that dies with a 429, so this is also the cheap
route when the search quota is gone.

usage:
  python3 tools/artist_catalogue.py --artists "A,B,C" --out .tmp/cat_ids.txt [--max-albums 20]
  python3 tools/artist_catalogue.py --lane Broken --out .tmp/cat_broken.txt
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import argparse
import json
import os
import sys
import time
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute                                   # noqa: E402

CACHE = os.path.join(ROOT, '.state', 'artist_catalogue.json')


def load_cache():
    try:
        return json.load(open(CACHE))
    except Exception:
        return {}


def artist_id(name, cache):
    if name.lower() in cache.get('_ids', {}):
        return cache['_ids'][name.lower()]
    d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': name, 'type': ['artist'], 'limit': 3})
    items = (((d or {}).get('artists') or {}).get('items') or [])
    hit = None
    for a in items:
        if a.get('name', '').strip().lower() == name.strip().lower():
            hit = a
            break
    if not hit and items:
        hit = items[0]
    if hit:
        cache.setdefault('_ids', {})[name.lower()] = hit['id']
    return hit['id'] if hit else None


def walk(name, cache, max_albums=25):
    aid = artist_id(name, cache)
    if not aid:
        return []
    if name.lower() in cache.get('_albums', {}):
        albums = cache['_albums'][name.lower()]
    else:
        albums, offset = [], 0
        while len(albums) < max_albums:
            d = execute('SPOTIFY_GET_ARTIST_S_ALBUMS',
                        {'id': aid, 'limit': 10, 'offset': offset})
            got = (((d or {}).get('items')) or [])
            if not got:
                break
            albums += [{'id': a['id'], 'name': a.get('name')} for a in got if a.get('id')]
            if len(got) < 10:
                break
            offset += 10
            time.sleep(0.3)
        cache.setdefault('_albums', {})[name.lower()] = albums[:max_albums]
    ids, seen = [], set()
    for a in cache['_albums'][name.lower()]:
        key = a['id']
        tracks = cache.get('_tracks', {}).get(key)
        if tracks is None:
            tracks, offset = [], 0
            while True:
                d = execute('SPOTIFY_GET_ALBUM_TRACKS', {'id': key, 'limit': 50, 'offset': offset})
                items = (((d or {}).get('items')) or [])
                if not items:
                    break
                for t in items:
                    if not t.get('id'):
                        continue
                    tracks.append({'id': t['id'], 'name': t.get('name'),
                                   'artists': [x['name'] for x in (t.get('artists') or [])],
                                   'duration_ms': t.get('duration_ms')})
                if len(items) < 50:
                    break
                offset += 50
                time.sleep(0.3)
            cache.setdefault('_tracks', {})[key] = tracks
        for t in tracks:
            if t['id'] not in seen:
                seen.add(t['id'])
                ids.append(t)
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--artists')
    ap.add_argument('--lane')
    ap.add_argument('--out', required=True)
    ap.add_argument('--max-albums', type=int, default=25)
    args = ap.parse_args()

    if args.artists:
        names = [a.strip() for a in args.artists.split(',') if a.strip()]
    else:
        lanes = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
        names = lanes[args.lane]['artists']

    cache = load_cache()
    out, total = [], 0
    for n, name in enumerate(names, 1):
        got = walk(name, cache, args.max_albums)
        total += len(got)
        out += [t['id'] for t in got]
        json.dump(cache, open(CACHE, 'w'))
        print(f'  [{n}/{len(names)}] {name}: {len(got)} tracks', file=sys.stderr)
        time.sleep(0.4)
    seen = set()
    ids = [i for i in out if not (i in seen or seen.add(i))]
    open(args.out, 'w').write('\n'.join(ids))
    print(f'{len(names)} artists -> {total} track rows, {len(ids)} unique ids -> {args.out}')


if __name__ == '__main__':
    main()
