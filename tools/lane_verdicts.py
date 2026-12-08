#!/usr/bin/env python3
"""What he did to the last set — every channel, not only the removals.

Soheil, 2026-12-08: *"i like tracks and add them to liked songs to have them onboard overall, it
doesnt necessarily mean they all align together but it does note how my taste has worked listening
to that song and yes a track out of your rotation work is also a lead and should be considered."*

A removal was the only channel the scan read. This tool reads the rest, in one ledger row per lane
per day, so the next set is built against what he actually did — not only against what he deleted.

Channels and weights (agreed 2026-12-08):

  cut        -1.0  permanent; delivered id gone. Written to never_again, verdicts, removals.jsonl.
  add        +1.0  live id we never delivered. The clearest "the lane missed this" statement.
  like       +1.0  a delivered id liked after delivery. Scope is TASTE, not lane fit: he keeps a
                   like "onboard overall", and a liked record does not prove the lane's register.
  like-lead  +1.0  a like outside every set. A taste lead for discovery, never a lane verdict.
  reorder    +0.5 / +0.25 / -0.25 / -0.5 by how far he moved it (earlier is positive).
  play       -0.6 … +0.75  band × position. An opener's play counts less; a deep loop counts most.

Two decisions worth keeping with the code:

  * A reorder that also breaks an energy/tempo seam gets ONE weight. The seam break is our design
    fault, not his statement; it is recorded as `seam_break` evidence and fixed next set. Giving it
    a second weight would double-count one action.
  * A like on a track he previously cut is a `rescue` FLAG, never a silent un-ban. `never_again`
    stays until he confirms; the flag says so in the report and the brief.

It runs before the build, like the removal scan it generalises: a full rotation replaces every
track, so after the build his additions and our replacements look identical.

usage:
  python3 lane_verdicts.py --rotation     # the lanes tools/rotation.json authorises
  python3 lane_verdicts.py --lane Deep    # one lane
  python3 lane_verdicts.py --all          # every lane with a playlist id
  python3 lane_verdicts.py --dry          # measure and print, write nothing
  python3 lane_verdicts.py --selftest     # judge every channel on synthetic data
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT  # noqa: E402
import datetime, json, os, sqlite3, statistics, sys

import dwell                                  # dwell ÷ length, guest-filtered
import removal_scan as rs                     # delivered/live/feat/reason/record — one definition

DB = os.path.join(ROOT, 'taste.db')
LANE_DIR = os.path.join(ROOT, 'lanes')
FEEDBACK = os.path.join(ROOT, 'feedback')
LEDGER = os.path.join(FEEDBACK, 'lane-verdicts.jsonl')
LIKES = os.path.join(ROOT, 'likes_snapshot.json')

CUT_W, ADD_W, LIKE_W = -1.0, 1.0, 1.0
PLAY_BASE = {'cut': -0.6, 'short': -0.2, 'through': 0.3, 'loop': 0.75}


# --------------------------------------------------------------------------- the weights

def play_weight(band, pos, n):
    """Band × position: an opener's play is routine, a deep loop is the strongest play signal."""
    base = PLAY_BASE.get(band)
    if base is None:
        return 0.0
    factor = 0.25 if pos <= 1 else (1.0 if pos >= n / 2 else 0.6)
    return round(base * factor, 2)


def reorder_weight(delta):
    """delta = live position - delivered position. Negative means he moved it earlier."""
    if delta <= -2:
        return 0.5
    if delta == -1:
        return 0.25
    if delta == 1:
        return -0.25
    if delta >= 2:
        return -0.5
    return 0.0


def seam(cfg, live_ids, idx, feat_of):
    """Does the record at this live index now break the seam? Measured, and only where it applies."""
    if idx <= 0 or idx >= len(live_ids):
        return False, None
    a, b = feat_of(live_ids[idx - 1]), feat_of(live_ids[idx])
    notes = []
    jump = cfg.get('max_energy_jump')
    if isinstance(jump, (int, float)) and a.get('E') is not None and b.get('E') is not None:
        if b['E'] - a['E'] > jump:
            notes.append(f'energy {a["E"]:.2f}->{b["E"]:.2f} over the {jump} climb limit')
    if not cfg.get('allow_untempoed') and a.get('bpm') and b.get('bpm'):
        step = abs(b['bpm'] - a['bpm'])
        if step > 2.5:
            notes.append(f'tempo step {step:.1f} BPM over 2.5')
    return bool(notes), '; '.join(notes) or None


# --------------------------------------------------------------------------- inputs

