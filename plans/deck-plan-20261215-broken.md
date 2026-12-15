# Deck plan 2026-12-15 — Broken (planner seat, round 1)

Lane: Broken. Seat: planner (judgement only — no tracks designed, no playlist
written, no Spotify API call). Set size this cycle: **8 tracks** (tools/lanes.json
Broken min_len 8, max_len none, rotate_days 2, repeat_days 5, full_rotation true,
design true, discovery false; plans/deck-measure-20261215.txt prints set 8;
plans/broken-full-brief.md target 8).

Trial context (current config): Broken runs `scoring_v1.mode=scored` (2026-12-15
listening trial, plans/trial-charter-20261215.md). Taste gates — reach floor,
valence, loudness, register band/median, energy jump/fall, window density, artist
cap, tail, BPM band/step, per-record length — are REPORTED scores/WARNs, never
vetoes; validity stays hard (ids, duplicates, live holds, served <3d,
never_again, compilation/radio renderings, count bounds, read-back). The design
target remains the ratified sad-adrenaline register below; the critic still
judges the world, named bans and the arc, and a departure must be argued, never
silent.

Inputs read: plans/deck-measure-20261215.txt; feedback/lane-verdicts.jsonl
(Broken rows, last ledger row 2026-12-15T12:39:22 and last graded row
2026-12-13T08:01:19); feedback/like-leads.jsonl (last row 2026-12-15T12:39:18);
tools/lanes.json Broken `_brief` / `_register_note` / `_hard_gate_note_20261213`
/ `_avoid_note` / `_min_len_note` / `_floor_note` / `_rotation_note` /
`scoring_v1` + numeric fields; skill/references/lane-identity-and-worlds.md
(Broken row); tools/deck.json lanes.Broken + model_policy.loop (max_rounds 2;
rounds exhausted on BLOCK leaves the lane unrotated); plans/broken-full-brief.md
(generated 2026-12-15 10:59); plans/broken-refresh-20261214.json;
lanes/broken.json; lanes/_served.json; features_cache.json.

Last delivered set on disk: the fallback names `plans/broken-refresh-20261215.json`
first, else `lanes/broken.json`. `plans/broken-refresh-20261215.json` does not
exist yet (the builder authors it this cycle). `lanes/broken.json` is a stale
8-track mechanical chain whose ids include 2 of the live 8 (Concave 1,
Elecktroids Bonus Circuit), not the delivered set. The actual last delivered /
live set is **plans/broken-refresh-20261214.json**: its 8 ids equal both the
delivered ids and live ids in today's verdict row, and clocks.Broken is
2026-12-14.

## 1. Measured feedback pattern

Today's measure (plans/deck-measure-20261215.txt line 39):
"Broken: delivered 8 on 2026-12-14, live 8 — 0 cut, 0 added, 0 reordered, 0
liked, 0 play(s) graded"; would write one ledger row, lane score +0.00. The
ledger row at 2026-12-15T12:39:22 agrees: `verdicts: []`, cuts 0, adds 0,
reorders 0, likes 0, plays 0, kept_E 0.80, lane_score 0; the 2026-12-14
delivered id list (5bvHQZlEKjOaMGiziCSz3j, 0Lu3aE79Tb0zIVMe6oKOYo,
2AFtfheEQwKT3d4CYKO9Ix, 6njp5m0fyIGQo5QRH3WtD6, 7cYSQ4M48bgy8xWKkK8Yu8,
5MpfKZh2pjNkCkaDlvPWAv, 7o8KnfGSB4rmxmc9ZHJUNP, 7meJ8QcZsFz2ZndIg3g8ap) is
identical to the live 8, 8/8.

- **Cuts: 0. Adds: 0. Reorders: 0. Likes: 0. Plays graded: 0.**
- The measured pattern is the empty set: there is no position cluster, no
  cut-vs-kept energy difference, no length bias and no remix pattern to cite.
  Any such claim for last round would be invented.
