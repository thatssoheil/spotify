#!/usr/bin/env python3
"""Propose new ground for a lane: names its roster does not already contain.

A lane's roster is a closed world — harvest only queries the artists we listed, so a lane can
run dry even when the genre around it is full. This walks outward from the roster through
Deezer's "related artists" graph and ranks what comes back by how many of our own artists point
at it and how large the artist is.

Nothing here writes to a lane. The output is a proposal: names, why they surfaced, and a
reach proxy. A human decides what joins the roster, then the harvest runs as usual.

usage:
  python3 tools/grounds.py <Lane> [--top 25] [--min-votes 2] [--out plans/grounds-<lane>.json]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, urllib.parse, urllib.request
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
ID_CACHE = os.path.join(ROOT, 'lanes/_deezer_ids.json')
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0.0.0 Safari/537.36')


def get(url, tries=3):
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.load(r)
        except Exception:
            if n == tries - 1:
                return None
            time.sleep(2 + n * 3)


def artist_id(name):
    cache = json.load(open(ID_CACHE)) if os.path.exists(ID_CACHE) else {}
    key = name.lower()
    if key in cache:
        return cache[key]
    d = get('https://api.deezer.com/search/artist?' + urllib.parse.urlencode({'q': name, 'limit': 5}))
    best = None
    if d:
        for a in d.get('data') or []:
            if a['name'].lower() == name.lower():
                best = a
                break
        if best is None and d.get('data'):
            best = d['data'][0]
    cache[key] = (best['id'], best.get('nb_fan', 0)) if best else None
    json.dump(cache, open(ID_CACHE, 'w'), indent=1)
    return cache[key]


def main():
    lane = sys.argv[1]
    top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 25
    min_votes = int(sys.argv[sys.argv.index('--min-votes') + 1]) if '--min-votes' in sys.argv else 2
    out = (sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv
           else os.path.join(ROOT, f'plans/grounds-{lane.lower()}.json'))

    seeds = LANES[lane]['artists']
    everywhere = {a.lower() for cfg in LANES.values() for a in cfg['artists']}
    print(f'{lane}: {len(seeds)} seed artists, walking the related graph…')

    votes, fans = {}, {}
    for i, seed in enumerate(seeds, 1):
        got = artist_id(seed)
        if not got:
            print(f'  [{i}/{len(seeds)}] {seed}: no Deezer match, skipped')
            continue
        d = get(f'https://api.deezer.com/artist/{got[0]}/related?limit=40')
        rel = (d or {}).get('data') or []
        for a in rel:
            n = a['name']
            if n.lower() in everywhere:
                continue                     # already ours somewhere
            votes[n] = votes.get(n, 0) + 1
            fans[n] = max(fans.get(n, 0), int(a.get('nb_fan') or 0))
        print(f'  [{i}/{len(seeds)}] {seed}: {len(rel)} related')
        time.sleep(0.25)

    ranked = sorted(((n, v, fans.get(n, 0)) for n, v in votes.items() if v >= min_votes),
                    key=lambda r: (-r[1], -r[2]))[:top]
    print(f'\n{len(votes)} names surfaced · {len(ranked)} shown (votes ≥ {min_votes})\n')
    print(f'{"votes":>5} {"fans":>9}  name')
    for n, v, f in ranked:
        print(f'{v:5d} {f:9d}  {n}')

    json.dump({'lane': lane, 'seeds': seeds,
               'proposals': [{'name': n, 'votes': v, 'fans': f} for n, v, f in ranked]},
              open(out, 'w'), indent=1, ensure_ascii=False)
    print(f'\nwritten: {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
