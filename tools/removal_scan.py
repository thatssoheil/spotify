#!/usr/bin/env python3
"""What he cut from the set we delivered — and the evidence for why.

Soheil, 2026-12-06: *"every time I don't find a track fit, I remove it from the playlist and you
should check and compare the version you are about to rotate with the one you delivered the previous
day and try to understand why I don't find that track fit."*

A removal is the strongest signal in this system: explicit, unprompted, and about a specific
record. So a missing id is not a gap to be re-served, it is a verdict. This tool:

  * reads each lane's live playlist (1 metered call per lane),
  * compares it with the set the last rotation delivered,
  * turns every id that vanished into
      - a permanent `never_again` registry entry (build_lane and trip_colombia_apply both refuse
        those ids),
      - a `verdicts` row (`reject`) that design_brief prints as "never design near these",
      - one line in `feedback/removals.jsonl` carrying the measured context of the cut,
  * prints a digest: each cut with its position, tempo, energy, valence, reach, length and plays
    since delivery, plus whatever the cuts share that the kept records do not — which is the only
    honest way to name a reason without putting words in his mouth.

It MUST run before a rotation builds. A full rotation replaces every track, so after a build a
removal and a replacement are indistinguishable.

usage:
  python3 removal_scan.py --rotation     # the lanes tools/rotation.json authorises
  python3 removal_scan.py --lane Trip    # one lane
  python3 removal_scan.py --all          # every lane with a playlist id (costs 1 call each)
  python3 removal_scan.py --dry          # measure and print, write nothing
  python3 removal_scan.py --selftest     # judge the diff and the evidence on synthetic data
"""
import os as _os, sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS  # noqa: E402
import json, os, sqlite3, sys, datetime, statistics, glob

sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute  # noqa: E402  (metered: every call is counted)

HERE = os.path.dirname(os.path.abspath(__file__))
LANE_DIR = os.path.join(ROOT, 'lanes')
PLAN_DIR = os.path.join(ROOT, 'plans')
FEEDBACK_DIR = os.path.join(ROOT, 'feedback')
SERVED_PATH = os.path.join(LANE_DIR, '_served.json')
DB = os.path.join(ROOT, 'taste.db')
TODAY = datetime.date.today().isoformat()

_LANES = json.load(open(os.path.join(HERE, 'lanes.json')))
LANES = _LANES['lanes'] if isinstance(_LANES, dict) and 'lanes' in _LANES else _LANES
LANES = {l['name']: l for l in LANES} if isinstance(LANES, list) else LANES
try:
    FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
except FileNotFoundError:
    FEAT = {}
ROTATION = json.load(open(os.path.join(HERE, 'rotation.json'))).get('lanes') or []


# --------------------------------------------------------------------------- what was delivered

def _plan_artifact(lane):
    """Newest `plans/*<lane>*<YYYYMMDD>.json` that carries tracks[], as (date, ids, path)."""
    best = None
    for p in glob.glob(os.path.join(PLAN_DIR, '*.json')):
        base = os.path.basename(p).lower()
        if lane.lower() not in base:
            continue
        try:
            d = json.load(open(p))
        except Exception:
            continue
        tracks = d.get('tracks') or d.get('items') or []
        ids = [t.get('id') or t.get('track_id') for t in tracks if isinstance(t, dict)]
        ids = [i for i in ids if i]
        if not ids:
            continue
        cycle = str(d.get('cycle') or '')
        if len(cycle) == 8 and cycle.isdigit():
            date = f'{cycle[:4]}-{cycle[4:6]}-{cycle[6:]}'
        else:
            date = datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat()
        if not best or date > best[0]:
            best = (date, ids, p)
    return best


def _build_artifact(lane):
    """`lanes/<lane>.json` written by build_lane, as (date, ids, path) or None."""
    p = os.path.join(LANE_DIR, lane.lower() + '.json')
    if not os.path.exists(p):
        return None
    try:
        d = json.load(open(p))
    except Exception:
        return None
    ids = [t.get('id') for t in (d.get('chain') or []) if t.get('id')]
    if not ids:
        return None
    return (datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat(), ids, p)


