# Deck plan 2026-12-15 — Deep (planner seat, round 1)

Lane: Deep. Seat: planner (judgement only — no tracks designed, no playlist
written, no Spotify API call). Set size this cycle: **10 tracks** (lanes.json
Deep min_len 10, max_len none; rotate_days 3, repeat_days 10, full_rotation
true, discovery false; _brief "sessions never pass #9 — 10 tracks").

Trial context (current config, 10:56 today): Deep runs
`scoring_v1.mode=scored` (2026-12-15 listening trial, plans/trial-charter-
20261215.md). Taste gates (reach floor, valence, loudness, register band/
median, energy jump/fall, window density, artist cap, tail, BPM band/step,
per-record length) are REPORTED with measured numbers and scores, not hard
vetoes; validity stays hard (ids, duplicates, live holds, served <3d,
never_again, count bounds, compilation/radio renderings, read-back). Config
`min_pop` 70,000 is the single reach floor (prior anchor, not a per-track
veto); set-median reach target >=150,000; the 120k per-track prose floor was
superseded today. Rest decay: records served 3..repeat_days ago are eligible
again in scored lanes (reported with age decay), never_again and served <3d
stay hard-banned. A morning Deep plan (plans/deep-refresh-20261215.json
.blocked) was BLOCKed on the old 120k prose floor; that floor no longer
governs.

Inputs read: plans/deck-measure-20261215.txt; feedback/lane-verdicts.jsonl
(last Deep rows; last ledger row 2026-12-13T08:01:16 — today's measure row is
not yet a ledger row); feedback/like-leads.jsonl (last row 2026-12-13T08:01:12);
tools/lanes.json Deep._brief / ._register_note_20261213 / ._register_note_20261130
/ ._floor_note / ._avoid_note / ._widened_note / ._rotation_note /
._design_note_20261213 / scoring_v1 and numeric fields;
skill/references/lane-identity-and-worlds.md (Deep row + "Design from the
setup"); tools/deck.json lanes.Deep (kind designed, builder artifact
plans/deep-refresh-20261215.json, fix_rule) + model_policy.loop (max_rounds 2;
rounds exhausted on BLOCK leaves the lane unrotated). plans/deep-refresh-
20261215.json does not exist (only the parked .blocked artifact); lanes/deep.json
was read as the fallback lane artifact but is a stale earlier chain — the
live 10 are the ids in plans/deep-20261213-direct-rotate.json / today's
measure. Pool figures are zero-API reads (lane-verdict history, features_cache,
tools/pool_windows.py Deep, tools/centroid.py, today's plans/deep-full-brief.md).

## 1. Measured feedback pattern

Today's measure (plans/deck-measure-20261215.txt): Deep delivered 20 on
2026-12-13, live 10 — **10 cut, 0 added, 10 reordered, 0 liked, 8 plays
graded**; lane score would be -6.79 (dry measure; row not yet written).

History: the previous graded row (2026-12-13T08:01:16; delivered 2026-12-12
n=20, live 10) had the same 20→10 shape — 10 cuts, 0 adds, 9 reorders, 0
likes, 0 plays graded, kept_E 0.63, lane_score -9.5.

What the 10 cuts share (positions 1, 5, 8, 9, 11, 14, 17, 18, 19, 20 of 20):

- **Energy vs the kept median — the dominant separation.** Kept 10 energy
  median **0.607** (range 0.487-0.680; all 10 inside 0.45-0.72). Cut 10
  energy median **0.835** (range 0.441-0.986); cut mean 0.798 vs kept mean
  0.589. **8 of 10 cuts sit above the lane's 0.72 band ceiling** (0.743,
  0.770, 0.779, 0.891, 0.891, 0.907, 0.942, 0.986); 0 of 10 kept records
  sit above 0.72. The two in-band cuts are "Soñando Contigo - Kiko's Rework
  Of Yotam Avni Remix Edit" E 0.441 (below the 0.45 floor) and "Crossroads"
  E 0.632 (inside the band) — both short (4.53 and 3.25 min). The scan's
  "set 0.65" is the 20-record median; the kept median is 0.607.
