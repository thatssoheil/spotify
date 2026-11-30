#!/usr/bin/env python3
"""Harvest candidates by artist (one metered Spotify search per name) into a single list.

Written for vibe lanes whose roster is not yet in `lanes.json` — Trip, re-seeded by Soheil on
2026-11-29 with two anchors (DA TI 'Take Me There', Yellow House 'Say You Will'). Public playlist
reads are 403 on this token, so a curated playlist cannot be the discovery surface; `artist:"X"`
searches are, at one call each.

  python3 tools/vibe_harvest.py --out lanes/trip_candidates.txt --limits 10 \
      "Oscar and the Wolf" "Thomas Azier" "HÆLOS"

Removes everything in the served registry, every live lane track, and any id passed with --keep-out
(the anchors that are already in the playlist). Features are not fetched here — run tools/tf_fetch.py
on the output (free) and filter on measured values.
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


def banned():
    served = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))
    out = set(served.get('archive', []))
    for v in served.get('lanes', {}).values():
        out |= set(v)
    return out


def norm(s):
    return ''.join(ch for ch in str(s or '').lower() if ch.isalnum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('artists', nargs='+')
    ap.add_argument('--out', required=True)
    ap.add_argument('--limits', type=int, default=10)
    ap.add_argument('--keep-out', default='', help='comma-separated ids that are already placed')
    args = ap.parse_args()

    ban = banned() | {x for x in args.keep_out.split(',') if x}
    rows, seen = [], set()
    for name in args.artists:
        try:
            d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': f'artist:"{name}"', 'type': ['track'], 'limit': args.limits})
        except Exception as e:  # noqa: BLE001 - a quota stop must not look like an empty artist
            print(f'!! {name}: {e}')
            continue
        block = (d or {}).get('tracks') or (d or {}).get('items') or {}
        items = block.get('items') if isinstance(block, dict) else block
        got = 0
        for it in items or []:
            t = it.get('item') if 'item' in it else it
            if not t or not t.get('id') or t['id'] in ban or t['id'] in seen:
                continue
            arts = [a.get('name') for a in (t.get('artists') or []) if a.get('name')]
            if not any(norm(name) in norm(a) or norm(a) in norm(name) for a in arts):
                continue
            seen.add(t['id'])
            rows.append({'id': t['id'], 'name': t.get('name'), 'artists': arts,
                         'pop': t.get('popularity'), 'dur': t.get('duration_ms'), 'seed': name})
            got += 1
        print(f'   {name:28s} {got:2d} new')

    out = os.path.join(ROOT, args.out) if not os.path.isabs(args.out) else args.out
    with open(out, 'w') as f:
        for r in rows:
            f.write(f"{r['id']}\t{r['name']}\t{', '.join(r['artists'])}\t{r['seed']}\n")
    with open(out + '.json', 'w') as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    print(f'{len(rows)} candidates -> {out}')


if __name__ == '__main__':
    main()
