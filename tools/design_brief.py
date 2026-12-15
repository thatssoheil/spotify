#!/usr/bin/env python3
"""Emit a self-contained design brief for one lane.

The brief is what the design model (Opus/Sonnet) receives: the lane's identity, what he
actually played, what he rejected and why, the not-resting candidate pool with tempos,
the hard rules, and the exact JSON contract to write. Everything the designer needs is in
the file — it never gets to improvise facts.

usage: python3 design_brief.py Broken --to 8 [--pool-min 128 --pool-max 140]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, sqlite3
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

# Calibrated 2026-11-16: preview LUFS vs trackify loudness r=0.74, offset -4.3 dB; a -10 dB ceiling
# becomes -14.3 LUFS with 0.5 dB of margin (Opus ruling), because a 30 s excerpt can open quiet.
PREVIEW_CUT = -14.8
try:
    PREVIEW = json.load(open(os.path.join(ROOT,
                                          '.state', 'preview_loudness.json')))
except Exception:
    PREVIEW = {}

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = json.load(open(os.path.join(HERE, 'lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
sys.path.insert(0, HERE)
import served  # noqa: E402  the registry is a rest window, not a permanent ban
PLANS = os.path.join(ROOT, 'plans')
os.makedirs(PLANS, exist_ok=True)
BAN_ARTISTS = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow', 'adam beyer', 'monolink')

LANE_NOTE = {
    'Gilt':   'high-confidence tech house and melodic techno that smells like money, 122-134. Peggy Gou '
              '(Italo-tinged tech funk) and Adriatique (Zurich melodic weight: Home, Horizon, Vera, '
              'Accordia) are the poles; the body is the Afterlife / Diynamic / Innervisions orbit that '
              'Deep deliberately excludes - ARTBAT, Innellea, Colyn, Fideles, Agents Of Time, Undercatt, '
              'Marino Canal, Mind Against, Tale Of Us, Konstantin Sibold, Kevin de Vries, Mathame, Trikk, '
              'Ame, Dixon, DJ Tennis, Mano Le Tough, Marc Romboy, Stephan Bodzin. Glossy and expensively '
              'produced: a motif, a bassline or a voice treated as an instrument, not a drop. Hard '
              'negatives: radio edits and 3-minute single versions, festival EDM drops, toy/plink melody, '
              'compilation-advert vocal toplines, wedding-EDM chord stacks, Anyma/Monolink/CamelPhat/'
              'Meduza. Peggy Gou\'s euphoric peaks (Find The Way 0.96, Han Jan 0.92 valence) fail the '
              '0.72 ceiling on purpose - her daytime tech-funk side is the play. Confidence is the '
              'register, not brightness: pick by what the record IS (motif, bassline, arrangement), never '
              'by tempo arithmetic, and a record justified only by fitting the step is an elimination '
              'pick - leave it out. Measured setup: 120-131 material is played 12:00-22:00 with peaks at '
              '14-15h and 20h - afternoon into evening, never a 02:00 club and never a whisper-quiet '
              'headphone set.',
    'Broken': 'electro and Detroit machine funk, 128-141 - Drexciya / Dopplereffekt / DJ Stingray 313 / '
              'E.R.P. / Morphology / Anthony Rother / The Hacker / Client_03 / Sansibar / Scanone / Helena '
              'Hauff are the spine. Cold, dry, precise, minor; no MC or sung toplines; no UK bass, garage, '
              '2-step or hard techno, at any tempo. Radioactive Man is legal at the 40k floor and was his '
              'strongest reaction on record - use him. Two named rejects (Installation - a mid-set +0.41 '
              'energy cliff to 0.94, major key; Session 1 - 0.58 valence, 11.7 min): no mid-set jump into '
              'the 0.9s, and a record over 9 minutes needs a stated reason. The opener may lift into the '
              'body (<= 0.85 energy at track 2). Sessions since 11-14 stop by #9, so a 10-track set is the '
              'whole lane - design the close, but do not pad it.',
    'Haze': 'dub techno / dub house, 112-126. Rewired 2026-11-14: the old woozy indie-house register (RUFUS DU SOL, Marsh, WhoMadeWho, Bicep, Overmono, Bonobo) is exactly what he called a bad vibe — festival house reads cheap to him. What he wants in this slot is the dub canon: Basic Channel, Rhythm & Sound, Maurizio, Deepchord, Pole, Deadbeat, Yagya, Shinichi Atobe, Monolake, Levon Vincent, Joey Anderson, DJ Sprinkles. Space and delay instead of hooks. This canon measures 40-110k reach, so the lane runs an 80k floor on purpose. No toplines, no bright chords, no drops.',
    'Deep': 'warm melodic house - QUIET LUXURY. SUPERSEDED 2026-11-30: the authoritative text is the '
            '_brief in tools/lanes.json (restraint with weight, quality first). The paragraphs below are '
            'the retired 2026-11-18 "character" reading and are kept only as history. '
            'warm melodic house WITH CHARACTER (re-identified 2026-11-18, superseding the quiet-luxury '
            'standard): every record must carry an idea - a hook, a riff, a signature groove, a vocal treated '
            'as an instrument, an arrangement that goes somewhere. He rejected the old register in his own '
            'words: "too soft for my taste, i need more character to the songs, repetitive progressive does '
            'whisper quiet luxury but i want more class". What that killed: the quiet-luxury gate (median '
            'energy 0.53, nothing at 0.70+, masters <=-10 dB, long low-contrast arrangements, hooks treated as '
            'vulgar). Evidence: he played 7 of the 9 records that went live on 11-18 and skipped "Distant '
            'Shores" 3\'24" into a 12\'30" loop. What still stands: bright diva toplines and strip-club vocals '
            'are a hard negative (Cinthie - Just Us; Luuk van Dijk / Kolter - Good 4 U are the recorded '
            'rejections), 118-127 BPM only (above that the pool is tech-house), no compilation or radio '
            'renderings, nothing over 8 minutes without a stated reason. Popularity is a tiebreaker, never a '
            'virtue: a 400k record with no idea in it is still a bad pick. Character is not a measurable field '
            '- it is enforced by the designer stating what each record IS, and a pick justified only by tempo '
            'or register arithmetic is an elimination pick that should be left out instead. Reference names '
            'for the register: Monkey Safari, Guy Gerber & Dixon, Ame / Henrik Schwarz, Jimi Jules, Super Flu, '
            'Dominik Eulberg, Nils Hoffmann, Satori, Sainte Vie, Recondite. Median valence may run higher than '
            'the old 0.30 - character does not have to be sad. Sessions never pass #9 - 10 tracks. '
            'THE NEIGHBOURING LANES OWN THE OTHER WORLDS, and a record from them is wrong here however well it '
            'scores: electro and Detroit machine funk belong to Broken (Drexciya, Dopplereffekt, Model 500, '
            'Claudio PRC, Polygonia, Primal Code, nthng, Svreca, Polar Inertia, Mono Junk); dub techno and '
            'austere techno belong to Haze (Monolake, Rrose, Vril, Conforce, Dozzy, Batu, Deepchord, Basic '
            'Channel); glossy Afterlife/Diynamic melodic techno belongs to Gilt (Bodzin, Monolink, Tale Of Us, '
            'Mind Against, Colyn, Konstantin Sibold, Ben Boehmer, Marc Romboy). Deep is organic, melodic and '
            'afro house with a human character in it - a voice, a phrase, a groove with swing - played on a '
            'weekday afternoon, not a techno set. Measured 2026-11-29: a designer given 93 mechanically legal '
            'candidates picked four records from those neighbouring worlds and every one passed the referee.',
    'Room':   'dark, spacious techno. First played 2026-11-02, six tracks deep before he moved on — the genre '
              'holds, the length does not. Situational: late-night, not weekday.',
    'Trip':   'RE-IDENTIFIED 2026-11-14: Colombian, sung in Spanish, and quiet luxury. Bolero, vallenato, '
              'bullerengue, gaita and the dub/downtempo end of modern Bogotá — a room, not a genre survey. '
              'This lane is NOT beat-matched (allow_untempoed: true, no reach floor: the canon predates '
              'streaming and measures near-zero) so sequence by feel, key colour and vocal weight, never by '
              'BPM step. Restraint and expense: space, deep low end, original recordings over club remixes and '
              'EDM reworks of folk material. Sorrow as seasoning: minor keys, close-miked low voices, loss and '
              'distance. Rejects bright pop toplines, diva vocals, party anthems (La Colegiala, La Bicicleta, '
              'anything with Shakira or Bad Bunny on it) and novelty edits. The 130-140 BPM psychedelic techno '
              'training trip that used to be this lane is retired and archived in lanes_retired.json — do not '
              'design toward it, and do not let its roster back in.',
    'Drift': 'noir: dark jazz and night ambient, 60-100. Rewired 2026-11-14 away from polite wallpaper ambient (Frahm, Arnalds, Rani) toward weather: Bohren & der Club of Gore, Kilimanjaro Darkjazz Ensemble, Dictaphone, Dale Cooper Quartet, Svarte Greiner, Deaf Center, with Biosphere / Loscil / Davachi / Basinski as the ambient spine. Late-night horns, bowed strings, tape hiss, funeral pacing. Sorrow as seasoning, never as a wail. Long pieces are correct here.',
    'Peak':   'melodic peak-time. **Situational lane** — hard party nights. Quiet in the log because most of his '
              'listening is work and driving, not because it is wrong. Keep it stocked for the occasion.',
    'Sun':    'cosmic indie-disco. **Situational lane** — rooftop mornings and the back end of a long night, not '
              'weekday listening. Low play counts are the occasion, not a verdict: never retire or redesign this lane '
              'because it looks quiet in the log.',
    'Forge':  'training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. '
              'Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. '
              'Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md',
    'Signal': 'the audition bin — orphans, not a mood.',
}


def evidence(lane):
    """What he actually played, rejected and liked — the designer must see this."""
    import sqlite3, datetime
    db = os.path.join(ROOT, 'taste.db')
    if not os.path.exists(db):
        return []
    c = sqlite3.connect(db)
    out = []
    rows = c.execute("""SELECT p.played_at, t.name, t.artists, l.lane, l.position
                        FROM plays p LEFT JOIN tracks t ON t.id=p.track_id
                        LEFT JOIN lanes l ON l.track_id=p.track_id
                        ORDER BY p.played_at DESC LIMIT 14""").fetchall()
    if rows:
        out += ['## What he actually played (most recent first — this is the evidence)', '']
        out += ['**Read the position, not just the play.** He runs a set from the top, so positions 0-1 are '
                'heard by default and a play there is routine, not preference. A play past the halfway point, '
                'or a repeat anywhere, is the real signal. A tail track with no plays says nothing about '
                'taste — he simply did not get that far.', '']
        for r in rows:
            pos = r[4]
            tag = ''
            if pos is not None:
                tag = ' — top of set, routine' if pos <= 1 else (' — deep play, strong signal' if pos >= 6 else '')
            lane_bit = ('[' + r[3] + (' #' + str(pos) if pos is not None else '') + ']') if r[3] else ''
            out += [f'- {r[0][:16]} — **{r[1]}** — {r[2]}  {lane_bit}{tag}']
        out += ['']
    rej = c.execute("""SELECT t.name, t.artists, v.lane, v.reason FROM verdicts v
                       LEFT JOIN tracks t ON t.id=v.track_id
                       WHERE v.verdict='reject'""").fetchall()
    if rej:
        out += ['## Tracks he rejected (never design near these)', '']
        out += [f'- {r[0]} — {r[1]} ({r[2] or "any lane"}): {r[3]}' for r in rej]
        out += ['']
    top = c.execute("""SELECT t.artists, COUNT(*) n FROM plays p JOIN tracks t ON t.id=p.track_id
                       GROUP BY t.artists ORDER BY n DESC LIMIT 8""").fetchall()
    if top:
        out += ['## Artists in his recent rotation', '']
        out += [f'- {r[0]} ({r[1]} plays)' for r in top]
        out += ['']
    c.close()
    return out


def ledger(lane, path=None):
    """The newest lane-verdicts row for this lane — every channel, not only the removals.

    `feedback/lane-verdicts.jsonl` is written by tools/lane_verdicts.py before each build. The block
    is deliberately explicit about scope: an ADD is a lane-fit verdict, a LIKE is a taste lead that
    does not prove the lane's register, and a reorder is arc evidence. A designer must not read a
    like as permission to copy the register.
    """
    path = path or os.path.join(ROOT, 'feedback', 'lane-verdicts.jsonl')
    if not os.path.exists(path):
        return []
    row, bad = None, 0
    with open(path) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                bad += 1
                continue
            if r.get('lane') != lane:
                continue
            if not row or (r.get('at') or '') >= (row.get('at') or ''):
                row = r
    if not row:
        return [f'(no verdict scan on record for {lane})', ''] if bad == 0 else []
    v = row.get('verdicts') or []
    cuts = [x for x in v if x.get('kind') == 'cut']
    adds = [x for x in v if x.get('kind') == 'add']
    likes = [x for x in v if x.get('kind') == 'like']
    reo = [x for x in v if x.get('kind') == 'reorder']
    out = [f"## What he did to the last set (delivered {row['delivered']['date']}, "
           f"scanned {row['at'][:10]})", '']
    if cuts:
        out.append('**He removed these. Never design near them.**')
        out += [f"- {x['evidence'].get('artists')} — {x['evidence'].get('name')} "
                f"(#{x['evidence']['pos']} of {x['evidence']['n']})" for x in cuts]
        out.append('')
    if adds:
        out.append('**He added these to the lane. The clearest statement of what the lane missed — '
                   'build near them, not around them.**')
        out += [f"- {x['evidence'].get('artists')} — {x['evidence'].get('name')} at "
                f"#{x['evidence']['pos']}"
                + (f", dwell {x['evidence']['dwell_median']:.2f}"
                   if x['evidence'].get('dwell_median') is not None else '')
                for x in adds]
        out.append('')
    if likes:
        out.append("**He liked these delivered records. The record worked for him; this is a taste "
                   "lead, not proof that the lane's register was right.**")
        out += [f"- {x['evidence'].get('artists')} — {x['evidence'].get('name')}" for x in likes]
        out.append('')
    if reo:
        out.append('**He changed this order** (earlier is positive):')
        out += [f"- {x['evidence'].get('name') or x['id']}: #{x['evidence']['from']} -> "
                f"#{x['evidence']['to']}"
                + (f"  ! seam: {x['evidence']['seam']}" if x['evidence'].get('seam_break') else '')
                for x in reo]
        out.append('')
    if row.get('leads'):
        out.append('**New likes outside every set — taste leads, direction only, never lane fit:**')
        out += [f"- {l.get('artists')} — {l.get('name')} (liked {l.get('added')})"
                for l in row['leads']]
        out.append('')
    for f in row.get('flags') or []:
        out.append(f"**Flag:** {f.get('artists')} — {f.get('name')}: {f.get('why')} "
                   f"(cut {f.get('cut')}, liked {f.get('liked')}).")
        out.append('')
    if not (cuts or adds or likes or reo or row.get('leads') or row.get('flags')):
        out += ['He did not change the last set. No positive or negative verdict to act on.', '']
    return out


def like_leads(lane, path=None):
    """New likes that read like this lane — direction, never lane proof.

    Written by tools/like_leads.py before the build from the day's likes diff, measured against this
    lane's own delivered profile (tempo band, energy median, valence ceiling, roster/affinity). A
    lead says where discovery should look; it does not make the lane's register right — he keeps
    likes "onboard overall" — and it never authorises a copy of one.
    """
    path = path or os.path.join(ROOT, 'feedback', 'like-leads.jsonl')
    if not os.path.exists(path):
        return []
    row = None
    with open(path) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            if not row or (r.get('at') or '') >= (row.get('at') or ''):
                row = r
    if not row:
        return []
    prof = (row.get('profiles') or {}).get(lane) or {}
    picks = [e for e in (row.get('new') or [])
             if (e.get('lanes') or {}).get(lane, {}).get('class') in ('strong', 'near')]
    out = [f"## New likes since {str(row.get('since'))[:10]} that read like this lane", '']
    if prof:
        gate = ('no tempo gate' if not prof.get('tempo_gated')
                else f"tempo {'-'.join(str(int(x)) for x in prof.get('band') or [])}")
        out.append(f"Lane profile measured today: {prof.get('n')} records live, energy median "
                   f"{prof.get('med_E')}, {gate}"
                   + (f", valence ceiling {prof.get('V_ceiling')}"
                      if prof.get('V_ceiling') is not None else '') + '.')
        out.append('')
    if not picks:
        out += ['No new like reads like this lane today — design from the pool and the feedback '
                'above.', '']
        return out
    picks.sort(key=lambda e: (e['lanes'][lane]['class'] != 'strong',
                              abs(e['lanes'][lane].get('dE') if e['lanes'][lane].get('dE')
                                  is not None else 9)))
    out.append('**Direction for discovery — he saved these and they measure near this lane. A lead, '
               'not a lane fit: never copy a register because a lead sits close to one.**')
    # Three, not the whole list: a brief that hands over six "numbers only" records invites a
    # shopping list, and one of them (Bedouin's 'Radio Edit') is banned by this lane's own brief.
    out += [f"- {e.get('artists')} — {e.get('name')} (liked {e.get('added')}): "
            f"{e['lanes'][lane]['why']}" for e in picks[:3]]
    if len(picks) > 3:
        out.append(f'({len(picks) - 3} further lead(s) in `feedback/like-leads.jsonl` for '
                   f'{lane} — read it only if the pool is thin.)')
    out.append('')
    return out


def lane_state(lane, cfg):
    """Current contents of the lane.

    A lane that has just been created has no playlist id yet (or a dead one, in the phantom-lane case),
    and a brief must still be writable for it — so an absent id or a failed read means 'empty lane',
    not a crash. `--refresh` does not use holds anyway; a re-cut needs the id and will simply see none.
    """
    pid = cfg.get('playlist_id')
    if not pid:
        return []
    try:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    except Exception as e:
        print(f'  ! lane read failed ({str(e)[:80]}) — treating {lane} as empty', file=sys.stderr)
        return []
    rows = [r.get('item') or {} for r in d.get('items') or []]
    out = []
    for t in rows:
        f = FEAT.get(t.get('id') or '', {})
        out.append({'id': t.get('id'), 'name': t.get('name'),
                    'artists': ', '.join(a['name'] for a in t.get('artists', [])),
                    'bpm': round(float(f['tempo']), 1) if f.get('tempo') else None,
                    'pop': f.get('pop')})
    return out


def main():
    lane = sys.argv[1]

    def arg(flag, default=None):
        return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default

    target = int(arg('--to', 8))
    lo, hi = arg('--lo'), arg('--hi')
    label = arg('--label', 'full')
    keep = int(arg('--keep', 0))
    # FULL ROTATION is the standing rule now (Soheil, 2026-11-23): a re-cut replaces every track in
    # the lane, and the version currently live is never kept. `--blend` is the only way back to holds,
    # and it exists so an old brief can be reproduced - not for routine work.
    refresh = '--blend' not in sys.argv
    out_override = arg('--out')
    join_lo, join_hi = arg('--join-lo'), arg('--join-hi')
    excluded = [a.strip().lower() for a in (arg('--exclude') or '').split(',') if a.strip()]
    cfg = LANES[lane]
    cur = lane_state(lane, cfg)
    known = [c['bpm'] for c in cur if c['bpm']]
    band = cfg['bpm'] if not known else (min(known) - 3, max(known) + 4)
    if lo: band = (float(lo), float(hi or band[1]))

    banned = served.banned(cfg=cfg)
    rest = served.repeat_days(cfg)
    arts = [a.lower() for a in cfg['artists']]
    avoid = cfg.get('avoid', [])
    floor_here = int(cfg['min_pop']) if 'min_pop' in cfg else 120_000
    # DISCOVERY (Soheil, 2026-11-23: "don't put hard limits on the discovery journey"). The pool is
    # no longer limited to the hand-kept artist list, and the taste gates stop deleting candidates:
    # a record outside the roster or under the floor is listed and marked, because a lane that can
    # only draw from 93 names after six cycles has no material left to discover.
    DISCOVER = bool(cfg.get('discovery'))
    SCORED = bool((cfg.get('scoring_v1') or {}).get('mode') == 'scored')

    def roster_tokens(raw):
        """Token match, never substring: a brief built on substring hits hands the designer
        records the referee then rejects (Adult DVD for ADULT., Jefferson Airplane for Air)."""
        if isinstance(raw, (list, tuple)):
            toks = [str(x) for x in raw]
        else:
            toks = str(raw or '').split(',')
        return [t.strip().strip("'\"[]").lower() for t in toks if t.strip()]
    pool = []
    for tid, r in FEAT.items():
        if tid in banned or not r.get('name'):
            continue
        # An untempoed lane (Drift, Trip) is sequenced by feel, not by BPM step, and most of its
        # canon has no measurable tempo at all. Excluding those candidates hands the designer a
        # brief with an empty pool while the lane's own charter says they are legal.
        no_tempo_ok = bool(cfg.get('allow_untempoed'))
        if not r.get('tempo') and not no_tempo_ok:
            continue
        low = str(r.get('artists') or '').lower()
        # `avoid` matches the TITLE as well as the credits: a lane vetoes records he named
        # ("mothra", Broken 2026-11-16), and an artist-only match let a designer re-pick it
        # three cycles later because the rejection lived in nobody's config.
        _hay = low + ' ' + str(r.get('name') or '').lower()
        if any(b in low for b in BAN_ARTISTS) or any(x in _hay for x in avoid) or any(x in _hay for x in excluded):
            continue
        toks = roster_tokens(r.get('artists'))
        _in_roster = bool(arts) and any(t in arts for t in toks)
        if not _in_roster and not DISCOVER:
            continue
        # The brief's table must be pickable: a sub-floor record in it costs the designer a
        # whole draft when the referee refuses the plan. Scored lanes (2026-12-15 trial) list
        # sub-floor records too — scored mode reports reach, never vetoes it — but they carry
        # their score so the designer sees the cost.
        if not DISCOVER and not SCORED and isinstance(r.get('pop'), int) and floor_here and r['pop'] < floor_here:
            continue
        # Gate-aware, same as pool_windows.legal() (ruling 2026-11-16 §0.3): a record over the
        # lane's valence ceiling is not a candidate, and listing it invites a rejected draft.
        if not DISCOVER and not SCORED and isinstance(r.get('valence'), (int, float)) \
                and isinstance(cfg.get('max_valence'), (int, float)) and r['valence'] > cfg['max_valence']:
            continue
        # Loudness ceiling, same argument (2026-11-16): the brief lists only records that can ship.
        # A preview measurement stands in when trackify has none, at the calibrated cut.
        if isinstance(cfg.get('max_loudness'), (int, float)) and not DISCOVER and not SCORED:
            _lo = r.get('loudness')
            if isinstance(_lo, (int, float)):
                if _lo > cfg['max_loudness']:
                    continue
            else:
                _pv = (PREVIEW.get(tid) or {}).get('preview_lufs')
                _cut = round(cfg['max_loudness'] - 4.8, 1)   # offset 4.3 + 0.5 margin, per lane
                if not isinstance(_pv, (int, float)) or _pv > _cut:
                    continue
        if not r.get('tempo'):
            pool.append((None, r['name'], str(r.get('artists')), tid, r.get('pop'),
                         'R' if _in_roster else 'N'))
            continue
        t = float(r['tempo'])
        if t > cfg.get('halve_above', 400):
            t /= 2
        _lo_b, _hi_b = (band[0] - 4, band[1] + 4) if DISCOVER else (band[0], band[1])
        if not (_lo_b <= t <= _hi_b):
            continue
        pool.append((round(t, 1), r['name'], str(r.get('artists')), tid, r.get('pop'),
                     'R' if _in_roster else 'N'))
    # popularity first inside each tempo region: he asked for tracks worth the ears, not just
    # tracks that fit the ladder. Unscored material sorts last, so a known quantity wins ties.
    if DISCOVER:
        from collections import defaultdict as _dd
        keep_row, buckets = [], _dd(list)
        for row in pool:
            if row[5] == 'R' or row[0] is None:
                keep_row.append(row)
            else:
                buckets[round(row[0])].append(row)
        for _b, rows_ in buckets.items():
            rows_.sort(key=lambda x: -(x[4] if isinstance(x[4], int) else -1))
            keep_row.extend(rows_[:6])          # six strongest strangers per 1-BPM window
        pool = keep_row
    pool.sort(key=lambda x: (x[0] is None, x[0] or 0, -(x[4] if isinstance(x[4], int) else -1)))

    plan_path = out_override or os.path.join(PLANS, f'{lane.lower()}-{time.strftime("%Y%m%d")}.json')
    lines = []
    A = lines.append
    A(f'# Design brief — {lane}')
    A('')
    A(f'Lane file: `{plan_path}`')
    A(f'Playlist id: `{cfg["playlist_id"]}`')
    A(f'Target length: **{target} tracks**')
    A(f'Working BPM window: {band[0]}–{band[1]}')
    if DISCOVER:
        A('')
        A('**DISCOVERY MODE (Soheil, 2026-11-23: \'don\'t put hard limits on the discovery journey\').** '
          'The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, '
          'artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and '
          'still ships the plan. What still rejects a plan is what makes a mix invalid rather than '
          'unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count '
          'bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and '
          'the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column '
          'as a compass, not a law.** Records marked '
          '`·new` are outside the lane\'s hand-kept artist list — that is the discovery surface, judge '
          'them on the record itself.')
    A('')
    A('## What this lane is')
    # lanes.json `_brief` wins when present: a lane's identity is data, not source code, and a
    # re-identification (Trip 2026-11-18) must not have to be typed into this file to take effect.
    A(cfg.get('_brief') or LANE_NOTE.get(lane, ''))
    A('')
    A('## What is in it right now (measured tempo, reach)')
    A('')
    A('| raw bpm | pop | energy | valence | len | track | artist | id |')
    A('|---|---|---|---|---|---|---|---|')
    for c in cur:
        f = FEAT.get(c['id']) or {}
        raw = f.get('tempo')
        dur = f.get('duration_ms')
        A(f'| {f"{float(raw):.2f}" if raw else "?"} | {"?" if c["pop"] is None else c["pop"]:>7} | '
          f'{"?" if f.get("energy") is None else f"{float(f["energy"]):.2f}"} | '
          f'{"?" if f.get("valence") is None else f"{float(f["valence"]):.2f}"} | '
          f'{f"{int(dur//60000)}m{int(round(dur/1000))%60:02d}" if dur else "?"} | '
          f'{c["name"]} — {c["artists"]}  `{c["id"]}`')
    A('')
    A('Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not '
      'against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is '
      'legal**; what is banned is a descending order.')
    # The kept shell (mechanism agreed 2026-11-18): the only unambiguous statement of his taste.
    # Everything else here is inference — plays, skips, reach, register. This section is him.
    kept_rows = []
    db_path = os.path.join(ROOT, 'taste.db')
    if os.path.exists(db_path):
        try:
            con = sqlite3.connect(db_path)
            for tid, added, nm, ar in con.execute(
                    'select track_id, added_at, name, artists from keeps where lane=? '
                    'order by added_at', (lane,)):
                f = FEAT.get(tid) or {}
                kept_rows.append({'id': tid, 'added': (added or '')[:10], 'name': nm or f.get('name'),
                                  'artists': ar or f.get('artists'), 'tempo': f.get('tempo'),
                                  'energy': f.get('energy'), 'valence': f.get('valence'),
                                  'pop': f.get('pop'),
                                  'dur': round((f.get('duration_ms') or 0) / 60000, 1) if f.get('duration_ms') else None})
        except sqlite3.Error:
            kept_rows = []
    if kept_rows:
        A(f'## What he has KEPT in this lane ({len(kept_rows)} records, his own hand)')
        A('')
        A('This is the strongest evidence in the file: he put these in a playlist himself. Every other '
          'signal here — plays, skips, reach — is an inference; this is a statement. Design **around '
          'these records**, not around the register arithmetic:')
        A('')
        for k in kept_rows:
            A(f'- {k["tempo"] or "?"} BPM · E {k["energy"] if k["energy"] is not None else "?"} · '
              f'V {k["valence"] if k["valence"] is not None else "?"} · pop {k["pop"] if k["pop"] is not None else "?"} · '
              f'{k["dur"] or "?"} min — {k["name"]} — {k["artists"]}  (kept {k["added"]})')
        scored = [k for k in kept_rows if isinstance(k['tempo'], (int, float))]
        if scored:
            def med(key):
                v = sorted(k[key] for k in scored if isinstance(k[key], (int, float)))
                return round(v[len(v) // 2], 6) if v else None
            A('')
            A(f'- **His kept profile:** median {med("tempo")} BPM · energy {med("energy")} · valence '
              f'{med("valence")} · reach {med("pop")} · {med("dur")} min')
            A('- Read the profile as the centre of gravity, not a fence. A pick far from it must have a reason '
              'you can say out loud; a pick that merely matches it must still be a record worth hearing.')
        A('- **Say what each pick owes to this list.** "Neighbour of X because Y" is the sentence that makes a '
          'proposal confident instead of hopeful. A pick with no line to any kept record and no idea of its '
          'own is the wallpaper this lane was refreshed to escape.')
        A('- At least one pick should be an artist he has never had in this lane — his words: "so I can widen '
          'my ear experience". New names are the point; they just have to stand next to the keeps.')
        A('')
    A('## Your block')
    if label == 'close':
        A('This is **the close** — the top of the tempo range, the tracks that end the session. '
          'It is designed FIRST, before the body, precisely so the ending is chosen rather than '
          'scavenged from leftovers. Take the strongest, most certain material in the pool. '
          'A great closer leaves him wanting the next session; a cheap one undoes everything before it.')
    elif label == 'open':
        A('This is **the open** — the bottom of the range, the first thing he hears. It has to '
          'establish the lane in ten seconds and still be worth hearing on the tenth listen.')
    elif label == 'body':
        A('This is **the body** — the middle stretch. Nothing here may be a filler pick: if a slot '
          'cannot be filled with material you would defend against the close, design fewer tracks '
          'and say so in `notes`.')
    else:
        A('Whole-lane design.')
    A('')
    if join_lo or join_hi:
        A('### Joining the neighbours')
        if join_lo:
            A(f'- The previous block ends at **{join_lo} BPM**. Your first track must be within 2.5 of it.')
        if join_hi:
            A(f'- The next block starts at **{join_hi} BPM**. Your last track must be within 2.5 of it.')
        A('')
    if refresh:
        A('## This cycle is a FULL REFRESH — no holds, every track changes')
        A('')
        A('Every track in this plan comes from the pool below. **None of the tracks currently in the lane may '
          'be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a '
          'is suspended for this cycle: his instruction is that a refresh replaces every track.')
        A('')
        A(f'- A track you drop **rests for {rest} days and then returns** — the registry is a rest window, '
          'not a ban (his rule, 2026-11-30: he does not relisten to a record inside a month). It may come '
          'back in a later cycle; it may not come back in the next one, and the live set is never kept.')
        A('- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record '
          "from 2015 that fits beats last month's record that fits less well.")
        A('- The current lane is listed above only so you know what the lane sounded like — not as a source of '
          'picks and not as a floor to match.')
        A('')
    if keep:
        A(f'## This cycle is a blended refresh — keep exactly {keep} of the {len(cur)} above')
        A('')
        A('His standing instruction changed on 2026-11-10: **do not fill the lane with new material only; '
          'keep a ratio between new and old.** Concretely — '
          f'**{keep} tracks of the current lane stay** and **{target - keep} come from the pool**. '
          f'Not {keep - 1}, not {keep + 1}. The count is the brief, not a suggestion.')
        A('')
        A(f'- Choose the {keep} on merit: what proves this lane works on him (played, kept through previous '
          'cycles, an artist he went looking for), at or above the reach floor, and sitting where the pool '
          'is thin. Not "the oldest", not "the most played" by default, and never a sub-floor track just '
          'because it is already there.')
        A('- Place them where they belong on the arc, not where they happen to sit now: tempo non-descending '
          '(a 0.0 BPM step is legal — four records at 120 is fine) and every step stays <=2.5 against the raw '
          'figures above.')
        A('- **No recency bias.** The pool is not sorted by release date, and a record from 2015 that fits '
          'this lane beats a record from last month that fits it less well. "New" here means new to this '
          'lane — never "recently released".')
        A('- Say in `rationale` which kept tracks you kept and what each one is holding in place.')
        A('')
    A('## Quality floor — read this before you pick')
    _floor = int(cfg.get('min_pop', 120_000))
    if SCORED:
        A(f'- **SCORED MODE (2026-12-15 trial): reach is a prior, not a veto.** Config floor '
          f'{_floor:,} is the prior\'s anchor; sub-floor picks are allowed and cost score '
          f'(see the scored pool below). Set-median reach target '
          f'{int((cfg.get("scoring_v1") or {}).get("reach_median_target") or 0):,}. '
          'The referee reports taste numbers and ships; the critic judges world + arc. '
          'Validity still hard-fails: duplicates, live holds, served <3d, never_again, '
          'compilation/radio renderings, count bounds.')
    else:
        A(f'- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ {_floor:,}.** '
          'The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. '
          + ('This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher '
             'floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. '
             if _floor < 120_000 else '')
          + 'A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), '
          'which is why a held record may sit near the floor to keep a seam legal.')
    A(f'- The pool below holds {len(pool)} candidates. Headroom needed: 2.5x the slots.')
    A('- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to '
      'the lane opener without embarrassing itself. If you would not defend it, leave the slot out '
      'and shorten the plan.')
    A('- If the pool cannot support this block at that standard, **design a shorter block** and say '
      'why in `notes`. A short, strong lane beats a long, thin one.')
    A('')
    # ---- approved 2026-11-15: the tail is designed first and may not be a discount ----
    win_counts, honest_max = {}, None
    try:
        import pool_windows as _pw
        for c in (_pw.legal(lane) or []):
            if c.get('win') is not None:
                win_counts[c['win']] = win_counts.get(c['win'], 0) + 1
        honest_max = sum(min(2, n) for w, n in win_counts.items() if n >= cfg.get('min_window_candidates', 4))
    except Exception:
        pass
    A('## Design the end first — approved 2026-11-15')
    A('')
    A('He enjoys the head of a set and not all the way along, and the reason is structural: a lane '
      'climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at '
      'track 1 spends the good material on the open and pads the close. So:')
    A('')
    A('1. **Choose the close before anything else** — the last three tracks, from the strongest and '
      'most certain material in the pool. Then the body backwards, then the open. The head is easy; '
      'the end is what the previous cycles got wrong.')
    A('2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of '
      'half its length; if the best material is in the first three tracks, the session that dies at '
      'track 8 never reached it. Put a real peak in the back half.')
    A('3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of '
      'the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper '
      'records — and `tail_exemption` with the measured reason if it truly cannot.')
    _mw = cfg.get('min_window_candidates', 4)
    if win_counts and _mw <= 0:
        A('4. **The 2-BPM window rule is waived for this lane** — it is sequenced by feel, not by '
          'tempo step, so there is no tempo band to pad. The density table below is context, not a '
          'constraint; the tail-reach rule and the end-first order still apply in full.')
        A('')
        A('| 2-BPM window | legal candidates |')
        A('|---|---|')
        for w in sorted(win_counts):
            A(f'| {w}-{w + 1} | {win_counts[w]} |')
        A('')
    elif win_counts:
        thin = sorted(w for w, n in win_counts.items() if n < _mw)
        A(f'4. **No slot may come out of a window that holds fewer than {_mw} legal candidates.** '
          f'A plan that does is rejected by the referee. Windows too thin to use: '
          f'{", ".join(map(str, thin)) or "none"}. **Honest maximum for this lane at the window '
          f'rule: ~{honest_max} tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 '
          f'if that is what is honest.')
        A('')
        A('| 2-BPM window | legal candidates |')
        A('|---|---|')
        for w in sorted(win_counts):
            flagging = '' if win_counts[w] >= cfg.get('min_window_candidates', 4) else ' ⛔'
            A(f'| {w}-{w + 1} | {win_counts[w]}{flagging} |')
        A('')
    A('')
    if cfg.get('register_band') and isinstance(cfg.get('register_in_band_min'), int):
        lo, hi = cfg['register_band']
        bits = [f'**at least {cfg["register_in_band_min"]} of {target} records must sit in '
                f'{lo}–{hi} energy** — this lane lives in the middle of the range, not at the top']
        if isinstance(cfg.get('register_median_max'), (int, float)):
            bits.append(f'the **median energy may not exceed {cfg["register_median_max"]}**')
        if isinstance(cfg.get('max_high_energy'), int):
            bits.append(f'at most **{cfg["max_high_energy"]} record(s) at '
                        f'{cfg.get("high_energy_above", 0.85)}+ energy**')
        if isinstance(cfg.get('max_energy_fall'), (int, float)):
            bits.append(f'a step may drop at most **{cfg["max_energy_fall"]}** energy '
                        f'(a sawtooth is not an arc)')
        if cfg.get('no_compilation_mixes'):
            bits.append('**no compilation or radio renderings** — "(Mixed)", "ABGT###" and friends '
                        'are a festival edit of the record, not the record')
        A('5. **Register — the shape of the set, not just its steps.** ' + '; '.join(bits) + '. '
          'A plan that misses any of these is rejected outright, so check your set against them '
          'before you write the file.')
        A('')
    if excluded:
        A(f'Reserved by other blocks (do not use): {", ".join(excluded)}.')
        A('')
    A('## Hard rules — a plan that breaks one is rejected by apply_plan.py')
    if refresh:
        A('1. **Pool ids only.** No track currently in the lane is legal — a refresh changes every track, '
          'and anything you drop is retired forever.')
    else:
        A('1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). '
          f'The pool is material that is not resting (nothing served in the last {rest} days); a current track you keep is not a repeat, it is a hold. '
          'Anything you drop is retired forever.')
    if not refresh:
        rule_1a = ('1a. **Read the current lane before you write.** A current track he has played, praised or '
                   'kept through several rebuilds outranks an unserved unknown for the same slot: it is the only '
                   'evidence you have that this lane works on him, and dropping one retires it permanently.')
        if keep:
            rule_1a += f' **This cycle the count is fixed: exactly {keep} held, the rest from the pool.**'
        A(rule_1a)
    A('2. Ordered by tempo, ascending. No step larger than 2.5 BPM.')
    A('3. At most two tracks by the same lead artist — count them before you finish, in the block '
      'and across the whole playlist. Three is a rejection.')
    A('4. Track 1 is the thesis: it must announce the lane within ten seconds.')
    A('5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.')
    A('6. Prefer artists already proven in his log over unknown names when all else is equal.')
    A('6a. **Popularity is a quality signal, and he asked for it explicitly.** `pop` is Deezer\'s rank '
      '(0-1,000,000 streams-weighted, roughly comparable across tracks). Inside a tempo window, the most '
      'listened track that still fits the lane is usually the one worth his ears: sorted descending, aim for '
      'the top half of the window and never fill a slot from the bottom quartile. `?` means unscored — treat '
      'it as unproven, not as bad. A held track with plays always outranks a popular stranger.')
    A('')
    for line in evidence(lane):
        A(line)
    for line in ledger(lane):
        A(line)
    for line in like_leads(lane):
        A(line)
    if SCORED:
        try:
            import centroid as _cen
            _rows, _cen_vec = _cen.score_pool(lane, ids=set(r[3] for r in pool))
            A(f'## Scored pool — vibe centroid ranking (trial 2026-12-15)')
            A('')
            A(f'Centroid from kept/played evidence (n={len(_cen.centroid_ids(lane))}); '
              'score = vibe-distance + log-reach prior + recency decay. '
              'Design from the top of this table; a low-scored pick must earn its slot in `why`.')
            A('')
            A('| score | dist | bpm | pop | E | V | len | track | artist | id |')
            A('|---|---|---|---|---|---|---|---|---|---|')
            for r in _rows:
                _f = FEAT.get(r['id']) or {}
                _dur = _f.get('duration_ms')
                _e = '?' if r['E'] is None else format(float(r['E']), '.2f')
                _v = '?' if r['V'] is None else format(float(r['V']), '.2f')
                _ln = (str(int(_dur // 60000)) + 'm' + str(int(round(_dur / 1000)) % 60).zfill(2)) if _dur else '?'
                _pp = '?' if r['pop'] is None else str(r['pop'])
                A('| ' + format(r['score'], '+.2f') + ' | ' + str(r['dist']) + ' | ' + str(r['eff']) +
                  ' | ' + _pp + ' | ' + _e + ' | ' + _v + ' | ' + _ln + ' | ' +
                  str(r['name']) + ' | ' + str(r['artists']) + ' | `' + str(r['id']) + '` |')
            A('')
        except Exception as _e:
            A(f'(scored pool unavailable: {_e})')
            A('')
    A(f'## The candidate pool (not resting — nothing served in the last {rest} days, measured tempo)')
    A('')
    A('| raw bpm | pop | energy | valence | len | track | artist | id |')
    A('|---|---|---|---|---|---|---|---|')
    for bpm, name, art, tid, pop, src in pool:
        f = FEAT.get(tid) or {}
        raw = f.get('tempo')
        dur = f.get('duration_ms')
        A(f'| {f"{float(raw):.2f}" if raw else "?"} | {"?" if pop is None else pop} | '
          f'{"?" if f.get("energy") is None else f"{float(f["energy"]):.2f}"} | '
          f'{"?" if f.get("valence") is None else f"{float(f["valence"]):.2f}"} | '
          f'{f"{int(dur//60000)}m{int(round(dur/1000))%60:02d}" if dur else "?"} | '
          f'{name} | {art}{"" if src == "R" else " ·new"} | `{tid}` |')
    A('')
    A('`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the '
      'register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.')
    A('## Output contract')
    A(f'Write this JSON to `{plan_path}` and print nothing else:')
    A('```json')
    A('{')
    A(f'  "lane": "{lane}",')
    A(f'  "playlist_id": "{cfg["playlist_id"]}",')
    A('  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",')
    A('  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],')
    A('  "notes": "anything the executor should know, or empty"')
    A('}')
    A('```')
    brief = '\n'.join(lines)
    path = os.path.join(PLANS, f'{lane.lower()}-{label}-brief.md')
    open(path, 'w').write(brief)
    print(path)
    print(f'pool {len(pool)} candidates, current {len(cur)} tracks, target {target}')
    # Feasibility guard (Opus ruling 2026-11-16): a lane needs twice its track count inside its own
    # gate to be designed honestly. Below that the designer is scraping, and scraping is how a lane
    # ends up with records that pass the referee and fail the ear. Refuse rather than emit a brief
    # nobody should follow.
    need = 2 * max(int(cfg.get('min_len') or target), target)
    if DISCOVER:
        need = 0
    if len(pool) < need:
        print(f'\nREFUSED: {lane} has {len(pool)} legal candidates inside its gate and needs {need} '
              f'(2x its {target}-track target). Widen the roster or loosen a gate deliberately — '
              f'do not design from this pool.', file=sys.stderr)
        sys.exit(3)


if __name__ == '__main__':
    main()
