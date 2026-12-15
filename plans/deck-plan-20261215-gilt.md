# Deck plan 2026-12-15 — Gilt (planner seat, round 1)

Seat: planner (judgement only — no tracks designed, no playlist written, no
Spotify API call; tools/deck.json is the seat map). Lane: Gilt — kind
`designed`, builder seat authors `plans/gilt-refresh-20261215.json` (playlist
`338FfSywmKSb1FBov53ali`), applier `tools/apply_plan.py`. Loop:
`model_policy.loop.max_rounds` = 2; critic CLEAR -> apply; rounds exhausted on
a BLOCK -> lane left unrotated and the finding quoted; no third set.

Set size: **10 tracks** — inside lane bounds `min_len` 10 / `max_len` None
(10 is the lane floor and the last delivered size; `max_len` is unbounded).
Lane config: `min_len` 10, `max_len` None, `rotate_days` 3, `repeat_days` 7,
`full_rotation` true, `discovery` false, `design` true, `scoring_v1.mode`
"scored" (2026-12-15 listening trial, plans/trial-charter-20261215.md).

Note on inputs: the literal "previous cycle" path `plans/gilt-refresh-20261215.json`
and the fallback `lanes/gilt.json` do not exist. The actual last delivered /
live set is **plans/gilt-refresh-20261213.json** (delivered 2026-12-13; its 10
ids equal the delivered ids in today's verdict row, with 9 still live after
the one cut below; clocks.Gilt = 2026-12-13). Read from that set.

## 1. Measured feedback pattern

Source: plans/deck-measure-20261215.txt (08:00 run) and the last Gilt ledger
row (feedback/lane-verdicts.jsonl, 2026-12-15T12:39:26) for the same delivered
set.

Round total: delivered **10** on 2026-12-13, live **9** — **1 cut, 0 adds, 0
reorders, 4 plays graded, lane score -0.27**, kept_E **0.66**. The 08:00
measure prints "0 liked"; the 12:39 ledger row records **1 taste-scope like**
(Stephan Bodzin — Zulu, pos 4, liked 2026-12-14) with the same lane score -0.27
(the like weight is not in the lane score). There are **0 adds and 0
reorders**, so no add/reorder share exists; everything below is the one cut
plus the play context.

**Cuts (n = 1):**
- **Tale Of Us — North Star** (id `7HTTX1bAueqIsakTgH5len`), cut -1.0.
- **Position: 5/10 (middle).** No other position carries a cut or negative
  verdict.
- **Energy: E 0.718** (measure prints 0.72) vs **kept median 0.660** (+0.058;
  E_vs_set +0.03 against the set median 0.69). Measure advice line, verbatim:
  "every cut is harder than the kept median (0.72-0.72 vs 0.66): keep the next
  set under 0.72."
- **Length: 7.8 min vs 4.7 min median between the rest** (+3.1 min; co-longest
  in the set with the kept/liked Zulu at 7.75 min).
- **Remix: not a remix** (`is_remix` false) — **0/1** cuts is a remix.
- Other fields: 124.008 BPM (0.0 vs set), V 0.221, pop 236,684 (over the
  110,000 floor), 0 plays since delivery.

**Adds: 0. Reorders: 0.**

**Plays in the same scan** (context, not cut evidence): 4 graded plays, all in
slots 1–4 — pos 1 dwell 1.82 loop (4 plays), pos 2 dwell 0.93 through (2
plays), pos 3 dwell 0.85 through (2 plays), pos 4 dwell 0.81 through (3 plays;
the liked Zulu). Their energies in plans/gilt-refresh-20261213.json are 0.528,
0.498, 0.448, 0.612 — all below 0.72. Slots 6–10 have 0 play grades and 0 cuts.

**History rows** (feedback/lane-verdicts.jsonl):
- 2026-12-13T08:01:30, delivered 2026-12-12 (n = 21, live 10): **11 cuts, 0
  adds, 10 reorders, 0 likes, 0 plays, lane score -10.75, kept_E 0.79.** Cuts
  sat at positions 2,4,5,6,7,9,10,12,13,18,19 (7/11 in slots 1–10); cut
  energies 0.513–0.95 vs set 0.75 (E_vs_set -0.24 to +0.20: 8/11 below the kept
  median 0.79, 3/11 above — no single energy direction); cut length median
  5.3 min (range 3.1–7.7); **4/11 cuts were remixes (36%)**; 10 reorders, 0
  seam breaks recorded.
