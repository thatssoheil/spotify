#!/usr/bin/env python3
"""Report every lane from the LIVE playlists (never from plan files).

Per lane: track count, runtime, median/min Deezer reach, how many sit under the
POP_FLOOR, artist count and the measured tempo span. This is the table that goes to
the owner after a refresh cycle, because a plan file says what was intended and the
playlist says what landed.

usage: python3 lane_report.py [--json out.json]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, statistics
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
FLOOR = 120_000


def lane_floor(cfg):
    """Per-lane reach floor — lanes.json `min_pop` overrides the 120k default, the same rule
    apply_plan/pool_audit/design_brief follow. Reading the constant here made a legal lane look
    like it had four sub-floor tracks."""
    return cfg.get('min_pop') or FLOOR


def eff_bpm(tempo, lane):
    hi = LANES.get(lane, {}).get('bpm', [0, 999])[1]
    t = float(tempo)
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t


def lane_tracks(pid):
    items, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        b = (d or {}).get('items') or []
        items += b
        if len(b) < 50 or off >= 200:
            break
        off += 50
    return [(r.get('item') or {}) for r in items]


def main():
    out = {}
    print(f"{'lane':8s} {'n':>3s} {'min':>5s} {'median reach':>12s} {'min reach':>10s} {'<floor':>6s} {'artists':>7s} {'bpm span':>13s}")
    for lane, cfg in LANES.items():
        rows = [t for t in lane_tracks(cfg['playlist_id']) if t.get('id')]
        pops, bpms, arts = [], [], set()
        for t in rows:
            f = FEAT.get(t['id'], {})
            if isinstance(f.get('pop'), int):
                pops.append(f['pop'])
            if f.get('tempo'):
                bpms.append(eff_bpm(f['tempo'], lane))
            for a in (t.get('artists') or []):
                arts.add(a['name'].lower())
        mins = sum((t.get('duration_ms') or 0) for t in rows) / 60000
        floor = lane_floor(cfg)
        under = sum(1 for p in pops if p < floor)
        rec = {
            'tracks': len(rows), 'minutes': round(mins), 'median_pop': int(statistics.median(pops)) if pops else None,
            'min_pop': min(pops) if pops else None, 'floor': floor, 'under_floor': under,
            'artists': len(arts), 'bpm': [round(min(bpms), 1), round(max(bpms), 1)] if bpms else None,
            'names': [f"{t.get('name')} — {', '.join(a['name'] for a in t.get('artists') or [])}" for t in rows],
        }
        out[lane] = rec
        med = format(rec['median_pop'], ',') if rec['median_pop'] else '—'
        mn = format(rec['min_pop'], ',') if rec['min_pop'] else '—'
        span = str(rec['bpm']) if rec['bpm'] else '—'
        print(f"{lane:8s} {len(rows):3d} {round(mins):5d} {med:>12s} {mn:>10s} "
              f"{under:6d} {len(arts):7d} {span:>13s}")
    if '--json' in sys.argv:
        p = sys.argv[sys.argv.index('--json') + 1]
        json.dump(out, open(p, 'w'), indent=1)
        print('written', p)


if __name__ == '__main__':
    main()