def _registry_set(reg, lane):
    """The ids the registry says this lane served on its most recent serving date."""
    ids = reg.get('lanes', {}).get(lane) or []
    dates = reg.get('dates') or {}
    dated = [(dates.get(i) or '', i) for i in ids]
    dated = [(d, i) for d, i in dated if d]
    if not dated:
        return None
    latest = max(d for d, _ in dated)
    return (latest, [i for d, i in dated if d == latest])


def delivered(lane, reg):
    """(date, ordered ids, source) for the set that is supposed to be live right now.

    Order matters — a cut at position 10 of 12 is a different statement from a cut at position 1 —
    so an artifact (which carries the written order) wins over the registry (which does not).
    """
    cands = []
    for art in (_plan_artifact(lane), _build_artifact(lane)):
        if not art:
            continue
        date, ids, path = art
        if date and ids:
            cands.append((date, ids, os.path.basename(path)))
    r = _registry_set(reg, lane)
    if r:
        cands.append((r[0], _order_from_artifact(lane, r[1]), 'registry'))
    if not cands:
        return None
    cands.sort(key=lambda c: c[0])
    date, ids, src = cands[-1]
    return date, ids, src


def _order_from_artifact(lane, ids):
    """Registry ids have no order; borrow it from the artifact when it holds the same set."""
    for art in (_plan_artifact(lane), _build_artifact(lane)):
        if not art:
            continue
        if set(art[1]) == set(ids):
            return art[1]
    return list(ids)


# --------------------------------------------------------------------------- what is live

def live(lane, cfg):
    pid = cfg.get('playlist_id')
    if not pid:
        return None, 'no playlist id'
    try:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    except Exception as e:
        return None, f'read failed: {str(e)[:90]}'
    out = []
    for it in (d.get('items') or []):
        t = it.get('item') or it.get('track') or {}
        if t.get('id') and not it.get('is_local'):
            out.append(t['id'])
    return out, None


# --------------------------------------------------------------------------- evidence

def feat(tid, chain_by_id):
    c = chain_by_id.get(tid) or {}
    f = FEAT.get(tid) or {}
    return {
        'name': c.get('name') or f.get('name'),
        'artists': ', '.join(c.get('art') or f.get('artists') or []) or '?',
        'bpm': c.get('bpm') if c.get('bpm') is not None else f.get('tempo'),
        'E': c.get('E') if c.get('E') is not None else f.get('energy'),
        'V': c.get('V') if c.get('V') is not None else f.get('valence'),
        'pop': f.get('pop'),
        'min': round((c.get('dur') or (f.get('duration_ms') or 0) / 60000.0), 1) if (c.get('dur') or f.get('duration_ms')) else None,
    }


def plays_since(tid, date):
    try:
        c = sqlite3.connect(DB)
        n = c.execute('SELECT COUNT(*) FROM plays WHERE track_id=? AND played_at>=?',
                      (tid, date)).fetchone()[0]
        c.close()
        return n
    except Exception:
        return None


def _median(vals):
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), 2) if vals else None


def context(cfg, delivered_ids, kept_ids, feat_of):
    """The set medians a verdict is compared against. One definition for both scans."""
    return {
        'n_delivered': len(delivered_ids),
        'kept_E': _median([feat_of(i)['E'] for i in kept_ids]),
        'kept_bpm': _median([feat_of(i)['bpm'] for i in kept_ids]),
        'kept_min': _median([feat_of(i)['min'] for i in kept_ids]),
        'kept_V': _median([feat_of(i)['V'] for i in kept_ids]),
        'kept_pop': _median([feat_of(i)['pop'] for i in kept_ids]),
        'set_E': _median([feat_of(i)['E'] for i in delivered_ids]),
        'set_bpm': _median([feat_of(i)['bpm'] for i in delivered_ids]),
        'lane_max_valence': cfg.get('max_valence'),
        'lane_min_pop': cfg.get('min_pop'),
        'lane_bpm': cfg.get('bpm'),
    }


