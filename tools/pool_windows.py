#!/usr/bin/env python3
"""How much legal material sits in each 2-BPM window of a lane's band — the tail fix.

Approved 2026-11-15. The fall-off toward the bottom of a set is arithmetic before it is
taste: a lane climbs in tempo, and the top of every band is the thinnest slice of the
reach-qualified pool. A designer filling 12 slots from a band whose last three windows
hold 1-3 legal records each is forced to pad, and the padding lands at the bottom.

This prints, per lane, every 2-BPM window that is *legal to fill from* (>= N legal
candidates), the windows that are too thin to touch, and the resulting honest maximum
length. `apply_plan.py` enforces the same rule on every non-held, scored pick.

Legality is the pool_audit definition — present in THIS lane's harvest file, matching a
roster artist by token, inside the band, outside every ban, and either scored at or above
the lane floor or unscored (a bridge).

usage:
  python3 tools/pool_windows.py                 # every registered lane
  python3 tools/pool_windows.py Haze Trip       # named lanes
  python3 tools/pool_windows.py --min 4 --json out.json
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, statistics as st
# Calibrated 2026-11-16: preview LUFS vs trackify loudness, r=0.74, offset -4.3 dB; a -10 dB
# ceiling becomes -14.3 LUFS plus 0.5 dB of margin (Opus ruling) because a 30 s excerpt can open
# quiet over a loud body.
PREVIEW_CUT = -14.8
try:
    PREVIEW = json.load(open(os.path.join(ROOT, '.state', 'preview_loudness.json')))
except Exception:
    PREVIEW = {}
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  the registry is a rest window, not a permanent ban
FLOOR = 120_000
WINDOW = 2


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


MIN = int(arg('--min', 4))
WANT = [a for a in sys.argv[1:] if not a.startswith('--')]


def banned(cfg=None):
    """Ids still resting (repeat_days, default 30) or cut for good. See tools/served.py."""
    return served.banned(cfg=cfg)


def eff_bpm(tempo, lane):
    hi = LANES.get(lane, {}).get('bpm', [0, 999])[1]
    t = float(tempo)
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t


def artist_tokens(r):
    """features_cache stores artists either as a string ("A, B") or as a list — normalise both.
    Splitting a list's repr never matches the roster, which silently zeroed every tempoed lane."""
    a = r.get('artists')
    if isinstance(a, (list, tuple)):
        raw = [str(x) for x in a]
    else:
        raw = str(a or '').split(',')
    return [x.strip().strip("'\"[]").lower() for x in raw if x.strip()]


