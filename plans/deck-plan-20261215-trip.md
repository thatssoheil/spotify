# Deck plan 2026-12-15 — Trip (planner seat, round 1)

Lane: Trip. Seat: planner (judgement only — no tracks designed, no playlist
written, no Spotify API call). Set size for this cycle: 12 tracks
(lanes.json Trip min_len 12, max_len none, rotate_days 1, repeat_days 4;
pool 244 ids on lanes/trip_candidates.txt; set 12 in
plans/deck-measure-20261215.txt).

Inputs read: plans/deck-measure-20261215.txt; feedback/lane-verdicts.jsonl
(last Trip rows, 32-row ledger, 8 Trip rows); feedback/like-leads.jsonl
(last row 2026-12-13T08:01:12); skill/SKILL.md;
skill/references/lane-no-tempo.md; tools/lanes.json Trip._brief /
._discovery_note / ._opener_note; tools/deck.json lanes.Trip (kind, builder,
fix rule) + model_policy.loop; lanes/_served.json; data/lanes.csv;
reports/daily-20261215.md; plans/deck-critique-20261214.md;
plans/trip-refresh-20261213.json and plans/trip-refresh-20261214.json;
plans/trip-refresh-20261212.json and plans/trip-refresh-20261211-night.json
(the two halves of the last graded row).

Last delivered set on disk: the brief's fallback says
`plans/trip-refresh-20261215.json` first, else `lanes/trip.json`.
`plans/trip-refresh-20261215.json` does not exist yet (the builder authors
it this cycle). `lanes/trip.json` is a stale 2026-12-01 4-track built chain,
not the live set. The actual last delivered / live set is
`plans/trip-refresh-20261213.json` (its 12 ids are dated 2026-12-13 in
lanes/_served.json with clocks.Trip 2026-12-13, 12 rows in the 2026-12-14
data/lanes.csv snapshot). `plans/trip-refresh-20261214.json` exists but is
the parked BLOCKed artifact from yesterday, never applied (see §1).

## 1. Measured feedback pattern

Today's measurement records no Trip verdicts, and that is a scanner
artifact, not a curation signal.

- plans/deck-measure-20261215.txt, Trip line: "12 of 12 ids are gone — that
  reads as a replaced set, not a curation signal. Not recording verdicts;
  check the lane before rotating."
- Why it fired: tools/removal_scan.py `delivered()` prefers the newest plan
  artifact by cycle date over the registry, so it returned
  `plans/trip-refresh-20261214.json` (date 2026-12-14) as the delivered set
  against the live playlist, which still holds the 2026-12-13 set. That
  2026-12-14 plan was BLOCKed by the critic (plans/deck-critique-20261214.md:
  slot 3 Lykke Li, The Magician — "I Follow Rivers - The Magician Remix" —
  a title returned in another version; the original "I Follow Rivers" was
  served in Trip on 2026-12-11) and was never applied.
- Lane check (zero-API reads): 0 of the 12 ids in trip-refresh-20261214.json
  appear in lanes/_served.json lanes.Trip or dates; clocks.Trip is
  2026-12-13; the 12 ids in the 2026-12-14 data/lanes.csv snapshot are the
  2026-12-13 plan; reports/daily-20261215.md reads Trip: 12 tracks, 17 plays
  (21d), standing 2d, "ok - 9 of 12 entered". The live set is intact and
  unchanged; no cut, add or reorder was recorded today.
- Like-leads: "no unprocessed likes diff — nothing new since
  2026-12-13T08:01:07". The last like-leads row (2026-12-13T08:01:12) holds
  2 new likes, neither Trip evidence: "Memento" (Saaren, Keymonkey) classed
  weak for Trip (E 0.457 vs lane 0.70, no provenance) and "DOORIM - M.H
  PROJECT REMIX" (unmeasured). No lead enters the set.

Last graded Trip row (feedback/lane-verdicts.jsonl, 2026-12-13T08:01:27):
delivered 24 on 2026-12-12, live 12 — 12 cut, 0 added, 12 reordered, 0
liked, 0 plays graded; kept_E 0.70; lane_score -11.25.