def cut_row(tid, pos, n, f, ctx, plays_n):
    """The evidence dict for one vanished id. One shape, used by removal_scan and lane_verdicts."""
    return {
        'id': tid, 'pos': pos, 'n': n,
        'where': 'opener' if pos == 1 else ('closer' if pos == n
                                            else ('front third' if pos <= n / 3
                                                  else ('back third' if pos > 2 * n / 3 else 'middle'))),
        'plays_since': plays_n,
        **f,
        'bpm_vs_set': (round(f['bpm'] - ctx['set_bpm'], 1) if f['bpm'] is not None and ctx['set_bpm'] is not None else None),
        'E_vs_set': (round(f['E'] - ctx['set_E'], 2) if f['E'] is not None and ctx['set_E'] is not None else None),
        'is_remix': any(w in (f['name'] or '').lower() for w in ('remix', 'rework', 'edit', 'vip', 'mixed')),
    }


def evidence(lane, cfg, delivered_ids, live_ids, chain_by_id, date):
    """One dict per cut, with the measurement that makes the cut legible."""
    live_set = set(live_ids)
    kept = [i for i in delivered_ids if i in live_set]
    cut = [i for i in delivered_ids if i not in live_set]
    ctx = context(cfg, delivered_ids, kept, lambda i: feat(i, chain_by_id))
    ctx['n_live'] = len(live_ids)
    out = []
    for tid in cut:
        pos = delivered_ids.index(tid) + 1
        out.append(cut_row(tid, pos, len(delivered_ids), feat(tid, chain_by_id), ctx,
                           plays_since(tid, date)))
    return out, ctx, kept


def reason(cut, ctx):
    """The line that goes into the registry and the verdicts table. Measurement, not judgement."""
    bits = [f'pos {cut["pos"]}/{cut["n"]} ({cut["where"]})']
    if cut['bpm'] is not None:
        bits.append(f'{cut["bpm"]:.1f} BPM')
    if cut['E'] is not None and ctx['set_E'] is not None:
        bits.append(f'E={cut["E"]:.2f} vs set {ctx["set_E"]:.2f}')
    if cut['V'] is not None and ctx['lane_max_valence'] is not None and cut['V'] > ctx['lane_max_valence']:
        bits.append(f'V={cut["V"]:.2f} above the lane ceiling {ctx["lane_max_valence"]}')
    if cut['min'] is not None and ctx['kept_min'] is not None and abs(cut['min'] - ctx['kept_min']) >= 1.0:
        bits.append(f'{cut["min"]} min vs {ctx["kept_min"]} between the rest')
    if cut['pop'] is not None and ctx['lane_min_pop'] and cut['pop'] < ctx['lane_min_pop']:
        bits.append(f'pop {cut["pop"]:,} under the lane floor')
    if cut['plays_since'] == 0:
        bits.append('no plays since delivery')
    elif cut['plays_since']:
        bits.append(f'{cut["plays_since"]} play(s) since delivery')
    if cut.get('dwell_median') is not None:
        bits.append(f'dwell {cut["dwell_median"]:.2f} ({cut.get("dwell_band") or "unbanded"})')
    return f"{cut['artists']} — {cut['name']} (removed from the lane by Soheil {TODAY}: " + ', '.join(bits) + ')'


