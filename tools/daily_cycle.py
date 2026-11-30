#!/usr/bin/env python3
"""Daily pass over every lane: measure, decide what is due, and ready the brief.

Soheil, 2026-11-23, two instructions this file obeys:

  * "i want all recurated on a daily basis with proper quota management on the spotify and composeio
    api so we dont face limitations"
  * "i always want the new recuration to fully replace tracks, you can use tracks from previous
    versions but avoid keeping a track from the latest version so my ears dont get bored"

Consequence, and it is the whole design: a re-cut is a FULL ROTATION - every track replaced, nothing
from the version currently live. There is therefore no such thing as a small automatic repair any
more: a top-up that keeps nine records would break the rule. So the daily pass spends **zero API
calls**, and its job is to:

  1. measure every lane from the local database (dwell per track, plays in the window);
  2. read the rotation clock in `lanes/_served.json` -> `cycles[lane]`;
  3. name the lanes that are DUE - the set failed, or it has stood longer than the lane's
     `rotate_days` - and rank them, worst first;
  4. with `--brief`, write the brief for the top lane so a design round costs nothing to start.

The write itself stays a separate, deliberate step: designer -> `plan_sweep.py` -> `apply_plan.py`
(3 calls: read the live set, write, read back).

Usage:
  python3 daily_cycle.py              # measure, queue, write the report
  python3 daily_cycle.py --brief      # also build the brief for the top due lane
  python3 daily_cycle.py --dry        # print only
  python3 daily_cycle.py --lane Gilt  # one lane
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, subprocess, sqlite3, datetime, statistics
STATE = os.path.join(ROOT, '.state')
DB = os.path.join(ROOT, 'taste.db')
PLANS = os.path.join(ROOT, 'plans')
REPORTS = os.path.join(ROOT, 'reports')
sys.path.insert(0, SKILL_SCRIPTS)
import refresh_likes as rl

FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))

DEAD_BELOW = 0.35          # played for less than a third of its length
LOOKBACK_DAYS = 21


def args():
    a = {'dry': '--dry' in sys.argv, 'brief': '--brief' in sys.argv, 'lane': None}
    for i, x in enumerate(sys.argv):
        if x == '--lane':
            a['lane'] = sys.argv[i + 1]
    return a


def eff_bpm(tempo, lane):
    ceil_ = (LANES.get(lane, {}).get('bpm') or [None, None])[1]
    if tempo and ceil_ and ceil_ <= 110 and tempo > 1.35 * ceil_:
        return tempo / 2
    return tempo


def lane_tracks(con, lane):
    rows = con.execute(
        """select l.position, t.id, t.name, t.artists from lanes l join tracks t on t.id=l.track_id
           where l.lane=? order by l.position""", (lane,)).fetchall()
    return [{'pos': p, 'id': tid, 'name': name, 'artist': arts,
             'bpm': eff_bpm((FEAT.get(tid) or {}).get('tempo'), lane)} for p, tid, name, arts in rows]


def dwell_by_track(con, since):
    """gap to the next play, divided by the record's length. Median per track."""
    rows = con.execute(
        """select p.track_id, p.played_at, t.duration_ms
           from plays p join tracks t on t.id=p.track_id
           where p.played_at >= ? order by p.played_at""", (since,)).fetchall()
    ratios = {}
    for i, (tid, at, dur) in enumerate(rows):
        if not dur:
            continue
        try:
            t0 = datetime.datetime.fromisoformat(at.replace('Z', '+00:00'))
        except Exception:
            continue
        if i + 1 < len(rows):
            try:
                t1 = datetime.datetime.fromisoformat(rows[i + 1][1].replace('Z', '+00:00'))
            except Exception:
                continue
            gap = (t1 - t0).total_seconds()
        else:
            gap = dur / 1000
        ratios.setdefault(tid, []).append(min(gap / (dur / 1000), 12.0))
    return {k: statistics.median(v) for k, v in ratios.items()}


def standing_days(lane):
    c = (SERVED.get('cycles') or {}).get(lane)
    if not c:
        return None
    try:
        return (datetime.datetime.now() - datetime.datetime.fromisoformat(c)).days
    except Exception:
        return None


def verdict(tracks, dwell, plays):
    dead = [t for t in tracks if t['id'] in dwell and dwell[t['id']] < DEAD_BELOW]
    unplayed = [t for t in tracks if t['id'] not in dwell]
    if not tracks:
        return 'empty', 'no tracks in the registry'
    if len(dead) >= max(2, round(0.4 * len(tracks))):
        return 'spent', f'{len(dead)} of {len(tracks)} cut short (dwell < {DEAD_BELOW})'
    if plays == 0:
        return 'cold', 'not entered once in the window'
    if dead:
        return 'wearing', f'{len(dead)} of {len(tracks)} cut short'
    return 'ok', f'{len(tracks) - len(unplayed)} of {len(tracks)} played through'