- **Like-leads:** "no unprocessed likes diff — nothing new since
  2026-12-13T08:01:07". The verdict row carries 3 taste-scope leads added
  2026-12-14: Universal Mind Chaos (Nouveau Monica), Big Devil Energy (Fonzo),
  Zulu (Stephan Bodzin). The last like-leads row (2026-12-15T12:39:18) classes
  them for Broken: Universal Mind Chaos weak (130.0 BPM, E 0.636 vs lane 0.80,
  V 0.279, no reach); Big Devil Energy near (132.0 BPM, E 0.667, V 0.268, no
  reach); Zulu off-band (124.0 BPM, E 0.612, V 0.076, pop 372,157, provenance
  Gilt/Peak/Signal). No strong lead, none is lane proof (like scope = taste, not
  lane fit). The same like-leads row also lists City of Atlantis (Molly
  Nilsson, off-band 125.0 BPM, V 0.618 over the 0.50 ceiling) and Liquid
  Reflections (Yo Speed, near, 136.0 BPM, E 0.939): also taste-scope only.
- **History — previous graded Broken row, not last round** (already absorbed by
  the 2026-12-13 brief re-identification): 2026-12-13T08:01:19, delivered
  2026-12-12 n=16, live 7 — 9 cut, 0 added, 7 reordered, 0 liked, 7 plays
  graded; kept_E 0.81, lane_score -8.08. Its numbers, for the record:
  - Positions: cuts at 1, 5, 6, 7, 8, 9, 10, 11, 15 of 16 — opener #1 cut;
    middle-heavy (5 of 9 in positions 6-10); closer #16 kept (Reptant, looped
    3 plays, dwell 1.40, +0.75).
  - Energy vs kept median: kept median E **0.815** (range 0.511-0.967); cut
    median E **0.722** (range 0.496-0.910); 7 of 9 cuts below the kept median;
    the 2 above it (Aloka "Convex" 0.910, Anthony Rother "Red Light District"
    0.867) were removed unplayed. The brief's finding stands: energy did not
    separate keeps from cuts; plays did (kept half: 2 loops, 4 through, 1
    short; cuts: 9 of 9 no graded play).
  - Valence: cut median **0.130** vs kept median **0.077** (Δ +0.053; all 16
    under 0.50).
  - Length: cut median **4.7 min** (range 2.8-9.2) vs kept median **5.0 min**
    (range 3.9-8.9); 2 cuts over 8 min (At Les 9.2, When The Sun Goes Down
    8.7); 1 cut 2.8 min.
  - Remix: **1 of 9 cuts** carries a remix tag (At Les - Christian Smith's
    Hypnotica Remix) vs **0 of 7 kept**; that cut is also the longest (9.2
    min).
  - Reorders (7): three back-half records moved earlier (#12→#3 Eutow,
    #14→#4 Lab 8, #16→#1 IntrospectionDecimator) and three earlier records
    moved later (#3→#5 Simulant, #4→#6 Mind Wash, #13→#7 Transcendents), plus
    #2→#2 recorded one later (-0.25). Three seams broke (two 4.0 BPM steps,
    one 0.51→0.97 energy climb).
- **Current live set (plans/broken-refresh-20261214.json), measured zero-API:**
  8 tracks — Concave 1 (Juan Atkins, Moritz Von Oswald), Elecktroids Bonus
  Circuit (Elecktroids), Common Land (James Holden), Monolith (Reptant),
  Depressurization (Drexciya), Hall Of Mirrors (B12), The Final Frontier
  (Nomadico Remix) (Underground Resistance, Nomadico), TranSonicDelta_A5
  (Client_03). Energy values 0.656, 0.792, 0.691, 0.629, 0.908, 0.934, 0.808,
  0.843 → median **0.800**, 8/8 inside 0.55-0.97, 1 record above 0.92 (0.934);
  valence median **0.302** (range 0.123-0.421, all <=0.50); BPM 128.006-139.993
  ascending (max step 2.216); max energy fall 0.126, max jump 0.279; lengths
  2.72-6.96 min, median 5.24, total 41.54 min; 1/8 titled remix; 8 distinct
  lead artists; reach 30,933-173,310, tail median (last 3) 149,747 vs head
  median (first 5) 52,314 (tail >=80%). It is register-compliant and has no
  verdict against it yet.

Pattern in one line: last round produced zero verdict events on an
8/8-untouched, register-compliant live set — nothing was cut, added, reordered,
liked or play-graded, so no corrective pattern exists; the only measured cut
row (2026-12-13) was already answered by the sad-adrenaline register and the
live 2026-12-14 set carries it.

## 2. Correction this set applies

Plainly: **nothing changes from last round's feedback.** With 0 cuts, 0 adds,
0 reorders, 0 likes and 0 graded plays there is no corrective shift; the next
set holds the sad-adrenaline shape the live set already satisfies, with fresh
records. Per axis:

- **Energy profile: unchanged.** Band 0.55-0.97 (8/8 inside), set median
  <=0.90, at most 2 records above 0.92, nothing at 1.00; live median 0.800,
  one record above 0.92. Loudness <= -8.0 dB. Do not re-impose the repealed
  0.35-0.68 quiet band or the quiet2/quiet3 median 0.49-0.58 whisper shape.
- **Span: unchanged.** BPM 126-142, ascending on raw cache values, step <=2.5
  BPM, energy fall <=0.15 / jump <=0.30; the slot 1→2 opener lift over the
  climb limit is allowed only with slot 2 at or under `opener_lift_cap` 0.85.
  Effective span today: **126-139** — 140-141 holds 2 legal candidates and
  142-143 holds 1, both below the 4-candidate window minimum; 124-125 is below
  the 126 band floor.
- **Valence shape: unchanged.** Per record <=0.50, set median <=0.35; live
  median 0.302. Every slot stays minor/cold/hollow/sorrowful; no happy lift.
- **Remix share: no feedback-driven change.** Live set carried 1/8 titled
  remix; this plan holds **<=1 titled remix/edit rendering of 8** (flagged
  below; the brief sets no share cap).
- **Lengths: no new floor or ceiling.** Config max_track_minutes 8 per track
  and max_minutes 75 total (live median 5.24, total 41.54).
- **Reach/tail: unchanged.** Reach >=30,000; tail median reach over the last
  40% at least 80% of the first 60% (or a measured tail_exemption); live
  passes at 149,747 vs 52,314.
- **Rotation/rest: unchanged.** Full rotation true: zero ids from the live 8,
  zero never_again ids, zero records served inside the last 3 days; the brief
  pool is the 5-day-rest pool (repeat_days 5) and no rest-decay picks are made.
- **Scored-trial guard:** the applier/strict reports taste gates with measured
  numbers and does not veto them; validity stays hard, and the critic still
  judges the world, named bans and arc. Scored latitude is not a licence to
  drift off the register or into happy/quiet/off-world records.

## 3. Author-direction for the builder

The builder authors **plans/broken-refresh-20261215.json** in the shape of
tools/deck.json lanes.Broken.builder (shape on disk: plans/broken-20261201.json;
top-level `lane`: "Broken", `cycle`: "2026-12-15", `playlist_id`:
"0YdYdYdm6bUtWOIRhplWZu", `notes`, `tracks[]` each with id, name, artists, bpm,
energy, valence, popularity, minutes and a `why`; the 2026-12-14 reference also
carries `rationale`). Applier:
`python3 tools/apply_plan.py plans/broken-refresh-20261215.json --dry` then
without `--dry`; zero-call gate `python3 skill/scripts/strict_check.py
plans/broken-refresh-20261215.json` before any write. Paste both outputs
verbatim into the report. Nothing reaches Spotify before critic CLEAR. On a
critic BLOCK: edit only the flagged tracks (all other ids untouched, in order),
re-dry both, critic re-reads; bounded by model_policy.loop max_rounds 2; rounds
exhausted on BLOCK leaves the lane unrotated.

Constraints the set must satisfy:

- **Candidate pool:** plans/broken-full-brief.md (generated today 2026-12-15
  10:59) is the ONLY legal source for ids — 510 candidate rows, the 5-day-rest
  pool, including the scored-pool centroid table (centroid from kept/played
  evidence n=47; score = vibe distance + log-reach prior + recency decay).
  Design from the top of that table; a low-scored pick must earn its slot in
  `why`. Do not reach outside the brief table, outside the roster, or across
  worlds; no harvest is authorised. The brief's window table counts legal
  candidates after its gates: 126-127 10, 128-129 19, 130-131 14, 132-133 10,
  134-135 14, 136-137 10, 138-139 5; 140-141 2 and 142-143 1 are closed by
  the 4-candidate window rule; 124-125 (18) is outside the config 126 floor.
- **Set size:** exactly 8 tracks; ids unique; no padding.
- **One record per lead artist** (planner tightening; config max_per_artist is
  2). Check every credited name, not only the lead: do not repeat a
  collaborator token across records (the applier caps any credit token at 2).
- **Nothing live / nothing cut:** zero ids from the 8 live records named in
  §4; zero alternate versions of any live or cut title; zero ids from
  `never_again` (the 9 recent Broken cuts are named in §4 and the registry
  holds older ones); zero records served inside the last 3 days; no rest-decay
  picks (brief pool only). `At Les` (Carl Craig, 0LBTxmhGhEXbQQtmse1t4r) is in
  today's brief table but is banned as another version of a never_again title.
- **Register bans by name:** §4 applies to artist and title; the world is
  electro and Detroit machine funk only (sad adrenaline), not any other lane's
  world. A happy high-energy record (valence >0.50) and a quiet sad record
  (energy <0.55) are both wrong however well they measure on the other axis.
- **Numbers the set must hold:** BPM 126-139 effective (config 126-142; no slot
  from a window with <4 legal candidates), ascending on raw cache values, step
  <=2.5 BPM; energy band 0.55-0.97 for 8/8, median <=0.90, at most 2 above
  0.92, nothing at 1.00; energy fall <=0.15 / jump <=0.30 (slot 1→2 lift only,
  slot 2 <=0.85); valence <=0.50 per record and set median <=0.35; masters
  <=-8.0 dB; reach >=30,000; length <=8 min per record, total <=75 min;
  titled remix/edit renderings <=1 of 8; no compilation/radio renderings; tail
  reach rule satisfied or a measured tail_exemption stated.
- **Valence shape:** cold/minor/hollow/sorrowful at every slot; no grin, lift,
  celebration or resolution into happiness. Each `why` must argue from the
  record itself — drums, bassline, arrangement, vocal/voice use, mood, what the
  record is and why it belongs in this arc — never tempo arithmetic.
- **Arc:** see §4 (opener thesis within ten seconds, strongest material in the
  back half, strongest/ certain close designed first; live set shows the shape:
  opener E 0.656, crest slot 6 E 0.934, closer E 0.843).
- **Quality first:** no elimination pick, no padding. If fewer than 8 honest
  records can be stood up under the world gate, bans and these targets, state
  the measured shortfall in `notes`/`rationale` and let the loop's stopping
  rule leave the lane unrotated rather than relaxing a ban.
- **After a write (apply arm only):** the applier does the read-back, syncs the
  lane table and records served ids; verify `python3 bin/rotate.py` prints
  Broken at 0d of 2 (stamp through served.record if it still prints DUE, then
  re-run rotate.py to prove it). No commit or push.

## 4. Register bans by name, and the arc

**Named world-gate bans (from _brief's history — no off-world fills):**
Leon Vynehall, Pangaea, Animistic Beliefs, Sansibar. These appear in today's
brief pool and are banned despite the table listing them:
- Leon Vynehall — "From The Sea/It Looms (Chapters I & II)" `0lDKZO6dS927plsK7SGmh4`;
  "Undo (Your Body)" `75hIYCHHwBSkO3rU03zEqt`; "Cruel Love"
  `10NDK7nxUJzG4Csso2zxJM`.
- Sansibar — "Elastic" `1g44A83UZPDzuiqvds59j6`; "Stereo Hemisphere"
  `21p0s087ZsnNbdqeeC1kRL`; "Absence Of Being - DJ Mix"
  `7mODzaynOzh6TltnAMpNSa`; "Housche - Sansibar Tekkimix"
  `0CjSFV7RLamxHhYgdZfHzJ`; "Sonic Minds" `5e8gR11lSpBCc7v0aiuDhd`;
  "Currents - Sansibar Remix" `2CadG8QG89YONIaUe73qIT`; "Sissi"
  `7zd6i9I6mSlrE3EcOZMaQw`; "What Now?" `3PMEmnyXP0hsUkDteuKp5j`; "My Boom -
  Reptant's Lizard Tech" `5H3k8Re3h9xqiI8prX737K`; "My Boom"
  `6i9yAzzNBd7CY6A7hzHPLB`; "We Rise" `4283lKA0GlKqgWzeKiF2WU`.
- Animistic Beliefs — "Blind Submission" `1M1B39uXtePV8rB47HW6qB`;
  "Ojo de las Grayas" `6AmAJi2iBH0KZxf5FbDAVY`.

**Config `avoid` tokens, verbatim:** 2-step, facta, garage, k-lone, kush jones,
overmono, pangaea, peverelist, special request, sputnik one, tim reaper,
mothra. ("Mothra" is the title ban; Leon Vynehall is also a named world-gate
ban above. Peverelist and Special Request are in the roster but `avoid` wins.)

**Recent owner cuts — never_again by verdict (2026-12-13, 9 records):**
Cignol — "Asking For A Friend" (`0fEc4egKNQsYff5XwfV8N9`); Carl Craig,
Christian Smith — "At Les - Christian Smith's Hypnotica Remix"
(`2tYKnmwiOrpbgtMNelF4vA`); Cnjim, Erph, Ellora — "Hichi Nist"
(`2tn6Dw6kCg4wyl4E39feNt`); Anthony Rother — "When The Sun Goes Down"
(`3BhPcVp2yFGF7O5hrm31rc`); Aloka — "Convex" (`3K6ms1vFgFiT8jJiRxNoB7`);
Aloka — "Enigma" (`3QqMTNRZcsvSImAGj90vdP`); The Exaltics, Helena Hauff —
"Futuros" (`3UFnBcMSsdnyDFr1xpXnQq`); Cignol — "Botnet"
(`4E5ROmvLQIT8PkNNaQhLEl`); Anthony Rother — "Red Light District"
(`6r9w4SQ3FpsYlUsUZi2ouM`). All older never_again ids are excluded by the
registry as well.

**Live 2026-12-14 set — full rotation bans all 8 ids and alternate versions:**
- Juan Atkins, Moritz Von Oswald — "Concave 1" (`5bvHQZlEKjOaMGiziCSz3j`)
- Elecktroids — "Elecktroids Bonus Circuit" (`0Lu3aE79Tb0zIVMe6oKOYo`)
- James Holden — "Common Land" (`2AFtfheEQwKT3d4CYKO9Ix`)
- Reptant — "Monolith" (`6njp5m0fyIGQo5QRH3WtD6`)
- Drexciya — "Depressurization" (`7cYSQ4M48bgy8xWKkK8Yu8`)
- B12 — "Hall Of Mirrors" (`5MpfKZh2pjNkCkaDlvPWAv`)
- Underground Resistance, Nomadico — "The Final Frontier - Nomadico Remix"
  (`7o8KnfGSB4rmxmc9ZHJUNP`)
- Client_03 — "TranSonicDelta_A5" (`7meJ8QcZsFz2ZndIg3g8ap`)

**Title-version law:** no record whose base title returns in another version on
this set; in today's brief pool the collision is "At Les" (Carl Craig,
`0LBTxmhGhEXbQQtmse1t4r`) against the never_again "At Les - Christian Smith's
Hypnotica Remix". Also no compilation/radio renderings ("(Mixed)", "Radio
Edit", "Remix Edit", "[Mixed]", or equivalent) per the trial's hard validity.

**Register shape bans:** nothing at 1.00 energy; at most 2 records above 0.92;
nothing below 0.55 or above 0.97; valence >0.50 is happy energy and out however
hard it hits; set valence median >0.35 is out; loudness > -8.0 dB is out;
record length >8 min is out; reach <30,000 is out; BPM outside 126-142 or a
descending/2.5+ step is out; energy fall >0.15 or jump >0.30 is out. The old
quiet register (0.35-0.68, median <=0.58, nothing >=0.75, <=-10 dB) and the
quiet2/quiet3 sets at median 0.49-0.58 are repealed — do not re-impose them.

**Arc the set must hold** (brief's "Design the end first" + hard rule 4, read
for an 8-track set):
- **Opener (slot 1):** the thesis — must announce the lane within ten seconds;
  cold/hollow pressure, not the set's energy peak, not a slot spent on a lift.
  The live opener Concave 1 is E 0.656 / V 0.33; keep the head from spending
  the strongest material (design the end first, strongest records in the back
  half, never slots 1-2).
- **Body (slots 2-5):** relentless drums and urgency inside 0.55-0.97; every
  seam inside energy fall <=0.15 / climb <=0.30 and ascending raw BPM step
  <=2.5; the slot 1→2 opener lift is allowed only with slot 2 <=0.85.
- **Back-half peak (slots 6-7):** strongest, most certain records go here
  (brief's "positions 8-10" translated to slots 6-8 of 8); a real peak lives
  in the back half, with at most 2 records above 0.92 and nothing at 1.00.
  Live reference: crest slot 6 Hall Of Mirrors E 0.934.
- **Closer (slot 8):** designed first from the strongest, most certain
  material; strong close, not a discount or a quiet exhale; highest legal
  closing window is 138-139 (5 legal — 140-141 and 142-143 are closed by the
  window rule); tail median reach over the last 40% must be at least 80% of
  the first 60% (or a measured `tail_exemption`). Live closer TranSonicDelta_A5
  is E 0.843 in that window.
- **Valence shape across the arc:** per record <=0.50; set median <=0.35;
  minor/cold/hollow colour throughout; no happy crest, no resolve into
  happiness.

## Unratified choices:

- **Set size exactly 8.** tools/lanes.json ratifies min_len 8 and no max_len;
  choosing 8 rather than a longer set is this planner's decision (measure
  prints set 8, brief target 8, recent Broken sets 8).
- **One record per lead artist.** Config max_per_artist is 2; this plan
  tightens to one per lead (and asks the builder to avoid repeating a
  collaborator token across records; applier token cap 2 remains the backstop).
- **Pool = today's plans/broken-full-brief.md only (510 candidate rows, 5-day
  rest), no rest-decay picks.** The scored trial permits records served 3..5
  days ago with a recency-decay score; this plan keeps the brief table as the
  only legal source and makes no decay picks, and authorises no harvest.
