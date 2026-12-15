#!/usr/bin/env python3
"""Strict one-pass gate for a lane plan — zero API calls, every breach in one run.

`apply_plan.py --dry` is the referee of record but stops at the first violation and only
knows a subset of the lane's own limits; `plan_sweep.py` prints many of the same checks but
still leaves the structural ones to the designer's word. This script closes the gap that has
actually shipped bad sets: a lane written with "warnings" that descended in tempo, broke its
energy register, kept sub-floor records, or concentrated ten slots in six artists.

usage:
  python3 strict_check.py <plan.json> [--lane NAME]
      [--valence-median-max 0.30] [--hot-band 0.35,0.45] [--hot-max 2] [--hot-not-in-first 3]

exit: 0 clean or warnings only · 1 any FAIL

Run it on the set that is LIVE now to prove it can fail before you trust it on a new plan.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tools'))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, os, sys, sqlite3
import statistics as st
from collections import Counter, defaultdict
FEAT = json.load(open(f'{ROOT}/features_cache.json'))
LANES = json.load(open(f'{ROOT}/tools/lanes.json'))
SERVED = json.load(open(f'{ROOT}/lanes/_served.json'))
try:
    PREVIEW = json.load(open(f'{ROOT}/.state/preview_loudness.json'))
except Exception:
    PREVIEW = {}

LIVE = defaultdict(set)
try:
    for lane, tid in sqlite3.connect(f'{ROOT}/taste.db').execute('select lane,track_id from lanes'):
        LIVE[lane].add(tid)
except Exception:
    pass


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


P = sys.argv[1]
plan = json.load(open(P))
lane = arg('--lane') or plan.get('lane')
cfg = LANES[lane]
tr = plan['tracks']

lo, hi = cfg['bpm']
floor = cfg.get('min_pop', 120_000)
# Scored mode (2026-12-15 trial): taste breaches WARN, validity breaches FAIL.
# Mirrors apply_plan.py SCORED — the two referees must agree or the builder
# iterates against whichever is stricter and the trial measures nothing.
SCORED = bool((cfg.get('scoring_v1') or {}).get('mode') == 'scored') or bool(cfg.get('discovery'))


def taste(msg, bucket):
    """Route a taste finding to warn in scored/discovery mode, else bucket."""
    return warn if SCORED else bucket


def eff(t):
    """Half-time correction: detectors double the pulse on drone/ambient material, so a raw
    measurement above 1.35x a slow lane's ceiling is halved before any step is measured."""
    t = float(t)
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t


rows = []
for i, x in enumerate(tr, 1):
    f = FEAT.get(x['id'], {})
    rows.append(dict(
        i=i, id=x['id'],
        bpm=eff(f.get('tempo') or x.get('bpm') or 0),
        name=f.get('name') or x.get('name'),
        artists=f.get('artists') or x.get('artists') or [],
        pop=f.get('pop'), en=f.get('energy'), va=f.get('valence'),
        lo=f.get('loudness'), prv=(PREVIEW.get(x['id']) or {}).get('preview_lufs'),
        min=(f.get('duration_ms') or 0) / 60000))

bad, warn = [], []
print(f"{'#':>2} {'bpm':>7} {'step':>6} {'en':>5} {'va':>5} {'pop':>8} {'dB':>6} {'min':>5}  track")
for r in rows:
    step = ''
    if r['i'] > 1:
        d = r['bpm'] - rows[r['i'] - 2]['bpm']
        step = f'{d:+.2f}'
        if d < -0.001:
            taste(flow := f'slot {r["i"]}: descending {d:+.2f} BPM into {r["name"]}', bad).append(flow)
        elif d > 2.5:
            taste(flow := f'slot {r["i"]}: step {d:+.2f} BPM over 2.5', bad).append(flow)
    if not (lo <= r['bpm'] <= hi):
        taste(flow := f'slot {r["i"]}: {r["bpm"]:.1f} BPM outside {lo}-{hi}', bad).append(flow)
    if r['pop'] is not None and r['pop'] < floor:
        taste(flow := f'slot {r["i"]}: reach {r["pop"]:,} under {floor:,} — {r["name"]}', bad).append(flow)
    if cfg.get('max_valence') is not None and r['va'] is not None and r['va'] > cfg['max_valence']:
        taste(flow := f'slot {r["i"]}: valence {r["va"]:.2f} over {cfg["max_valence"]} — {r["name"]}', bad).append(flow)
    ceil = cfg.get('max_loudness')
    if ceil is not None:
        if r['lo'] is not None and r['lo'] > ceil:
            taste(flow := f'slot {r["i"]}: {r["lo"]:.1f} dB louder than {ceil} — {r["name"]}', bad).append(flow)
        elif r['lo'] is None and r['prv'] is not None and r['prv'] > ceil - 4.8:
            taste(flow := f'slot {r["i"]}: preview {r["prv"]:.1f} LUFS over the cut for {ceil} dB — {r["name"]}', bad).append(flow)
        elif r['lo'] is None and r['prv'] is None:
            warn.append(f'slot {r["i"]}: loudness unmeasured, ceiling unproven — {r["name"]}')
    en_s = f"{r['en']:.2f}" if r['en'] is not None else '-'
    va_s = f"{r['va']:.2f}" if r['va'] is not None else '-'
    pop_s = f"{r['pop']:,}" if r['pop'] is not None else '?'
    db_s = f"{r['lo']:.1f}" if r['lo'] is not None else '?'
    print(f"{r['i']:2d} {r['bpm']:7.2f} {step:>6} {en_s:>5} {va_s:>5} {pop_s:>8} {db_s:>6} {r['min']:5.1f}  "
          f"{str(r['name'])[:40]} — {', '.join(r['artists'])[:38]}")