def main():
    a = args()
    con = sqlite3.connect(DB)
    since = (datetime.date.today() - datetime.timedelta(days=LOOKBACK_DAYS)).isoformat()
    dwell = dwell_by_track(con, since)
    b = rl.budget_state()
    cd = rl.cooldown_state()

    lanes = [a['lane']] if a['lane'] else [l for l in LANES if not LANES[l].get('frozen')]
    rows, due = [], []
    for lane in lanes:
        tracks = lane_tracks(con, lane)
        plays = con.execute(
            """select count(*) from plays p join lanes l on l.track_id=p.track_id and l.lane=?
               where p.played_at >= ?""", (lane, since)).fetchone()[0]
        kind, why = verdict(tracks, dwell, plays)
        age = standing_days(lane)
        rotate_after = int(LANES.get(lane, {}).get('rotate_days', 5))
        # A set written today has no plays yet by definition: reading that as "cold" queued the lane
        # it had just replaced (2026-11-23, Broken: written at 13:05, condemned at 13:06).
        if age is not None and age < 1 and kind == 'cold':
            kind, why = 'fresh', 'written today - no play data yet'
        reason = None
        if kind in ('spent', 'cold'):
            reason = why
        elif age is None:
            reason = 'no rotation clock yet (set written before the clock existed) - re-cut to start it'
        elif age >= rotate_after:
            reason = f'the set has stood {age} days (rotation is every {rotate_after})'
        rows.append({'lane': lane, 'n': len(tracks), 'plays': plays, 'kind': kind, 'why': why,
                     'age': age, 'due': reason, 'tracks': tracks})
        if reason:
            due.append((lane, reason, kind, age))

    due.sort(key=lambda x: (0 if x[2] in ('spent', 'cold') else 1, -(x[3] if x[3] is not None else 999)))

    lines = [f'# Daily lane pass - {datetime.date.today().isoformat()}', '']
    lines.append(f'quota: {b["used"]}/{b["cap"]} calls used today'
                 + (f', cooldown until {cd["until"]}' if cd else ', no cooldown')
                 + ' - this pass spends none')
    lines.append('')
    lines.append('| lane | tracks | plays (21d) | standing | verdict | due? |')
    lines.append('|---|---|---|---|---|---|')
    for r in rows:
        age = '-' if r['age'] is None else f"{r['age']}d"
        lines.append(f"| {r['lane']} | {r['n']} | {r['plays']} | {age} | {r['kind']} - {r['why'][:64]} | "
                     f"{'**YES**' if r['due'] else 'no'} |")
    lines.append('')
    if due:
        lines.append(f"**Next full rotation: {due[0][0]}** - {due[0][1]}")
        for lane, reason, kind, age in due[1:]:
            lines.append(f'- queued behind it: {lane} - {reason}')
        lines.append('')
        lines.append('A re-cut replaces every track in the lane; the version live now is never kept. '
                     '`design_brief.py <lane> --to <n>` is already a full rotation, `plan_sweep.py` vets '
                     'all faults in one pass, `apply_plan.py` writes it in 3 calls.')
    else:
        lines.append('Nothing is due: every set is playing through and standing inside its rotation window.')
    report = '\n'.join(lines)

    if a['dry']:
        print(report)
        print('\n(dry run - nothing written)')
        return

    os.makedirs(REPORTS, exist_ok=True)
    os.makedirs(STATE, exist_ok=True)
    qpath = os.path.join(STATE, 'design-queue.json')
    json.dump({lane: {'said': datetime.date.today().isoformat(), 'why': reason}
               for lane, reason, _, _ in due}, open(qpath, 'w'), indent=1)

    if a['brief'] and due:
        lane = due[0][0]
        n = int(LANES[lane].get('slots') or len(next(r for r in rows if r['lane'] == lane)['tracks']) or 10)
        p = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'design_brief.py'), lane, '--to', str(n)],
                           capture_output=True, text=True)
        tail = ((p.stdout or '') + (p.stderr or '')).strip().splitlines()
        report += f"\n\nbrief ready: {tail[-1] if tail else 'FAILED'}"

    open(os.path.join(REPORTS, f'daily-{datetime.date.today():%Y%m%d}.md'), 'w').write(report + '\n')
    print(report)
    print(f'\nbudget after: {rl.budget_state()["used"]}/{rl.budget_state()["cap"]}')


if __name__ == '__main__':
    main()