def like_index(since_date=None):
    """({track_id: like record}, fetched_at) for likes added on or after `since_date`."""
    try:
        d = json.load(open(LIKES))
    except Exception:
        return {}, None
    out = {}
    for r in d.get('all') or []:
        added = str(r.get('added') or '')[:10]
        tid = str(r.get('uri') or '').split(':')[-1]
        if not tid or not added:
            continue
        if since_date and added < since_date:
            continue
        out[tid] = r
    return out, d.get('fetched_at')


def reject_dates():
    c = sqlite3.connect(DB)
    try:
        return {tid: (at or '')[:10] for tid, at in
                c.execute("select track_id, at from verdicts where verdict='reject'")}
    finally:
        c.close()


def plays_by_id(con, since, ids):
    """{tid: {'n': plays seen, 'r': [dwell ratios]}} from the guest-filtered series."""
    ps, _ = dwell.play_series(con, since)
    out = {}
    for p in ps:
        if p['tid'] not in ids:
            continue
        e = out.setdefault(p['tid'], {'n': 0, 'r': []})
        e['n'] += 1
        if 'dwell' in p:
            e['r'].append(p['dwell'])
    return out


# --------------------------------------------------------------------------- the judgement

def judge(lane, cfg, delivered_ids, live_ids, delivered_date, feat_of, likes, likes_all,
          rejects, plays):
    """Pure: one ledger row for one lane, or (None, guard message). No I/O."""
    n = len(delivered_ids)
    live_set, del_set = set(live_ids), set(delivered_ids)
    kept_del = [i for i in delivered_ids if i in live_set]
    cuts = [i for i in delivered_ids if i not in live_set]
    kept_live = [i for i in live_ids if i in del_set]
    adds = [i for i in live_ids if i not in del_set]

    if n and len(cuts) > 0.6 * n:
        return None, (f'{len(cuts)} of {n} ids are gone — that reads as a replaced set, not a '
                      f'curation signal. Not recording verdicts; check the lane before rotating.')

    ctx = rs.context(cfg, delivered_ids, kept_del, feat_of)
    dpos = {tid: i + 1 for i, tid in enumerate(delivered_ids)}
    lpos = {tid: i + 1 for i, tid in enumerate(live_ids)}
    # Order deltas are ranks inside the KEPT subset. An absolute position also shifts when he cuts a
    # track above it, and reading that as "moved earlier" would invent a verdict for every record
    # below a cut.
    drank = {tid: i + 1 for i, tid in enumerate(kept_del)}
    lrank = {tid: i + 1 for i, tid in enumerate(kept_live)}
    verdicts = []

    for tid in cuts:
        p = plays.get(tid) or {'n': 0, 'r': []}
        row = rs.cut_row(tid, dpos[tid], n, feat_of(tid), ctx, p['n'])
        if p['r']:
            med = statistics.median(p['r'])
            row['dwell_median'] = round(med, 2)
            row['dwell_band'] = dwell.band(med)
        verdicts.append({'id': tid, 'kind': 'cut', 'weight': CUT_W, 'scope': 'lane',
                         'evidence': row, 'why': rs.reason(row, ctx)})

    for tid in adds:
        p = plays.get(tid) or {'n': 0, 'r': []}
        row = {'id': tid, 'pos': lpos[tid], 'n': len(live_ids), **feat_of(tid),
               'plays_since': p['n']}
        if p['r']:
            med = statistics.median(p['r'])
            row['dwell_median'] = round(med, 2)
            row['dwell_band'] = dwell.band(med)
        verdicts.append({'id': tid, 'kind': 'add', 'weight': ADD_W, 'scope': 'lane',
                         'evidence': row})

    for tid in kept_del:
        w = reorder_weight(lrank[tid] - drank[tid])
        if w == 0.0:
            continue
        broken, note = seam(cfg, live_ids, lpos[tid] - 1, feat_of)
        verdicts.append({'id': tid, 'kind': 'reorder', 'weight': w, 'scope': 'lane',
                         'evidence': {'from': dpos[tid], 'to': lpos[tid],
                                      'delta': lrank[tid] - drank[tid],
                                      'seam_break': broken, 'seam': note}})

    for tid in delivered_ids:
        if tid in likes:
            r = likes[tid]
            verdicts.append({'id': tid, 'kind': 'like', 'weight': LIKE_W, 'scope': 'taste',
                             'evidence': {'name': r.get('name'), 'artists': r.get('artists'),
                                          'added': str(r.get('added') or '')[:10],
                                          'pos': dpos[tid]}})

    for tid in kept_del:
        p = plays.get(tid) or {'n': 0, 'r': []}
        if not p['r']:
            continue
        med = statistics.median(p['r'])
        band = dwell.band(med)
        w = play_weight(band, dpos[tid], n)
        if w == 0.0:
            continue
        verdicts.append({'id': tid, 'kind': 'play', 'weight': w, 'scope': 'lane',
                         'evidence': {'dwell': round(med, 2), 'band': band,
                                      'pos': dpos[tid], 'plays': p['n']}})

    leads = []
    for tid, r in likes.items():
        if tid in del_set or tid in live_set:
            continue
        leads.append({'id': tid, 'name': r.get('name'), 'artists': r.get('artists'),
                      'added': str(r.get('added') or '')[:10],
                      'weight': LIKE_W, 'scope': 'taste'})

    flags = []
    for tid, cut_at in rejects.items():
        rec = likes_all.get(tid)
        if not rec:
            continue
        added = str(rec.get('added') or '')[:10]
        if added and cut_at and added >= cut_at:
            flags.append({'kind': 'rescue', 'id': tid, 'name': rec.get('name'),
                          'artists': rec.get('artists'), 'cut': cut_at, 'liked': added,
                          'why': 'he cut this record and later liked it — confirm before re-serving'})

    kept_E = rs._median([feat_of(i)['E'] for i in kept_del])
    score = round(sum(v['weight'] for v in verdicts if v['scope'] == 'lane'), 2)
    return {
        'at': datetime.datetime.now().isoformat(timespec='seconds'),
        'lane': lane,
        'delivered': {'date': delivered_date, 'n': n, 'ids': delivered_ids},
        'live': {'n': len(live_ids), 'ids': live_ids},
        'verdicts': verdicts,
        'leads': leads,
        'flags': flags,
        'summary': {
            'cuts': sum(1 for v in verdicts if v['kind'] == 'cut'),
            'adds': sum(1 for v in verdicts if v['kind'] == 'add'),
            'reorders': sum(1 for v in verdicts if v['kind'] == 'reorder'),
            'likes': sum(1 for v in verdicts if v['kind'] == 'like'),
            'plays': sum(1 for v in verdicts if v['kind'] == 'play'),
            'leads': len(leads),
            'kept_E': kept_E,
            'lane_score': score,
        },
    }, None