- 2026-12-12T19:38:02, delivered 2026-12-12 (n = 10): 0 cuts, 0 adds, 0
  reorders, 3 plays (pos 1 0.93 through, pos 3 0.90 through, pos 4 0.84
  through), kept_E 0.73, lane score +0.43.

**Like-leads** (feedback/like-leads.jsonl last row, 12:39:18): no unprocessed
new like since 2026-12-13T08:01:07; Gilt profile n=10, med_E 0.687, band
120–130, V ceiling 0.80, min_pop 110,000. The new leads are numbers-only
(`near`/`off-band`) and none is lane proof; the in-lane like this round is on
the delivered Zulu (taste scope, not lane proof).

## 2. Correction this set applies

- **Energy profile:** every record strictly **under 0.72** (the one cut
  measured 0.718 vs kept median 0.660; measure advice above), with a set median
  target **≤ 0.66** (the last set's kept median; the last delivered median was
  0.687). The ratified lane band floor 0.60 stays the floor. This replaces the
  last set's upper half (0.772–0.858), which had no plays graded rather than
  approvals.
- **Span:** compress the energy span from the last set's **0.41**
  (0.448–0.858) to at most **0.12**, inside 0.60–0.72. Tempo span is unchanged:
  band 120–130, sorted ascending on raw cache tempo, step ≤ 2.5 BPM; the cut
  was at 124.008 (0.0 BPM vs set), so no tempo correction is measured.
- **Remix share:** unchanged — no new cap. The one cut is not a remix (0/1);
  history was 4/11 remixes among cuts, so remix status did not separate cuts
  from keeps. The brief's bans on radio edits and compilation mixes remain; a
  remix is allowed only when its `why` argues the record.
- **Lengths:** no change beyond the ratified `max_track_minutes` 9. The cut was
  7.8 min vs a 4.7-min rest median, but the co-longest record (Zulu, 7.75 min)
  was kept, played through and liked; length is not the measured separator —
  energy 0.61 vs 0.72 is. No tighter length cap is applied.
- **Pool correction (operational):** today's measure flags Gilt **POOL SHORT —
  pool 6 (measured), needs 10 — do not pad, report it**. The correction is not
  to fill the gap with low-ranked or live records; see builder direction.

## 3. Author-direction for the builder

The builder authors **plans/gilt-refresh-20261215.json** (shape:
`plans/gilt-refresh-20261208.json`; reference sets
`plans/gilt-refresh-20261212.json` + `plans/gilt-refresh-20261211-night.json`);
lane Gilt, cycle 20261215, playlist_id `338FfSywmKSb1FBov53ali`, notes, and
`tracks[]` each with id, name, artists, bpm, energy, valence, minutes and a
`why` argued from the record (motif, bassline, arrangement, vocal-as-texture,
what the record IS) — never tempo arithmetic. Lane is the designed path;
applier path: `python3 tools/apply_plan.py plans/gilt-refresh-20261215.json
--dry` then `skill/scripts/strict_check.py`, then apply only after critic CLEAR.

World and setup: glossy, expensively produced tech house / melodic techno that
smells like money — Peggy Gou (Italo-tinged tech funk) and Adriatique (Zurich
melodic weight) as poles, the Afterlife / Diynamic / Innervisions orbit that
Deep excludes; built on a motif or vocal hook, not a drop; confidence is the
register, not brightness. Setup: 120–131 BPM material is played 12:00–22:00
local with peaks 14–15h and 20h — afternoon/terrace/desk into early evening;
never a 02:00 club set and never a whisper-quiet headphone set.

Constraints the set must satisfy:
- **Set size 10** (bounds 10..None). **Never pad**: today's measured honest max
  is ~6 (`tools/pool_windows.py` default min 4: legal 32 = 22 scored + 10
  unscored; legal 2-BPM windows 120–121 with 10, 122–123 with 8, 124–125 with
  8; thin 118–119 with 3, 126–127 with 1, 128–129 with 2; at most 2 per
  window). Lane config sets `min_window_candidates` 3 (118–119 becomes legal
  at 3; the design brief computes ~8); either reading is below 10. If fewer
  than 10 records can each be defended to world standard, **stop and report
  POOL SHORT**; do not pad, do not write a sub-`min_len` set silently; the lane
  stays unrotated under the stopping rule.