- **Position — back-third heavy, both ends cut.** Cut slots: front third
  (1-6) 2/6 (pos 1, 5), middle (7-13) 3/7 (8, 9, 11), back third (14-20)
  5/7 (14, 17, 18, 19, 20), including #19 and the closer #20. Kept slots
  were 2, 3, 4, 6, 10, 12, 13, 15, 16 (front 4/6, middle 4/7, back 2/7).
  The opener #1 and closer #20 were both cut.
- **Length — cuts are short.** Cut median **4.69 min** (3.16-7.76); kept
  median **6.02 min** (3.91-11.84; the scan prints 6.05 as the "between the
  rest" figure). **7 of 10 cuts are under 5 min** vs **2 of 10 kept**
  (Far Behind 3.91, At The End 4.57). **0 of 10 cuts are over 8 min** vs
  **3 of 10 kept** (Hologram 8.15, The Space Between Us 8.39, Bad Love
  11.84).
- **Remix/edit — 6 of 10 cuts carry a remix/edit tag vs 2 of 10 kept.**
  Cut remixes: Work - Super Flu Remix; Hello Infinite - Kamilo Sanclemente
  Remix; Last Rhythm Vs. Galaxis - Nick Warren & Nicolas Rada Radio Edit;
  Soñando Contigo - Kiko's Rework Of Yotam Avni Remix Edit; Romantic
  Schizophremic - Henrik Schwarz Remix; More Love - Rampa &ME Remix.
  Kept remixes: Bad Love (Eagles & Butterflies Remix) and Injured Heaven -
  Hraach Remix - Mixed; 0 radio edits kept. 4 of the 6 cut remixes also sit
  at/above 0.89 energy; all 3 looped plays were on non-remix records.
- **Plays — all 10 cuts have 0 plays since delivery.** 8 of the 10 kept are
  graded: 3 looped (Hologram dwell 2.07 +0.45; Far Behind 1.78 +0.75; At
  The End 4.23 +0.75) and 5 played through (Space Between Us 0.83 +0.18;
  Heal Me 0.89 +0.18; Injured Heaven 0.82 +0.30; Bad Love 0.92 +0.30;
  Goodbye 0.85 +0.30). Unplayed kept: Lost in Brussels and Dance Machine.
- **Reorders — all 10 live records moved.** 5 earlier (Hologram #3→#1
  +0.25; Far Behind #10→#4 +0.50; At The End #15→#3 +0.50; Bad Love #13→#2
  +0.50; Goodbye #16→#6 +0.50) and 5 later (Space Between Us #2→#5 -0.50;
  Lost in Brussels #4→#9 -0.50; Dance Machine #6→#10 -0.50; Heal Me #7→#7
  two later -0.50; Injured Heaven #12→#8 one later -0.25). The earlier
  group averages E **0.616** vs **0.562** for the later group; all 3 loops
  are in the earlier group; both unplayed records are in the later group.
  The delivered/live order is the 2026-12-13 direct-rotate order; its seams
  are legal (max fall 0.126, max climb 0.136). The scan's two canned advice
  lines ("front too slow" / "front pushing too hard") are not used here;
  the per-record weights and energies are the evidence.
- **Tempo and valence — no hard separation.** Cuts span 122.0-126.0 BPM,
  6 of 10 at 122.0; kept span 118.0-125.0, only At The End at 122.02; all
  20 sit inside 118-127. Valence: cut median 0.205 (0.037-0.470) vs kept
  median 0.174 (0.042-0.350); all 20 under 0.50 — no valence violation and
  no separation.
- **Adds 0; in-lane likes 0.** Like-leads: no unprocessed diff — nothing
  new since 2026-12-13T08:01:07. Last row (2026-12-13T08:01:12) carries 2
  new likes, neither Deep evidence: "Memento" (Saaren, Keymonkey — 120.0
  BPM, E 0.46, V 0.14, pop unknown, Deep class weak/numbers only) and
  "DOORIM - M.H PROJECT REMIX" (unmeasured); leads_reading_like_a_lane 0.

Pattern in one line: the 10 cut records are the **hot, short, remix-heavy
half** (8/10 above the 0.72 ceiling, median E 0.835 vs kept 0.607; median
4.69 min vs kept 6.02; 6/10 remix/edit vs 2/10; 0 plays against 8/10 kept
records played through or looped), concentrated in the back third (5/7 cut)
and including both the opener and the closer; the kept half is entirely
inside 0.45-0.72, longer, mostly played through or looped.

## 2. Correction this set applies

Numeric gates stay as the brief states them (the scored trial makes them
reported warnings, not vetoes — but they are still the binding design
target for this lane; a departure must be argued, never silent):

- **Energy profile:** aim at the kept shape, not the ceiling. Target set
  median **0.58-0.64** (kept median 0.607; praised references measured 0.58
  and 0.66; brief ceiling <=0.68) and prefer **10 of 10 inside 0.45-0.72**
  (brief floor >=8/10 inside; nothing at 0.75+; no record below 0.45, the
  floor below which the E 0.441 cut sat). No record above 0.72, no "one
  hot record for the close", no below-band dread. Loudness <= -8 dB.
- **Span:** band 118-127 BPM held, ascending on raw cache BPM, step <= 2.5
  BPM. Today's window table (pool_windows / brief) makes 118-119 unusable
  (3 legal candidates < the window minimum 4), so the effective span is
  **120-127**; 120-121 holds 9 legal candidates, 122-123 20, 124-125 10,
  126-127 5. No slot from 118-119.
- **Valence shape:** no change ordered (valence did not separate cuts from
  kept: 0.205 vs 0.174). Per record <=0.50; set median 0.15-0.32; at most
  two records in 0.35-0.45, never adjacent and never in slots 1-2; above
  0.45 needs a stated reason and nothing above 0.50.
- **Remix share:** cap titled remix/edit renderings at **<=2 of 10** (kept
  2/10 vs cut 6/10); radio edits and compilation renderings are banned
  outright (brief hard negatives, config no_compilation_mixes): no
  "(Mixed)", "ABGT###", "Radio Edit", "Remix Edit", "[Mixed]" or equivalent
  radio/compilation rendering; no alternate version of a title in the live
  or cut sets.
- **Lengths:** correction UP, reversing the cut profile. Target set median
  **>=6.0 min** and **>=8 of 10 records at >=5 min** (kept 6.02 min / 8 of
  10 vs cuts 4.69 min / 3 of 10); a record under 5 min needs a stated
  reason. Total runtime <=80 min (config max_minutes). A record over 8 min
  needs a per-record reason in length_notes. The brief's default "at most
  2 over 8 min" collides with the clean in-band pool (only 4 clean in-band
  records are <=8 min today — see pool arithmetic below); see Unratified
  choices.
- **Reach:** config min_pop 70,000 is the prior anchor; set-median reach
  target >=150,000 (scoring_v1). Prefer records at/above the target; a
  sub-floor pick costs score and needs a world reason plus the stated score
  cost. The superseded 120k per-track prose floor is not re-imposed.
- **Scored-trial latitude:** the applier reports taste gates with measured
  numbers (WARN) and ships; the critic judges world + arc + centroid
  score. A sub-floor or off-band pick with a stated score cost and a world
  reason is CLEAR-able — but the measured correction above says the cut
  half was the hot/short/remix half, so trial latitude is not a licence to
  rebuild that half.
- **Rest / rotation:** full rotation unchanged — zero ids from the 10 live
  records (served 2026-12-13, age 2d) and zero ids from the 10 owner cuts
  (never_again). Under scored mode the applier would allow records served
  3..10 days ago with a recency-decay cost; this plan keeps the candidate
  pool to the brief's after-rest table (no decay picks), see Unratified
  choices. Cadence is rotate_days 3 / repeat_days 10.

Pool arithmetic for this cycle (zero-API, today): plans/deep-full-brief.md
(regenerated today 10:56) lists **372 roster+tempo candidates** (after-rest,
nothing served in the last 10 days). pool_windows.py Deep at floor 70,000:
**legal 58** (35 scored / 23 unscored), **honest max ~10 tracks**;
118-119 3 (thin), 120-121 9, 122-123 20, 124-125 10, 126-127 5. Applying
the brief's in-band/valence/loudness filters to the after-rest pool leaves
**17 in-band records** (0.45-0.72, V<=0.50, loudness<=-8, floor 70k), **15**
after world/rendering exclusions (Mesmerized - Henrik Schwarz Remix carries
a Monolink credit — Gilt's world; Far Behind (feat. Panama) - [Mixed] is an
alternate version of a live title and a compilation rendering), and only
**4 of those 15 run <=8 min** (How Can I Let Go, Lover - Jimi Jules Electro
Remix, Levo - (Club Edit), Lonely Raver). Ten honest records cannot satisfy
"8/10 in band + at most 2 over 8 min + a 120k per-track floor" at once;
that is the arithmetic the trial's scored mode and 70k prior exist to
answer. Do not pad and do not silently drop the world or register targets:
if ten argued records cannot be stood up, state the shortfall with its
measured numbers in notes/rationale and let the loop's stopping rule leave
the lane unrotated.

## 3. Author-direction for the builder

Builder artifact: **plans/deep-refresh-20261215.json** (shape per
tools/deck.json lanes.Deep.builder: plans/deep-20261130.json — lane,
playlist_id, rationale, tracks[] each with id, bpm, name, artist, `why`;
length_notes and notes as in the reference sets). Applier:
`python3 tools/apply_plan.py plans/deep-refresh-20261215.json --dry` then
without `--dry`; zero-call gate `python3 skill/scripts/strict_check.py
plans/deep-refresh-20261215.json` before any write. Paste both outputs
verbatim into the report. Nothing reaches Spotify before critic CLEAR. On a
critic BLOCK: edit only the flagged tracks (all other ids untouched, in
order), re-dry both, critic re-reads; bounded by model_policy.loop
(max_rounds 2; rounds exhausted on BLOCK leaves the lane unrotated).

Before writing: read the two loved reference sets named in
_register_note_20261130 / _brief — plans/deep-character-20261118.json and
plans/deep-20261121.json. Each track's `why` must argue from the record:
the motif or arrangement, how the low end and groove behave, how any voice
is used as texture, what makes it expensive rather than clever. A `why`
that only names tempo position or register compliance is an elimination
pick stated out loud — cut it.

Constraints the set must satisfy:

- **Candidate pool:** plans/deep-full-brief.md (today's brief; regenerate
  with `python3 tools/design_brief.py Deep --to 10 --label full --lo 118
  --hi 127` if its target/window is wrong or it predates today) is the ONLY
  legal source for ids. It includes the scored pool ranking (centroid from
  kept/played evidence n=59; score = vibe distance + log-reach prior +
  recency decay). Do not reach outside the brief table, outside the roster,
  or across worlds; a harvest is not authorised by this plan. Note the
  scored table's top ranks are hot (its contributing ids have E median
  0.731, 31/59 above 0.72, because centroid_ids counts every previously
  live id from older rows); the measured correction (kept median 0.607,
  all 10 kept inside 0.45-0.72) outranks a score boost — a top-of-table
  E>0.72 record is not a pick on score alone.
