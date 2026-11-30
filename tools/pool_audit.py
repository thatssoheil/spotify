#!/usr/bin/env python3
"""How much material a lane can actually build from — measured, not hoped for.

Headroom has been the number that lied. Counting "in-band tracks with reach" from the feature
cache over-counts badly: the cache holds tracks harvested for other lanes, and `artist:"X"`
searches leak name collisions (a roster entry "ADULT." pulls Adult DVD; a lane with "Air" pulls
Jefferson Airplane). A plan designed against that phantom headroom comes back short and padded.

This counts only what a designer may legally use: present in THIS lane's harvest file, matching a
roster artist, outside every ban, inside the band, and either scored at or above the floor or
unscored (a bridge). Slots come from the lane config.

usage: python3 tools/pool_audit.py [Lane ...] [--floor 120000]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  the registry is a rest window, not a permanent ban
FLOOR = int(sys.argv[sys.argv.index('--floor') + 1]) if '--floor' in sys.argv else 120_000
WANT = [a for a in sys.argv[1:] if not a.startswith('--')]


def banned(cfg=None):
    """Ids still resting (repeat_days, default 30) or cut for good. See tools/served.py."""
    return served.banned(cfg=cfg)


def audit(lane, ban):
    cfg = LANES[lane]
    lo, hi = cfg['bpm']
    slots = 10 if lane == 'Room' else 12
    path = os.path.join(ROOT, f'lanes/{lane.lower()}_harvest.txt')
    if not os.path.exists(path):
        return None
    arts = [a.lower() for a in cfg['artists']]
    avoid = cfg.get('avoid', [])
    scored = unscored = offroster = 0
    for tid in (l.strip() for l in open(path) if l.strip()):
        if not tid or tid in ban:
            continue
        r = FEAT.get(tid) or {}
        if not r.get('tempo') or not r.get('name'):
            continue
        t = float(r['tempo'])
        if t > cfg.get('halve_above', 400):
            t /= 2
        if not (lo - 2 <= t <= hi + 2):
            continue
        low = str(r.get('artists') or '').lower()
        if any(x in low for x in avoid) or not any(a in low for a in arts):
            offroster += 1
            continue
        p = r.get('pop')
        floor = int(LANES.get(lane, {}).get('min_pop', FLOOR))
        if p is None:
            unscored += 1
        elif p >= floor:
            scored += 1
    usable = scored + min(unscored, 2)
    verdict = ('ok' if scored >= slots * 2.5 else
               'thin' if usable >= slots else 'starved')
    return scored, unscored, offroster, usable, slots, verdict


def main():
    lanes = WANT or [l for l in LANES if l != 'Signal']
    print(f'reach floor {FLOOR:,} · bridges capped at 2 per lane · headroom bar 2.5x slots\n')
    print(f'{"lane":7s} {"scored":>6s} {"unsc":>5s} {"off-roster":>10s} {"usable":>6s} {"slots":>5s}  verdict')
    for lane in lanes:
        got = audit(lane, banned(LANES.get(lane)))
        if not got:
            print(f'{lane:7s}  no harvest file')
            continue
        s, u, o, usable, slots, verdict = got
        print(f'{lane:7s} {s:6d} {u:5d} {o:10d} {usable:6d} {slots:5d}  {verdict}')
    print('\nscored = reach >= floor · unsc = no reach figure (max 2 usable as bridges) · '
          'off-roster = harvested by a name collision, never legal')
    return 0


if __name__ == '__main__':
    sys.exit(main())
