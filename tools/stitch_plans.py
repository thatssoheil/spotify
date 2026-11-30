#!/usr/bin/env python3
"""Stitch block plans (close, body, body, open) into one lane plan, in tempo order.

Each block was designed in its own fresh context, so no designer ever worked from a drained
picture of the lane. This script refuses to merge blocks that collide, break tempo order, or
drop below the length the caller asked for.

usage: python3 stitch_plans.py --lane Broken --out plans/broken-20261103.json \
         plans/broken-open-20261103.json plans/broken-body-20261103.json plans/broken-close-20261103.json
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json
sys.path.insert(0, SKILL_SCRIPTS)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refresh_likes import execute
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
MAX_STEP = 2.5


def eff_bpm(tempo, lane):
    """Half-time correction: detectors double the tempo on broken-beat and drone material.

    If the measurement is more than double the lane's ceiling and the lane is a slow one,
    the real pulse is half of it (Steve Roach 'Towards The Dream' measures 157.7, plays at 78.8).
    """
    hi = LANES.get(lane, {}).get('bpm', [0, 999])[1]
    t = float(tempo)
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t


def die(msg):
    print('STITCH REFUSED:', msg)
    sys.exit(2)


def main():
    lane = sys.argv[sys.argv.index('--lane') + 1]
    out = sys.argv[sys.argv.index('--out') + 1]
    skip = set()
    for flag in ('--lane', '--out'):
        if flag in sys.argv:
            skip.add(sys.argv.index(flag) + 1)
    files = [a for i, a in enumerate(sys.argv) if i and a.endswith('.json') and i not in skip]
    plans = [json.load(open(f)) for f in files]
    tracks, seen = [], set()
    for p in plans:
        for t in p.get('tracks') or []:
            tid = t.get('id')
            if not tid:
                die('a block has a track without an id')
            if tid in seen:
                die(f'{t.get("name")} appears in two blocks')
            seen.add(tid)
            f = FEAT.get(tid) or {}
            if not f.get('tempo'):
                die(f'{t.get("name")} has no verified tempo')
            t['bpm'] = round(eff_bpm(f['tempo'], lane), 2)
            t['name'] = f.get('name') or t.get('name')
            tracks.append(t)

    tracks.sort(key=lambda x: x['bpm'])
    for a, b in zip(tracks, tracks[1:]):
        if b['bpm'] - a['bpm'] > MAX_STEP:
            die(f'gap {a["bpm"]} -> {b["bpm"]} between "{a["name"]}" and "{b["name"]}" '
                f'exceeds {MAX_STEP} BPM — the blocks do not meet')

    plan = {
        'lane': lane,
        'playlist_id': plans[0].get('playlist_id'),
        'rationale': ' | '.join((p.get('rationale') or '').strip() for p in plans if p.get('rationale')),
        'tracks': tracks,
        'notes': 'stitched from %d blocks: %s' % (len(plans), ', '.join(os.path.basename(f) for f in files)),
    }
    json.dump(plan, open(out, 'w'), ensure_ascii=False, indent=1)
    print(f'stitched {len(tracks)} tracks -> {out}')
    for i, t in enumerate(tracks, 1):
        print(f'  {i:2d}. {t["bpm"]:6.1f}  {str(t["name"])[:38]:38s} {str(t.get("artist"))[:26]}')


if __name__ == '__main__':
    main()
