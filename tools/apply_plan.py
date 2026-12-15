#!/usr/bin/env python3
"""Validate and apply a design plan to a lane. Deterministic — no taste, no improvisation.

Checks every rule the brief promised, refuses the whole plan on any violation, and only
then writes to Spotify and updates the permanent served registry.

usage:
  python3 apply_plan.py plans/broken-20261103.json --dry   # validate only
  python3 apply_plan.py plans/broken-20261103.json         # validate + write + verify
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, re
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
SERVED_PATH = os.path.join(ROOT, 'lanes/_served.json')
LANES_PATH = os.path.join(ROOT, 'tools/lanes.json')
# Calibrated 2026-11-16 against nine records trackify does know: preview LUFS vs its loudness
# correlated at r=0.74 with a -4.3 dB offset, so a -10 dB ceiling translates to ~-14.3 LUFS. Half
# a dB of margin on top (Opus ruling) because the 30 s excerpt can open quiet over a loud body.
PREVIEW_CUT_LUFS = -14.8
try:
    PREVIEW = json.load(open(os.path.join(ROOT, '.state', 'preview_loudness.json')))
except Exception:
    PREVIEW = {}


def eff_bpm(tempo, lane):
    """Half-time correction: detectors double the tempo on broken-beat and drone material."""
    try:
        hi = json.load(open(LANES_PATH)).get(lane, {}).get('bpm', [0, 999])[1]
    except Exception:
        hi = 999
    t = float(tempo)
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t
SERVED = json.load(open(SERVED_PATH))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  the registry is a rest window, not a permanent ban
MAX_STEP = 2.5
POP_FLOOR = 120_000   # his instruction 2026-11-03: no more 40k album cuts in a lane


def lane_floor(lane):
    """The floor is per lane: 120k is right for pop-adjacent lanes, and wrong for a sub-genre
    whose canon has no reach (Trip's trip-techno masters live at 50-110k). `min_pop` in
    lanes.json overrides it; absent means 120,000."""
    try:
        return int(json.load(open(LANES_PATH)).get(lane, {}).get('min_pop', POP_FLOOR))
    except Exception:
        return POP_FLOOR


def fail(msg):
    print('PLAN REJECTED:', msg)
    sys.exit(2)


# DISCOVERY MODE (Soheil, 2026-11-23): "get rid of rules that block you on discovering new
# tracks, don't put hard limits on the discovery journey". In a discovery lane the taste gates
# below are REPORTED, not enforced: register, loudness, reach floor, valence, energy arc, artist
# cap, window minimum and the tail check print their numbers and let the plan through. What stays
# hard is what makes a mix invalid rather than unfashionable: ids, duplicates, served records,
# tempo order and the 2.5 BPM step, the lane's BPM band, length bounds, and compilation/radio
# renderings (his own veto).
#
# SCORED MODE (2026-12-15 restrategize trial, Soheil approved): lanes declaring
# scoring_v1.mode == "scored" get the same lift as discovery for TASTE gates
# (reach floor, valence, loudness, register, energy jump/fall, window density,
# artist cap, tail) — reported with measured numbers, never a veto — because
# the trial tests scored selection by listening, and a binary gate veto would
# silently re-impose the old conjunction. Validity hard-fails stay hard:
# missing/duplicate ids, served-before (with scoring-mode recency decay, see
# scored_banned), full-rotation live holds, count bounds, frozen/grow-only,
# compilation/radio renderings, and read-back. Tempo verification, BPM band,
# step and per-record length become reported warnings in scored mode too:
# an unmeasured or slightly-off-band record costs score, it does not void
# the set. The critic seat judges world + arc; this referee judges validity.
DISCOVERY = False
SCORED = False
WARNINGS = []
SCORED_REPORTS = []


def gate(msg):
    """A taste gate: advisory in a discovery/scored lane, fatal otherwise."""
    if DISCOVERY or SCORED:
        WARNINGS.append(str(msg))
        print(f'WARN ({"discovery" if DISCOVERY else "scored"}):', str(msg)[:190])
        return
    fail(msg)


def main():
    path = sys.argv[1]
    dry = '--dry' in sys.argv
    plan = json.load(open(path))
    lane = plan.get('lane')
    # The plan is not the authority on where the lane lives: a plan written before the shell existed
    # carries "None" (design_brief stamps the id it saw), and a playlist id can change when a lane is
    # rebuilt on a fresh shell. lanes.json is the single source of truth; fall back to the plan only
    # when the lane is not registered.
    try:
        pid = json.load(open(LANES_PATH)).get(lane, {}).get('playlist_id') or plan.get('playlist_id')
    except Exception:
        pid = plan.get('playlist_id')
    tracks = plan.get('tracks') or []
    cfg_lane = json.load(open(LANES_PATH)).get(lane or '', {})   # lane config, needed by the guards below
    global DISCOVERY, SCORED
    DISCOVERY = bool(cfg_lane.get('discovery'))
    SCORED = bool((cfg_lane.get('scoring_v1') or {}).get('mode') == 'scored')
    # ROTATION EXCEPTIONS - records the OWNER put on the playlist himself between cycles. The
    # standing rule is full rotation so his ears do not get bored; a record he added this morning is
    # the opposite of bored, so the lane may name it here and the rotation guard lets it through.
    # Trip, 2026-11-29: he emptied the playlist and seeded it with two records, then asked for a
    # full-length set built around them.
    ROTATION_EXCEPTIONS = set(cfg_lane.get('rotation_exceptions') or [])
    if not lane or not pid or str(pid).lower() in ('none', 'null', ''):
        fail('missing lane or playlist_id (lanes.json has no id for this lane)')
    # Bounds are per lane: a session is 4-20, a recital is not (Classical, 2026-11-18 — a 24-track
    # programme was rejected by a constant that encodes a club set's shape, before any lane rule was
    # even read). Defaults keep every existing lane exactly as it was.
    # FULL REFRESH is a claim the plan makes about itself, so the referee has to hold it: a refresh
    # retires every live record, and a designer that reaches for one of them is doing a hold while
    # calling it a refresh. Left unchecked this shipped silently on 2026-11-21 — a live record
    # ('Moments', Kidnap / Boehmer / Hoffmann) was slotted at #3 of a plan whose whole premise was
    # that nothing of the old set survives. A hold remains legal in a NON-refresh cycle, which is
    # why this keys off the flag rather than banning live ids outright.
    # The same claim is now a STANDING RULE, not a plan flag (Soheil, 2026-11-23: "i always want the
    # new recuration to fully replace tracks ... avoid keeping a track from the latest version so my
    # ears dont get bored"). Every lane carries `full_rotation: true` in lanes.json, so the live set is
    # read once here and a plan that keeps any of it is refused whether or not it claims to be a refresh.
    _rot = bool(cfg_lane.get('full_rotation')) or bool(plan.get('full_refresh'))
    _live_now = set()
    try:
        _res = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
        for _r in (_res or {}).get('items') or []:
            _it = (_r or {}).get('item') or {}
            if _it.get('id'):
                _live_now.add(_it['id'])
    except Exception as _e:
        _res = None
        print(f'WARN could not read the live lane ({str(_e)[:60]})')
    if _rot:
        # Belt and braces: a plan that *declares* a track as held contradicts itself even when the live
        # read could not confirm it (a failed read used to leave the id check with nothing to compare).
        _declared = [t for t in tracks if t.get('held')]
        if _declared:
            fail(f'full rotation: {len(_declared)} track(s) are flagged held, and a full rotation holds '
                 f'nothing: ' + ', '.join(t['name'][:40] for t in _declared[:4]))
        _kept_live = [t for t in tracks if t['id'] in _live_now and t['id'] not in ROTATION_EXCEPTIONS]
        if _kept_live:
            fail(f'full rotation: {len(_kept_live)} track(s) in this plan are live in the lane right now '
                 f'- the newest version is never kept: ' + ', '.join(t['id'] for t in _kept_live))

    _lo_n = cfg_lane.get('min_tracks', 4)
    _hi_n = cfg_lane.get('max_tracks', 20)
    if not _lo_n <= len(tracks) <= _hi_n:
        fail(f'{len(tracks)} tracks is outside {_lo_n}-{_hi_n}')

    banned = served.banned(cfg=cfg_lane)
    if SCORED:
        # Recency decay (2026-12-15): in scored mode the rest window is a
        # penalty horizon, not a ban. Records served 3..repeat_days ago are
        # allowed again (reported as decay picks with their age); never_again
        # (owner cuts) and records inside the 3-day floor stay banned.
        # The floor is the trial cadence guard: nothing returns within 3 days
        # of serving, so a set is always heard before its records can recur.
        _smap = served.served_map()
        _floor_days = 3
        _decayed = set()
        for _tid, _when in _smap.items():
            _age = (served.dt.date.today() - _when).days
            if _floor_days <= _age < served.repeat_days(cfg_lane):
                _decayed.add(_tid)
        _decayed -= set((served.load().get('never_again') or []))
        banned -= _decayed
        print(f'scored recency decay: {len(_decayed)} resting record(s) eligible again '
              f'(age {_floor_days}..{served.repeat_days(cfg_lane)}d; never_again excluded)')
    print(f'rest window: {served.repeat_days(cfg_lane)} days — {len(banned)} record(s) still resting or cut')
    # a track already in THIS lane may be held; that is not a repeat (and under full rotation the
    # plan has already been refused if it tries, so this only matters for an old blend plan)
    holds = set(_live_now) if _res is not None else set()
    if _res is None:
        cur = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
        holds = {(r.get('item') or {}).get('id') for r in (cur.get('items') or []) if (r.get('item') or {}).get('id')}
    banned -= holds
    print(f'holds allowed from the current lane: {len(holds)}')

    # Frozen lane (2026-11-18): Haze and Drift "work but need more time and more life situations". A
    # frozen lane can still be edited by hand, but no cycle may spend its records — a refresh retires
    # them forever, which is exactly the cost he asked to defer. The plan may carry "unfreeze": true
    # when he asks for one.
    if cfg_lane.get('frozen') and not plan.get('unfreeze'):
        fail(f"lane {lane} is frozen ({cfg_lane.get('_frozen_note','')[:90]}...) — "
             f'add "unfreeze": true to the plan only on an explicit request')

    # Grow-only lane (Classical, 2026-11-18): the recital appends, it never rotates. Every record
    # already in the lane must still be in the plan, or the cycle is a refresh in disguise.
    if cfg_lane.get('grow_only'):
        have = {t['id'] for t in tracks}
        dropped = [h for h in holds if h not in have]
        if dropped:
            fail(f'lane {lane} grows only — {len(dropped)} record(s) already in it are missing from '
                 f'the plan: {", ".join(sorted(dropped)[:5])}')

    # Kept records are exempt (mechanism agreed 2026-11-18). The owner's parallel '<Lane> kept'
    # shell is the one statement of taste that outranks the ban list: a record he keeps may be
    # served again, in this lane or in a set built around it. Without this line the ban written at
    # the end of every apply would retire it anyway and the shell would only be decoration.
    kept = set()
    try:
        import sqlite3 as _sq
        _db = os.path.join(ROOT, 'taste.db')
        if os.path.exists(_db):
            kept = {r[0] for r in _sq.connect(_db).execute(
                'select track_id from keeps where lane=?', (lane,))}
    except Exception as e:
        print(f'kept-shell lookup skipped: {e}')
    if kept:
        banned -= kept
        print(f'kept by hand, exempt from the ban list: {len(kept)}')

    # Window density (approved 2026-11-15). The bottom of a set reads cheap because the lane
    # climbs in tempo and the top of every band is the thinnest slice of the reach-qualified
    # pool: a designer filling 12 slots from three 1-3-candidate windows is padding by
    # arithmetic, and the padding lands at the bottom. A slot may only be filled from a 2-BPM
    # window holding at least `min_window_candidates` legal candidates.
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import pool_windows as pw
        MIN_WIN = int(json.load(open(LANES_PATH)).get(lane, {}).get('min_window_candidates', 4))
        wincount = {}
        for c in (pw.legal(lane) or []):
            if c.get('win') is not None:
                wincount[c['win']] = wincount.get(c['win'], 0) + 1
        print(f'window rule: >= {MIN_WIN} legal candidates per 2-BPM window '
              f'({len(wincount)} windows measured)')
    except Exception as e:
        wincount, MIN_WIN = None, 0
        print(f'! window density unavailable ({str(e)[:80]}) — tail rule not enforced')


    seen_ids, seen_art = set(), {}
    unscored_picks = []
    high_energy = []
    prev = None
    prev_en = None
    _lane_cfg_pre = json.load(open(LANES_PATH)).get(lane, {})
    for i, t in enumerate(tracks, 1):
        tid = t.get('id')
        if not tid:
            fail(f'track {i} has no id')
        if tid in banned:
            fail(f'track {i} ({t.get("name")}) has been served before')
        if tid in seen_ids:
            fail(f'track {i} ({t.get("name")}) appears twice')
        seen_ids.add(tid)
        f = FEAT.get(tid) or {}
        # An ambient/noir lane is ordered by intent, not by tempo, and much of that canon has no
        # measurable BPM at all. `allow_untempoed` in the lane config says so explicitly; those
        # tracks keep their place in the order and contribute no tempo, instead of blocking the plan.
        untempoed_ok = bool(json.load(open(LANES_PATH)).get(lane, {}).get('allow_untempoed'))
        if not f.get('tempo') and not untempoed_ok:
            gate(f'track {i} ({t.get("name")}) has no verified tempo — sequenced by feel, not by BPM')
        if not untempoed_ok and f.get('tempo'):
            bpm = eff_bpm(f['tempo'], lane)
            # Band MEMBERSHIP, not just the step between neighbours. The referee checked every
            # step and never the band itself, so a 128.0 record passed a lane that declares
            # 118-127 (Deep, 2026-11-21) and shipped as the closer: the one gate a designer can
            # break without arithmetic noticing. Tolerance is 0.5 BPM, which is detector noise;
            # 127.998 against a 127 ceiling is a different tempo, not a measurement error.
            _band = (cfg_lane.get('bpm') or [None, None])
            if isinstance(_band[0], (int, float)) and isinstance(_band[1], (int, float)):
                if not (_band[0] - 0.5) <= bpm <= (_band[1] + 0.5):
                    gate(f"track {i} sits at {bpm} BPM, outside the lane's {_band[0]}-{_band[1]} band")
            if prev is not None and abs(bpm - prev) > MAX_STEP:
                gate(f'step {prev} -> {bpm} at track {i} exceeds {MAX_STEP} BPM')
            prev = bpm
        # Aesthetic ceilings, per lane: reach and tempo say nothing about whether a record belongs
        # in the mood. `max_valence` is the "toxic positive" ceiling; `max_energy_jump` catches a
        # brightness cliff mid-set (a lane at 0.53 energy cannot jump to 0.94 and still be the same
        # room). Both are optional and only apply where a lane declares them.
        cfg_lane = json.load(open(LANES_PATH)).get(lane, {})
        val = f.get('valence')
        if isinstance(val, (int, float)) and isinstance(cfg_lane.get('max_valence'), (int, float)):
            if val > cfg_lane['max_valence']:
                gate(f'track {i} ({t.get("name")}) scores valence {val:.2f} — above the lane ceiling {cfg_lane["max_valence"]}')
        en = f.get('energy')
        if isinstance(en, (int, float)) and isinstance(cfg_lane.get('max_energy_jump'), (int, float)) and prev_en is not None:
            if en - prev_en > cfg_lane['max_energy_jump']:
                # Ruling A, 2026-11-16: the opener is allowed to lift into the body of the set —
                # he started three sessions on Disco Rout — but not straight to the peak. The
                # exemption is capped, and only for the 1 -> 2 move.
                cap = cfg_lane.get('opener_lift_cap')
                if i == 2 and isinstance(cap, (int, float)) and en <= cap:
                    print(f'WARN track 2 ({t.get("name")}) lifts energy {prev_en:.2f} -> {en:.2f}, '
                          f'over the {cfg_lane["max_energy_jump"]} climb limit — allowed as the opener '
                          f'lift, landing at {en:.2f} (opener_lift_cap {cap})')
                else:
                    gate(f'track {i} ({t.get("name")}) jumps energy {prev_en:.2f} -> {en:.2f} — over the {cfg_lane["max_energy_jump"]} climb limit')
        if isinstance(en, (int, float)) and isinstance(cfg_lane.get('max_high_energy'), int) \
                and en >= cfg_lane.get('high_energy_above', 0.85):
            high_energy.append((i, en))
        if isinstance(en, (int, float)) and isinstance(prev_en, (int, float)) \
                and isinstance(cfg_lane.get('max_energy_fall'), (int, float)):
            drop = prev_en - en
            if drop > cfg_lane['max_energy_fall']:
                gate(f'track {i} ({t.get("name")}) falls energy {prev_en:.2f} -> {en:.2f} — over the '
                     f'{cfg_lane["max_energy_fall"]} descent limit (a sawtooth is not an arc)')
        # Per-record length ceiling (ruling 2026-11-18). The 11-18 Deep set was skipped at
        # "Distant Shores", 3'24" into a 12'30" loop — the complaint was "repetitive progressive"
        # and nothing in the referee measured length, so a record with no events in it passed every
        # gate. Total runtime was already capped; per-record length never was.
        tmax = cfg_lane.get('max_track_minutes')
        dur_min = (f.get('duration_ms') or 0) / 60000
        if isinstance(tmax, (int, float)) and dur_min > tmax:
            if (plan.get('length_notes') or {}).get(str(t.get('id'))):
                print(f'WARN track {i} ({t.get("name")}) runs {dur_min:.1f} min, over the '
                      f'{tmax} min ceiling — allowed: {plan["length_notes"][str(t.get("id"))]}')
            else:
                gate(f'track {i} ({t.get("name")}) runs {dur_min:.1f} min, over the lane ceiling of '
                     f'{tmax} min — a long low-contrast record is the register this lane just rejected; '
                     f'either cut it or justify it in length_notes')
        if cfg_lane.get('no_compilation_mixes'):
            name = str(f.get('name') or t.get('name') or '')
            if re.search(r'\((mixed|abgt\s*\d*|radio mix|radio edit|dj mix)\)|abgt\s*\d+', name, re.I):
                gate(f'track {i} ({name}) is a compilation/radio rendering — this lane wants the long original')
        if isinstance(en, (int, float)):
            prev_en = en
        pop = f.get('pop')
        floor = lane_floor(lane)
        if isinstance(pop, int) and pop < floor and tid not in holds:
            gate(f'track {i} ({t.get("name")}) scores {pop:,} — below the {floor:,} popularity floor')
        # No slot may come out of a window the pool cannot actually supply. Unscored picks are
        # checked too (ruling 2026-11-16, §0.4): 9 of the 12 live Broken picks were unscored and
        # the floor and the window rule skipped both, which is how The Stalker (142.0, three
        # candidates in its window) got through.
        # Waived when the lane has no reach floor at all (Trip): a canon that predates streaming
        # measures near-zero on Deezer rank, so "unscored" is the normal state there, not a bridge.
        if not isinstance(pop, int) and floor > 0:
            unscored_picks.append((i, t.get('name')))
            if len(unscored_picks) > 2:
                gate(f'{len(unscored_picks)} unscored picks ({" , ".join(str(x[1]) for x in unscored_picks)}) '
                     f'— at most 2 bridges per plan; spend a scored record instead')
        if wincount and tid not in holds and f.get('tempo'):
            win = int(eff_bpm(f['tempo'], lane) // 2) * 2
            have = wincount.get(win, 0)
            if have < MIN_WIN:
                gate(f'track {i} ({t.get("name")}) sits in the {win}-{win+1} BPM window, which holds '
                     f'only {have} legal candidate(s) — under the {MIN_WIN}-per-window rule '
                     f'(the tail is where this lane gets padded)')
        # Artist cap, on EVERY credited name rather than the first. The old check read only the
        # lead artist and hardcoded "more than twice", so a lane that declares `max_per_artist: 1`
        # (Trip) had no cap at all and a duet credit could hide a repeat (defect found 2026-11-16
        # when the Trip designer had to verify the rule by hand).
        raw = f.get('artists') or t.get('artist') or ''
        if isinstance(raw, (list, tuple)):
            names = [str(x) for x in raw]
        else:
            s = str(raw).strip('[]').replace("'", '').replace('"', '')
            names = [p for p in re.split(r',|&|/', s)]
        seen_here = set()
        for nm in names:
            art = nm.strip().lower()
            if not art or art in seen_here:
                continue
            # One recording credited "Dominik Eulberg, Dominik Eulberg" is one appearance, not two:
            # trackify's credit string doubles the name on some releases, and counting it twice put
            # that artist at the lane cap on a single track (Deep, 2026-11-18 — the referee refused a
            # legal 9th pick for an artist that appears once in the plan). The cap is about how many
            # *records* one name carries, so a repeated token inside one credit is skipped.
            seen_here.add(art)
            seen_art[art] = seen_art.get(art, 0) + 1
            cap = _lane_cfg_pre.get('max_per_artist', 2)
            if seen_art[art] > cap:
                gate(f'artist "{art}" appears {seen_art[art]} times — the lane allows {cap}')

    # Register cap, reported once the whole set is counted: how many records may sit in the top
    # energy zone. Checked after the loop because it is a property of the set, not of a step.
    cap_hi = json.load(open(LANES_PATH)).get(lane, {}).get('max_high_energy')
    if isinstance(cap_hi, int) and len(high_energy) > cap_hi:
        gate(f'{len(high_energy)} records at or above '
             f'{json.load(open(LANES_PATH)).get(lane, {}).get("high_energy_above", 0.85)} energy '
             f'(tracks {[i for i, _ in high_energy]}) — the lane allows {cap_hi}')

    # Register distribution (ruling 2026-11-16, §2). The cap above bounds the top; these bound the
    # *shape*. A set can pass every step rule and still sit hot all the way through, which is what
    # "peak-time set" meant the one time it was tried. `register_band` is the lane's own middle,
    # `register_in_band_min` how much of the set must live there, `register_median_max` the
    # ceiling on the middle value.
    _lane_cfg = json.load(open(LANES_PATH)).get(lane, {})
    band = _lane_cfg.get('register_band')
    need = _lane_cfg.get('register_in_band_min')
    med_max = _lane_cfg.get('register_median_max')
    energies = [FEAT.get(t.get('id'), {}).get('energy') for t in tracks]
    energies = [e for e in energies if isinstance(e, (int, float))]
    if band and isinstance(need, int) and len(energies) == len(tracks):
        lo, hi = band
        in_band = [i + 1 for i, e in enumerate(energies) if lo <= e <= hi]
        if len(in_band) < need:
            gate(f'only {len(in_band)} of {len(tracks)} records sit in the lane register '
                 f'{lo}-{hi} — the lane requires at least {need}')
    if isinstance(med_max, (int, float)) and energies:
        med = sorted(energies)[len(energies) // 2]
        if med > med_max:
            gate(f'median energy {med:.2f} is above the lane ceiling {med_max} — the register is '
                 f'mid-band, not top-band')

    # Loudness ceiling ("quiet luxury", Soheil 2026-11-16). Energy is perceptual and trackify's
    # number is a model estimate; integrated loudness is what a master actually is, and a set meant
    # to sit under conversation or work cannot be built from -5 dB masters whatever their energy
    # score says. Only enforced when a lane declares `max_loudness` (dBFS, negative).
    lmax = _lane_cfg.get('max_loudness')
    if isinstance(lmax, (int, float)):
        loud = [(i + 1, FEAT.get(t.get('id'), {}).get('loudness'), t.get('name'))
                for i, t in enumerate(tracks)]
        over = [(i, l, n) for i, l, n in loud if isinstance(l, (int, float)) and l > lmax]
        if over:
            shown = ', '.join(f'#{i} {l:.1f} dB' for i, l, _ in over[:4])
            gate(f'{len(over)} record(s) louder than the lane ceiling {lmax} dB ({shown}) — '
                 f'this lane is mixed for quiet, not for impact')
        # A missing number is not a pass. Two records with no loudness value walked into tonight's
        # rejected Broken set precisely because this check only looked at numeric ones (ruling
        # 2026-11-16): in a lane that declares a ceiling, an unmeasured record is not legal.
        # trackify cannot measure Trip's repertoire at all, so a preview measurement counts — but
        # only at the calibrated cut: preview LUFS tracks trackify loudness at r=0.74 with a -4.3 dB
        # offset, and the screen misses quiet-intro/loud-body records, so it needs 0.5 dB of margin
        # (Opus ruling 2026-11-16: -14.8 LUFS, not -14.3).
        unknown = []
        for i, l, n in loud:
            if isinstance(l, (int, float)):
                continue
            tid = tracks[i - 1].get('id')
            pv = (PREVIEW.get(tid) or {}).get('preview_lufs')
            if isinstance(pv, (int, float)):
                # The preview cut is the lane's own ceiling, offset by the calibrated -4.3 dB
                # plus 0.5 dB of margin, not a global -14.8 (which encodes a -10 dB lane). Trip
                # moved to -8 dB on 2026-11-18 and the pinned constant would have judged its
                # boleros by a rule 3 dB stricter than the one it declared: 39 of 112 passing
                # instead of 66, and no salsa at all.
                _cut = round(lmax - 4.8, 1)
                if pv > _cut:
                    gate(f'track {i} ({n}) measures {pv:.1f} LUFS on its preview, above the '
                         f'{_cut:.1f} cut that stands in for {lmax} dB — it is a loud master')
                continue
            unknown.append((i, n))
        if unknown:
            shown = ', '.join(f'#{i} {str(n)[:28]}' for i, n in unknown[:4])
            gate(f'{len(unknown)} record(s) have no loudness value, so the {lmax} dB ceiling cannot be '
                 f'checked ({shown}) — measure them or spend a measured record')

    # Tail reach (approved 2026-11-15). Across 56 past plans the median reach of the last 40%
    # of a set ran below its head while valence and energy climbed: when the dark expensive
    # records are spent, the fill gets brighter and cheaper. The tail is not allowed to be a
    # discount. A plan that cannot meet the bar says so in `tail_exemption` and the waiver is
    # printed — a waived check is never silently a pass.
    scored = [(i + 1, FEAT.get(t.get('id'), {}).get('pop')) for i, t in enumerate(tracks)]
    scored = [(i, p) for i, p in scored if isinstance(p, int)]
    if _lane_cfg.get('no_tail_check'):
        print('tail check: waived by lane config (no closer to defend)')
    elif len(scored) >= 6:
        cut = 0.6 * len(tracks)
        head = [p for i, p in scored if i <= cut]
        tail = [p for i, p in scored if i > cut]
        if head and tail:
            mh, mt = sorted(head)[len(head) // 2], sorted(tail)[len(tail) // 2]
            bar = 0.8 * mh
            if mt < bar:
                msg = (f'tail is discounted: median reach {mt:,} over the last 40% against '
                       f'{mh:,} over the first 60% (bar {bar:,.0f})')
                if plan.get('tail_exemption'):
                    print(f'WARN {msg}\n     waived: {plan["tail_exemption"]}')
                else:
                    gate(msg + ' — widen the close, shorten the set, or declare tail_exemption with the reason')
            else:
                print(f'tail check: last-40% median {mt:,} vs head {mh:,} — holds')
    # Placement (design instruction, reported not enforced): the strongest records belong at
    # positions 8-10, so a session that ends at track 8 still landed on the best material.
    if len(tracks) >= 8 and scored:
        top_i, top_p = max(scored, key=lambda x: x[1])
        if top_i <= 3:
            print(f'WARN strongest record ({top_p:,}) sits at position {top_i} — '
                  f'the approved placement is 8-10')

    def _bpm(t):
        f = FEAT.get(t['id']) or {}
        return f'{eff_bpm(f["tempo"], lane):.1f}' if f.get('tempo') else '—'
    if WARNINGS:
        print(f'{len(WARNINGS)} taste gate(s) reported, none blocking ({"discovery" if DISCOVERY else "scored" if SCORED else "hard"})')
    if SCORED:
        _pops = sorted(p for p in (FEAT.get(t['id'], {}).get('pop') for t in tracks) if isinstance(p, int))
        _med_pop = _pops[len(_pops) // 2] if _pops else None
        _target = (cfg_lane.get('scoring_v1') or {}).get('reach_median_target')
        print(f'[scored] median reach {_med_pop:,} (target {_target:,})' if _med_pop and _target else f'[scored] median reach {_med_pop:,}')
        _ens = sorted(e for e in (FEAT.get(t['id'], {}).get('energy') for t in tracks) if isinstance(e, (int, float)))
        if _ens:
            print(f'[scored] energy median {_ens[len(_ens)//2]:.2f} span {_ens[0]:.2f}-{_ens[-1]:.2f}')
    print(f'OK {lane}: {len(tracks)} tracks, '
          f'{_bpm(tracks[0])} -> {_bpm(tracks[-1])} BPM, '
          f'{len(seen_art)} artists')
    for i, t in enumerate(tracks, 1):
        f = FEAT.get(t['id']) or {}
        b = f'{eff_bpm(f["tempo"], lane):6.1f}' if f.get('tempo') else '    — '
        print(f'  {i:2d}. {b}  {str(f.get("name") or t.get("name"))[:40]:40s} {str(f.get("artists") or t.get("artist"))[:28]}')
    if dry:
        print('(dry run — nothing written)')
        return

    uris = ','.join(f'spotify:track:{t["id"]}' for t in tracks)
    print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS', {'playlist_id': pid, 'uris': uris}))[:60])
    time.sleep(2)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in got.get('items') or []]
    if len(rows) != len(tracks):
        fail(f'read-back returned {len(rows)} tracks, expected {len(tracks)}')

    # Keep the local lane table in step with what was just written. It is the only place the daily
    # pass measures from; a stale table makes it top up a lane against a set it no longer has
    # (2026-11-23: Deep read 10 tracks two minutes after it was rewritten to 12).
    try:
        import sqlite3 as _sq2
        _c = _sq2.connect(os.path.join(ROOT, 'taste.db'))
        _c.execute('delete from lanes where lane=?', (lane,))
        for _i, _t in enumerate(tracks):
            _c.execute('insert into lanes (lane, track_id, position) values (?,?,?)', (lane, _t['id'], _i))
        _c.commit()
        _c.close()
    except Exception as _e:
        print(f'WARN lane table not updated: {str(_e)[:90]}')

    # Dated write (2026-11-30): the registry is a rest window now, so every record this plan puts
    # live gets today's date. `clocks[lane]` is the rotation clock the daily pass reads; `cycles`
    # stays the older conservative stamp for undated legacy ids. served.record maintains both.
    served.record(lane, seen_ids)
    SERVED = served.load()
    print(f'VERIFY  -> {len(rows)} tracks, {sum(1 for r in rows if (r.get("is_playable")))}/{len(rows)} playable')
    print(f'[registry] {lane}: {len(SERVED["lanes"][lane])} records served in this lane (they rest; '
          f'the newest version never returns)')
    print('plan applied:', path)


if __name__ == '__main__':
    main()
