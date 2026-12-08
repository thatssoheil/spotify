#!/usr/bin/env python3
"""Which authorised lanes are due today, and whether their pool can fill an honest set.

Zero API calls. The 08:00 rotation job reads this and then does the design round for the
lanes that are DUE — and only those. Every lane not listed in `tools/rotation.json` is manual:
this script reports it as untouched, and the job must not touch it.

A lane is DUE when its set has stood for its `rotate_days`, or when the daily pass calls it
spent/cold. The pool line is the guard against padding: a lane whose honest maximum is below
its current set size cannot be rotated today without thinning the set, and the job is told so
instead of being invited to fill the gap.
"""
import datetime
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from paths import ROOT  # noqa: E402

LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
ROTATION = json.load(open(os.path.join(ROOT, 'tools', 'rotation.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))


def standing_days(lane):
    stamp = (SERVED.get('clocks') or {}).get(lane) or (SERVED.get('cycles') or {}).get(lane)
    if not stamp:
        return None
    return (datetime.date.today() - datetime.datetime.fromisoformat(stamp).date()).days


def live_count(lane):
    import sqlite3
    con = sqlite3.connect(os.path.join(ROOT, 'taste.db'))
    try:
        return con.execute('select count(*) from lanes where lane=?', (lane,)).fetchone()[0]
    finally:
        con.close()


def pool_size(lane):
    """The honest maximum a lane can fill today, and where that number came from."""
    try:
        out = subprocess.run(
            [sys.executable, os.path.join(ROOT, 'tools', 'pool_windows.py'), lane],
            capture_output=True, text=True, timeout=300).stdout
    except Exception:
        out = ''
    m = re.search(r'honest max ~(\d+)', out)
    if m and int(m.group(1)) > 0:
        return int(m.group(1)), 'measured'
    # Lanes with their own hand-curated pool and referee (Trip, Classical): pool_windows
    # cannot measure them, so the pool file itself is the honest number.
    # A no-tempo lane keeps a candidate list instead of a tempo grid: count what is on it and
    # still free of its rest window. The curated canon files are older readings of the lane.
    import served as _served
    cand = os.path.join(ROOT, 'lanes', f'{lane.lower()}_candidates.txt')
    if os.path.exists(cand):
        ids = [x.strip() for x in open(cand) if x.strip()]
        resting = _served.banned(cfg=LANES.get(lane) or {})
        free = [i for i in ids if i not in resting]
        return len(free), f'candidates ({len(ids)} on the list)'
    for name in (f'{lane.lower()}_colombia_curated.json', f'{lane.lower()}_curated.json'):
        path = os.path.join(ROOT, 'lanes', name)
        if os.path.exists(path):
            return len(json.load(open(path))), f'curated ({name})'
    return 0, 'unmeasurable'


def main():
    lanes = ROTATION['lanes']
    print(f"rotation set: {', '.join(lanes)}   (tools/rotation.json — every other lane is manual)")
    print()
    rows, rotate = [], []
    for lane in lanes:
        cfg = LANES.get(lane, {})
        if cfg.get('frozen'):
            rows.append((lane, 'FROZEN', '—', '—', 'not touched until you unfreeze it'))
            continue
        age = standing_days(lane)
        every = int(cfg.get('rotate_days', 5))
        size = live_count(lane)
        pool, source = pool_size(lane)
        due = age is None or age >= every
        if not due:
            rows.append((lane, 'not due', f'{age}d of {every}', f'{pool} ({source})',
                         f'set {size}'))
            continue
        if pool and pool < size:
            rows.append((lane, 'POOL SHORT', f'{age}d of {every}', f'{pool} ({source})',
                         f'needs {size} — do not pad, report it'))
            continue
        rows.append((lane, 'DUE', f'{age}d of {every}', f'{pool} ({source})', f'set {size}'))
        rotate.append(lane)

    for lane, state, clock, pool, note in rows:
        print(f'  {lane:<10} {state:<11} {clock:<10} pool {pool:<28} {note}')
    print()
    if rotate:
        print(f'ROTATE: {", ".join(rotate)}')
    else:
        print('ROTATE: none')
    short = [r[0] for r in rows if r[1] == 'POOL SHORT']
    if short:
        print(f'POOL SHORT: {", ".join(short)} — the pool cannot fill a full set today. '
              f'Widen the roster or lower the floor; never pad.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