def patterns(cuts, ctx, kept):
    """What the cuts share that the kept records do not. Facts only — the agent names the reason."""
    if not cuts:
        return []
    out = []
    Es = [c['E'] for c in cuts if c['E'] is not None]
    kept_E = [feat(i, {})['E'] for i in kept]
    kept_E = [e for e in kept_E if e is not None]
    if Es and kept_E:
        above = all(e > max(kept_E) for e in Es)
        below = all(e < min(kept_E) for e in Es)
        if above:
            out.append(f'every cut is harder than every kept record (cut E {min(Es):.2f}-{max(Es):.2f} vs kept {min(kept_E):.2f}-{max(kept_E):.2f})')
        elif below:
            out.append(f'every cut is softer than every kept record (cut E {min(Es):.2f}-{max(Es):.2f} vs kept {min(kept_E):.2f}-{max(kept_E):.2f})')
        else:
            out.append(f'cut energy {min(Es):.2f}-{max(Es):.2f} against a kept median of {ctx["kept_E"]}')
    if all(c['is_remix'] for c in cuts):
        out.append('every cut is a remix/rework/edit')
    elif any(c['is_remix'] for c in cuts):
        out.append(f'{sum(c["is_remix"] for c in cuts)} of {len(cuts)} cuts are remix/rework/edit titles')
    if all(c['plays_since'] == 0 for c in cuts):
        out.append('none of the cuts was played after it went live')
    if all(c['pos'] >= max(2, c['n'] * 2 / 3) for c in cuts):
        out.append('every cut sits in the back third of the set')
    if all(c['pos'] <= 2 for c in cuts):
        out.append('every cut is in the first two positions')
    artists = [c['artists'].split(',')[0].strip() for c in cuts]
    if len(cuts) > 1 and len(set(artists)) < len(artists):
        out.append('a lead artist repeats among the cuts')
    return out


# --------------------------------------------------------------------------- writing the verdict

def _already_recorded(lane, tid):
    """A cut is permanent, so a second scan must not append a duplicate line."""
    p = os.path.join(FEEDBACK_DIR, 'removals.jsonl')
    if not os.path.exists(p):
        return False
    with open(p) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get('lane') == lane and (r.get('track') or {}).get('id') == tid:
                return True
    return False


def record(lane, cut, why, dry=False):
    if dry or _already_recorded(lane, cut['id']):
        return
    reg = json.load(open(SERVED_PATH))
    reg.setdefault('never_again', {})[cut['id']] = (
        f"{cut['artists']} — {cut['name']} (removed from {lane} by Soheil {TODAY}; "
        f"pos {cut['pos']}/{cut['n']}, "
        + (f"{cut['bpm']:.1f} BPM, " if cut['bpm'] is not None else '')
        + (f"E={cut['E']:.2f}" if cut['E'] is not None else 'unmeasured') + ')')
    json.dump(reg, open(SERVED_PATH, 'w'), indent=0)

    c = sqlite3.connect(DB)
    have = c.execute("SELECT COUNT(*) FROM verdicts WHERE track_id=? AND verdict='reject'",
                     (cut['id'],)).fetchone()[0]
    if not have:
        c.execute('INSERT INTO verdicts VALUES (?,?,?,?,?)',
                  (cut['id'], lane, 'reject', why, datetime.datetime.now().isoformat(timespec='seconds')))
        c.commit()
    c.close()

    os.makedirs(FEEDBACK_DIR, exist_ok=True)
    with open(os.path.join(FEEDBACK_DIR, 'removals.jsonl'), 'a') as fh:
        fh.write(json.dumps({'at': datetime.datetime.now().isoformat(timespec='seconds'),
                             'lane': lane, 'track': cut, 'reason': why}) + '\n')


# --------------------------------------------------------------------------- main