- **World gate:** organic / melodic house as quiet luxury — restraint with
  weight: deep low end you feel before you notice, patient unfolding, minor
  and slightly sorrowful, a groove that stays under the threshold of
  attention, voice as texture not topline. The self-inquiry instrument
  (2026-12-13): it must not perform for the room or the listener — no hook
  aimed at the ear, no drop, no grin. Named centre: Satori, Henry Saiz, Nils
  Hoffmann, Hraach, Super Flu, Monkey Safari, Recondite, Dominik Eulberg
  (plus the restrained melodic names in _widened_note). Cleverness,
  indie-dance-adjacent, piano-led and ironic records read as "fancy" and
  are banned.
- **Nothing live / nothing cut:** zero ids from the 10 currently live
  records (plans/deep-20261213-direct-rotate.json = today's live set: The
  Space Between Us - Original Mix; Hologram; Lost in Brussels; Dance
  Machine; Heal Me; Far Behind; Injured Heaven - Hraach Remix - Mixed; Bad
  Love (Eagles & Butterflies Remix); At The End; Goodbye). Zero ids from
  the 10 owner cuts of 2026-12-15 (Work - Super Flu Remix; In My Head;
  Hello Infinite - Kamilo Sanclemente Remix; Human Rights; Last Rhythm Vs.
  Galaxis - Nick Warren & Nicolas Rada Radio Edit; Soñando Contigo -
  Kiko's Rework Of Yotam Avni Remix Edit; Crossroads; DIK; Romantic
  Schizophremic - Henrik Schwarz Remix; More Love - Rampa &ME Remix).
  Zero alternate versions of any live or cut title (e.g. Far Behind -
  Jeremy Olander Remix, Far Behind (feat. Panama) - [Mixed] are in the
  wider cache and banned). Zero ids served within the last 3 days; the
  brief table already excludes everything served within 10 days, and this
  plan makes no rest-decay picks (see Unratified choices).