def advice(row):
    """What the measurements say the next set must do differently. Facts, not instructions."""
    out = []
    v, s = row['verdicts'], row['summary']
    cuts = [x for x in v if x['kind'] == 'cut']
    adds = [x for x in v if x['kind'] == 'add']
    reo = [x for x in v if x['kind'] == 'reorder']
    if cuts:
        Es = [c['evidence']['E'] for c in cuts if c['evidence'].get('E') is not None]
        if Es and s.get('kept_E') is not None and min(Es) > s['kept_E']:
            out.append(f'every cut is harder than the kept median ({min(Es):.2f}-{max(Es):.2f} vs '
                       f'{s["kept_E"]:.2f}): keep the next set under {min(Es):.2f}.')
        bands = [c['evidence'].get('dwell_band') for c in cuts]
        if bands and all(b is not None for b in bands) and all(b in ('cut', 'nav', 'short') for b in bands):
            out.append('he played every cut short before removing it: the skip and the cut agree.')
    if adds:
        Ea = [a['evidence']['E'] for a in adds if a['evidence'].get('E') is not None]
        if Ea and s.get('kept_E') is not None and max(Ea) < s['kept_E'] - 0.08:
            out.append(f'the additions are quieter than the kept median ({max(Ea):.2f} vs '
                       f'{s["kept_E"]:.2f}): the lane was missing something quieter.')
        elif Ea and s.get('kept_E') is not None and min(Ea) > s['kept_E'] + 0.08:
            out.append(f'the additions are harder than the kept median ({min(Ea):.2f} vs '
                       f'{s["kept_E"]:.2f}): the lane was missing more drive.')
    up = [r for r in reo if r['evidence']['delta'] < 0]
    down = [r for r in reo if r['evidence']['delta'] > 0]
    if up:
        out.append(f'he moved {len(up)} record(s) earlier: the front of the arc was too slow.')
    if down:
        out.append(f'he moved {len(down)} record(s) later: the front was pushing too hard.')
    return out


# --------------------------------------------------------------------------- output

