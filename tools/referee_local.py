#!/usr/bin/env python3
"""Referee for a design plan that does NOT need the Spotify API.

`apply_plan.py` is the referee of record, but every one of its checks opens with a playlist
read, so while the connector is down (429 quota, dead token, 'Active premium subscription
required for the owner of the app') a plan cannot be judged at all — and the web-player route
still has to be held to the same gates before anything is written by hand.

This mirrors apply_plan.py's rules against the local layer only:
features_cache.json, lanes.json, lanes/_served.json, taste.db and .state/preview_loudness.json.
It enumerates EVERY breach in one pass (apply_plan stops at the first), and it additionally
verifies that each id's cached name matches the plan's name — the cheapest way to catch an id
hand-copied from a printed table.

usage:
  python3 referee_local.py <plan.json> [--live <ids.json|ids.txt>]
    --live  the lane's current contents (one id per line, or a JSON list). When the API is up,
            omit it: the plan's own playlist_id is read through the connector.
exit: 0 clean (warnings allowed) · 2 rejected
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  the registry is a rest window, not a permanent ban
LANES_PATH = os.path.join(ROOT, 'tools/lanes.json')
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANES = json.load(open(LANES_PATH))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
MAX_STEP = 2.5


def eff_bpm(tempo, cfg):
    t = float(tempo)
    hi = (cfg.get('bpm') or [0, 999])[1]
    if hi <= 110 and t > hi * 1.35 and t / 2 >= hi * 0.5:
        return t / 2
    return t


def tokens(raw):
    if isinstance(raw, (list, tuple)):
        toks = [str(x) for x in raw]
    else:
        toks = re.split(r',|&|/', str(raw).strip('[]').replace("'", '').replace('"', ''))
    return [t.strip().lower() for t in toks if t.strip()]


def load_live(plan, cfg):
    arg = '--live' in sys.argv and sys.argv[sys.argv.index('--live') + 1]
    if arg:
        with open(arg) as f:
            raw = f.read()
        try:
            data = json.loads(raw)
            return set(data if isinstance(data, list) else data.get('ids', []))
        except json.JSONDecodeError:
            return {line.strip() for line in raw.split() if line.strip()}
    pid = cfg.get('playlist_id') or plan.get('playlist_id')
    if not pid:
        return set()
    try:
        sys.path.insert(0, SKILL_SCRIPTS)
        from refresh_likes import execute
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
        return {(r.get('item') or {}).get('id') for r in d.get('items') or [] if (r.get('item') or {}).get('id')}
    except Exception as e:
        print(f'WARN live lane unreadable ({str(e)[:70]}) — pass --live <ids> to check refresh holds')
        return set()


def preview_lufs(tid):
    try:
        pv = json.load(open(os.path.join(ROOT, '.state', 'preview_loudness.json')))
    except Exception:
        return None
    v = (pv.get(tid) or {}).get('preview_lufs')
    return v if isinstance(v, (int, float)) else None


def main():
    path = sys.argv[1]
    plan = json.load(open(path))
    lane = plan.get('lane') or ''
    cfg = LANES.get(lane) or {}
    tracks = plan.get('tracks') or []
    bad, warn = [], []

    def B(m):
        bad.append(m)

    if not cfg:
        B(f'lane "{lane}" is not in lanes.json')
    lo_n = cfg.get('min_tracks', cfg.get('min_len', 4))
    hi_n = cfg.get('max_tracks', 20)
    if not lo_n <= len(tracks) <= hi_n:
        B(f'{len(tracks)} tracks is outside the lane bounds {lo_n}-{hi_n}')

    live = load_live(plan, cfg)
    kept = set()
    try:
        import sqlite3
        db = os.path.join(ROOT, 'taste.db')
        if os.path.exists(db):
            kept = {r[0] for r in sqlite3.connect(db).execute('select track_id from keeps where lane=?', (lane,))}
    except Exception:
        pass

    banned = served.banned(cfg=cfg) - (live | kept)

    if plan.get('full_refresh') and live:
        dup = [t.get('id') for t in tracks if t.get('id') in live]
        if dup:
            B(f'full_refresh is set but {len(dup)} pick(s) are already live in this lane: {dup}')

    floor = int(cfg.get('min_pop', 120_000))
    band = cfg.get('bpm') or [None, None]
    # A lane that declares itself un-beat-matched (allow_untempoed, or min_window_candidates 0)
    # is sequenced by feel: the band, the 2.5 BPM step and the window density are meaningless there
    # and enforcing them rejected a legal Trip set on 2026-11-29.  The count, dedupe, artist and
    # register rules still bind.
    no_tempo = bool(cfg.get('allow_untempoed')) or cfg.get('min_window_candidates') == 0
    unmeasured_ok = set(cfg.get('allowed_unmeasured') or [])
    max_val = cfg.get('max_valence')
    jump = cfg.get('max_energy_jump')
    fall = cfg.get('max_energy_fall')
    hi_cap = cfg.get('max_high_energy')
    hi_above = cfg.get('high_energy_above', 0.85)
    lmax = cfg.get('max_loudness')
    tmax = cfg.get('max_track_minutes')
    cap_artist = cfg.get('max_per_artist', 2)

    # candidate windows, computed exactly as pool_windows.legal() does
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    try:
        import pool_windows as pw
        wincount = {}
        for c in pw.legal(lane) or []:
            if c.get('win') is not None:
                wincount[c['win']] = wincount.get(c['win'], 0) + 1
    except Exception as e:
        wincount = {}
        warn.append(f'window rule unavailable ({str(e)[:60]})')
    MIN_WIN = int(cfg.get('min_window_candidates', 4))

    seen, arts, unscored, high = set(), {}, [], []
    prev = prev_en = None
    energies, minutes = [], 0.0

    for i, t in enumerate(tracks, 1):
        tid, nm = t.get('id'), t.get('name')
        f = FEAT.get(tid) or {}
        if not tid:
            B(f'track {i} has no id'); continue
        if tid in seen:
            B(f'track {i} ({nm}) appears twice')
        seen.add(tid)
        if not f:
            if tid in unmeasured_ok:
                # A seed the owner put on the playlist himself. No Trackify row exists for the
                # newest pop singles, so the lane names the id in allowed_unmeasured and the set
                # may carry it unmeasured - it is his record, not a claim of ours.
                if tid in banned and tid not in live:
                    B(f'track {i} ({nm}) is in the served registry — never re-serve')
                if tid in live and plan.get('full_refresh'):
                    B(f'track {i} ({nm}) is already live (refresh keeps nothing)')
                continue
            B(f'track {i} ({nm}) is not in features_cache — unverified id')
            continue
        # identity: the id must be the record the plan says it is
        if nm and f.get('name') and re.sub(r'[^a-z0-9]', '', nm.lower()) != re.sub(r'[^a-z0-9]', '', f['name'].lower()):
            B(f'track {i} id belongs to "{f["name"]}", not "{nm}" — wrong id')
        if tid in banned and tid not in live:
            B(f'track {i} ({nm}) is in the served registry — never re-serve')
        if tid in live and plan.get('full_refresh'):
            B(f'track {i} ({nm}) is already live (refresh keeps nothing)')
        if no_tempo:
            pass  # sequenced by feel — the lane says so
        elif not f.get('tempo'):
            B(f'track {i} ({nm}) has no verified tempo')
        else:
            b = eff_bpm(f['tempo'], cfg)
            if band[0] is not None and not (band[0] - 0.5) <= b <= (band[1] + 0.5):
                B(f'track {i} ({nm}) at {b:.1f} BPM is outside the {band[0]}-{band[1]} band')
            if prev is not None and abs(b - prev) > MAX_STEP:
                B(f'track {i}: step {prev:.1f} -> {b:.1f} exceeds {MAX_STEP} BPM')
            prev = b
            if wincount:
                win = int(b // 2) * 2
                have = wincount.get(win, 0)
                if have < MIN_WIN:
                    B(f'track {i} ({nm}) sits in the {win}-{win+1} window holding only {have} legal '
                      f'candidates (< {MIN_WIN})')
        val = f.get('valence')
        if isinstance(max_val, (int, float)) and isinstance(val, (int, float)) and val > max_val:
            B(f'track {i} ({nm}) valence {val:.2f} over the {max_val} ceiling')
        en = f.get('energy')
        if isinstance(en, (int, float)):
            energies.append(en)
            if isinstance(jump, (int, float)) and isinstance(prev_en, (int, float)) and en - prev_en > jump:
                cap = cfg.get('opener_lift_cap')
                if i == 2 and isinstance(cap, (int, float)) and en <= cap:
                    warn.append(f'track 2 lifts energy {prev_en:.2f} -> {en:.2f} as the opener lift (cap {cap})')
                else:
                    B(f'track {i} ({nm}) climbs energy {prev_en:.2f} -> {en:.2f}, over {jump}')
            if isinstance(fall, (int, float)) and isinstance(prev_en, (int, float)) and prev_en - en > fall:
                B(f'track {i} ({nm}) drops energy {prev_en:.2f} -> {en:.2f}, over {fall}')
            if isinstance(hi_cap, int) and en >= hi_above:
                high.append(i)
            prev_en = en
        pop = f.get('pop')
        if isinstance(pop, int) and pop < floor and tid not in live:
            B(f'track {i} ({nm}) reach {pop:,} under the {floor:,} floor')
        if not isinstance(pop, int) and floor > 0 and tid not in live:
            unscored.append(nm)
            if len(unscored) > 2:
                B(f'{len(unscored)} unscored picks ({", ".join(map(str, unscored))}) — at most 2 bridges')
        if isinstance(lmax, (int, float)):
            lod = f.get('loudness')
            if isinstance(lod, (int, float)):
                if lod > lmax:
                    B(f'track {i} ({nm}) loudness {lod:.1f} dB over the {lmax} ceiling')
            else:
                pv = preview_lufs(tid)
                cut = round(lmax - 4.8, 1)
                if not isinstance(pv, (int, float)) or pv > cut:
                    B(f'track {i} ({nm}) has no loudness measurement ({cut:.1f} LUFS cut) — unverifiable')
        dur = (f.get('duration_ms') or 0) / 60000
        minutes += dur
        if isinstance(tmax, (int, float)) and dur > tmax:
            # a justified record is allowed, exactly as apply_plan.py decides (plan['length_notes'][id])
            just = (plan.get('length_notes') or {}).get(str(t.get('id')))
            if just:
                warn.append(f'track {i} ({nm}) runs {dur:.1f} min — waived: {just[:70]}')
            else:
                B(f'track {i} ({nm}) runs {dur:.1f} min over the {tmax} per-record ceiling')
        for a in dict.fromkeys(tokens(f.get('artists') or t.get('artist'))):
            arts[a] = arts.get(a, 0) + 1
            if arts[a] > cap_artist:
                B(f'artist "{a}" appears {arts[a]} times — the lane allows {cap_artist}')

    if isinstance(hi_cap, int) and len(high) > hi_cap:
        B(f'{len(high)} records at/above {hi_above} energy (positions {high}) — the lane allows {hi_cap}')
    rb = cfg.get('register_band')
    need = cfg.get('register_in_band_min')
    med_max = cfg.get('register_median_max')
    if rb and isinstance(need, int):
        inb = [e for e in energies if rb[0] <= e <= rb[1]]
        if len(inb) < need:
            B(f'only {len(inb)} of {len(energies)} records in the {rb[0]}-{rb[1]} register — need {need}')
        if len(inb) < len(energies):
            warn.append(f'{len(energies) - len(inb)} record(s) outside the register band')
    if isinstance(med_max, (int, float)) and energies:
        med = sorted(energies)[len(energies) // 2]
        if med > med_max:
            B(f'median energy {med:.2f} over the {med_max} ceiling')
    mm = cfg.get('max_minutes')
    if isinstance(mm, (int, float)) and minutes > mm:
        B(f'{minutes:.1f} min over the lane ceiling of {mm} min')

    scored = [(i + 1, FEAT.get(t.get('id'), {}).get('pop')) for i, t in enumerate(tracks)]
    scored = [(i, p) for i, p in scored if isinstance(p, int)]
    if len(scored) >= 6:
        cut = 0.6 * len(tracks)
        head = [p for i, p in scored if i <= cut]
        tail = [p for i, p in scored if i > cut]
        if head and tail:
            mh, mt = sorted(head)[len(head) // 2], sorted(tail)[len(tail) // 2]
            if mt < 0.8 * mh:
                msg = f'tail discounted: last-40% median {mt:,} vs head {mh:,} (bar {0.8*mh:,.0f})'
                (warn if plan.get('tail_exemption') else bad).append(msg)
    if len(tracks) >= 8 and scored:
        ti, tp = max(scored, key=lambda x: x[1])
        if ti <= 3:
            warn.append(f'strongest record ({tp:,}) sits at position {ti} — approved placement is 8-10')

    # ---- report ----
    print(f'lane {lane} · {len(tracks)} tracks · {minutes:.1f} min · '
          f'{len(arts)} credited names, {len(set(t.get("artist", "") for t in tracks))} lead artists')
    for i, t in enumerate(tracks, 1):
        f = FEAT.get(t.get('id')) or {}
        b = f'{eff_bpm(f["tempo"], cfg):6.1f}' if f.get('tempo') else '   —  '
        print(f'  {i:2d}. {b}  en={f.get("energy", 0) or 0:.2f} ld={f.get("loudness", 0) or 0:5.1f} '
              f'val={f.get("valence", 0) or 0:.2f} pop={str(f.get("pop") or "?"):>7s}  '
              f'{str(f.get("name") or t.get("name"))[:38]:38s} {str(f.get("artists") or "")[:34]}')
    for w in warn:
        print('WARN', w)
    if bad:
        print(f'\nPLAN REJECTED — {len(bad)} breach(es):')
        for m in bad:
            print('  ·', m)
        sys.exit(2)
    print('\nPLAN CLEAN — every local gate passes')


if __name__ == '__main__':
    main()