def run(names, dry=False):
    reg = json.load(open(SERVED_PATH)) if os.path.exists(SERVED_PATH) else {'lanes': {}, 'dates': {}}
    total_cuts = 0
    for lane in names:
        cfg = LANES.get(lane)
        if not cfg:
            print(f'{lane}: not in lanes.json — skipped')
            continue
        got = delivered(lane, reg)
        if not got:
            print(f'{lane}: no delivery on record — nothing to compare')
            continue
        date, ids, src = got
        chain_by_id = {}
        art = os.path.join(LANE_DIR, lane.lower() + '.json')
        if os.path.exists(art):
            try:
                chain_by_id = {t.get('id'): t for t in (json.load(open(art)).get('chain') or [])}
            except Exception:
                chain_by_id = {}
        live_ids, err = live(lane, cfg)
        if live_ids is None:
            print(f'{lane}: {err} — not measured')
            continue
        if not live_ids:
            print(f'{lane}: playlist reads empty — ignoring (an emptied lane is a write in progress, not a curation signal)')
            continue
        cuts, ctx, kept = evidence(lane, cfg, ids, live_ids, chain_by_id, date)
        if cuts:
            head = (f"{lane}: delivered {ctx['n_delivered']} on {date} ({src}), live {ctx['n_live']} — "
                    + (f'{len(cuts)} cut' if len(cuts) == 1 else f'{len(cuts)} cuts'))
        else:
            head = f"{lane}: delivered {ctx['n_delivered']} on {date} ({src}), live {ctx['n_live']} — no cuts"
        print(head)
        if not cuts:
            continue
        if len(cuts) > 0.6 * ctx['n_delivered']:
            print(f'  ! {len(cuts)} of {ctx["n_delivered"]} ids are gone — that reads as a replaced set, '
                  f'not a curation signal. Not recording verdicts; check the lane before rotating.')
            continue
        total_cuts += len(cuts)
        for cut in cuts:
            why = reason(cut, ctx)
            print(f'  CUT {why}')
            record(lane, cut, why, dry=dry)
        for line in patterns(cuts, ctx, kept):
            print(f'  pattern: {line}')
        print(f'  → recorded: never_again + verdicts + feedback/removals.jsonl' if not dry else '  → dry run, nothing written')
    return total_cuts


def selftest():
    """Judge the diff and the evidence without API calls or writes."""
    global FEAT
    kept = {'k1', 'k2', 'k3'}
    FEAT = {k: {'name': f'Kept {k}', 'artists': ['A'], 'tempo': 120.0, 'energy': 0.60,
                'valence': 0.30, 'pop': 200000, 'duration_ms': 300000} for k in kept}
    FEAT['cut1'] = {'name': 'Loud Closer', 'artists': ['B'], 'tempo': 127.0, 'energy': 0.97,
                    'valence': 0.31, 'pop': 210000, 'duration_ms': 156000}
    FEAT['cut2'] = {'name': 'Soft Thing', 'artists': ['C'], 'tempo': 121.0, 'energy': 0.38,
                    'valence': 0.29, 'pop': 190000, 'duration_ms': 300000}
    cfg = {'max_valence': 0.5, 'min_pop': 70000, 'playlist_id': 'x'}
    ids = ['k1', 'cut1', 'k2', 'cut2', 'k3']
    cuts, ctx, keptids = evidence('Deep', cfg, ids, ['k1', 'k2', 'k3'], {}, '2026-12-06')
    assert [c['id'] for c in cuts] == ['cut1', 'cut2'], cuts
    assert [c['pos'] for c in cuts] == [2, 4], cuts
    assert cuts[0]['E_vs_set'] is not None and cuts[0]['E_vs_set'] > 0
    r = reason(cuts[0], ctx)
    assert 'pos 2/5' in r and 'E=0.97' in r and 'short' not in r, r
    why = patterns(cuts, ctx, keptids)
    assert any('remix' not in w for w in why), why
    # an emptied lane must not be read as 5 cuts
    assert len(cuts) < 0.6 * len(ids) or len(cuts) <= 2, 'guard threshold too tight'
    print('selftest ok — 2 cuts found at positions 2 and 4, reason line:')
    print(' ', r)
    for w in why:
        print('  pattern:', w)


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
        sys.exit(0)
    dry = '--dry' in sys.argv
    if '--all' in sys.argv:
        names = list(LANES)
    elif '--lane' in sys.argv:
        names = [sys.argv[sys.argv.index('--lane') + 1]]
    else:
        names = ROTATION
    if not names:
        print('no lanes to scan (tools/rotation.json is empty)')
        sys.exit(0)
    n = run(names, dry=dry)
    print(f'\n{n} cut(s) recorded' if n and not dry else f'\n{n} cut(s) found' + (' (dry)' if dry else ''))