def digest(row):
    s = row['summary']
    print(f"{row['lane']}: delivered {row['delivered']['n']} on {row['delivered']['date']}, "
          f"live {row['live']['n']} — {s['cuts']} cut, {s['adds']} added, {s['reorders']} reordered, "
          f"{s['likes']} liked, {s['plays']} play(s) graded")
    for v in row['verdicts']:
        e = v['evidence']
        if v['kind'] == 'cut':
            print(f"  CUT ({v['weight']}) {v['why']}")
        elif v['kind'] == 'add':
            print(f"  ADD ({v['weight']:+.2f}) {e.get('artists')} — {e.get('name')} at #{e['pos']} "
                  f"of {e['n']} — build near it"
                  + (f", dwell {e['dwell_median']:.2f}" if e.get('dwell_median') is not None else ''))
        elif v['kind'] == 'reorder':
            direction = 'earlier' if e['delta'] < 0 else 'later'
            print(f"  REORDER ({v['weight']:+.2f}) {e.get('name') or v['id']} #{e['from']}->#{e['to']} "
                  f"({abs(e['delta'])} {direction})"
                  + (f"  ! seam: {e['seam']}" if e.get('seam_break') else ''))
        elif v['kind'] == 'like':
            print(f"  LIKE ({v['weight']:+.2f}) {e.get('artists')} — {e.get('name')} "
                  f"(liked {e.get('added')}; taste lead, not lane proof)")
        elif v['kind'] == 'play':
            print(f"  PLAY ({v['weight']:+.2f}) {v['id']} dwell {e['dwell']:.2f} ({e['band']}, "
                  f"#{e['pos']})")
    for l in row['leads']:
        print(f"  LEAD ({l['weight']:+.2f}) {l['artists']} — {l['name']} (liked {l['added']}, "
              f"outside every set)")
    for f in row['flags']:
        print(f"  FLAG {f['kind']}: {f['artists']} — {f['name']} (cut {f['cut']}, liked {f['liked']}) "
              f"— {f['why']}")
    for a in advice(row):
        print(f"  advice: {a}")


def write_ledger(row):
    os.makedirs(FEEDBACK, exist_ok=True)
    with open(LEDGER, 'a') as fh:
        fh.write(json.dumps(row) + '\n')


def run(names, dry=False):
    reg = json.load(open(rs.SERVED_PATH)) if os.path.exists(rs.SERVED_PATH) else {'lanes': {}, 'dates': {}}
    con = sqlite3.connect(DB)
    rejects = reject_dates()
    likes_all, fetched_at = like_index(None)
    age = None
    if fetched_at:
        try:
            age = (datetime.datetime.now() - datetime.datetime.fromisoformat(fetched_at)).days
        except Exception:
            age = None
    if fetched_at is None:
        print('!! no likes snapshot — the like and lead channels are silent this run')
    elif age is not None and age > 1:
        print(f'! likes snapshot is {age} days old — refresh_likes.py runs before this scan in rotate.sh')
    rows = []
    for lane in names:
        cfg = rs.LANES.get(lane)
        if not cfg:
            print(f'{lane}: not in lanes.json — skipped')
            continue
        got = rs.delivered(lane, reg)
        if not got:
            print(f'{lane}: no delivery on record — nothing to compare')
            continue
        date, delivered_ids, src = got
        live_ids, err = rs.live(lane, cfg)
        if live_ids is None:
            print(f'{lane}: {err} — not measured')
            continue
        if not live_ids:
            print(f'{lane}: playlist reads empty — ignoring (an emptied lane is a write in progress, '
                  f'not a curation signal)')
            continue
        chain_by_id = {}
        art = os.path.join(LANE_DIR, lane.lower() + '.json')
        if os.path.exists(art):
            try:
                chain_by_id = {t.get('id'): t for t in (json.load(open(art)).get('chain') or [])}
            except Exception:
                chain_by_id = {}
        feat_of = lambda tid: rs.feat(tid, chain_by_id)          # noqa: E731
        likes, _ = like_index(date)
        plays = plays_by_id(con, date, set(delivered_ids) | set(live_ids))
        row, guard = judge(lane, cfg, delivered_ids, live_ids, date, feat_of,
                           likes, likes_all, rejects, plays)
        if guard:
            print(f'{lane}: {guard}')
            continue
        digest(row)
        if not dry:
            for v in row['verdicts']:
                if v['kind'] == 'cut':
                    rs.record(lane, v['evidence'], v['why'])
            write_ledger(row)
        rows.append(row)
        print(f"  → {'would write' if dry else 'wrote'} one ledger row"
              f" (lane score {row['summary']['lane_score']:+.2f})")
    con.close()
    return rows


# --------------------------------------------------------------------------- selftest