- Membership: the 12 cuts are exactly the 12 ids of
  plans/trip-refresh-20261211-night.json; the 12 kept/live are exactly the
  12 ids of plans/trip-refresh-20261212.json. This row is a set choice
  between two coexisting deliveries (the night set cut whole, the day set
  kept whole), not slot-by-slot curation inside one arc.
- Position: the scanner prints cuts at pos 1, 3, 4, 5, 10, 13, 15, 16, 17,
  19, 21, 22 of 24 (4 front / 4 middle / 4 back) and 12 reorders (7 earlier,
  5 later; deltas -7..-1 and +1..+9). Both are order artifacts, not
  measurements: the row's delivered ids are sorted by id (registry fallback
  — no single artifact held the 24-id union), and the live kept order equals
  plans/trip-refresh-20261212.json position-for-position (12/12). Real
  reorders are 0; the cut "positions" are alphabetical-id ranks, so no
  position pattern is measurable from this row.
- Energy vs the kept median: cuts (12 measured) median E 0.577, range
  0.327–0.796; kept (11 measured; Ane Brun "How Can I Hold Your Hand"
  unmeasured) median E 0.705, range 0.441–0.903; whole 24 median 0.634 (the
  scan's "set 0.63"). 9 of 12 cuts sit below the kept median 0.705, 3 above.
  The one remix in the kept half, "Turning Stones - Mind Against Remix" (E
  0.903), is its highest-energy record. The kept set is harder by 0.128
  median.
- Valence: cut median V 0.285 (0.096–0.659); kept median V 0.261
  (0.038–0.624). Δ 0.024 — no separation.
- Length: cut median 4.03 min (2.16–6.19; total 52.4); kept median 4.30 min
  (3.44–6.61; total 51.8). Overlap, no separation. (The ledger's `min` field
  is null for all 12 cuts; lengths resolved from the two plan artifacts,
  zero API.)
- Remix: 0 of 12 cuts carry a remix/edit tag in the title; 1 of 12 kept does
  ("Turning Stones - Mind Against Remix"); 0 radio edits either side.

The current live set's own record (plans/trip-refresh-20261213.json, 12
tracks, delivered 2026-12-13; this is the set the next one replaces):

- Previous cycle's measurement (plans/deck-measure-20261214.txt): delivered
  12 on 2026-12-13, live 12 — 0 cut, 0 added, 0 reordered, 0 liked, 9 plays
  graded; lane score +3.06.
- Local play log since 2026-12-13 (taste.db, zero API): 17 play events on
  its 12 ids, 9 of 12 distinct tracks entered; 15 dwell-graded events (9
  through, 6 loop, 0 in a cut/skip band) and 2 no-gap stamps. #7 "City of
  Atlantis" (Molly Nilsson) drew 9 of the 17 events (5 looped, dwell
  1.17–8.89; 2 through 0.97–1.04; 2 no-gap stamps). The 3 unentered slots
  are #1 Kaleida "Take Me To The River", #5 iamamiwhoami "chasing kites",
  #6 Röyksopp "What Else Is There? (True Electric)".

Pattern in one line: today's guard line is a never-applied-artifact
artifact; the last graded row separates on no axis except energy (kept
median 0.705 vs cut 0.577; valence and length overlap; 0 cut remixes / 1
kept), and the 2026-12-13 set that followed has come back whole (0 cuts, 0
reorders, 9/12 entered, 17 play events).

## 2. Correction this set applies

Plainly: no ratified register number changes. The builder holds the
validated shape with fresh records, carrying these measured lines:

- Energy profile: hold the live 2026-12-13 set's arc and level (measured
  median 0.663, range 0.348–0.846; crest slot 10 E 0.846; close 0.457) and
  the kept half's harder centre (kept median 0.705), not the cut half's
  median 0.577 — no drift down to the cut set's level. The ratified advisory
  register numbers (band 0.10–0.80, median ≤ 0.55, max one ≥ 0.90, masters
  ≤ -4.0 dB) stay advisory under discovery=true and unchanged; but note the
  pool floor: of 66 applier-legal ids today, 64 measured, pool median E
  0.774, only 10 measured ≤ 0.55 (yesterday's builder documented only 4
  usable leads ≤ 0.55). A 12-record set at median ≤ 0.55 is not reachable
  from the legal pool; flagged below.
