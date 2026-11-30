#!/usr/bin/env python3
"""Post-cycle report, computed from the LIVE playlists — never from the plan files.

Per lane: count, minutes, median/lowest reach, how many sit under the floor, artist count,
BPM span, and the release mix (which the playlist payload carries as album.release_date, so
"a third kept, the rest new" can be checked against what actually landed).

usage: python3 cycle_report.py [--json out.json]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, statistics, datetime
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

FLOOR = 120000
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
ORDER = ['Haze', 'Deep', 'Peak', 'Sun', 'Broken', 'Forge', 'Room', 'Drift', 'Signal']


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def eff(tid, lane):
    f = FEAT.get(tid) or {}
    t = f.get('tempo')
    if not t:
        return None
    h = LANES.get(lane, {}).get('halve_above', 400)
    return t / 2 if t > h else t


def read_lane(pid):
    out, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        b = (d or {}).get('items') or []
        out += [(r.get('item') or r.get('track') or {}) for r in b]
        if len(b) < 50 or off >= 200:
            break
        off += 50
    return [t for t in out if t.get('id')]


def main():
    rows, report = [], {}
    for lane in ORDER:
        cfg = LANES.get(lane)
        if not cfg:
            continue
        tr = read_lane(cfg['playlist_id'])
        pops = []
        under = 0
        bpm = []
        years = []
        ms = 0
        artists = set()
        for t in tr:
            tid = t['id']
            f = FEAT.get(tid) or {}
            p = f.get('pop')
            if isinstance(p, int):
                pops.append(p)
                if p < FLOOR:
                    under += 1
            e = eff(tid, lane)
            if e:
                bpm.append(e)
            ms += (t.get('duration_ms') or 0)
            for a in (t.get('artists') or []):
                artists.add(a.get('name'))
            rd = ((t.get('album') or {}).get('release_date') or '')
            if rd[:4].isdigit():
                years.append(int(rd[:4]))
        med = int(statistics.median(pops)) if pops else 0
        lo = min(pops) if pops else 0
        recent = sum(1 for y in years if y >= 2024)
        mid = sum(1 for y in years if 2019 <= y <= 2023)
        old = sum(1 for y in years if y <= 2018)
        report[lane] = dict(n=len(tr), minutes=round(ms / 60000, 1), median_pop=med, min_pop=lo,
                            under_floor=under, artists=len(artists),
                            bpm=(round(min(bpm), 1), round(max(bpm), 1)) if bpm else None,
                            years=(old, mid, recent), year_known=len(years))
        rows.append((lane, len(tr), report[lane]['minutes'], med, lo, under, len(artists),
                     report[lane]['bpm'], f'{old}/{mid}/{recent}'))

    print(f"{'lane':7s} {'n':>3s} {'min':>6s} {'med reach':>10s} {'lowest':>9s} {'<floor':>6s} "
          f"{'artists':>7s} {'bpm span':>14s} {'≤18 /19-23 /24+':>16s}")
    for lane, n, mins, med, lo, under, arts, bpm, mix in rows:
        span = f'{bpm[0]}-{bpm[1]}' if bpm else 'n/a'
        print(f'{lane:7s} {n:3d} {mins:6.1f} {med:10,} {lo:9,} {under:6d} {arts:7d} {span:>14s} {mix:>16s}')

    total_under = sum(v['under_floor'] for v in report.values())
    print(f'\nlane tracks: {sum(v["n"] for v in report.values())} · under floor: {total_under}')
    out = arg('--json')
    if out:
        json.dump(report, open(out, 'w'), indent=1)
        print(f'written {out}')
    return 0 if total_under == 0 else 2


if __name__ == '__main__':
    sys.exit(main())