def selftest():
    def f(name, bpm, E, V=0.3, pop=200000):
        return {'name': name, 'artists': 'A', 'bpm': bpm, 'E': E, 'V': V, 'pop': pop, 'min': 4.0}

    feats = {'a': f('A', 120, 0.50), 'b': f('B', 121, 0.55),
             'c': f('C', 122, 0.90), 'd': f('D', 123, 0.60)}
    cfg = {'bpm': [118, 127], 'max_valence': 0.5, 'min_pop': 70000, 'max_energy_jump': 0.28}

    # weights
    assert play_weight('loop', 8, 10) == 0.75
    assert play_weight('loop', 1, 10) == 0.19          # opener factor 0.25
    assert play_weight('cut', 1, 10) == -0.15
    assert play_weight('nav', 5, 10) == 0.0
    assert [reorder_weight(x) for x in (-3, -1, 0, 1, 3)] == [0.5, 0.25, 0.0, -0.25, -0.5]

    # cuts + reorder + play
    plays = {'b': {'n': 2, 'r': [1.02, 0.98]}, 'a': {'n': 1, 'r': [0.30]}}
    row, guard = judge('Deep', cfg, ['a', 'b', 'c', 'd'], ['b', 'a', 'd'], '2026-12-08',
                       lambda t: feats[t], {}, {}, {}, plays)
    assert guard is None, guard
    kinds = [(v['kind'], v['id'], v['weight']) for v in row['verdicts']]
    assert ('cut', 'c', -1.0) in kinds, kinds
    assert ('reorder', 'b', 0.25) in kinds and ('reorder', 'a', -0.25) in kinds, kinds
    assert ('play', 'b', 0.3) in kinds, kinds          # through, delivered pos 2 of 4
    assert ('play', 'a', -0.15) in kinds, kinds        # cut band, opener
    assert row['summary']['lane_score'] == round(-1.0 + 0.25 - 0.25 + 0.3 - 0.15, 2)

    # additions, a like on a delivered record, a lead, and a rescue
    likes = {'d': {'name': 'D', 'artists': 'A', 'added': '2026-12-08', 'uri': 'spotify:track:d'},
             'e': {'name': 'E', 'artists': 'Z', 'added': '2026-12-09', 'uri': 'spotify:track:e'}}
    likes_all = dict(likes, x={'name': 'X', 'artists': 'Q', 'added': '2026-12-05',
                               'uri': 'spotify:track:x'})
    row2, guard2 = judge('Deep', cfg, ['a', 'b', 'c', 'd'], ['a', 'b', 'c', 'd', 'e'], '2026-12-08',
                         lambda t: dict(feats, e=f('E', 119, 0.40))[t],
                         likes, likes_all, {'x': '2026-12-01'}, {})
    assert guard2 is None
    k2 = [(v['kind'], v['id'], v['weight'], v['scope']) for v in row2['verdicts']]
    assert ('add', 'e', 1.0, 'lane') in k2, k2
    assert ('like', 'd', 1.0, 'taste') in k2, k2
    assert [l['id'] for l in row2['leads']] == [], row2['leads']   # e is in the live set
    assert row2['flags'] and row2['flags'][0]['id'] == 'x', row2['flags']

    # a reorder that breaks the climb limit is still ONE weight, with the seam recorded
    cfg2 = dict(cfg, max_energy_jump=0.20)
    row3, _ = judge('Deep', cfg2, ['a', 'b', 'c'], ['a', 'c', 'b'], '2026-12-08',
                    lambda t: feats[t], {}, {}, {}, {})
    r = [v for v in row3['verdicts'] if v['kind'] == 'reorder' and v['id'] == 'c'][0]
    assert r['weight'] == 0.25 and r['evidence']['seam_break'], r

    # a replaced set must not become a pile of verdicts
    row4, guard4 = judge('Deep', cfg, list('abcde'), ['a'], '2026-12-08',
                         lambda t: dict(feats, e=f('E', 120, 0.5))[t], {}, {}, {}, {})
    assert row4 is None and 'replaced set' in guard4, (row4, guard4)

    print('lane_verdicts selftest ok — cut -1, add +1, like +1 taste, reorder ±0.5/±0.25,')
    print('  play band×position, seam recorded once, rescue flagged, replaced set refused')
    print('  example row: ', json.dumps({k: row['summary'][k] for k in ('cuts', 'adds', 'lane_score')}))


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
        sys.exit(0)
    dry = '--dry' in sys.argv
    if '--all' in sys.argv:
        names = list(rs.LANES)
    elif '--lane' in sys.argv:
        names = [sys.argv[sys.argv.index('--lane') + 1]]
    else:
        names = rs.ROTATION
    if not names:
        print('no lanes to scan (tools/rotation.json is empty)')
        sys.exit(0)
    run(names, dry=dry)