def legal(lane):
    """Every legal candidate for the lane, with its window key (None when untempoed)."""
    cfg = LANES[lane]
    lo, hi = cfg['bpm']
    # 0 is a legitimate floor (Trip's Colombian canon has no streaming reach), so presence
    # decides, not truthiness.
    floor = int(cfg['min_pop']) if 'min_pop' in cfg else FLOOR
    path = os.path.join(ROOT, f'lanes/{lane.lower()}_harvest.txt')
    if not os.path.exists(path):
        return None
    ban = banned(cfg)
    roster = {a.strip().lower() for a in cfg['artists']}
    avoid = [x.lower() for x in cfg.get('avoid', [])]
    out = []
    for tid in (l.strip() for l in open(path) if l.strip()):
        if not tid or tid in ban:
            continue
        r = FEAT.get(tid) or {}
        if not r.get('name'):
            continue
        tokens = artist_tokens(r)
        if not any(t in roster for t in tokens):
            continue
        if any(a in str(r.get('artists') or '').lower() for a in avoid):
            continue
        pop = r.get('pop')
        if isinstance(pop, int) and pop < floor:
            continue
        # Gate-aware legality (ruling 2026-11-16, §0.3): a candidate the valence ceiling will
        # refuse is not a candidate. Without this the window rule, the audit and the designer's
        # honest maximum all count records that can never ship.
        val = r.get('valence')
        if isinstance(val, (int, float)) and isinstance(cfg.get('max_valence'), (int, float)) \
                and val > cfg['max_valence']:
            continue
        # Loudness ceiling (second refresh, 2026-11-16): the same argument applies to the quiet
        # register. A record louder than the lane's ceiling, or one with no loudness at all when the
        # lane declares a ceiling, can never ship — so it is not a candidate and must not inflate the
        # window counts or the honest maximum.
        if isinstance(cfg.get('max_loudness'), (int, float)):
            lmax = cfg['max_loudness']
            lo_dB = r.get('loudness')
            if isinstance(lo_dB, (int, float)):
                if lo_dB > lmax:
                    continue
            else:
                pv = (PREVIEW.get(tid) or {}).get('preview_lufs')
                if not isinstance(pv, (int, float)) or pv > PREVIEW_CUT:
                    continue
        t = r.get('tempo')
        if not t:
            if cfg.get('allow_untempoed'):
                out.append({'id': tid, 'win': None, 'tempo': None, 'pop': pop,
                            'name': r.get('name'), 'artists': r.get('artists')})
            continue
        t = eff_bpm(t, lane)
        if not (lo - 2 <= t <= hi + 2):
            continue
        out.append({'id': tid, 'win': int(t // WINDOW) * WINDOW, 'tempo': round(t, 1),
                    'pop': pop, 'name': r.get('name'), 'artists': r.get('artists')})
    return out


def window_stat(v):
    scored = [c['pop'] for c in v if isinstance(c.get('pop'), int)]
    return {
        'n': len(v),
        'scored': len(scored),
        'unscored': len(v) - len(scored),
        'median_reach': int(st.median(scored)) if scored else None,
    }


def report(lane):
    cand = legal(lane)
    cfg = LANES[lane]
    if cand is None:
        return {'lane': lane, 'error': 'no harvest file', 'windows': {}, 'honest_max': 0,
                'untempoed': 0, 'candidates': 0}
    wins = {}
    for c in cand:
        if c['win'] is None:
            continue
        wins.setdefault(c['win'], []).append(c)
    legal_wins = {k: v for k, v in wins.items() if len(v) >= MIN}
    thin_wins = {k: v for k, v in wins.items() if len(v) < MIN}
    unscored = sum(1 for c in cand if not isinstance(c.get('pop'), int))
    # Honest maximum: a rising arc can take at most two records out of one 2-BPM window
    # (any more and the set stops being an ascent). Thin windows hold no slot at all, so the
    # arc skips those tempos — which is exactly what the rule means.
    if MIN <= 0:
        honest = None
    else:
        honest = sum(min(2, len(v)) for v in legal_wins.values())
    out = {
        'lane': lane,
        'band': cfg['bpm'],
        'floor': int(cfg['min_pop']) if 'min_pop' in cfg else FLOOR,
        'candidates': len(cand),
        'scored': len(cand) - unscored,
        'unscored': unscored,
        'untempoed': sum(1 for c in cand if c['win'] is None),
        'windows': {k: window_stat(v) for k, v in sorted(wins.items())},
        'legal_windows': sorted(legal_wins),
        'thin_windows': {k: len(v) for k, v in sorted(thin_wins.items())},
        'honest_max': honest,
        'min_window_candidates': MIN,
    }
    return out


def main():
    lanes = WANT or list(LANES)
    results = [report(l) for l in lanes]
    print(f'window rule: a slot may only be filled from a {WINDOW}-BPM window holding '
          f'>= {MIN} legal candidates\n')
    for r in results:
        if r.get('error'):
            print(f"{r['lane']}: {r['error']}")
            continue
        honest = ('n/a (window rule waived)' if r['honest_max'] is None else f"~{r['honest_max']} tracks")
        print(f"{r['lane']}  band {r['band'][0]}-{r['band'][1]}  floor {r['floor']:,}  "
              f"legal {r['candidates']} ({r['scored']} scored, {r['unscored']} unscored, "
              f"{r['untempoed']} untempoed)  honest max {honest}")
        for k, v in r['windows'].items():
            mark = 'LEGAL' if k in r['legal_windows'] else 'thin '
            reach = f"{v['median_reach']:,}" if v.get('median_reach') else '—'
            un = f" ({v['unscored']} unscored)" if v['unscored'] else ''
            print(f"   {k:>3}-{k + WINDOW - 1:<3} {v['n']:>3} cand{un:<14} median reach {reach:>9}  {mark}")
        if r['thin_windows']:
            print(f"   thin windows (cannot be filled): {r['thin_windows']}")
        print()
    jf = arg('--json')
    if jf:
        json.dump(results, open(jf, 'w'), indent=1)
        print('json ->', jf)


if __name__ == '__main__':
    main()
