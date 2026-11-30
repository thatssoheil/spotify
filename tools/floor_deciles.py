#!/usr/bin/env python3
"""Where a lane's reach floor should sit — the Haze method, as a tool.

The floor is a decision, not a constant. A floor inherited from another lane's canon
silently discards the register it was meant to select (Haze lost a third of its scored
records to a 40k floor copied from a claim about a different canon; Broken's 110k floor
pushed it into UK bass). The method approved 2026-11-15: take the in-band, in-register,
gate-passing, scored records for the lane, read their reach deciles, and set the floor at
the lowest one that keeps the lane's own character — for a wide canon that is the 3rd
decile, rounded down to the nearest 5k.

This prints the deciles and the candidate floor. It never writes lanes.json.

usage:
  python3 tools/floor_deciles.py Deep [--decile 3] [--band 118 127]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pool_windows as pw


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def main():
    lane = sys.argv[1]
    which = int(arg('--decile', 3))
    cfg = pw.LANES[lane]
    lo, hi = cfg['bpm']
    if '--band' in sys.argv:
        lo, hi = float(arg('--lo', lo)), float(arg('--hi', hi))
    ban = pw.banned()
    roster = {a.strip().lower() for a in cfg['artists']}
    avoid = [x.lower() for x in cfg.get('avoid', [])]
    val_cap = cfg.get('max_valence')

    reaches, discarded = [], []
    for tid in (l.strip() for l in open(os.path.join(ROOT, f'lanes/{lane.lower()}_harvest.txt')) if l.strip()):
        if tid in ban:
            continue
        r = pw.FEAT.get(tid) or {}
        if not r.get('name') or not r.get('tempo'):
            continue
        if not any(t in roster for t in pw.artist_tokens(r)):
            continue
        if any(a in str(r.get('artists') or '').lower() for a in avoid):
            continue
        if isinstance(val_cap, (int, float)) and isinstance(r.get('valence'), (int, float)) \
                and r['valence'] > val_cap:
            continue
        t = pw.eff_bpm(r['tempo'], lane)
        if not (lo <= t <= hi):
            continue
        pop = r.get('pop')
        if not isinstance(pop, int):
            continue
        reaches.append(pop)

    if len(reaches) < 10:
        print(f'{lane}: only {len(reaches)} scored in-register records — too few to derive a floor')
        return
    reaches.sort()
    print(f'{lane}  band {lo:.0f}-{hi:.0f}  scored in-register records {len(reaches)}  '
          f'declared floor {cfg.get("min_pop") or 120_000:,}')
    print('\nreach deciles:')
    for d in range(1, 11):
        idx = max(0, int(round(len(reaches) * d / 10)) - 1)
        keep = len(reaches) - idx
        print(f'  d{d:>2}  {reaches[idx]:>9,}   keeps {keep:>3} of {len(reaches)} '
              f'({100 * keep / len(reaches):.0f}%)')
    idx = max(0, int(round(len(reaches) * which / 10)) - 1)
    floor = (reaches[idx] // 5000) * 5000
    declared = int(cfg.get('min_pop') or 120_000)
    below = [p for p in reaches if p < declared]
    print(f'\ncandidate floor: {floor:,} (d{which}, rounded down to 5k)')
    print(f'  vs declared {declared:,}: it currently discards {len(below)} of {len(reaches)} '
          f'in-register records ({100 * len(below) / len(reaches):.0f}%)')
    print('  a lower floor adds obscure canon, not bright records — the valence, energy and '
          'window rules still apply')


if __name__ == '__main__':
    main()