- **One record per lead artist** (planner tightening; config
  max_per_artist is 2). Check every credited name, not just the lead: the
  applier's token cap is 2 per credit token, so do not repeat a collaborator
  across records. No duplicate ids; no removal of a credited token by
  reformatting (`a, b` vs `a, b)`).
- **Numbers:** BPM 118-127 on raw cache values, ascending, step <=2.5 BPM,
  no slot from a 2-BPM window holding <4 legal candidates (118-119 closed
  today; lowest legal window 120-121); energy band 0.45-0.72 for >=8/10
  (aim 10/10), median <=0.68 (aim 0.58-0.64), nothing >=0.75; adjacent
  energy fall <=0.15 and climb <=0.28; valence <=0.50 per record, median
  0.15-0.32, at most two in 0.35-0.45 never adjacent and never in slots
  1-2, above 0.45 needs a stated reason; loudness <= -8 dB; reach prior
  >=70,000, set-median target >=150,000 (brief's scored-pool score shown
  beside the pick where it costs); runtime <=80 min; at most 2 unscored
  picks; remix/edit renderings <=2 of 10; no compilation/radio/edit
  renderings; per-record length_notes reason for anything over 8 min.
- **Quality first:** no elimination pick, no padding. If fewer than ten
  honest records can be stood up under the world gate and these targets,
  say so with the measured arithmetic and let the critic/loop stopping
  rule decide rather than shipping filler or silently relaxing a ban.
