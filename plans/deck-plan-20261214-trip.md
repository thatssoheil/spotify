# Deck plan 2026-12-14 — Trip (planner seat, round 1)

Lane: Trip. Seat: planner (judgement only — no tracks designed, no playlist
written, no Spotify API call). Set size for this cycle: 12 tracks
(lanes.json Trip min_len 12, max_len none, rotate_days 1, repeat_days 4;
pool 244 candidates on lanes/trip_candidates.txt, set 12, per
plans/deck-measure-20261214.txt).

Inputs read: plans/deck-measure-20261214.txt (today's measure);
feedback/lane-verdicts.jsonl (last Trip rows, incl. the last graded row
2026-12-13T08:01:27); feedback/like-leads.jsonl (last row 2026-12-13T08:01:12);
skill/SKILL.md; skill/references/lane-no-tempo.md; tools/lanes.json
Trip._brief / ._register_note / ._discovery_note / ._opener_note /
._rotation_exception_note; tools/deck.json lanes.Trip (kind designed,
builder, fix rule) + model_policy.loop (max_rounds 2); last delivered set
plans/trip-refresh-20261213.json. No plans/trip-refresh-20261214.json exists
yet — the builder authors it this cycle.

## 1. Measured feedback pattern

Today's round (plans/deck-measure-20261214.txt): delivered 12 on
2026-12-13, live 12 — 0 cut, 0 added, 0 reordered, 0 liked, 9 plays
graded; lane score would be +3.06. There is no cut/add/reorder pattern
to name this round, because none of the three happened. What the round
does measure:

- Plays — 9 of 12 graded: 2 looped (pos 2 Agar Agar "Prettiest Virgin",
  dwell 1.34, +0.45; pos 7 Molly Nilsson "City of Atlantis", dwell 2.98,
  +0.75 — the round's strongest Trip play) and 7 played through
  (pos 3, 4, 8, 9, 10, 11, 12, dwell 0.97-0.99). No play was graded
  "cut". The 3 records with no play stamp are pos 1 (Kaleida "Take Me
  To The River", E=0.35), pos 5 (iamamiwhoami "chasing kites", E=0.65)
  and pos 6 (Röyksopp "What Else Is There? (True Electric)", E=0.67) —
  unplayed is not cut: all 12 stayed live, in delivered order.
- Energy — delivered set median ~0.66 (computed from the plan:
  energies 0.35-0.85, crest 0.85 at slot 10, close 0.46). Every part of
  that range was played through or looped, including the crest
  (Minuit Machine 0.85, through) and the 0.46 close (Chromatics,
  through). Nothing in the round separates keeps from cuts because
  there were no cuts.
- Valence — delivered range 0.04-0.62, median ~0.39. The brightest
  record (Molly Nilsson, V=0.62) looped; Drab Majesty at V=0.62 played
  through at pos 11. Brightness at these levels did not cost a slot.
- Length — delivered 3.06-7.64 min per record, 56.7 min total against
  the ratified 65-minute cap. The longest record (GusGus, 7.64 min,
  pos 4) played through; the shortest (Chromatics close, 3.06 min)
  played through. No length signal either way beyond "this shape
  survived whole".
- Remix — 0 of the 12 delivered titles is a titled remix; all 9 graded
  plays are on non-remix titles. That is the delivery's composition,
  not a rejection measured against remixes.
- Adds — 0. Likes in-lane — 0.
- Like-leads — measure: no unprocessed likes diff, nothing new since
  2026-12-13T08:01:07. The last like-leads row (2026-12-13T08:01:12)
  carries 2 new likes, neither Trip evidence: "Memento" (Saaren,
  Keymonkey — class weak for Trip, E=0.46 vs lane 0.70, no Trip
  provenance) and "DOORIM - M.H PROJECT REMIX" (unmeasured — not
  guessed, left unread). No like-lead enters this set.

History (feedback/lane-verdicts.jsonl, last graded Trip row,
2026-12-13T08:01:27): delivered 24, live 12 — 12 cut, 0 added,
12 reordered, 0 liked, 0 plays graded; lane score -11.25, kept_E 0.70.
That row is the one with cuts to analyse, and its numbers still carry
no separating pattern:

- Position — cuts at pos 1, 3, 4, 5, 10, 13, 15, 16, 17, 19, 21, 22 of
  24: 4 in the front third, 4 in the middle, 4 in the back third.
  Perfectly spread; position did not separate.
- Energy vs the set median (0.63) — cut median 0.58 (range
  0.33-0.80); kept median 0.70 (11 measured, range 0.44-0.90). 7 cuts
  sit below the set median, 1 at it (0.631), 4 above it (0.70-0.80).
  Kept records sit on both sides too (0.44 below, 0.90 above). Energy
  tilts the right way and separates nothing.
- Valence — cut median 0.29 (range 0.10-0.66); kept median 0.26
  (range 0.04-0.62). Identical for practical purposes.
- Length — unmeasured in that row: `min` is null for all 12 cuts (the
  scan's copy of the pool lacked durations). No length claim is
  available from it, in either direction.
- Remix — 0 of 12 cuts is a titled remix (`is_remix` false throughout);
  1 of 12 kept records is one ("Turning Stones - Mind Against Remix",
  E=0.90, the kept half's highest energy). Remix did not separate;
  if anything it survived.
- Reorders — kept records moved both ways, with the largest promotions
  out of the delivered back third (#14->#1, #18->#2, #24->#5, #23->#7)
  and the delivered #2 demoted to #10. The 2026-12-13 builder already
  answered that row (low dark open, dub close, crest at slot 10), and
  today's measure is the result: 0 reorders on the answering set.

Pattern in one line: a 24-record delivery halved with cuts spread
evenly across position (4/4/4), energy overlapping both halves
(cut median 0.58 vs kept 0.70 against a 0.63 set median), valence
identical (0.29 vs 0.26), length unmeasured and remix absent from the
cuts — and the 12-record set built in answer to it came back whole:
0 cuts, 0 reorders, 9 plays (+3.06).

## 2. Correction this set applies

Plainly: nothing changes on register numbers. Today's round gives no
licence to tighten or loosen anything — there were no cuts, adds or
reorders to correct against, and the one graded row with cuts
separates on no measured axis (position 4/4/4, energy overlapping,
valence 0.29 vs 0.26, length unmeasured, 0 of 12 cuts remixes).

What this set applies is repetition of the already-validated shape:
the 2026-12-13 arc (bare low open, sung body building to one short
crest late, stripped low close) held as delivered order with zero
reorders and 9 plays. Full rotation means fresh records in that shape;
the shape itself is not revised.

- Energy profile: held at the delivered shape (open ~0.35, body
  rising through 0.6-0.7, one crest no higher than ~0.85 late, close
  back under 0.5). No new median, band or ceiling is adopted; the
  ratified advisory register (band 0.10-0.80, median <=0.55, at most
  one record at 0.90+, masters <=-4.0 dB) stays advisory under
  discovery mode, unchanged.
- Span/sequence: held ratified — allow_untempoed, no BPM band, no
  step rule; sequence by feel and arc, not tempo (`_tempo_note`).
- Valence shape: held as delivered (low at both ends — opener V=0.26,
  closer V=0.04 — brightest tolerated mid-set at V~0.62, which looped).
  No numeric valence ceiling is adopted; Trip has none ratified.
- Remix share: no cap adopted. The last graded row cut 0 remixes and
  kept its one remix; today the delivery simply contained none.
- Lengths: no per-track floor or ceiling adopted (the graded row's
  lengths are unmeasured; today's 3.06-7.64 min all survived). The
  ratified total cap stands: <=65 minutes.
- Nothing else changes: no new gates, no relaxed gates.

## 3. Author-direction for the builder

Builder artifact: plans/trip-refresh-20261214.json, shape per
tools/deck.json lanes.Trip.builder (shape: plans/trip-refresh-20261201.json;
lane, cycle, playlist_id, tracks[] each carrying a `why` argued from
the record — voice, beat, arrangement — not from tempo arithmetic).
Applier: tools/trip_colombia_apply.py (deck.json). This plan picks no
tracks. Constraints the set must satisfy:

- Set size 12.
- Candidate pool: lanes/trip_candidates.txt only (244 ids on the list;
  78 were applier-legal last cycle per the 2026-12-13 plan notes —
  headroom is not thin, no harvest is needed). Ids must also clear the
  applier registry (archive + never_again + rest window).
- Nothing live: zero ids from the 12 now live in the lane (the
  2026-12-13 delivered set) and zero ids inside the repeat_days 4
  rest window. Full rotation holds for every slot, subject only to
  the two ratified rotation exceptions in §4.
- One record per lead artist (ratified max_per_artist 1): 12 records,
  12 lead artists.
- Register bans by name (§4) apply to artist and title alike.
- Arc (§4): bare low opener, one late crest, stripped low closer;
  close designed first with the rest of the set (lane-no-tempo.md).
- Valence shape (§2): dark/minor at every slot as argued in each
  `why`; no bright topline, no major-key uplift (§4).
- Total runtime <=65 min (ratified max_minutes). No per-track length
  rule beyond that.
- If the pool cannot stand up 12 argued records, the lane stays
  unrotated (deck.json fix rule; model_policy.loop stopping rule,
  max_rounds 2). Do not pad.
- On a critic BLOCK: edit only the flagged tracks, same ids elsewhere
  untouched, re-dry, critic re-reads (deck.json fix_rule).

## 4. Register bans by name and the arc

Banned by name (tools/lanes.json Trip._brief — brightness exclusions;
the brief names no artists, so these are register bans by description,
applied to any record that is one): EDM drop; festival synth;
major-key uplift; acoustic singer-songwriter. In the brief's words:
"dark pop that hits, not ambient" — what is excluded is brightness,
not weight.

Not carried forward: the superseded 2026-11-18 narco-luxury reading
(`_prior_reading_20261118`: cumbia party records, festival Latin,
reggaeton, trap, novelty edits, club remixes, EDM reworks of folk
material, bright pop toplines) is history, not a ban list for this
round — `_brief` (2026-11-29) superseded it. Only the brightness
exclusions above bind.

Rotation exceptions (ratified, by Soheil's own hand,
`_rotation_exception_note`): DA TI "Take Me There"
(5Xlm6r0hBIxe0OvtfUG9UX) and Yellow House "Say You Will"
(7yXoBxYhK4lQ6DG9x4pisC) are exempt from full rotation. Neither is
required; if the builder uses one, its `why` must say it is a seed
pick, not a rotation pick.

Banned by verdict (never_again, by record name; names resolved from
lanes/trip_candidates.txt — the scan recorded them as "?") — the
2026-12-13 graded row's 12 cuts:
- Susanne Sundfør — "Fade Away" (0rb0aRVkYbrwnGF2sBhGno)
- Kaleida — "Detune" (14PiRPmkNgbxq3RbQzTaKO)
- Warhaus — "Just a Spark Away" (15dKV97tfPah9U97C307uo)
- Moderat — "A New Error" (1fmoCZ6mtMiqA5GHWPcZz9)
- Austra — "Spellwork" (2f3BbVM1AAzTKc31EKZpYj)
- Two Feet — "Go Fuck Yourself" (4NZrZgrRoR4GwR7flWOXRI)
- Röyksopp, Susanne Sundfør — "Stay Awhile" (4wCZOU5q8Xlir3MBux8WzO)
- GusGus — "Within You" (5C0XqIOYARJjsTudtGD0fe)
- Zola Jesus — "Lost" (5NIrChwN4QRg8sGrFalgMU)
- Agar Agar — "Sorry About the Carpet" (5z4rXPO6B5SSMVnRfPWb61)
- Molly Nilsson — "Going Places" (6kOwagGl16JkXwCFvykAak)
- Fyfe — "Love Hurts" (6tt2gRV87mghb7uX7NTFSh)

Banned this cycle by full rotation (the live 2026-12-13 set, by name):
Kaleida "Take Me To The River"; Agar Agar "Prettiest Virgin"; Warhaus
"Simple Pleasures"; GusGus "Changes Come"; iamamiwhoami "chasing
kites"; Röyksopp/Fever Ray "What Else Is There? (True Electric)";
Molly Nilsson "City of Atlantis"; trentemøller "Deceive"; Austra
"Beat And The Pulse"; Minuit Machine "Party People"; Drab Majesty
"Too Soon to Tell"; Chromatics "Girls Just Wanna Have Dub". (Artists
may return with different records once the rest window clears; these
recordings may not.)

Arc the set must hold:

- Opener: the ratified shape (`_opener_note`): bare voice and space,
  not a groove — close-miked voice over a sparse arrangement in the
  register of La Serpiente (E=0.29, -11.7 dB). Last cycle's opener
  held that shape (Kaleida, E=0.35) and was neither cut nor
  reordered, though it drew no graded play; the shape stands, the
  record carrying it must still earn slot 1 in its `why`.
- Body: sung, a real beat under it, building through the 0.6-0.7
  energies toward one crest in the late slots (today's crest sat at
  slot 10 of 12, E=0.85, and played through). One crest, short
  relative to the set; nothing at 0.90+ without argument (advisory
  register: at most one).
- Closer: chosen first, stripped and low — the last track leaves the
  room quieter than it found it (lane-no-tempo.md). Last cycle's
  close (Chromatics dub, E=0.46 / V=0.04 / -13.3 dB, pos 12) played
  through in delivered position. The closer is not a second crest
  and not a groove trade-in.

## Unratified choices:

- Set size exactly 12: the brief ratifies min_len 12 with no maximum,
  not this count. Chosen because every recent Trip set is 12, the
  pool list holds 244 ids (78 applier-legal last cycle), and today
  gives no reason to change the count.
- Energy profile held at the delivered shape (median ~0.66, crest
  ~0.85) although the ratified advisory register says median <=0.55:
  discovery mode makes the register advisory, and today's round
  played the 0.66-median set whole (0 cuts, 9 plays). Tightening to
  0.55 would be a change today's evidence does not license. The
  deviation is flagged, not smoothed over.
- Valence arc (low at both ends, brightest mid-set, no numeric
  ceiling): the brief ratifies darkness qualitatively ("no major-key
  uplift") and Trip has no valence ceiling in config. The shape is
  read off today's played set (V=0.26 opener, V=0.62 looped mid-set,
  V=0.04 closer), not ratified as numbers.
- Closer shape (stripped dub/low close, designed first): ratified
  for the opener only (`_opener_note`). The closer half generalises
  lane-no-tempo.md's arc rule and last cycle's played-through close;
  the brief does not name a closer register for Trip.
- Opener energy expectation (~0.35 zone): `_opener_note` ratifies the
  La Serpiente shape by example (E=0.29), not a numeric bound. No
  opener energy cap is adopted as a gate.
- Declining a remix cap and per-track length rules: considered
  against §1 (graded row: 0 of 12 cuts remixes, 1 of 12 kept a remix;
  cut lengths unmeasured; today's lengths 3.06-7.64 min all played)
  and rejected — recorded here so neither is silently adopted
  downstream. The ratified <=65-minute total is the only length rule.
- The two rotation exceptions (DA TI, Yellow House) are noted as
  available, not directed: the brief ratifies their exemption, not
  their inclusion in this set.
