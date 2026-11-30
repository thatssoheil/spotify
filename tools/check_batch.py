#!/usr/bin/env python3
"""Batch referee — the checks that only exist across lanes, plus the blend ratio.

apply_plan.py referees one lane at a time and cannot see the other seven plans, so three
classes of mistake survive it: the same record designed into two lanes, the same recording
under two ids (single vs album), and a plan whose held count ignored the brief. This runs
before any write and refuses the batch, not the lane.

usage:
  python3 check_batch.py --date 20261110 --keep Haze=4,Deep=4,Room=3 [--plans DIR]
exit 1 if anything is wrong.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, glob, collections
LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
sys.path.insert(0, SKILL_SCRIPTS)


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


DATE = arg('--date')
PLANS = arg('--plans', os.path.join(ROOT, 'plans'))
KEEP = {}
for kv in (arg('--keep') or '').split(','):
    if '=' in kv:
        k, v = kv.split('=')
        KEEP[k.strip()] = int(v)


def live_lane(lane):
    """Current contents of the lane, ids only — a hold is 'already in this lane'."""
    import sqlite3
    db = os.path.join(ROOT, 'taste.db')
    c = sqlite3.connect(db)
    try:
        rows = c.execute('SELECT track_id FROM lanes WHERE lane=?', (lane,)).fetchall()
        return {r[0] for r in rows}
    except sqlite3.Error:
        return set()
    finally:
        c.close()


def main():
    FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
    cands = sorted(glob.glob(os.path.join(PLANS, f'*-{DATE}*.json'))) if DATE else \
        sorted(p for p in glob.glob(os.path.join(PLANS, '*.json')) if not p.endswith('_claimed_ids.json'))
    # One plan per lane, newest wins. The old glob demanded the filename END at the date, so a
    # re-designed plan named `...-20261115b.json` was silently dropped and the superseded one was
    # referee'd in its place — the batch passed a six-track Haze while a ten-track one sat beside it.
    by_lane = {}
    for pth in cands:
        try:
            ln = json.load(open(pth)).get('lane') or os.path.basename(pth).split('-')[0].capitalize()
        except Exception:
            continue
        by_lane.setdefault(ln, []).append(pth)
    routes = []
    for ln, plist in by_lane.items():
        plist.sort(key=os.path.getmtime)
        routes.append(plist[-1])
        if len(plist) > 1:
            print(f'note: {ln} — using {os.path.basename(plist[-1])}, ignoring '
                  f'{", ".join(os.path.basename(x) for x in plist[:-1])}')
    bad = []
    by_id, by_name = {}, collections.defaultdict(list)
    per_lane = {}

    for path in routes:
        plan = json.load(open(path))
        if 'tracks' not in plan:
            continue                      # a report/registry dump, not a plan
        lane = plan.get('lane') or os.path.basename(path).split('-')[0].capitalize()
        tr = plan.get('tracks') or []
        cur = live_lane(lane)
        held = [t for t in tr if t['id'] in cur]
        new = [t for t in tr if t['id'] not in cur]
        per_lane[lane] = (len(tr), len(held), len(new))

        want = KEEP.get(lane)
        if want is not None and len(held) != want:
            bad.append(f'{lane}: held {len(held)}, brief said {want}')
        if len(tr) < 4 or len(tr) > 20:
            bad.append(f'{lane}: {len(tr)} tracks — outside 4-20')
        for t in tr:
            f = FEAT.get(t['id']) or {}
            pop = f.get('pop')
            # The floor is per lane (`min_pop` in lanes.json): dub techno runs 40k and the
            # Colombian repertoire runs 0 on purpose. A hard-coded 120k here flagged live,
            # already-accepted Deep and Broken records every cycle — a false red hides a real one.
            floor = LANES.get(lane, {}).get('min_pop', 120000)
            if isinstance(pop, int) and pop < floor and t['id'] not in cur:
                bad.append(f"{lane}: {t.get('name')} pop {pop} < {floor} floor")
            if t['id'] in by_id:
                bad.append(f"duplicate id across lanes: {t.get('name')} in {by_id[t['id']]} and {lane}")
            by_id[t['id']] = lane
            art = (t.get('artist') or (f.get('artists') or [''])[0] or '')
            key = (str(t.get('name', '')).strip().lower(), str(art).split(',')[0].strip().lower())
            by_name[key].append(lane)
        # per-artist cap across the plan
        cnt = collections.Counter()
        for t in tr:
            f = FEAT.get(t['id']) or {}
            names = f.get('artists') or [t.get('artist') or '']
            lead = str(names[0]).strip().lower() if names else ''
            if not lead:
                continue          # Classical plans are curated by work/performer, not artist
            cnt[lead] += 1
        for a, n in cnt.items():
            if n > 2:
                bad.append(f'{lane}: {a} appears {n}x (cap 2)')

    for key, lanes in by_name.items():
        if len(set(lanes)) > 1:
            bad.append(f"same recording under two ids: '{key[0]}' — {key[1]} in {', '.join(lanes)}")

    print(f"{'lane':8s} {'tracks':>6s} {'held':>5s} {'new':>4s} {'target held':>11s}")
    for lane, (n, h, nw) in sorted(per_lane.items()):
        print(f'{lane:8s} {n:6d} {h:5d} {nw:4d} {str(KEEP.get(lane, "-")):>11s}')
    print(f'\ncross-lane ids: {len(by_id)} unique in {sum(v[0] for v in per_lane.values())} slots')

    if bad:
        print(f'\nFAIL — {len(bad)} problem(s):')
        for b in bad:
            print('  -', b)
        return 1
    print('\nPASS — no cross-lane duplicates, no sub-floor strangers, held counts match the brief')
    # Claim from the same routes this run refereed — a second, looser glob here rewrote the
    # claim file from the superseded plan (six Haze ids claimed while ten were applied), so the
    # next designer was free to take four records already in a lane.
    claimed = {}
    for path in routes:
        lane = json.load(open(path)).get('lane') or os.path.basename(path).split('-')[0].capitalize()
        for t in json.load(open(path)).get('tracks', []):
            claimed[t['id']] = lane
    json.dump(claimed, open(os.path.join(PLANS, '_claimed_ids.json'), 'w'), indent=1)
    print(f'wrote {os.path.join(PLANS, "_claimed_ids.json")} ({len(claimed)} ids)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