- **After a write (apply arm only):** the applier does the read-back,
  syncs the lane table and records served ids; the builder verifies
  `python3 bin/rotate.py` prints Deep at 0d of 3 (stamp through
  served.record if it still prints DUE, then re-run rotate.py to prove it).
  No commit or push.

## 4. Register bans by name, and the arc

Banned by title (from _register_note_20261130 / _avoid_note / _brief):

- "True Crime" — Axel Boman, Superpitcher
- "Fingers of Steel - Hypnolove Remix" — Sébastien Tellier
- "The Melody - Versus Edit" — Carl Craig, Francesco Tristano
- "better" — Joy Orbison, Léa Sen
- "From The Sea" / "It Looms" — Leon Vynehall

Config avoid tokens, verbatim: luuk van dijk, kolter, cloonee, prospa,
anyma, tame impala, eli & fur, shouse, adam port, true crime, fingers of
steel, versus edit, it looms.

Owner cuts of 2026-12-15 (permanent never_again, no alternate version):
"Work - Super Flu Remix", "In My Head", "Hello Infinite - Kamilo
Sanclemente Remix", "Human Rights", "Last Rhythm Vs. Galaxis - Nick Warren
& Nicolas Rada Radio Edit", "Soñando Contigo - Kiko's Rework Of Yotam Avni
Remix Edit", "Crossroads", "DIK", "Romantic Schizophremic - Henrik Schwarz
Remix", "More Love - Rampa &ME Remix".