- **Effective BPM span 126-139.** Config band is 126-142; the brief prints a
  working window of 125.0-144.0 and lists 124-125 with 18 legal candidates.
  This plan excludes 124-125 (below the config 126 floor) and closes at 139
  because 140-141 (2 legal) and 142-143 (1 legal) are below the 4-candidate
  window minimum (140 and 142 declared too thin in the brief).
- **Remix/edit share cap <=1 of 8.** The brief sets no remix-share cap; the
  live set carried 1/8 and last round produced no negative feedback, so this
  plan holds the live shape rather than introducing a new share rule.
- **Back-half peak / closer arc translation for an 8-track set.** The brief's
  "strongest records at positions 8-10, not 1-2" is written for a 10-track
  set; this plan reads it as slots 6-8 with a real peak in the back half and
  a strong closer (no extra numeric closer-energy floor is set beyond the
  register and tail-reach rules). The live set's figures (opener 0.656, crest
  0.934, closer 0.843) are cited as shape reference, not as gates.
- **No extra length floor.** The config caps are <=8 min per track and <=75
  min total; the live median 5.24 min is reference only, not a ratified
  minimum or target.
- **Title-version ban and the "At Les" exclusion.** The critic enforced the
  title-version law previously; it is not written in lanes.json Broken. This
  plan adopts it as a hard constraint and bans the brief-pool id "At Les"
  (Carl Craig, `0LBTxmhGhEXbQQtmse1t4r`) for colliding with a never_again
  title.
- **Named bans that override the roster.** Sansibar appears in the lane's
  artist list, but the brief's world gate names "no Vynehall/Pangaea/Sansibar
  fills"; Peverelist and Special Request likewise appear in the roster while
  their tokens are in config `avoid`. This plan treats the brief/avoid bans as
  overriding roster inclusion and lists all their pool rows by name in §4.
- **No like-lead is directed into the set.** The three taste leads in today's
  Broken verdict row (Universal Mind Chaos, Big Devil Energy, Zulu) are weak/
  near/off-band for Broken and none is lane proof; no lead is included or
  required. The builder may use one only if it clears the pool, world and
  gates and is argued in `why`.
- **Artifact path.** The brief's output contract names `plans/broken-20261215.json`;
  tools/deck.json lanes.Broken.builder/applier (authoritative) names
  `plans/broken-refresh-20261215.json`. This plan directs the builder to the
  deck-map path.
