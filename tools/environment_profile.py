#!/usr/bin/env python3
"""Read the environment, not the genre.

Soheil's frame (2026-11-15): taste is the ability to analyse a *setup* — hour, light, activity,
state — and find the music proper to it. So the unit of measurement is not "which lane" but
"which material survived which setup". This prints, per local hour of day:

  - how many plays landed in that hour, and in which lane
  - the median dwell ratio: for each play, the gap between the PREVIOUS play's stamp and this
    one, divided by this track's own length. `played_at` marks when a track ended, so the gap
    before the stamp is the time this record was actually heard: a full play reads about
    0.77-0.95, a cut about 0.6 or lower, >1.15 looped/paused. Charging the gap AFTER the stamp
    to the current track measures the next record's length instead (r=0.05 vs 0.38 over 605
    pairs, measured 2026-11-16).
  - the median position within the lane (openers collect plays by default)

Played-at values are UTC; local is +3:30.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sqlite3, statistics, collections, datetime, json, os
import dwell                                   # the one dwell ÷ length + guest-window implementation

DB = os.path.join(ROOT, 'taste.db')


def load():
    """Every play with its dwell ratio charged to the right side, guest windows already removed.

    `played_at` marks when a track ended, so the gap BEFORE the stamp is the time this record
    was actually heard; charging the gap after it measures the next record's length instead
    (r=0.05 vs 0.38 over 605 pairs, measured 2026-11-16). That rule, the +03:30 offset and the
    guest-window filter now live in one place: `tools/dwell.py`.
    """
    c = sqlite3.connect(DB)
    lane_of = {tid: lane for lane, tid in c.execute('select lane, track_id from lanes')}
    plays, dropped = dwell.play_series(c)
    c.close()
    for p in plays:
        p['lane'] = lane_of.get(p['tid'])
    if dropped:
        print(f'({dropped} guest plays excluded: {len(dwell.guest_windows())} window(s) '
              f'in guest_plays.json)\n')
    return plays


def bucket(h):
    if h < 6: return '00-06 night'
    if h < 10: return '06-10 morning'
    if h < 14: return '10-14 midday'
    if h < 18: return '14-18 afternoon'
    if h < 21: return '18-21 evening'
    if h < 24: return '21-24 late evening'
    return '24-03'


def main():
    plays = load()
    print(f'{len(plays)} plays, {sum(1 for p in plays if p["lane"])} of them inside a lane\n')

    print('== plays by local hour, with median dwell and which lanes were running')
    byhour = collections.defaultdict(list)
    for p in plays:
        byhour[bucket(p['local'].hour)].append(p)
    for b in ['06-10 morning', '10-14 midday', '14-18 afternoon', '18-21 evening', '21-24 late evening', '24-03', '00-06 night']:
        ps = byhour.get(b) or []
        if not ps:
            continue
        dwells = [p['dwell'] for p in ps if 'dwell' in p]
        lanes = collections.Counter(p['lane'] or 'no lane' for p in ps)
        cut = sum(1 for d in dwells if d < 0.6)
        full = sum(1 for d in dwells if 0.7 <= d <= 1.15)
        print(f'  {b:16} n={len(ps):>3}  dwell med={statistics.median(dwells):.2f}' if dwells else f'  {b:16} n={len(ps):>3}')
        print(f'  {"":16} cut {cut}/{len(dwells)} · played-through {full}/{len(dwells)} · lanes {dict(lanes.most_common(4))}')

    print('\n== by lane: what actually held, independent of hour')
    bylane = collections.defaultdict(list)
    for p in plays:
        bylane[p['lane'] or 'no lane'].append(p)
    for lane, ps in sorted(bylane.items(), key=lambda kv: -len(kv[1])):
        dwells = [p['dwell'] for p in ps if 'dwell' in p]
        pos = [p for p in ps]
        med = statistics.median(dwells) if dwells else 0
        print(f'  {lane:10} plays={len(ps):>3}  dwell med={med:.2f}  '
              f'cut={sum(1 for d in dwells if d<0.6)}  looped={sum(1 for d in dwells if d>1.15)}')

    print('\n== last 24 hours, in local time (the setup that rejected Drift)')
    now = max(p['utc'] for p in plays)
    for p in plays:
        if (now - p['utc']).total_seconds() < 36 * 3600:
            d = f"{p['dwell']:.2f}" if 'dwell' in p else '  - '
            print(f"  {p['local'].strftime('%a %H:%M')}  dwell {d}  {(p['lane'] or '-'):9} "
                  f"{(p['name'] or '?')[:38]:38} — {(p['artists'] or '?')[:24]}")


if __name__ == '__main__':
    main()