Live set 2026-12-13 (full rotation — zero ids, no alternate version): "The
Space Between Us - Original Mix", "Hologram", "Lost in Brussels", "Dance
Machine", "Heal Me", "Far Behind", "Injured Heaven - Hraach Remix - Mixed",
"Bad Love (Eagles & Butterflies Remix)", "At The End", "Goodbye".

Renderings banned by name/pattern (brief hard negatives + no_compilation_
mixes + the measured 6/10 remix/edit cut share): any "(Mixed)", "ABGT###",
"Radio Edit", "Remix Edit", "[Mixed]" or equivalent radio/compilation
rendering; no alternate version of any live or cut title (specifically "Far
Behind - Jeremy Olander Remix" and "Far Behind (feat. Panama) - [Mixed]" in
today's wider cache are banned); remix/edit titles capped at 2 of 10 in
total; no "(Mixed)" anywhere (including "Injured Heaven - Hraach Remix -
Mixed", which is live anyway).

Families banned with them (_brief): the clever/stylish indie-dance-adjacent,
piano-led or ironic family; anything that grins or performs at the listener;
bright diva toplines and strip-club vocals; hooks, drops and vocal hooks;
festival lift; radio edits and compilation renderings; anything outside
118-127 BPM.

Neighbouring worlds kept out on purpose (_widened_note, _brief,
lane-identity): Monolink, Jan Blomqvist, Tale Of Us, Agents Of Time,
Innellea, Stephan Bodzin, Fideles (Gilt's world), and electro/Detroit
(Broken), dub techno (Haze), ambient/noir (Drift), glossy tech house /
melodic techno (Gilt). "Mesmerized - Henrik Schwarz Remix" carries a
Monolink credit and is excluded by this world gate even though the Henrik
Schwarz token matches the roster. The tech-house edge above 127 (Luuk Van
Dijk, Kolter, Franky Rizardo, Sidney Charles, Darius Syrossian, East End
Dubs) is kept out by the band. "Distant Shores" (Petar Dundov, 12.46 min)
is the long low-contrast loop he skipped after 3'24" of 12'30" — the sound
of the old register; do not pick it.

Arc the set must hold (design from the setup — _brief "THE ROOM", 2026-12-13;
brief "Design the end first"):

- **Opener (slot 1):** the thesis — it must announce the lane inside ten
  seconds. Grounded, full low-end weight, groove under the threshold of
  attention, voice at most as texture; inside 0.45-0.72 and not the set's
  energy peak; from the lowest legal window **120-121** (118-119 is closed
  today). No short hot remix opener: the cut opener was 3.46 min, E 0.743,
  remix; the kept opener Hologram was 8.15 min, E 0.544, looped twice.
- **Body:** patient unfolding inside the band; every neighbour seam inside
  fall <=0.15 / climb <=0.28; minor and sorrowful over bright or clever.
  Design the end first: strongest, most certain records at positions 8-10,
  not 1-2 (a session that dies at track 8 still lands on them). Tail must
  not be a reach discount: median reach of the last 40% >=80% of the first
  60% (or a measured tail_exemption).
- **Closer (slot 10):** settling, not lifting. Inside 0.45-0.72; not the
  set's highest record; no last-minute peak, no bright hook, no festival
  close; energy at or within a 0.15 fall from slot 9. The cut closer was
  hot (E 0.779, remix); the kept closer Dance Machine settled at E 0.501.
- **Valence shape across the arc:** per record <=0.50; set median
  0.15-0.32; at most two records in 0.35-0.45, never adjacent and never in
  slots 1-2; above 0.45 needs a stated reason and nothing above 0.50.

## Unratified choices:

Values this plan chose that the lane brief did not ratify (or where the
config field and the brief conflict):

- **One record per lead artist.** Config max_per_artist is 2 and the design
  brief's rule allows up to two tracks by the same lead artist; this plan
  chooses one per lead (applier token cap 2 remains the backstop for
  collaborators).
- **Energy target median 0.58-0.64 and preference for 10/10 inside
  0.45-0.72.** The brief ratifies only >=8/10 inside, median <=0.68 and
  nothing 0.75+; the tighter aim is read off the 10 kept records (0.607
  median, 10/10 in band) and the two praised sets (0.58, 0.66).
- **Length correction thresholds — set median >=6.0 min, >=8/10 at >=5 min,
  and "a record under 5 min needs a stated reason".** The brief sets no
  minimum length, only the <=8 min default (at most 2 over) and the 80 min
  total; these thresholds are chosen from the kept vs cut medians (6.02 vs
  4.69; 8/10 vs 3/10 >=5 min).
- **Remix/edit share cap of <=2 of 10, with Club Edit / - Edit counting
  against the cap.** The brief sets no remix share cap; it bans radio edits
  and compilation renderings. The 6/10 cut vs 2/10 kept share licenses the
  cap; the two kept remixes were played through while all 3 loops were on
  non-remix records.
- **Over-8-min count handling.** The brief says "at most 2 over" with a
  stated reason clears each. The clean in-band pool has only 4 records
  <=8 min (and 15 in band total), so a 10-track set holding >=8/10 in band
  cannot also stay at <=2 over unless off-band/sub-floor picks enter. This
  plan keeps the per-record length_notes reason and the <=80 min total,
  and allows more than two over-8 records only when each is argued and the
  alternative would be an elimination pick; flagged for the critic.
- **Effective span 120-127 and the window-density reading.** The brief
  ratifies 118-127 and the >=4-candidate window rule. The window counts
  read from pool_windows legal candidates (which include valence/loudness/
  floor/tempo but NOT the energy filter): 126-127 holds 5 legal candidates
  but only 2 of them are in-band 0.45-0.72; an in-band-only count would
  close 126-127 and force the close into 124-125. This plan uses the brief/
  pool_windows count (5 legal) and allows the 126-127 close.
- **No rest-decay picks this round.** The trial charter and applier permit
  records served 3..10 days ago with a recency-decay cost, but the brief's
  candidate table still excludes everything served within 10 days; this
  plan keeps the brief table as the only legal source and makes no decay
  picks. Flagged because it is a narrower pool than the scored guard allows.
- **Full-rotation exclusion read as the union** of the live 10 ids (age 2d),
  the served registry's 10-day rest window and the 10 owner cuts treated as
  never_again even though today's measure is dry and the ledger row /
  never_again entry is written at rotation time; plus the title-version ban
  across live and cut titles. The brief ratifies "zero ids from the version
  currently live"; the union is the conservative reading.
- **No like-lead is directed into the set.** The only Deep-classified new
  lead ("Memento") is weak, numbers-only and has no reach figure; "DOORIM -
  M.H PROJECT REMIX" is unmeasured; leads_reading_like_a_lane 0. Including
  either is the builder's call only if it clears the pool, world and gates
  and is argued in `why`.
- **Valence median target read as _brief's 0.15-0.32** where design_note
  says "median valence target <= 0.30"; _brief (later re-identification,
  instrument added 2026-12-13) governs; the 0.35-0.45 placement rule from
  design_note is retained.
- **Scored ranking vs measured correction.** This plan treats the brief's
  centroid ranking as a design aid, not authority: the centroid's
  contributing ids have energy median 0.731 with 31/59 above 0.72 (it
  includes every previously live id from older rows), hotter than today's
  kept shape (0.607); the measured energy correction above outranks a
  centroid score boost. Flagged because the trial charter says score sets
  by centroid and the plan deliberately subordinates it to the cut pattern.
- **Arc specifics chosen from the measured kept/cut shape,** not explicit
  brief rules: no hot opener (not the set's energy peak), closer not the
  set's highest-energy record, and the opener's energy ceiling of 0.72.
  The brief ratifies "design the end first", strongest at 8-10, tail >=80%
  of head reach, and the register band; the specific opener/closer
  invariants are this plan's reading of the 20→10 cut pattern.
- **Set size exactly 10 read as a hard bound.** _brief says "cut it and
  shorten the set rather than ship elimination picks", but config min_len
  10 refuses anything shorter; if fewer than 10 honest records can be
  stood up, this plan holds the lane unrotated under the loop stopping rule
  rather than shipping under-min_len or padding.
