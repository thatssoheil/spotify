#!/usr/bin/env python3
"""The served registry as a REST, not a permanent ban.

Soheil, 2026-11-30: "i need new music everyday and not much of a fan of relistening to
records i have already listened to unless a good while has passed on, like a month or so..."

Until now `lanes/_served.json` meant "never serve again": a record that left a lane was
retired for good. The pool paid for it — every lane's legal universe shrank with every cycle
and the answer was always another harvest. A month is the window he actually stated, so:

  * a record rests for `repeat_days` (30 by default, per-lane override in `lanes.json`) and
    then returns to the pool;
  * `never_again` stays permanent — a record HE cut is a verdict, not a rest;
  * the lane's live contents stay out by construction: full rotation already refuses them
    before this module is consulted, and the lane's own cycle stamp keeps them rested after
    they leave.

Dates. The registry grew up without them (`archive` + per-lane id lists). The migration
reads what is knowable and does not invent the rest:

  * `dates[id]` when a write recorded it (new writes always do);
  * the lane's `cycles[lane]` stamp for an id that appears only in that lane's list — the
    conservative reading ("served at least as recently as the lane's last cycle"), so an
    undated record stays out until the window passes from that stamp;
  * nothing for `archive`: it is the pre-2026-10-31 library, older than any sane window, so
    those 995 records return to the pool now. That is deliberate: it is the largest pool
    increase available without a single API call.

usage:
  python3 served.py                     # what is rested right now, per lane
  python3 served.py --free              # ids whose rest has expired (the pool this unlocks)
  python3 served.py selftest            # prove the window can fail, then pass
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import datetime as dt
import json
import os
import sys
SERVED_PATH = os.path.join(ROOT, 'lanes/_served.json')
LANES_PATH = os.path.join(ROOT, 'tools/lanes.json')
DEFAULT_REPEAT_DAYS = 30


# ---------------------------------------------------------------- dates

def _as_date(v):
    if not v:
        return None
    if isinstance(v, dt.date) and not isinstance(v, dt.datetime):
        return v
    s = str(v)
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def served_map(reg=None):
    """{track_id: last-served date} — dated where known, lane-cycle stamp where not."""
    reg = load() if reg is None else reg
    out = {}
    cycles = {k: _as_date(v) for k, v in (reg.get('cycles') or {}).items()}
    for tid, when in (reg.get('dates') or {}).items():
        when = _as_date(when)
        if when:
            out[tid] = when
    for lane, ids in (reg.get('lanes') or {}).items():
        stamp = cycles.get(lane)
        if not stamp:
            continue
        for tid in ids or []:
            if tid not in out or out[tid] < stamp:
                out[tid] = stamp
    return out


def repeat_days(cfg=None):
    cfg = cfg or {}
    try:
        return int(cfg.get('repeat_days', DEFAULT_REPEAT_DAYS))
    except (TypeError, ValueError):
        return DEFAULT_REPEAT_DAYS


# ---------------------------------------------------------------- the rule

def banned(days=None, cfg=None, reg=None, today=None):
    """Ids that may not be picked yet: still resting, or cut for good."""
    reg = load() if reg is None else reg
    days = repeat_days(cfg) if days is None else int(days)
    today = today or dt.date.today()
    cutoff = today - dt.timedelta(days=days)
    out = set(reg.get('never_again') or [])
    for tid, when in served_map(reg).items():
        if when > cutoff:          # served inside the window; on day +N it is free again
            out.add(tid)
    return out


def free(days=None, cfg=None, reg=None, today=None):
    """Ids the registry holds whose rest has expired (never_again excluded)."""
    reg = load() if reg is None else reg
    days = repeat_days(cfg) if days is None else int(days)
    return {t for t in served_map(reg) if t not in banned(days, cfg, reg, today)}


# ---------------------------------------------------------------- writes

def load():
    with open(SERVED_PATH) as f:
        return json.load(f)


def save(reg):
    tmp = SERVED_PATH + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(reg, f, indent=1)
    os.replace(tmp, SERVED_PATH)


def record(lane, ids, when=None, reg=None):
    """Stamp ids as served today, keep them in the lane's historical list, and move the clock.

    `clocks[lane]` is the rotation clock that `bin/rotate.py` and `daily_cycle.py` read. It is NOT
    `cycles[lane]`: that older key doubles as the conservative served-stamp for undated legacy ids
    (`served_map` takes the later of `dates[id]` and `cycles[lane]`), so moving it would re-stamp
    every old record in the lane. Gilt, 2026-12-08: rotated today, clock still read 2026-11-23 and
    a 5-day lane was due again the next morning.
    """
    want = save if reg is None else None
    reg = load() if reg is None else reg
    day = (when or dt.date.today()).isoformat()
    dates = reg.setdefault('dates', {})
    for tid in ids:
        dates[tid] = day
    lanes = reg.setdefault('lanes', {})
    lanes[lane] = sorted(set(lanes.get(lane) or []) | set(ids))
    reg.setdefault('clocks', {})[lane] = day
    if want:
        want(reg)
    return reg


# ---------------------------------------------------------------- cli

def report():
    reg = load()
    days = DEFAULT_REPEAT_DAYS
    today = dt.date.today()
    sm = served_map(reg)
    rest = banned(days, reg=reg, today=today)
    print(f'registry: {len(sm)} dated ids, {len(reg.get("archive") or [])} archived, '
          f'{len(reg.get("never_again") or [])} never again · window {days} days (today {today})')
    for lane, ids in sorted((reg.get('lanes') or {}).items()):
        resting = sum(1 for t in ids or [] if t in rest)
        print(f'  {lane:10s} {len(ids):4d} held historically, {resting:4d} still resting')
    print(f'resting total {sum(1 for t in sm if t in rest)} · returned to the pool: '
          f'{len(free(reg=reg, today=today))} dated + {len(reg.get("archive") or [])} archived')


def selftest():
    today = dt.date(2026, 11, 30)
    D = lambda n: (today - dt.timedelta(days=n)).isoformat()  # noqa: E731
    reg = {
        'archive': ['arch1', 'arch2'],
        'lanes': {'Deep': ['old_deep']},
        'cycles': {'Deep': D(2)},
        'never_again': ['cut1'],
        'dates': {
            'fresh1': D(1),      # yesterday: resting
            'edge1': D(30),      # exactly the window: free on the day
            'old1': D(40),       # past the window: free
            'cut1': D(400),      # cut for good, however old
        },
    }
    checks = [
        ('served yesterday is banned', 'fresh1' in banned(reg=reg, today=today)),
        ('served 30 days ago is free', 'edge1' not in banned(reg=reg, today=today)),
        ('served 40 days ago is free', 'old1' not in banned(reg=reg, today=today)),
        ('never_again is permanent', 'cut1' in banned(reg=reg, today=today)),
        ('the archive is free (pre-reset)', 'arch1' not in banned(reg=reg, today=today)),
        ('an undated lane id falls back to its cycle stamp',
         'old_deep' in banned(reg=reg, today=today)),
        ('a per-lane window shortens the rest',
         'old1' not in banned(reg={'dates': {'old1': D(10)}}, cfg={'repeat_days': 7}, today=today)
         and 'old1' in banned(reg={'dates': {'old1': D(10)}}, today=today)),
        ('a window of 0 bans nothing except cuts',
         banned(reg={'dates': {'fresh1': D(1)}}, days=0, today=today) == set()),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(('PASS ' if ok else 'FAIL ') + n)
    print(f'{len(checks) - len(bad)}/{len(checks)} fixtures')
    return 1 if bad else 0


def main(argv):
    if 'selftest' in argv:
        return selftest()
    if '--free' in argv:
        reg = load()
        for tid in sorted(free(reg=reg)):
            print(tid)
        return 0
    report()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