- **Nothing live / full rotation:** zero of the 9 live ids. Banned live ids:
  `7CuXB3Dr61IvDFEWfqG3sE`, `0ycTj4BB8FFmFL6tWw7m6N`,
  `3iC3Ih4Z4zok0iak2IxYZQ`, `3MDEbfPekrI2EzxFTUzu5m`,
  `02f2n3usAnFXyRejWROsHs`, `3idzZymcIlk0Icn8zeq5pX`,
  `6pxGh4VRJmkswOKKpmepbs`, `5sjsIBzfE5cfRj8XBkk5B8`,
  `6QcU4iwfLjjsrW7zsqyc1D`. Also banned: every `never_again` / owner cut
  (including the freshly cut `7HTTX1bAueqIsakTgH5len`, North Star), all
  previously served Gilt records still inside `repeat_days` 7, and every id
  served in the last 3 days (validity hard under the scored trial). Every id
  comes from the never-served / rest-eligible pool
  (`lanes/gilt_harvest.txt` filtered through `features_cache.json`),
  tempo-measured — no `allow_untempoed`, no unmeasured picks.
- **Candidate pool / gates:** band 120–130 BPM; floor 110,000 is a scored
  prior, not a cliff (set-median reach target 150,000; sub-floor picks need a
  stated score cost and world reason); valence ≤ 0.80 per record; loudness
  ≤ -8 dB; length ≤ 9 min; at most 2 unscored bridges per plan; roster/avoid
  filter enforced. Under `scoring_v1.mode=scored` the taste gates (floor,
  valence, loudness, band/median, energy jump/fall, window density, artist
  cap, tail) are reported with measured numbers and do not veto; validity stays
  hard (duplicate/missing ids, live holds, served <3d, never_again,
  compilation/radio renderings, count bounds, read-back). The critic still
  judges world + arc.
- **Energy:** every record strictly under 0.72; set median target ≤ 0.66; floor
  0.60 from the lane register (scored, reported); no record above 0.72; max
  energy jump 0.25 and max fall 0.15 are the lane's ratified seam caps.
- **Valence shape:** ceiling 0.80 per record; at most one record above 0.72,
  never in slots 1–2 and never in the last two slots (lane `_valence_note`). No
  valence correction from this round's feedback: the cut's V 0.221 equals the
  lane profile V 0.221.
- **One record per lead artist:** at most one record per lead
  (first-credited) artist across the set; no single credit token may appear
  more than twice (config `max_per_artist` 2).
- **Arc (opener -> closer):** within the 0.60–0.72 corridor:
  - opener slot 1 in the lower end **0.60–0.64**, a confident motif/bassline or
    vocal-as-instrument record that announces Gilt within ten seconds (the last
    set's graded plays were slots 1–4 at 0.448–0.612, opener looped at dwell
    1.82; the liked Zulu was 0.612 at pos 4) — not a quiet drift, not a 02:00
    club peak;
  - body rising, no record ≥ 0.72; dense tempo windows 120–121 / 122–123 /
    124–125 preferred, ascending raw tempo with step ≤ 2.5 BPM;
  - crest **0.70–0.71 in the back half (slots 7–9)**, not slot 5 (the only
    cut); peak stays under 0.72;
  - closer **0.64–0.69**, one step under the crest, motif intact, one single
    descent at the tail (no sawtooth/climb after a fall).
- **Fix rule:** on a critic BLOCK, edit only the flagged tracks (same ids
  elsewhere untouched), re-dry with `apply_plan.py --dry` AND
  `skill/scripts/strict_check.py`, and the critic re-reads. Bounded by
  `loop.max_rounds` 2.

## 4. Register bans by name and the arc

**Register bans (config `avoid`):** **Monolink, Anyma, CamelPhat, Meduza,
Benny Benassi, Shouse, Adam Port, Eli & Fur** — by any credit.

