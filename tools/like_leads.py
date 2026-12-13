#!/usr/bin/env python3
"""New likes, read as taste leads — what he saved, what it sounds like, which lane it reads like.

Soheil, 2026-12-12: *"you should analyze everyday before the rotation is my liked songs; now my
liked songs are a batch of songs from various genres and vibes, you need to find the newly added
tracks, track their vibe and feel and if they match the playlist you are rotating, it should help
you better understand my taste."*

His likes are the one channel that is his taste and not a verdict on a delivered set: he keeps them
"onboard overall" and says they "doesn't necessarily all align together". So this tool sorts them,
it does not score them into a lane. Every new like is measured against each rotation lane's own
delivered profile and printed with the numbers behind the reading — and the reading never becomes
lane proof. `feedback-language.md` § The other channels is the rule; this is the daily measurement.

Two gaps it closes:

  * The likes diff was EPHEMERAL. `refresh_likes.py` diffed the snapshot, printed NEW LIKES, and
    overwrote the snapshot. A run that died afterwards (2026-12-12 died at the model call) lost the
    day's diff for good, and the ledger the designer reads never saw it. The diff is now persisted
    to `feedback/like-deltas.jsonl` by the refresh and consumed here by a cursor.
  * A new like carried no vibe. It carries tempo, energy, valence, reach, how close it sits to each
    lane's median, and whether its artist is already on that lane's roster or has played there.

Zero metered calls: features come from features_cache.json / taste.db, affinity from the lane
rosters and the lanes table, rejects from verdicts. The one call a day is the likes refresh itself,
which the daily job already spends.

usage:
  python3 tools/like_leads.py                  # scan the unprocessed deltas, print, write ledger
  python3 tools/like_leads.py --dry            # print, write nothing, do not move the cursor
  python3 tools/like_leads.py --lane Gilt      # one lane's slice (design_brief.py uses this)
  python3 tools/like_leads.py --backfill 2026-12-05   # re-read deltas from that date (no cursor move)
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT  # noqa: E402
import datetime, json, os, sqlite3, sys

DB = os.path.join(ROOT, 'taste.db')
FEEDBACK = os.path.join(ROOT, 'feedback')
DELTAS = os.path.join(FEEDBACK, 'like-deltas.jsonl')      # written by refresh_likes.py
LEDGER = os.path.join(FEEDBACK, 'like-leads.jsonl')       # written here
CURSOR = os.path.join(ROOT, '.state', 'like-leads.json')  # processed_through: at
LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
try:
    FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
except Exception:
    FEAT = {}
SERVED = json.load(open(os.path.join(ROOT, 'lanes', '_served.json')))

# The distance bands the reading rests on. Named here so the report can quote them instead of
# asserting a feeling: energy is compared to the lane's own median, valence to its declared ceiling.
NEAR_E, STRONG_E = 0.15, 0.10
V_TOL = 0.02


# --------------------------------------------------------------------------- inputs

def lanes_rotating():
    try:
        return json.load(open(os.path.join(ROOT, 'tools', 'rotation.json')))['lanes']
    except Exception:
        return [l for l, c in LANES.items() if c.get('playlist_id')]


def track_ids_for(lane):
    """The lane as it stands on Spotify, from the lanes table (the exported live state)."""
    con = sqlite3.connect(DB)
    try:
        return [r[0] for r in con.execute(
            'select track_id from lanes where lane=? order by position', (lane,))]
    finally:
        con.close()


def db_features():
    con = sqlite3.connect(DB)
    try:
        return {r[0]: {'tempo': r[1], 'energy': r[2], 'valence': r[3]}
                for r in con.execute('select id, tempo, energy, valence from features')}
    finally:
        con.close()


def feat_of(tid, dbf):
    """features_cache first (it carries reach and name), then the lanes join; None when unknown.

    No halving here: `halve_above` is a lane's own convention, so the double-time read belongs to
    classify() where the lane is known.
    """
    f = FEAT.get(tid)
    if f and f.get('tempo') is not None:
        return f
    d = dbf.get(tid)
    if d and d.get('tempo') is not None:
        return {**d, 'pop': None}
    return None


FETCH_MAX = 8


def unmeasured_ids(rows, dbf):
    """New-like ids with no features on file, in the order they were saved."""
    ids, seen = [], set()
    for r in rows:
        for rec in r.get('new') or []:
            tid = str(rec.get('uri') or '').split(':')[-1]
            if tid and tid not in seen:
                seen.add(tid)
                if feat_of(tid, dbf) is None:
                    ids.append(tid)
    return ids


def enrich(ids, limit=FETCH_MAX, pace=2.0):
    """Fill missing audio features from trackify.am — free, through the standing local proxy.

    Spotify's development quota is the scarce resource and trackify is not part of it, so the
    measurement that makes a lead readable is worth spending here: an unmeasured like is a lead
    nobody can read. Bounded per run — the daily diff is a handful of records, and a backlog fills
    over several days instead of stalling the rotation.
    """
    global FEAT
    import subprocess
    todo = ids[:limit]
    if not todo:
        return 0, 0
    try:
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'tf_fetch.py'), ','.join(todo),
                        '--pace', str(pace), '--workers', '2'],
                       cwd=ROOT, capture_output=True, text=True,
                       timeout=int(90 + pace * len(todo) * 2))
    except Exception as e:
        print(f'  ! feature enrichment failed: {str(e)[:100]}')
    try:
        FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
    except Exception:
        pass
    return sum(1 for t in todo if (FEAT.get(t) or {}).get('tempo') is not None), len(ids)


def halve(tempo, on):
    """Double-time records are read at half: the repo's own `halve_above` convention."""
    if tempo is None:
        return None
    try:
        on = float(on) if on else 0
    except Exception:
        on = 0
    return round(tempo / 2 if on and tempo > on else tempo, 2)


