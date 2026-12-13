# Deck plan 2026-12-13 — Deep (planner seat, round 1)

Lane: Deep. Seat: planner (judgement only — no tracks designed, no playlist
written, no Spotify API call). Set size for this cycle: 10 tracks
(lanes.json Deep min_len 10, max_len null; _brief ratifies 10 tracks).

Inputs read: plans/deck-measure-20261213.txt; feedback/lane-verdicts.jsonl
(last Deep rows); feedback/like-leads.jsonl (last row); tools/lanes.json
Deep._brief / ._register_note_20261213 / ._register_note_20261130;
skill/references/lane-identity-and-worlds.md (Deep row + "Design from the
setup"); tools/deck.json lanes.Deep + model_policy.loop; last delivered set
on disk lanes/deep.json (plans/deep-refresh-20261213.json does not exist —
it is the artifact this plan directs the builder to author).

## 1. Measured feedback pattern

Two different rows must not be conflated:

- Today's measure (plans/deck-measure-20261213.txt): Deep delivered 10 on
  2026-12-13, live 10 — 0 cut, 0 added, 0 reordered, 0 liked, 0 plays
  graded; lane score would be +0.00; pool 12 (measured); set 10; not due
  (0d of 1). This newest 10 is UNGRADED. It contributes no taste evidence.
- Last GRADED Deep row (feedback/lane-verdicts.jsonl, 2026-12-13T08:01:16,
  delivered 2026-12-12): delivered n=20, live n=10 — 10 cuts, 0 adds,
  9 reorders, 0 likes, 0 plays, lane_score -9.5, kept_E 0.63 (survivors'
  median). The pattern below is that row's, with the prior graded row
  (2026-12-11T23:44:54, delivered 2026-12-11 n=10: 1 cut, 0 adds,
  7 reorders, kept_E 0.72) as history. Kept_E history across Deep rows:
  0.58 (delivered 2026-12-08), 0.76, 0.82, 0.72, 0.82, then survivors 0.63.

What the 10 cuts share, each with its number:

- Energy vs the kept median — bimodal, not one-sided. Cut energies sorted:
  0.445, 0.491, 0.516, 0.582, 0.786, 0.855, 0.860, 0.887, 0.901, 0.933
  (median 0.82 vs kept median 0.63, +0.19). 6 of 10 sit above the lane's
  0.72 band ceiling (0.786–0.933); 3 of 10 are inside the band
  (0.491, 0.516, 0.582); 1 of 10 is below the 0.45 band floor (0.445).
  So the plurality failure is over-ceiling energy, but 4 of 10 cuts are
  not explained by energy at all — the same non-discrimination recorded
  for 2026-11-30 in _register_note_20261130. No invented taste reason is
  attached to the in-band cuts here; they are flagged as unexplained by
  the numbers.
- Position — no cluster. Cuts at positions 2, 4, 6, 7, 10, 11, 12, 14, 15,
  18 of 20: front third 3, middle 4, back third 3. No slot (opener,
  closer, middle) separates cuts from survivors.
- Length — no separation. Cut lengths median 5.6 min, range 3.1–7.4 min;
  0 of 10 over the 8-minute cap; 2 of 10 under 4 min (3.1, 3.8).
- Remix — 2 of 10 cuts are remixes (Guy Mantzur/Khen/Matthias Meyer —
  "Where Is Home - Matthias Meyer remix", E 0.786; Henry Saiz/Mariano
  Mellino — "Madre Noche - Mariano Mellino Remix", E 0.887). Both are
  also over-ceiling; remix status alone does not separate them.
- Tempo and valence — cuts span 120.0–126.0 BPM (all inside 118–127) and
  valence median 0.25, range 0.054–0.479 (all under the 0.50 ceiling).
  Neither axis separates cuts from survivors.
- Reach — 5 of 10 cuts measure under 120k (73,849; 87,347; 104,120;
  114,848; 117,891), all at or above the config field min_pop 70,000.
  (Source conflict on the floor is flagged under Unratified choices.)
- Plays — 0 plays since delivery for all 10 cuts; 0 graded plays in the
  row overall.
- Adds — 0. He added nothing back.
- Reorders — 9 of 10 survivors moved; 3 of 9 reorders are seam breaks,
  every one an energy climb over the 0.28 jump limit: 0.55→0.89 (+0.34),
  0.41→0.90 (+0.49), 0.57→0.94 (+0.37). The prior graded row shows the
  same churn shape: 7 reorders, 2 seam breaks (0.23→0.55, 0.29→0.86),
  and its single cut was SOFTER than its set (Toni Braxton — "Spanish
  Guitar", pos 4/10, E 0.563 vs set 0.70, −0.14) — reordering and seam
  breaks are the recurring behaviour, not over-ceiling energy alone.
- Like-leads — no Deep direction today. Measure: no unprocessed likes
  diff since 2026-12-13T08:01:07. Last like-leads row (2026-12-13T08:01:12):
  2 new likes total; for Deep 0 strong, 0 near, 1 weak (Saaren/Keymonkey —
  "Memento", 120.0 BPM, E 0.46, V 0.14, numbers-only classification),
  1 unmeasured ("DOORIM - M.H PROJECT REMIX"); leads_reading_like_a_lane 0.

Pattern in one line: a 20-record delivery (median energy 0.71,
10 of 20 above the 0.72 ceiling, features_cache) that he emptied by
halves — the 10 he cut are exactly the earlier n=10 delivery of
2026-12-12 (kept_E 0.82 in those rows; against praised sets at 0.58
and 0.66 per _register_note_20261213), survivors kept at median
0.63 — while re-sequencing almost everything and leaving three
energy-climb seams broken; length, position, tempo, valence and remix
status do not separate the cuts, and 4 of 10 cuts sit at or inside the
register the numbers would have passed.

## 2. Correction this set applies

Numeric gates: none invented, none changed. The 2026-12-13 hard gates in
_brief (discovery OFF for Deep) already postdate the failed deliveries and
are held binding for this set. The correction is enforcement through the
designed path (deck.json Deep.kind=designed): the builder authors the set
against the world gate and states the case per pick; the critic blocks
what the numbers cannot catch. Applied profiles:

- Energy: band 0.45–0.72, at least 8 of 10 inside; at most 2 peaks above
  the band, nothing at 0.75+; set median ≤0.68. Neighbour seams: energy
  fall ≤0.15, climb/jump ≤0.28 — the 3 seam-break climbs in the graded
  row are the specific failure this closes.
- Span: 118–127 BPM (all 10 cuts already sat inside it; span is retained,
  not widened — above 127 the gate-passing pool is tech-house per
  design_note).
- Valence shape: per record ≤0.50; set median target 0.15–0.32 (_brief);
  at most two records in 0.35–0.45, never adjacent, never in slots 0–2
  (design_note).
- Lengths: no correction beyond the gates — cuts showed no length
  pattern. Per record ≤8 min (at most 2 over 8 min, each only with a
  stated reason in the plan); set total ≤80 min (config max_minutes).
- Remix share: NO cap imposed. Measured basis is 2/10 cuts, both already
  failing on energy, so remix share does not separate; only the named
  banned edits/families below bind. (Flagged under Unratified choices.)
- Loudness ≤ −8 dB per record; reach per _brief/_floor_note (see flag).
- Full rotation: zero ids from the currently live version; repeat_days 10
  and the served registry still bind through the applier.
- Set size 10. Pool measured today is 12 for 10 slots (1.2×) — below the
  2.5× headroom a sorter needs, which is why this is the designed path.
  Never pad: a slot that cannot be argued from the record is cut from
  consideration, not filled; if 10 honest records cannot be stood up, the
  round ends under the deck loop stopping rule (model_policy.loop: rounds
  exhausted on BLOCK leaves the lane unrotated) rather than shipping
  elimination picks. Quality first (_brief) outranks count, subject to
  the config min_len 10 hard bound.

## 3. Author-direction for the builder

Builder artifact: plans/deep-refresh-20261213.json, shape per
plans/deep-20261130.json (lane, playlist_id, tracks[] each carrying id,
name, artist, bpm and a `why`). Before writing it, read the two loved
reference sets named in _register_note_20261130 and _brief:
plans/deep-character-20261118.json and plans/deep-20261121.json. Each
track's `why` must argue from the record — motif, arrangement, signature,
how the low end and groove behave, how any voice is used — what makes it
expensive rather than clever. A `why` that only cites tempo position or
register compliance is an elimination pick stated out loud; cut it.

Constraints the set must satisfy:

- Candidate pool: the after-rest, hard-gated Deep pool only (roster-matched
  per build_pool's 2026-12-13 filters: energy band, valence ≤0.50,
  loudness ≤−8 dB, length, reach), inside the Deep world
  (skill/references/lane-identity-and-worlds.md Deep row): organic/melodic
  house as quiet luxury and self-inquiry instrument — Satori, Henry Saiz,
  Nils Hoffmann, Hraach, Super Flu, Monkey Safari, Recondite, Eulberg are
  the row's named centre. No mechanical chain as delivery: build_lane.py
  is a pool inspector only for Deep (deck.json fix_rule).
- Nothing live: no id from the live version (full rotation), nothing
  already served inside the rest window, no compilation mixes or radio
  edits (config no_compilation_mixes; _brief hard negatives).
- One record per lead artist (see Unratified choices — stricter than the
  config max_per_artist 2).
- Arc (see §4): grounded opener, settling closer, patient middle; energy
  seams obey fall ≤0.15 / jump ≤0.28 throughout.
- The pool is the only legal source and the gates bind even where a
  referee treats them as advisory; prove legality offline before any
  write (strict_check.py / apply_plan.py --dry per deck.json
  hard_gates_note). Nothing reaches Spotify before a critic CLEAR.
- On a critic BLOCK: edit only the flagged tracks, same ids elsewhere
  untouched, re-dry, critic re-reads (deck.json fix_rule, max 2 rounds).

## 4. Register bans by name, and the arc

Banned by name (titles, not just artists — _avoid_note 2026-11-30):
"True Crime" (Axel Boman, Superpitcher); "Fingers of Steel - Hypnolove
Remix" (Sébastien Tellier); "The Melody - Versus Edit" (Carl Craig,
Francesco Tristano); "better" (Joy Orbison, Léa Sen); "From The Sea" /
"It Looms" (Leon Vynehall). Config avoid tokens, verbatim: luuk van
dijk, kolter, cloonee, prospa, anyma, tame impala, eli & fur,
shouse, adam port, true crime, fingers of steel, versus edit, it looms.
Families banned with them (_brief, _register_note_20261130): the
clever/stylish indie-dance-adjacent, piano-led or ironic family; anything
that grins at the listener; bright diva toplines and strip-club vocals;
hooks, drops and vocal hooks aimed at the ear; festival lift; anything
outside 118–127 BPM; neighbouring worlds kept out on purpose
(_widened_note): Monolink, Jan Blomqvist, Tale Of Us, Agents Of Time,
Innellea, Stephan Bodzin, Fideles (Gilt's world), and electro/Detroit
(Broken), dub techno (Haze), ambient/noir (Drift), glossy tech house /
melodic techno (Gilt). The tech-house edge above 127 (Luuk Van Dijk,
Kolter, Franky Rizardo, Sidney Charles, Darius Syrossian, East End Dubs)
is excluded by the band itself.

Arc the set must hold (design from the setup — _brief "THE ROOM",
2026-12-13: the self-inquiry instrument; grounded, unhurried, slightly
sorrowful, with a body; nothing that performs):

- Opener (slot 1): arrival. Full low-end weight from the first record, a
  groove under the threshold of attention, voice as texture only if
  present. Inside the band, in the 118–122 opener zone the widened roster
  was built for (_widened_note). Not the set's energy peak.
- Body: patient unfolding at band energy; every neighbour seam inside
  fall ≤0.15 / jump ≤0.28. Minor and sorrowful over bright or clever.
- Closer (slot 10): settling, not lifting. No last-minute peak, no bright
  hook, no festival close; the set ends by exhaling. Not the set's
  highest-energy record.
- Valence shape across the arc per §2 (median 0.15–0.32; 0.35–0.45 records
  at most two, non-adjacent, never slots 0–2).

## Unratified choices:

Values this plan chose that the lane brief did not ratify (config field
values noted where they differ):

- One record per lead artist. Config allows max_per_artist 2; the brief
  is silent. Chosen at 1 for this set.
- Reach floor applied as ≥120k, per _brief ("reach >=120k") and
  _floor_note (raised 2026-11-30), OVER the config field min_pop 70,000,
  which was not updated. The two sources conflict; the builder applies
  120k and the dry-run output must show which floor the applier enforced.
  5 of 10 graded cuts sat in the 70k–120k gap.
- Median-energy neighbourhood aim of roughly 0.58–0.66 (the two praised
  sets measured 0.58 and 0.66; today's kept survivors sit at 0.63). The
  brief ratifies only the ceiling (median ≤0.68); landing near the ceiling
  rather than in the praised neighbourhood is left to the builder.
- Arc slot rules (opener not the energy peak; closer not the highest
  record and no lift; opener led from the 118–122 zone as a hard slot
  rule). The brief describes the room and the widened roster names an
  opener zone, but no slot rules are ratified verbatim.
- Full-rotation exclusion read as the UNION of lanes/deep.json chain ids
  and the last verdict row's live ids, because plans/deep-refresh-
  20261213.json does not yet exist and the on-disk sets differ. The brief
  ratifies "zero ids from the version currently live"; the union reading
  is this plan's conservative choice.
- No remix-share cap (see §2). Chosen deliberately because the measured
  2/10 does not separate; named bans still bind.
- Valence median target read as _brief's 0.15–0.32 where design_note says
  "median valence target <= 0.30". _brief is the later re-identification
  (2026-11-30, instrument added 2026-12-13) and governs; the design_note
  placement rule for 0.35–0.45 records is retained.
- No like-lead directed into the set. The only Deep-classified new lead
  ("Memento") is weak/numbers-only and unmeasured on reach; including or
  excluding it on taste grounds is the builder's call to argue in `why`,
  not a planner direction.
- min_len 10 read as a hard bound: _brief says shorten rather than ship
  elimination picks, but this plan ships no set under 10 without a
  lanes.json change — if fewer than 10 honest records can be stood up,
  the lane stays unrotated under the loop stopping rule instead.