**Named failed records / renderings (never pick):** **WORKOUT I** (DAVID
AUGUST), **Hollow (feat. Bonn)** (MORTEN, ARTBAT), **Palm Of Your Hands**
(Adriatique, V 0.92), **Lost in Space** (Konstantin Sibold, KAF3R), **Rumpta**
(Skrillex, Solomun), **Metro** (Kevin de Vries, Mau P), **Han Jan** (Peggy Gou,
V 0.92), **Starry Night** (Peggy Gou, V 0.90), **Find The Way** (Peggy Gou, V
0.96), **Wait So Long** (Swedish House Mafia), **Cafe Del Mar (VONYC Sessions
862) - Tale Of Us Remix**, **Trigger Your Sense** / **Trigger Your Sense -
Undercatt Remix** (8.2–8.3 min), every Radio Edit / single Edit /
WORKOUT-series rendering (e.g. Madeleine - Radio Edit, Best of Me - Radio Edit,
Vortex - Edit, It Makes You Forget (Itgehane) - Edit, Wo, man - Edit), every
compilation mix, and every Anyma / CamelPhat / Monolink credit.

**Owner cuts (`never_again`, not softened by scored mode):** **Tale Of Us —
North Star** (2026-12-15); **Röyksopp, Fever Ray, DJ Tennis — What Else Is
There? - DJ Tennis Remix** (2026-12-10); and the 2026-12-13 cuts **Âme, Henrik
Schwarz, Dixon, Derrick Carter — Where We At - Version 1**, **Agents Of Time —
Zodiac**, **Stephan Bodzin, Adriatique — River - Adriatique Remix**, **Solee,
Shall Ocin — Exhilaration - Shall Ocin Remix**, **Adriatique, Undercatt —
Horizon**, **Joris Voorn, Monkey Safari — Safe - Joris Voorn Remix**,
**GENESI, Emmit Fenn, Adriatique — Closer (Adriatique x GENESI)**, **Fideles,
Be No Rain — See You In Dreams**, **Kevin de Vries, Jas/t — Born Like That**,
**Jerome Isma-Ae, 8Kays, Diana Miro — Inside - Jerome Isma-Ae Remix**,
**Undercatt — Split**.

Also banned by brief: no radio edits or 3-minute single versions, no festival
EDM drop, no plinky-plonk toy melody, no vocal topline that belongs on a
compilation advert, no wedding-EDM chord stack.

**Arc to hold:** opener in 0.60–0.64 (thesis, confident, not quiet), rise
inside 0.60–0.72 with the crest at 0.70–0.71 in slots 7–9, closer in 0.64–0.69
one step under the crest, one tail descent, every record strictly under 0.72,
set median ≤ 0.66; tempo ascending within 120–130 (step ≤ 2.5 BPM on raw cache
values, corridor 120–125 preferred). Every pick's `why` argues the record
itself (motif/bassline/arrangement/vocal-as-texture/world), not tempo
arithmetic.

## Unratified choices:

- **Set size 10:** inside [10, None]; `min_len` 10 ratifies the floor but
  choosing exactly 10 (rather than a longer set, since max_len is None) tracks
  the last delivered set and the measure's "needs 10" line.
- **Energy cap strictly < 0.72 and set-median target ≤ 0.66:** taken from
  today's measure advice ("keep the next set under 0.72"; cut 0.718 vs kept
  median 0.660), not from the lane brief, whose ratified band top is 0.90 and
  median cap 0.85. It narrows this round's band to 0.60–0.72; the score/gate
  referee will report it, not enforce it.
- **Compressed energy span ≤ 0.12 (0.60–0.72):** derived from the same advice
  and the last set's 0.448–0.858 span; not a ratified number.
- **Arc numbers:** opener 0.60–0.64, crest 0.70–0.71 in slots 7–9 (not slot 5),
  closer 0.64–0.69, tempo corridor 120–125 preferred. Derived from the
  measured plays in slots 1–4 (0.448–0.612), the cut at slot 5, and the
  brief's band; the lane brief itself does not ratify these slot/energy
  windows.
- **One record per lead artist:** stricter than config `max_per_artist` 2 (the
  planner brief requires it); the per-credit-token cap stays at 2 from config.
- **Operative honest max = today's measure's 6 (`pool_windows` default min 4):**
  the lane config sets `min_window_candidates` 3 and the design brief computes
  ~8 with 118–119 legal at 3; neither was edited, and either honest max is
  below 10. The builder must not pad under either reading and must report
  POOL SHORT rather than change `min_len`.
- **No new length cap and no new remix cap:** keeping `max_track_minutes` 9
  and the brief's rendering bans only; explicitly rejecting a tighter length
  rule despite the 7.8 vs 4.7 min number because the 7.75-min Zulu was kept
  and liked.