- Span / sequence: unchanged. allow_untempoed, no BPM band, no step rule;
  feel and arc sequence, no tempo arithmetic.
- Valence shape: held as delivered (low at both ends — opener V 0.262, close
  V 0.036; mid-set brightness up to 0.51–0.62 played through; no numeric
  ceiling ratified).
- Remix share: no cap adopted (0/12 cuts remixes, 1/12 kept, the kept
  remix is the kept half's highest energy 0.903; live set has no
  remix/edit-tagged title).
- Lengths: no per-track rule adopted; cut median 4.03 vs kept median 4.30
  min overlap. The ratified total cap ≤ 65 min is the only length rule (live
  set 56.7 min, 3.06–7.64 min per track; the parked 2026-12-14 plan was
  60.5 min).
- Build law corrected at title level: full rotation is enforced by title as
  well as id — no title already served in Trip in another version. The
  2026-12-14 plan was BLOCKed on exactly that (slot 3 Lykke Li "I Follow
  Rivers - The Magician Remix"; original served 2026-12-11). Eight
  currently applier-legal pool ids collide by base title and are banned by
  name in §4.

## 3. Author-direction for the builder

The builder authors `plans/trip-refresh-20261215.json` in the shape of
tools/deck.json lanes.Trip.builder (shape on disk:
plans/trip-refresh-20261201.json; top-level lane, cycle "2026-12-15",
playlist_id "08045rJHF7CwPDhNm6AoKe", notes, tracks[] each with id, name,
artists, bpm, energy, valence, minutes, why). Applier:
tools/trip_colombia_apply.py.

Constraints the set must satisfy:

- Set size: 12 tracks, ids unique. Pool: lanes/trip_candidates.txt only
  (244 ids; measured applier-legal today 66 — 178 excluded by archive /
  never_again / historical lanes lists, 12 live overlap, 36 inside the
  4-day rest window; 32 distinct lead artists among the 66, 64 measured
  E/V/loudness, 36 in the 0.10–0.80 band, 2 over the -4.0 dB cap,
  durations 1.71–7.57 min). Headroom is adequate; no harvest needed.
  (The 2026-12-14 plan's 12 ids are all applier-legal because that plan was
  never applied — see Unratified choices for how it is treated.)
- One record per lead artist: 12 tracks, 12 distinct lead artists
  (max_per_artist 1; lead = first-listed pool artist).
- Nothing live: zero ids from the 12 live 2026-12-13 records (named below),
  zero from the 12 never_again cuts (named below), zero from the rest
  window (repeat_days 4). The parked 2026-12-14 plan is not live.
- Title-version ban: no record whose base title matches a title already
  served in Trip (the 8 collisions named in §4), including the critic's
  slot-3 record.
- Register bans by name (§4) applied to artist and title. Brightness is what
  the brief excludes (EDM drop, festival synth, major-key uplift, acoustic
  singer-songwriter); dark pop that hits is in.
- Arc the set must hold: bare low opener in the ratified _opener_note shape
  (close-miked voice over sparse arrangement, not a mid-tempo groove that
  merely measures quiet); sung body with a real beat under it, building to
  one late crest; closer designed first, stripped and low, leaving the room
  quieter than it found it (§4 for the full arc).
- Valence shape: dark/minor at every slot, each `why` argued from the record
  (voice, beat, arrangement, production, what the record is) — no tempo
  arithmetic, no invented numbers. The `why` must argue the record's place
  in the arc, not its BPM.
- Mistakes to avoid repeats of: yesterday's parked plan failed only at slot
  3 by returning "I Follow Rivers" in remix form. The other 11 records in
  that plan were not judged. If the builder reuses any of them, each must
  stand on its own `why` under this plan; slot 3 must not reappear.
- Hard measurements from config the builder must keep: total runtime
  ≤ 65 min (applier sums pool durations and refuses over 65); masters
  ≤ -4.0 dB loudness (lane config max_loudness, 2 legal pool ids exceed it).
- If the pool cannot stand up 12 argued records, the lane stays unrotated —
  never pad (deck.model_policy.loop stopping rule, max_rounds 2). On critic
  BLOCK: edit only the flagged tracks, keep the unflagged ids and order
  untouched, re-dry, critic re-reads (deck.json lanes.Trip.fix_rule).

## 4. Register bans by name, and the arc

Brief bans (from Trip._brief, unchanged): EDM drop; festival synth;
major-key uplift; acoustic singer-songwriter. The lane is "dark pop that
hits, not ambient"; brightness is excluded, weight and groove are not. The
superseded 2026-11-18 narco-luxury reading (cumbia party, festival Latin,
reggaeton, trap, novelty edits, club remixes, EDM reworks of folk, bright
pop toplines) is history, not a ban list for this pool.

Never_again by verdict (the 12 cuts from 2026-12-13T08:01:27, confirmed
12/12 present in lanes/_served.json never_again):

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
- Fyfe, Iskra Strings — "Love Hurts" (6tt2gRV87mghb7uX7NTFSh)

Live 2026-12-13 set — full rotation bans all 12 (not never_again; they rest
4 days):

- Kaleida — "Take Me To The River" (4hcrAC7GCb5mshlhsSfYZA)
- Agar Agar — "Prettiest Virgin" (4L1wWr8E0GYeJ5h8tWZLxp)
- Warhaus — "Simple Pleasures" (2WrxJ6w8SWXFtCRs14cpso)
- GusGus — "Changes Come" (0eDhzKTaVZRzAIYedh8vXH)
- iamamiwhoami, ionnalee — "chasing kites" (4RE5ydfoQRy2CKj9GOC8E9)
- Röyksopp, Fever Ray, trentemøller — "What Else Is There? (True Electric)"
  (5GD884euAuIni7OGc4KOV1)
- Molly Nilsson — "City of Atlantis" (3zOmX6jiTzvCbmgeH1EPRU)
- trentemøller, Sune Rose Wagner — "Deceive" (4Kno4YoUHnuil25r5IFAxn)
- Austra — "Beat And The Pulse" (5hyEQ6BNYKYrsRNiUxrXT4)
- Minuit Machine — "Party People" (5VmAXABwtmOPa032hwPzFc)
- Drab Majesty — "Too Soon to Tell" (25rY3GbeeHIBRwyouz9jZT)
- Chromatics — "Girls Just Wanna Have Dub" (1C89fn3M9QZUdMWnANYem4)

Banned by the title-version law — 8 applier-legal pool ids whose base title
already has a Trip-served version (measured across the pool):

- Lykke Li, The Magician — "I Follow Rivers - The Magician Remix"
  (4Jv7lweGIUOFQ7Oq2AtAh9); original "I Follow Rivers" served 2026-12-11 —
  the 2026-12-14 critic BLOCK.
- Maceo Plex, Chromatics — "Shadow (Maceo Plex Remix)"
  (5BAJDNTutBFJL27pKunac1); "Shadow" served (00axgzroYkux1s1srQwxWP and
  3sJQGz6WX2YIBaHsH3bRMq).
- Röyksopp, Fever Ray — "What Else Is There? (True Electric) - Mixed"
  (6WuXtcF1i4Ze10TmzGb2FI); live set's "What Else Is There? (True Electric)".
- Susanne Sundfør — "Fade Away - MAPS Remix" (3msSWckYk40B2YgYXXxI94);
  "Fade Away" cut (never_again).
- Minuit Machine, RAUMM — "Honey - RAUMM Remix"
  (1QylvMBAhhwxKwWmO302Dk); "Honey" served (1Y8H5rovFUs2RMk7bLWhce).
- Gryffin, Josef Salvat — "Heading Home" (4iZ3YEN89TU8Uwan4NwkB8);
  "Heading Home - Feki Remix" served (5XvNX0RDgDZ3OmMM6fbLxd).
- Rachel Chinouriri, sombr — "All I Ever Asked (with sombr)"
  (3h1SACNX5U6CytntiBHEZn); "All I Ever Asked" served
  (1awQLv1J6LkeEQ5co4OOoQ).
- Ian Asher, Phantogram — "Black Out Days (Stay Away)"
  (6r7b1UHvO3fBZe7wBXWTaZ); "Black Out Days - Future Islands Remix" served
  (5ivXg85TnUTKCJBZAfEVMX).

Rotation exceptions (ratified by Soheil, noted as available, not
directed): DA TI — "Take Me There" (5Xlm6r0hBIxe0OvtfUG9UX), Yellow House
— "Say You Will" (7yXoBxYhK4lQ6DG9x4pisC). Neither is required; if the
builder uses one, the `why` must say it is a seed pick.

Arc the set must hold:

- Opener: ratified _opener_note shape — bare voice and space, close-miked
  voice over a sparse arrangement, low and unhurried (reference La Serpiente
  E 0.29, -11.7 dB); not a mid-tempo groove that merely measures quiet. The
  live opener (Kaleida "Take Me To The River", E 0.348) was neither cut nor
  reordered but drew 0 plays in 2 days; the shape stands, the slot-1 `why`
  must earn it.
- Body: sung records with a real beat, building through the 0.6–0.7 energy
  zone to one late crest (live crest slot 10 E 0.846; kept half highest E
  0.903 remix). One crest per set, short relative to the set; nothing at
  ≥ 0.90 without argument (ratified advisory: at most one).
- Closer: designed first, stripped and low, leaving the room quieter than
  it found it (lane-no-tempo.md arc rule; live close Chromatics "Girls Just
  Wanna Have Dub" E 0.457, V 0.036, played through). Not a second crest, not
  a groove trade-in.

## Unratified choices:

- Set size exactly 12. tools/lanes.json ratifies min_len 12 and no max_len;
  12 is chosen from the measured set (plans/deck-measure-20261215.txt "set
  12"), the 66 applier-legal pool headroom and the recent Trip sets all 12.
- Energy profile held at the live/kept centre (median ≈ 0.66–0.70) while
  the ratified advisory register says median ≤ 0.55. discovery=true makes
  the register advisory; the live set played whole at median 0.663 and the
  kept half measured 0.705, while only 10 of 64 measured legal ids sit
  ≤ 0.55. Deviation recorded, not silently adopted.
- Valence shape numbers (low both ends — opener ≈ 0.26, close ≈ 0.04 — and
  mid-set brightness tolerated up to ≈ 0.6). The brief ratifies darkness
  and no numeric ceiling is in config; these figures are read off the
  played 2026-12-13 set.
- Closer register (stripped, low, designed first; E ≈ 0.46 / V ≈ 0.04).
  The brief ratifies the opener shape only; the closer generalizes
  lane-no-tempo.md's arc rule and the played-through close.
- Opener energy expectation (≈ 0.35–0.44 zone): _opener_note ratifies the
  shape by example (La Serpiente E 0.29), not by a numeric bound; no opener
  cap gate is adopted.
- No remix cap and no per-track length floor/ceiling. Both were considered
  against §1 (0/12 cuts remixes, 1/12 kept remix; cut median 4.03 min vs
  kept median 4.30 min overlap) and rejected so neither ships silently;
  the ratified ≤ 65 min total is the only length rule.
- Title-version full-rotation ban and the 8-id collision list. The critic
  enforced it on 2026-12-14 (plans/deck-critique-20261214.md) but it is not
  written in tools/lanes.json; adopted here as a hard constraint for this
  set.
- Rotation exceptions (DA TI "Take Me There", Yellow House "Say You Will")
  are available, not directed; the brief ratifies exemption, not inclusion.
- The parked 2026-12-14 BLOCKed plan is treated as never delivered: its 12
  ids remain registry-legal by id today (none is live or served) except the
  title-colliding ones; this is a lane-state read, not a config rule, and
  no reuse or exclusion of its 11 other records is directed.