mins = sum(r['min'] for r in rows)
if len(tr) != cfg.get('min_len', len(tr)):
    bad.append(f'{len(tr)} tracks vs lane min_len {cfg.get("min_len")}')
if mins > cfg.get('max_minutes', 10 ** 9):
    bad.append(f'runtime {mins:.1f} min over {cfg["max_minutes"]}')
if cfg.get('max_track_minutes'):
    for r in rows:
        if r['min'] > cfg['max_track_minutes']:
            warn.append(f'{r["name"]}: {r["min"]:.1f} min over the {cfg["max_track_minutes"]}-min cap')

# artist cap counts EVERY credit token; concentration is judged on distinct leads
tok = Counter()
for r in rows:
    for a in r['artists']:
        tok[str(a).strip()] += 1
leads = {str(r['artists'][0]).strip() for r in rows if r['artists']}
for a, n in tok.items():
    if n > cfg.get('max_per_artist', 2):
        taste(flow := f'{a}: {n} credits over {cfg.get("max_per_artist")}', bad).append(flow)
if len(rows) >= 10 and len(leads) < 7:
    taste(flow := f'only {len(leads)} distinct lead artists for {len(rows)} slots', bad).append(flow)

ens = [r['en'] for r in rows if r['en'] is not None]
if cfg.get('register_band'):
    rlo, rhi = cfg['register_band']
    inb = [e for e in ens if rlo <= e <= rhi]
    if cfg.get('register_in_band_min') and len(inb) < cfg['register_in_band_min']:
        taste(flow := f'register: {len(inb)}/{len(ens)} inside {rlo}-{rhi}, need {cfg["register_in_band_min"]}', bad).append(flow)
    if cfg.get('register_median_max') and ens and st.median(ens) > cfg['register_median_max']:
        taste(flow := f'register: median energy {st.median(ens):.2f} over {cfg["register_median_max"]}', bad).append(flow)
if cfg.get('max_high_energy') is not None and cfg.get('high_energy_above'):
    n = sum(1 for e in ens if e >= cfg['high_energy_above'])
    if n > cfg['max_high_energy']:
        taste(flow := f'{n} records at/above {cfg["high_energy_above"]} energy, cap {cfg["max_high_energy"]}', bad).append(flow)
for a, b in zip(rows, rows[1:]):
    if a['en'] is not None and b['en'] is not None:
        d = b['en'] - a['en']
        if d > cfg.get('max_energy_jump', 9) or d < -abs(cfg.get('max_energy_fall', 9)):
            taste(flow := f'{a["name"]} -> {b["name"]}: energy {d:+.2f} outside the jump/fall limits', bad).append(flow)

# valence distribution: the lane may cap the median and how many bright records it tolerates
vmed = arg('--valence-median-max')
vas = [r['va'] for r in rows if r['va'] is not None]
if vmed and vas and st.median(vas) > float(vmed):
    bad.append(f'valence median {st.median(vas):.2f} over {vmed}')
hot_band, hot_max = arg('--hot-band'), arg('--hot-max')
if hot_band:
    hlo, hhi = [float(x) for x in hot_band.split(',')]
    hot = [r['i'] for r in rows if r['va'] is not None and hlo <= r['va'] <= hhi]
    if hot_max and len(hot) > int(hot_max):
        bad.append(f'{len(hot)} records in {hlo}-{hhi} valence, cap {hot_max}')
    if any(abs(a - b) == 1 for a in hot for b in hot):
        bad.append('two bright records adjacent')
    first = int(arg('--hot-not-in-first', 0))
    if first and any(i <= first for i in hot):
        bad.append(f'bright record inside the first {first} slots: {hot}')

# window density: every slot must sit in a 2-BPM window that could actually supply it
mw = cfg.get('min_window_candidates')
if mw:
    banned = set(SERVED.get('archive', []))
    for v in SERVED.get('lanes', {}).values():
        banned |= set(v)
    pool = [eff(f['tempo']) for tid, f in FEAT.items()
            if tid not in banned and f.get('tempo') and lo <= eff(f['tempo']) <= hi]
    for r in rows:
        c = sum(1 for t in pool if r['bpm'] - 1 <= t < r['bpm'] + 1)
        if c < mw:
            warn.append(f'slot {r["i"]} ({r["bpm"]:.1f}): window holds {c} legal candidates, want {mw}')

# registry: nothing already serving elsewhere, nothing held from the version being replaced
for r in rows:
    for other, ids in LIVE.items():
        if other != lane and r['id'] in ids:
            bad.append(f'{r["name"]} is live in {other}')
    if r['id'] in LIVE.get(lane, set()):
        bad.append(f'{r["name"]} is in the CURRENT {lane} set — full rotation forbids holds')

for b in bad:
    print('  FAIL', b)
for w in warn:
    print('  warn', w)
print(f"\n{len(tr)} tracks | {mins:.1f} min | {len(leads)} distinct leads | energy median "
      f"{st.median(ens) if ens else float('nan'):.2f} | valence median "
      f"{st.median(vas) if vas else float('nan'):.2f} | bpm {rows[0]['bpm']:.1f}->{rows[-1]['bpm']:.1f}")
print('VERDICT', 'FAIL' if bad else ('PASS with warnings' if warn else 'PASS'))
sys.exit(1 if bad else 0)
