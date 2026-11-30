#!/usr/bin/env python3
"""One-pass referee sweep for a lane plan: enumerate EVERY breach, not just the first.

`apply_plan.py` stops at the first violation, so a single --dry run never shows the
whole plan's problems (a plan rejected at track 2 once hid a valence breach at 9 and an
energy cliff at 5 behind it). This prints the complete list against the same lane config
and the same caches, and exits 1 if any gate fails.

usage: python3 plan_sweep.py <plan.json> [--lane Deep]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, os, sys
from collections import Counter
from statistics import median

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  rest window, not a permanent ban
try:
    import sqlite3 as _sq
    _LIVE = {r[0] for r in _sq.connect(os.path.join(ROOT, 'taste.db')).execute(
        'select track_id from lanes')}
except Exception:
    _LIVE = set()
try:
    PREVIEW = json.load(open(os.path.join(ROOT, '.state', 'preview_loudness.json')))
except Exception:
    PREVIEW = {}

plan_path = sys.argv[1]
plan = json.load(open(plan_path))
lane = sys.argv[sys.argv.index('--lane') + 1] if '--lane' in sys.argv else plan['lane']
cfg = LANES[lane]

bad, warn = [], []
DISCOVER = bool(cfg.get('discovery'))
STRUCTURAL = ('has no verified tempo', 'already served', 'appears twice')
def _bad(msg):
    (warn if DISCOVER and not any(k in msg for k in STRUCTURAL) else bad).append(msg)


def artists_of(tid, fallback=''):
    r = FEAT.get(tid) or {}
    a = r.get('artists')
    if isinstance(a, (list, tuple)):
        return [str(x) for x in a]
    xs = [x.strip().strip("'\"[]") for x in str(a or '').split(',') if x.strip()]
    return xs or [x.strip() for x in fallback.split(',') if x.strip()]


def eff_bpm(bpm):
    """Half-time correction: tempo detectors double drone/ambient pulses."""
    ceil_ = (cfg.get('bpm') or [None, None])[1]
    if bpm and ceil_ and ceil_ <= 110 and bpm > 1.35 * ceil_:
        return bpm / 2
    return bpm


tracks = plan['tracks']
n = len(tracks)
floor = int(cfg.get('min_pop', 120_000))
banned = served.banned(cfg=cfg) - _LIVE   # resting inside repeat_days, or cut for good          # a record already live in a lane is a hold, not a repeat

rows = []
for i, t in enumerate(tracks):
    tid = t['id']
    f = FEAT.get(tid) or {}
    raw = f.get('tempo') or t.get('bpm')
    rows.append(dict(
        i=i, tid=tid, name=t.get('name') or f.get('name') or tid,
        artist=', '.join(artists_of(tid, t.get('artist', ''))),
        bpm=eff_bpm(raw), en=f.get('energy'), va=f.get('valence'),
        dur=(f.get('duration_ms') or 0) / 60000, pop=f.get('pop'),
        held=bool(t.get('held')), verified=bool(f.get('tempo')),
    ))

for r in rows:
    tag = f'#{r["i"]+1} {r["name"]}'
    if not r['verified']:
        _bad(f'{tag}: no verified tempo in cache')
    if not r['held']:
        if r['pop'] is None:
            warn.append(f'{tag}: reach unscored — legal only as a hold or with a stated reason')
        elif r['pop'] < floor:
            _bad(f'{tag}: reach {r["pop"]:,} under the {floor:,} floor')
        if r['tid'] in banned:
            _bad(f'{tag}: already served (registry ban)')
    if r['va'] is not None and cfg.get('max_valence') is not None and r['va'] > cfg['max_valence']:
        _bad(f'{tag}: valence {r["va"]:.2f} over {cfg["max_valence"]}')
    lmax = cfg.get('max_loudness')
    if isinstance(lmax, (int, float)):
        loud = FEAT.get(r['tid'], {}).get('loudness')
        if isinstance(loud, (int, float)):
            if loud > lmax:
                _bad(f'{tag}: {loud:.1f} dB louder than the lane ceiling {lmax} dB')
        else:
            pv = (PREVIEW.get(r['tid']) or {}).get('preview_lufs')
            cut = round(lmax - 4.8, 1)
            if isinstance(pv, (int, float)):
                if pv > cut:
                    _bad(f'{tag}: preview {pv:.1f} LUFS over the {cut} cut that stands in for {lmax} dB')
            else:
                _bad(f'{tag}: no loudness value and no preview measurement - the {lmax} dB ceiling cannot be checked')
    if r['dur'] and cfg.get('max_track_minutes') and r['dur'] > cfg['max_track_minutes']:
        warn.append(f'{tag}: {r["dur"]:.2f} min over the {cfg["max_track_minutes"]} min cap — needs a stated reason')

for a, b in zip(rows, rows[1:]):
    edge = f'#{a["i"]+1}->#{b["i"]+2} {a["name"][:28]} → {b["name"][:28]}'
    if cfg.get('allow_untempoed') or cfg.get('min_window_candidates') == 0:
        pass  # sequenced by feel; tempo is measured and reported, never gated
    elif a['bpm'] is None or b['bpm'] is None:
        pass  # unmeasured seed, or a lane that does not sequence on tempo
    elif b['bpm'] - a['bpm'] < -0.005:
        _bad(f'{edge}: descending tempo {a["bpm"]:.3f} → {b["bpm"]:.3f}')
    elif b['bpm'] - a['bpm'] > 2.5:
        _bad(f'{edge}: step {b["bpm"] - a["bpm"]:.2f} BPM over 2.5')
    if a['en'] is not None and b['en'] is not None:
        d = b['en'] - a['en']
        if d < 0 and abs(d) > cfg.get('max_energy_fall', 1):
            _bad(f'{edge}: energy fall {d:+.2f} over -{cfg["max_energy_fall"]}')
        if d > 0 and d > cfg.get('max_energy_jump', 1):
            _bad(f'{edge}: energy jump {d:+.2f} over +{cfg["max_energy_jump"]}')

if cfg.get('min_len') and n < cfg['min_len']:
    _bad(f'{n} tracks, lane minimum {cfg["min_len"]}')
total_min = sum(r['dur'] for r in rows)
if cfg.get('max_minutes') and total_min > cfg['max_minutes']:
    _bad(f'runtime {total_min:.1f} min over the {cfg["max_minutes"]} min cap')

credits = Counter()
for r in rows:
    for a in {x.strip().lower() for x in r['artist'].split(',') if x.strip()}:
        credits[a] += 1
cap = cfg.get('max_per_artist', 2)
for a, c in credits.items():
    if c > cap:
        _bad(f'artist "{a}" credited {c} times, cap {cap}')

distinct = len({r['artist'].split(',')[0].strip().lower() for r in rows})
if n >= 10 and distinct < 7:
    warn.append(f'only {distinct} distinct lead artists across {n} slots')

if cfg.get('register_band'):
    lo, hi = cfg['register_band']
    inband = [r for r in rows if r['en'] is not None and lo <= r['en'] <= hi]
    if len(inband) < cfg.get('register_in_band_min', 0):
        _bad(f'register: {len(inband)} of {n} inside {lo}–{hi} energy, need {cfg["register_in_band_min"]}')
    if cfg.get('register_median_max') is not None:
        med = median([r['en'] for r in rows if r['en'] is not None])
        if med > cfg['register_median_max']:
            _bad(f'register: median energy {med:.2f} over {cfg["register_median_max"]}')
    thick = cfg.get('high_energy_above', 0.85)
    hi_e = [r for r in rows if r['en'] is not None and r['en'] >= thick]
    if cfg.get('max_high_energy') is not None and len(hi_e) > cfg['max_high_energy']:
        _bad(f'register: {len(hi_e)} at {thick}+ energy, cap {cfg["max_high_energy"]}')

print(f'PLAN {plan_path} · lane {lane} · {n} tracks · {total_min:.1f} min')
print(f'{"#":>3} {"bpm":>7} {"en":>5} {"va":>5} {"pop":>9} {"len":>6}  track')
for r in rows:
    en = '?' if r['en'] is None else f'{r["en"]:.2f}'
    va = '?' if r['va'] is None else f'{r["va"]:.2f}'
    pop = '?' if r['pop'] is None else f'{r["pop"]:,}'
    bpm = '   —   ' if r['bpm'] is None else f'{r["bpm"]:7.3f}'
    print(f'{r["i"]+1:>3} {bpm:>7} {en:>5} {va:>5} {pop:>9} {r["dur"]:6.2f}  '
          f'{"HOLD " if r["held"] else "     "}{r["name"][:44]} — {r["artist"][:44]}')
print()
for b in bad:
    print('  RED  ', b)
for w in warn:
    print('  WARN ', w)
if not bad and not warn:
    print('  clean')
sys.exit(1 if bad else 0)