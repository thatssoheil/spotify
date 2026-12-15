#!/usr/bin/env python3
"""Lane vibe centroid + candidate scoring (restrategize trial, 2026-12-15).

The lane's centre is measured from behaviour, not prose: records Soheil KEPT
(live at grading) or that PLAYED with positive dwell in the verdicts ledger
(feedback/lane-verdicts.jsonl), across all rows for the lane. Features:
energy, valence, danceability, loudness — normalised by the cache-wide
spread so no axis dominates by units. Candidate score (higher = closer):

  vibe    = -distance_to_centroid (Euclidean over standardised E/V/D/L)
  reach   = log10(pop) scaled 0..1 (unscored = 0.35 neutral prior)
  fresh   = served-recency decay: 1.0 if never served, else age/repeat_days
            capped at 1.0 (never_again excluded entirely by callers)

Combined per-lane weights live in lanes.json scoring_v1.weights.
This is a ranking aid for the deck seats, not a referee: apply_plan.py
validates validity; the critic judges world/arc. Zero API calls.

usage:
  python3 tools/centroid.py                # print every lane centroid
  python3 tools/centroid.py Deep           # centroid + top-25 scored pool
  python3 tools/centroid.py Deep --top 40  # scored pool size for briefs
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT  # noqa: E402
import json, math, os, sys, datetime

FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
VERDICTS = os.path.join(ROOT, 'feedback/lane-verdicts.jsonl')
AXES = ['energy', 'valence', 'danceability', 'loudness']


def _spread():
    out = {}
    for ax in AXES:
        vals = [f[ax] for f in FEAT.values() if isinstance(f.get(ax), (int, float))]
        vals.sort()
        if vals:
            out[ax] = (vals[len(vals)//2], max(vals[max(0, len(vals)*3//4)-1] - vals[len(vals)*10//100], 1e-6))
        else:
            out[ax] = (0.0, 1.0)
    return out


SPREAD = _spread()


def _vec(f):
    v = []
    for ax in AXES:
        x = f.get(ax)
        if isinstance(x, (int, float)):
            med, sc = SPREAD[ax]
            v.append(((x - med) / sc, 1.0))
        else:
            v.append((0.0, 0.0))
    return v


def centroid_ids(lane):
    """Kept (live) + positively-played ids for the lane, from the ledger."""
    ids = set()
    if not os.path.exists(VERDICTS):
        return ids
    for line in open(VERDICTS):
        try:
            row = json.loads(line)
        except Exception:
            continue
        if row.get('lane') != lane:
            continue
        for tid in ((row.get('live') or {}).get('ids') or []):
            ids.add(tid)
        for v in row.get('verdicts') or []:
            if v.get('kind') == 'play' and (v.get('weight') or 0) > 0:
                ids.add(v.get('id'))
    return {i for i in ids if i}


def centroid(lane):
    ids = [i for i in centroid_ids(lane) if FEAT.get(i)]
    if not ids:
        return None, 0
    sums = [[0.0, 0] for _ in AXES]
    for tid in ids:
        v = _vec(FEAT[tid])
        for j, (x, w) in enumerate(v):
            if w:
                sums[j][0] += x
                sums[j][1] += 1
    cen = [s[0] / s[1] if s[1] else None for s in sums]
    return cen, len(ids)


def vibe_dist(f, cen):
    if cen is None:
        return None
    v = _vec(f)
    tot, n = 0.0, 0
    for (x, w), c in zip(v, cen):
        if w and c is not None:
            tot += (x - c) ** 2
            n += 1
    return math.sqrt(tot / n) if n else None


def eff_tempo(f, cfg):
    t = f.get('tempo')
    if t is None:
        return None
    t = float(t)
    hi = (cfg.get('bpm') or [0, 999])[1]
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    if t > cfg.get('halve_above', 400):
        return t / 2
    return t


def served_age(tid, smap, today):
    when = smap.get(tid)
    return None if when is None else (today - when).days


def score_pool(lane, smap=None, today=None, ids=None):
    """Scored candidates: tempoed, in-band (eff), not never_again, not live,
    not banned-inside-3d. If `ids` is given, scoring is restricted to that
    set (the legal pool from pool_windows/design_brief) — the world gate
    stays upstream; this ranks within the legal pool, it does not replace it.
    Without `ids` it ranks the whole cache (diagnostic only)."""
    import served as _served
    cfg = LANES[lane]
    if smap is None:
        smap = _served.served_map()
    today = today or datetime.date.today()
    cen, _n = centroid(lane)
    repeat = _served.repeat_days(cfg)
    never = set((SERVED.get('never_again') or []))
    if ids is not None:
        never = never | (set(ids) - set(FEAT))  # no-op guard; ids already legal-filtered
    out = []
    src = ((tid, FEAT[tid]) for tid in ids if tid in FEAT) if ids is not None else FEAT.items()
    for tid, f in src:
        if tid in never and ids is None:
            continue
        if not f.get('name') or not f.get('tempo'):
            continue
        eff = eff_tempo(f, cfg)
        lo, hi = cfg.get('bpm') or [0, 999]
        if not (lo - 0.5 <= eff <= hi + 0.5):
            continue
        age = served_age(tid, smap, today)
        if age is not None and age < 3:
            continue
        dist = vibe_dist(f, cen)
        pop = f.get('pop')
        reach = (math.log10(pop) - 3.0) / 3.0 if isinstance(pop, int) and pop > 0 else 0.35
        reach = max(0.0, min(1.2, reach))
        fresh = 1.0 if age is None else min(1.0, age / max(repeat, 1))
        w = (cfg.get('scoring_v1') or {}).get('weights') or {}
        wv, wr, wf = w.get('vibe', 1.0), w.get('reach_log', 0.35), w.get('fresh_decay', 0.5)
        vibe = -dist if dist is not None else -1.5
        total = wv * vibe + wr * reach + wf * fresh
        out.append({'id': tid, 'name': f.get('name'), 'artists': str(f.get('artists')),
                    'eff': round(eff, 1), 'E': f.get('energy'), 'V': f.get('valence'),
                    'pop': pop, 'dist': None if dist is None else round(dist, 3),
                    'reach': round(reach, 2), 'fresh_age': age,
                    'score': round(total, 3)})
    out.sort(key=lambda r: -r['score'])
    return out, cen


def main():
    lane = sys.argv[1] if len(sys.argv) > 1 else None
    top = 25
    if '--top' in sys.argv:
        top = int(sys.argv[sys.argv.index('--top') + 1])
    if not lane:
        for ln in LANES:
            cen, n = centroid(ln)
            ride = (LANES[ln].get('scoring_v1') or {}).get('mode')
            if cen:
                print(f'{ln:10} n={n:3} centroid(Ez,Vz,Dz,Lz)=' +
                      ' '.join('—' if c is None else f'{c:+.2f}' for c in cen) +
                      (f'  [scored]' if ride == 'scored' else ''))
            else:
                print(f'{ln:10} n=0  no centroid (no kept/played evidence)')
        return
    rows, cen = score_pool(lane)
    cfg = LANES[lane]
    print(f'{lane}: centroid n={len(centroid_ids(lane))} ' +
          (' '.join('—' if c is None else f'{c:+.2f}' for c in cen) if cen else 'NONE'))
    print(f'scored pool: {len(rows)} candidates (tempoed, in-band, age>=3d or never)')
    head = rows[:top]
    for i, r in enumerate(head, 1):
        print(f"  {i:2d}. {r['score']:+.2f} d={r['dist']} pop={r['pop']} age={r['fresh_age']} "
              f"{r['eff']}bpm E{r['E']} V{r['V']} — {r['name']} — {r['artists'][:44]}")


if __name__ == '__main__':
    main()