def median(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def pct(xs, q):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    return xs[min(len(xs) - 1, int(round(q * (len(xs) - 1))))]


def lane_profile(lane, dbf):
    """What this lane measures like right now: its own delivered records, not a genre guess."""
    cfg = LANES.get(lane) or {}
    feats = [f for f in (feat_of(t, dbf) for t in track_ids_for(lane)) if f]
    Es = [f.get('energy') for f in feats]
    Vs = [f.get('valence') for f in feats]
    band = cfg.get('bpm') or [0, 300]
    return {
        'lane': lane, 'n': len(feats),
        'med_E': round(median(Es), 3) if Es else None,
        'band': band,
        'tempo_gated': not cfg.get('allow_untempoed'),
        'halve_above': cfg.get('halve_above'),
        'V_ceiling': cfg.get('max_valence') if cfg.get('max_valence') is not None else None,
        'V_own': round(pct(Vs, 0.9), 3) if Vs else None,
        'min_pop': cfg.get('min_pop') or 0,
        'roster': {a.strip().casefold() for a in (cfg.get('artists') or [])},
    }


def artist_play():
    """{artist: {lanes: set, ids: set}} over every lane row — where an artist has already played."""
    idx = {}
    con = sqlite3.connect(DB)
    try:
        for lane, tid in con.execute('select lane, track_id from lanes'):
            f = FEAT.get(tid) or {}
            for a in f.get('artists') or []:
                e = idx.setdefault(str(a).strip().casefold(), {'lanes': set(), 'ids': set()})
                e['lanes'].add(lane)
                e['ids'].add(tid)
    finally:
        con.close()
    return idx


def rejected_artists():
    """Artists he has cut. Evidence for a flag — never a ban on an artist he liked elsewhere."""
    out = {}
    con = sqlite3.connect(DB)
    try:
        rows = con.execute("""select v.reason, t.artists from verdicts v
                              left join tracks t on t.id = v.track_id
                              where v.verdict = 'reject'""").fetchall()
    except Exception:
        rows = []
    finally:
        con.close()
    for reason, artists in rows:
        for a in str(artists or '').split(','):
            a = a.strip().casefold()
            if a:
                out.setdefault(a, []).append(str(reason or '')[:120])
    return out


# --------------------------------------------------------------------------- the reading

def classify(rec, prof, play, rejects):
    """One new like against one lane. Pure: returns the class and the measurement it rests on."""
    f = rec.get('feat') or {}
    tempo, E, V, pop = f.get('tempo'), f.get('energy'), f.get('valence'), f.get('pop')
    names = [a.strip().casefold() for a in str(rec.get('artists') or '').split(',') if a.strip()]
    affinity = []
    for a in names:
        p = play.get(a) or {}
        if a in prof['roster']:
            affinity.append(f'roster:{a}')
        elif prof['lane'] in (p.get('lanes') or set()):
            affinity.append(f'proven:{a}')
        elif p.get('lanes'):
            affinity.append(f'elsewhere:{a} in {",".join(sorted(p["lanes"]))}')
    reject = next((r for a in names for r in rejects.get(a, [])), None)

    if tempo is None:
        return {'class': 'unmeasured', 'why': 'no audio features on file — not guessed, left unread'}

    # ``halve_above`` is the repo's double-time convention: a record above that ceiling is read at
    # half. Compare the RAW tempo, so a reading that rounds to the same number is never reported as
    # halved (it was: 123.997 printed "read at half of 123.997").
    try:
        halve_on = float(prof['halve_above']) if prof['halve_above'] else 0.0
    except Exception:
        halve_on = 0.0
    was_halved = bool(halve_on and tempo > halve_on)
    halved = round(tempo / 2, 2) if was_halved else round(tempo, 2)
    lo, hi = prof['band']
    in_band = (lo <= halved <= hi) if prof['tempo_gated'] else None
    dE = round(E - prof['med_E'], 3) if (E is not None and prof['med_E'] is not None) else None
    # A ceiling only gates where the lane declares one. Otherwise the lane's own p90 is printed as
    # context — a descriptive reading, never a rule this tool invents for the lane.
    Vceil = prof['V_ceiling']
    v_ok = (V <= Vceil + V_TOL) if (V is not None and Vceil is not None) else None
    pop_ok = (pop >= prof['min_pop']) if (pop is not None and prof['min_pop']) else None

    why = []
    if prof['tempo_gated']:
        why.append(f'{halved:.1f} BPM {"in" if in_band else "outside"} {lo}-{hi}'
                   + (f' (read at half of {tempo:.1f})' if was_halved else ''))
    else:
        why.append(f'{tempo:.1f} BPM, no tempo gate (allow_untempoed)')
    if dE is not None:
        why.append(f'E {E:.2f} vs lane {prof["med_E"]:.2f} ({dE:+.2f})')
    if V is not None:
        if Vceil is not None:
            why.append(f'V {V:.2f} {"<=" if v_ok else ">"} {Vceil:.2f} ceiling')
        elif prof['V_own'] is not None:
            why.append(f'V {V:.2f} vs lane p90 {prof["V_own"]:.2f} (no declared ceiling)')
    if pop_ok is not None:
        why.append(f'pop {pop} {"over" if pop_ok else "under"} floor {prof["min_pop"]}')
    if affinity:
        why.append('; '.join(affinity[:2]))
    else:
        why.append('no provenance in any lane — numbers only')
    if reject:
        why.append(f'! his reject near this artist: {reject}')

    if prof['tempo_gated'] and not in_band and not affinity:
        cls = 'off-band'
    elif reject:
        cls = 'flagged'
    elif (in_band is not False and dE is not None and abs(dE) <= STRONG_E
          and v_ok is not False and pop_ok is not False
          and any(a.startswith(('roster:', 'proven:')) for a in affinity)):
        # Provenance strengthens a lead; it never overrides the lane's own gate. Measured: Shed at
        # 170 BPM on the Broken roster first read "strong" purely because the name was familiar.
        cls = 'strong'
    elif (in_band is not False and dE is not None and abs(dE) <= NEAR_E and v_ok is not False
          and (in_band is not None or affinity)):
        # An ungated lane has no tempo band to prove fit, so energy proximity alone is not enough:
        # without provenance it is a coincidence, not a lead. Measured here — Client_03 sat "near"
        # Trip on energy (+0.12) purely because both are on the quiet side.
        cls = 'near'
    elif in_band is not False:
        cls = 'weak'
    else:
        cls = 'off-band'
    return {'class': cls, 'why': '; '.join(why), 'in_band': in_band,
            'dE': dE, 'v_ok': v_ok, 'pop_ok': pop_ok, 'affinity': affinity}


# --------------------------------------------------------------------------- the scan

def unread_deltas(since_at=None, backfill=None):
    """Rows of feedback/like-deltas.jsonl this scan has not read yet, oldest first."""
    if not os.path.exists(DELTAS):
        return []
    cursor = None
    if backfill:
        cursor = backfill
    elif os.path.exists(CURSOR):
        try:
            cursor = json.load(open(CURSOR)).get('processed_through')
        except Exception:
            cursor = None
    rows = []
    with open(DELTAS) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            if cursor and (r.get('at') or '') <= cursor:
                continue
            if since_at and (r.get('at') or '') < since_at:
                continue
            rows.append(r)
    return rows


def scan(rows, dbf=None):
    dbf = dbf or db_features()
    rot = lanes_rotating()
    profs = {l: lane_profile(l, dbf) for l in rot}
    play = artist_play()
    rejects = rejected_artists()
    new, removed, seen = [], [], set()
    for r in rows:
        for rec in r.get('new') or []:
            tid = str(rec.get('uri') or '').split(':')[-1]
            if not tid or tid in seen:
                continue
            seen.add(tid)
            feat = feat_of(tid, dbf)
            entry = {'id': tid, 'name': rec.get('name'), 'artists': rec.get('artists'),
                     'album': rec.get('album'), 'added': str(rec.get('added') or '')[:10],
                     'feat': ({k: feat.get(k) for k in ('tempo', 'energy', 'valence', 'pop')}
                              if feat else None),
                     'lanes': {}}
            for lane, prof in profs.items():
                entry['lanes'][lane] = classify(entry, prof, play, rejects)
            new.append(entry)
        for rec in r.get('removed') or []:
            removed.append({'name': rec.get('name'), 'artists': rec.get('artists'),
                            'liked': str(rec.get('added') or '')[:10],
                            'why': 'unliked since the last snapshot — a taste withdrawal, '
                                   'weaker than a lane cut and never a lane verdict'})
    per_lane = {l: {'strong': 0, 'near': 0, 'weak': 0, 'off-band': 0, 'flagged': 0,
                    'unmeasured': 0} for l in rot}
    for e in new:
        for lane, c in e['lanes'].items():
            per_lane[lane][c['class']] = per_lane[lane].get(c['class'], 0) + 1
    return {
        'at': datetime.datetime.now().isoformat(timespec='seconds'),
        'since': rows[0].get('prev_fetched_at') or (rows[0].get('at') if rows else None),
        'through': rows[-1].get('at') if rows else None,
        'profiles': {l: {k: v for k, v in p.items() if k != 'roster'} for l, p in profs.items()},
        'new': new, 'removed': removed,
        'summary': {'new': len(new), 'removed': len(removed), 'per_lane': per_lane,
                    'unmeasured': sum(1 for e in new if not e['feat']),
                    'leads_reading_like_a_lane': sum(
                        1 for e in new for c in e['lanes'].values()
                        if c['class'] in ('strong', 'near'))},
    }


def digest(row, lane=None):
    s = row['summary']
    lanes = [lane] if lane else list(s['per_lane'])
    print(f"new likes: {s['new']} since {str(row['since'] or 'the last scan')[:16]}"
          + (f", {s['removed']} unliked" if s['removed'] else '')
          + (f", {s['unmeasured']} unmeasured" if s['unmeasured'] else ''))
    for l in lanes:
        picks = [e for e in row['new'] if e['lanes'].get(l, {}).get('class') in ('strong', 'near')]
        picks.sort(key=lambda e: (e['lanes'][l]['class'] != 'strong',
                                  abs(e['lanes'][l].get('dE') or 9)))
        if not picks:
            print(f'  {l:<9} —       no new like reads like this lane')
            continue
        for e in picks[:2]:
            c = e['lanes'][l]
            print(f"  {l:<9} {c['class']:<7} {e.get('artists')} — {e.get('name')}  ({c['why']})")
    if not lane:
        other = [e for e in row['new']
                 if not any(c['class'] in ('strong', 'near') for c in e['lanes'].values())]
        if other:
            names = ', '.join(f"{e.get('artists')} — {e.get('name')}" for e in other[:3])
            print(f'  lead-only (reads like no rotation lane, direction only): {names}'
                  + (f' +{len(other) - 3}' if len(other) > 3 else ''))
    for r in row['removed'][:3]:
        print(f"  unlike: {r.get('artists')} — {r.get('name')} (liked {r.get('liked')})")
    print('  scope: a new like is taste evidence for direction and discovery — never lane proof, '
          'never a register to copy.')


# --------------------------------------------------------------------------- output

def main():
    dry = '--dry' in sys.argv
    lane = sys.argv[sys.argv.index('--lane') + 1] if '--lane' in sys.argv else None
    backfill = sys.argv[sys.argv.index('--backfill') + 1] if '--backfill' in sys.argv else None
    rows = unread_deltas(backfill=backfill)
    if not rows:
        why = ('no feedback/like-deltas.jsonl yet — refresh_likes.py writes it on its next success'
               if not os.path.exists(DELTAS) else 'no unprocessed likes diff — nothing new since '
               f'{(json.load(open(CURSOR)).get("processed_through") if os.path.exists(CURSOR) else "?")}')
        print(why)
        return 0
    dbf = db_features()
    missing = unmeasured_ids(rows, dbf)
    if missing and '--no-fetch' not in sys.argv:
        got, total = enrich(missing)
        if got:
            print(f'  enriched {got}/{total} unmeasured like(s) from trackify '
                  f'(free — the Spotify budget is untouched)')
    row = scan(rows, dbf)
    digest(row, lane)
    if dry:
        print('  (dry — ledger and cursor untouched)')
        return 0
    os.makedirs(FEEDBACK, exist_ok=True)
    with open(LEDGER, 'a') as fh:
        fh.write(json.dumps(row) + '\n')
        fh.flush()
    os.makedirs(os.path.dirname(CURSOR), exist_ok=True)
    json.dump({'processed_through': row['through'], 'at': row['at']}, open(CURSOR, 'w'), indent=1)
    print(f'  → wrote one like-leads row ({row["through"][:16]})')
    return 0


# --------------------------------------------------------------------------- selftest

def selftest():
    """Judge the classes on synthetic likes — the boundaries are the contract, not the prose."""
    prof = {'lane': 'Deep', 'n': 10, 'med_E': 0.80, 'band': [118, 127], 'tempo_gated': True,
            'halve_above': 400, 'V_ceiling': 0.5, 'V_own': 0.35, 'min_pop': 70000,
            'roster': {'sames'}}
    row = lambda tid, art, tempo, E, V, pop=None: {          # noqa: E731
        'id': tid, 'name': tid, 'artists': art,
        'feat': {'tempo': tempo, 'energy': E, 'valence': V, 'pop': pop}}
    play = {'sames': {'lanes': {'Deep'}, 'ids': {'x'}},
            'stranger': {'lanes': {'Haze'}, 'ids': {'y'}}}

    def cls(rec, p=prof, pl=play, rj=None):
        return classify(rec, p, pl, rj or {})

    # in band, close, on the roster -> strong
    assert cls(row('a', 'Sames', 121.0, 0.78, 0.10, 90000))['class'] == 'strong'
    # same numbers, provenance nowhere -> near, and it says so
    c = cls(row('a', 'Nobody', 121.0, 0.78, 0.10, 90000))
    assert c['class'] == 'near' and 'no provenance' in c['why'], c
    # roster does not override the gate: familiar name, 170 BPM
    assert cls(row('a', 'Sames', 170.2, 0.78, 0.10, 90000))['class'] == 'off-band'
    # over the valence ceiling is not "near"
    assert cls(row('a', 'Nobody', 121.0, 0.78, 0.61, 90000))['class'] == 'weak'
    # a reject near the artist flags, never silently passes
    c = cls(row('a', 'Sames', 121.0, 0.78, 0.10, 90000), rj={'sames': ['too hard']})
    assert c['class'] == 'flagged' and 'reject' in c['why'], c
    # no features -> unmeasured, never guessed
    assert classify({'id': 'z', 'name': 'z', 'artists': 'Q', 'feat': None}, prof, play,
                    {})['class'] == 'unmeasured'
    # an ungated lane has no band: energy alone must not read "near" without provenance
    trip = dict(prof, lane='Trip', tempo_gated=False, V_ceiling=None, min_pop=0,
                roster={'sames'})
    assert cls(row('a', 'Nobody', 96.0, 0.79, 0.10, 0), trip)['class'] == 'weak'
    assert cls(row('a', 'Sames', 96.0, 0.79, 0.10, 0), trip)['class'] == 'strong'

    print('like_leads selftest ok — strong needs the gate plus provenance, off-band survives a '
          'familiar name,')
    print('  a declared ceiling gates, an ungated lane needs provenance, unmeasured is never guessed')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
        raise SystemExit(0)
    sys.exit(main())
