# Curation rulings — Deep and Broken, 2026-11-16

Opus ruling, written because Soheil asked for one. These decisions are final for this refresh. The parent
makes the lanes.json, tool and LANE_NOTE edits listed under **Implement**. I edited nothing except this file.

Read §0 before the rulings. Two premises in the hand-off were wrong, and the rulings depend on fixing them.

## 0 · Premise corrections (measured today)

**0.1 The 11-15 plans *were* applied. Both live sets are those plans.**
- Every id in `plans/deep-refresh-20261115.json` (11/11) and `plans/broken-refresh-20261115.json` (12/12)
  is in `_served.json` → `lanes`. The stated live shapes match the plans exactly: Deep has 11 tracks,
  77 min, 120–127; Broken has 12 tracks, 75 min, 128–142.
- He has played them: Deep 31 plays since 11-15 10:49, Broken 18 plays since 11-15 13:02.
- `taste.db` → `lanes` still holds the **previous** sets. It is stamped `2026-11-15` because `store.py sync`
  ran before the apply. So `play_depth.py` matches positions against the old sets, and the
  "#2 and #5" Deep sessions it prints (11-15 06:19 / 07:41) were heard on the *previous* Deep, not the live one.
- What it means for the refresh: the full refresh replaces and bans the 11-15 plan tracks. That is correct.
- **Implement:** run `python3 tools/store.py sync` right after every `apply_plan.py`, and again before any
  behavioural read.

**0.2 `played_at` marks when a track ended, not when it started. The dwell ratio has been charged to the wrong record.**
- Over 605 consecutive play pairs (gap < 25 min), the gap between two stamps correlates with the *next*
  track's length (r = 0.38) and hardly at all with the current one's (r = 0.05).
- Correct formula: `heard_k = played_at_k − played_at_(k−1)` divided by `len_k`. With this formula, the
  uninterrupted live sessions read **0.77–0.90 on every track**. That is the full-play baseline.
  A cut reads about 0.6 or lower.
- The 11-14 profile's ratios (Installation 0.43, Session 1 0.55, Dance of the Droids 0.45) were each measuring
  the record that came next. Corrected: Installation 3.0/3.7 min = 0.80 (heard almost all of it),
  Session 1 6.0/11.7 = 0.51 (cut halfway), Dance of the Droids heard in full.
- Installation stays a reject because he said so. The log just does not back that verdict up on its own.
- **Implement:** fix the dwell rule in the docs and skill ("below ~0.5 = cut" becomes "full play ≈ 0.8–0.9,
  cut ≲ 0.6, using the gap *before* the stamp").

**0.3 The pool counts are inflated: they count candidates the gates will reject.**
- `pool_windows.legal()`, `pool_audit.py` and `apply_plan.py`'s window rule all ignore `max_valence`.
- Deep at the 80k floor: 137 legal, **50 pass valence ≤ 0.45, and 36 of those are scored**. Broken at 40k:
  149 legal, **90 pass valence ≤ 0.50, and 71 of those are scored**.
- So "116 / 125 usable, ok" overstates both lanes. Deep is the tight one.
- **Implement:** apply `max_valence` and `avoid` inside `legal()`, so the window rule, the audit and
  `design_brief`'s honest maximum all count only records that could actually ship.

**0.4 Unscored picks get past the floor and the window rule unchecked.**
- `apply_plan.py` checks the floor and the window only when `pop` is an int. In the live Broken set,
  9 of 12 picks had `pop: null`.
- The Stalker (142.0) sits in a window with 3 legal candidates, 2 after the valence gate. It passed only
  because it was unscored.
- **Ruling:** at most **2 unscored picks per plan**. That matches `pool_audit`'s own "max 2 usable as
  bridges". Before designing, run `popularity.py --ids-file` on the unscored legal candidates.
- **Implement:** in `apply_plan.py`, fail when more than 2 picks have `pop` = None, and run the window check
  on unscored tempoed picks too.

## Rulings at a glance

| # | Question | Ruling |
|---|---|---|
| A | Where Broken's energy-jump gate starts | Gate every move from track 3 on at 0.30. The 1→2 move is exempt **only if track 2's energy ≤ 0.85**. Deep is unchanged (gated from track 2). |
| B | Deep `max_valence` | **Keep 0.45. Do not raise it.** Design target: median ≤ 0.30, at most two records above 0.35, never next to each other. |
| C | Track count | **Deep 10, Broken 10.** The fallback ladder is below. Never loosen an aesthetic gate to buy windows. |
| D | Broken ceiling | Declared band becomes **[128, 142]**. Today the close must land in **140–141.9** (the 142–143 window is thin). Deep's band also tightens, to **[118, 127]**. |
| E | Other | Avoid lists, a LANE_NOTE rewrite, verdict rows for the two Broken rejects, Deep's pool runway warning. |

## A · Broken `max_energy_jump`: where the gate starts

**Ruling:**
- Every upward move from track 2→3 onward is gated at 0.30, as now.
- The opener→track 2 move may go over 0.30 **only if track 2 lands at energy ≤ 0.85**. The opener may lift
  into the body of the set, not straight to its peak.
- If track 2 is above 0.85, the 1→2 move is gated at 0.30 like any other.

**Evidence:**
- Disco Rout (0.38 → 0.73 at track 2) played 5 of 5 times at corrected heard-ratios of 0.76, 0.76, 1.10,
  1.33 and 0.92. All of those are full plays.
- In 3 of those 5 sessions he *started* the lane at Disco Rout (the opener was never logged). That is a
  preference for the lifted record, not a tolerance of it.
- Both named rejects sit at energy 0.93–0.94 in mid-set: Installation (+0.41 to 0.94) and Session 1 (0.93).
  The cliff he objects to is a mid-set jump into the 0.9s.
- Only 10% of his repeat canon sits above 0.90 (11-14 §6). A 0.85 cap on the exempt lift keeps the opener
  out of that zone.

**Implement:**
- New Broken key in lanes.json: `"opener_lift_cap": 0.85`.
- In `apply_plan.py`, at `i == 2`, when the jump is over the limit and `en <= opener_lift_cap`, print a WARN
  instead of failing.
- Deep gets no key. It has no evidence either way, and its live opener lift was only +0.15.

## B · Deep `max_valence`

**Ruling:** keep **0.45**. Raising it to 0.55 is rejected. Valence stays the binding gate, and these design
rules sit inside it:
- median valence ≤ 0.30
- at most two records in 0.35–0.45
- those two are never adjacent and never in slots 0–2

**Evidence:**
- The 11-15 note made 0.55 conditional on a session dropping before track 6. That 0.55 was a ceiling to
  *add*, aimed at the 0.63 records. 0.45 is already stricter. "Raise to 0.55" would loosen the gate, which
  the note never proposed.
- Previous Deep set (valence block at #7–#9: 0.52, 0.63, 0.63, with a vocal at #7): two full sessions
  stopped at #6, exactly at the edge of that block. In the 18:08 session he jumped from #6 straight to #11,
  skipping all of it.
- Live Deep set (every record ≤ 0.31): sessions reached **#9, #6, #3, #6, #8**, against 6, 2, 3, 6, 2, 5
  on the old set. Every play was full (0.77–0.90), and he replayed the first four tracks four times.
  The darker set runs deeper.
- What 0.45 → 0.55 would add (17 records): Luuk Van Dijk ×3, CINTHIE ×2, Sidney Charles ×3 (Hurricane,
  Turnover, Hyper Rave), M-High, and Guy Mantzur's Shine Tomorrow at 0.97 energy. That is the tech-house
  register he rejected, sitting mostly at 124–132.
- Tightening the gate to 0.35 is also rejected, because it costs a window. Gate-passing windows at 0.35 are
  118:4, 120:7, 122:11, 124:5, 126:2, an honest maximum of 8. That is why 0.35 is a design target, not a gate.

## C · Track count, and what to do when the window rule bites

**Ruling: Deep 10, Broken 10.** Both are their `min_len`. Expected runtimes: Deep about 70 of 80 min,
Broken about 62 of 75.

**Evidence:**
- Deep has never gone past position #9 on either set. The longest live session, #0–#9, ran 61 min.
- Broken has not gone past #9 in nine sessions since 11-14 (9, 3, 5, 6, 3, 9, 2, 1, 5). The 11-12
  "runs to the last track" finding is stale.
- A full refresh bans every record it removes, so a slot beyond the reached depth spends a candidate
  without it ever being heard.
- Deep can spend least: after the gate and the avoid list it has 31 scored records, exactly 5 per window
  across 118–127. That gives an honest maximum of **exactly 10**, with no slack.

**If the window rule makes 10 unreachable, apply in this order and stop at the first step that reaches 10:**
1. Spend up to the 2 unscored bridges (§0.4), in windows that hold ≥ 4 gate-passing candidates.
2. Re-derive the reach floor with the Haze method: deciles of in-band, gate-passing, in-register roster
   records, set at the lowest floor that opens the missing window. Record it in `_floor_note`, back up
   lanes.json, and state it in the reply.
   - The floor is the only number that may move.
   - A lower floor adds obscure canon. A higher valence ceiling, a looser energy jump or a wider BPM band
     would re-admit the exact records he rejected.
3. If it is still short, ship the honest maximum **if it is ≥ 8**. Record the reason in `notes`.
4. If it is under 8, do not apply. Trading 11–12 banned records for fewer than 8 is a net loss to the pool.
   Report the count and widen the roster first, as Broken did on 11-15.

## D · Broken's BPM ceiling

**Ruling:** lanes.json Broken `bpm` changes from **[128, 150] to [128, 142]**. The window rule (gate-aware,
per §0.3) then decides the real top. Today that is the **140–141 window**, so the close lands at 140.0–141.9.
The 142–143 window opens on its own once it holds ≥ 4 gate-passing, in-register candidates.

**Evidence (gate-aware windows above 140):**
- 140–141: 15 candidates after avoid. Plenty: Drexciya, Dopplereffekt, Radioactive Man, Aloka, Nite Fleit,
  Scanone. This window also holds the Special Request/KETTAMA remix with Novelist (141.99), which is why
  the E1 avoid entry matters right at the close.
- 142–143: 3 legal records; 2 left after the valence gate (Jensen Interceptor/Assembler Code
  *Turnin' Headz*, Aloka *B4-XL*). Reptant's *Ultra Violent Light* fails at 0.78 valence.
- 144–145: 2.
- 146–147: 4 (Objekt *Ganzfeld*, Drexciya *Digital Tsunami*, DJ Stingray, James Shinra). They are in
  register but **unreachable**: a 2.5 BPM step cannot cross the closed 142–145 gap.
- 148–151: 2, mostly UK bass and UR records at 0.55–0.92 valence.
- So 142 holds on today's evidence, with one refinement: The Stalker (142.0) would now fail the window rule.
- 140s plays are near zero in his whole log (6 of 179 tempo-matched plays). Nothing argues for marching up
  the band.

**Deep, same logic:** `bpm` changes from **[119, 131] to [118, 127]**.
- Gate-aware windows: 128–129 has 0, 130–131 has 3, 132–133 has 1.
- What sits above 127 is Kolter, Luuk Van Dijk, Prunk, Ferra Black and Sidney Charles at 0.5–0.97 valence.
- Every window from 118 to 127 has 5 or more gate-passing candidates.

## E · What the lanes need before a designer gets a brief

**E1 · Avoid lists (lanes.json `avoid`; substring match on the artist string)**

*Broken:*
- **Remove** facta, k-lone, kush jones and sputnik one from `artists`. They are already in `avoid` (his hand
  edit), and avoid wins in the code, but the double listing is a contradiction a designer will trip on.
- **Add to avoid:**
  - `peverelist`: 5 served, 0 plays. It is the lane's only dead-weight name in the 11-11 profile.
  - `special request`, `tim reaper`, `overmono`: the UK-bass/MC register the 11-15 design named as what got
    the lane rejected. Their pool records carry MC toplines (Novelist, Kwengface). Overmono and Tim Reaper
    are not on the roster; they leak in through collaborations.
- **Keep** Pangaea and Juan Atkins. Both rejects were record-level, not artist verdicts (Pangaea 2/2 played,
  Atkins 6/6 played). Their two records are banned already.

*Deep:* it has no avoid list yet. Create one with:
- `luuk van dijk`, `kolter`: the "Good 4 U" strip-club reject. 3 served, 0 played. Also **remove both from
  `artists`**.
- `cloonee`: 1 served, 0 played. Excluded by name in the 11-15 design. Its pool records are 360k–950k
  festival singles.
- Festival names that enter only through collaborations: `prospa`, `anyma`, `tame impala`, `eli & fur`,
  `shouse`, `adam port`.
- **Keep CINTHIE** (3 of 6 served records played). The reject was *Just Us*'s vocal, so it is handled
  record by record (see E3).
- Measured after avoid plus the gate: Deep has 42 candidates (31 scored, honest maximum 10). Broken has 85
  (66 scored, honest maximum 16).

**E2 · Rewrite Broken's LANE_NOTE in `design_brief.py`.** The current note is wrong in three places:
- It says Radioactive Man sits under the floor. At 40k his records are legal: *Yew Got 2 B Yew* at 140 BPM,
  68k.
- It points the fast end at Overmono and Joy Orbison. That is the rejected register.
- It says he runs the lane to the last track. He has not done so since 11-14.

Replacement text:

> electro and Detroit machine funk, 128–141 — Drexciya / Dopplereffekt / DJ Stingray 313 / E.R.P. /
> Morphology / Anthony Rother / The Hacker / Client_03 / Sansibar / Scanone / Helena Hauff are the spine.
> Cold, dry, precise, minor; no MC or sung toplines; no UK bass, garage, 2-step or hard techno, at any
> tempo. Radioactive Man is legal at the 40k floor and was his strongest reaction on record — use him.
> Two named rejects (Installation — a mid-set +0.41 energy cliff to 0.94, major key; Session 1 — 0.58
> valence, 11.7 min): no mid-set jump into the 0.9s, and a record over 9 minutes needs a stated reason.
> The opener may lift into the body (≤ 0.85 energy at track 2). Sessions since 11-14 stop by #9, so a
> 10-track set is the whole lane — design the close, but do not pad it.

**E3 · Add to Deep's LANE_NOTE:**

> Gate 0.45 valence, design to median ≤ 0.30 (the live ≤ 0.31 set ran #9/#8/#6/#6; the previous set
> stopped exactly at a 0.52–0.63 vocal block). 118–127 only — above 127 the pool is tech-house. No
> vocal-led records: a topline singer in the credit (feat., remix of a vocal single) is out by name even
> when valence passes. Sessions never pass #9 — 10 tracks.

**E4 · Record the two Broken rejects.** Installation and Session 1 are missing from `verdicts`, so
`design_brief`'s "Tracks he rejected" section leaves them out. Add both to `_served.json` → `never_again`
with the reasons from the 11-14 profile, then run `store.py sync`.

**E5 · Deep's pool runway is the next blocker.**
- This refresh spends 10 of Deep's 31 scored, gate-passing, in-register records. The 5-per-window margin
  then collapses.
- The next Deep refresh cannot be cut honestly until the roster is widened in register: more of the
  Rodriguez Jr. / Marino Canal / Guy Mantzur / Roy Rosenfeld / Baltra / Harrison BDP school, harvested,
  then `tf_fetch` + `popularity.py`.
- Schedule that widening before the next Deep refresh, the same way Broken was widened before this one.

**E6 · Out of scope, flagged:** the Haze LANE_NOTE still says 112–126 and an 80k floor. Live values are
116–134 and 25k.

## Implement checklist (for the parent)

1. Run `store.py sync`, then build a position-matched `play_depth` against the live sets (§0.1).
2. Tool fixes: gate-aware `legal()` (§0.3); in `apply_plan`, the unscored cap of 2 plus window checks on
   unscored picks (§0.4) and `opener_lift_cap` (A).
3. lanes.json:
   - Broken: `bpm` [128,142], `opener_lift_cap` 0.85, the avoid additions, the roster removals.
   - Deep: `bpm` [118,127], new `avoid`, roster removals.
   - Back up first.
4. Rewrite the LANE_NOTE for Broken and add to Deep's (E2, E3). Add the `never_again` rows (E4).
5. Re-run `pool_windows.py Deep Broken`. Expect an honest maximum of about 10 for Deep and about 16 for
   Broken, with the top Broken window at 140–141.
6. Design 10 + 10: tail first, full refresh, no holds. Follow the fallback ladder in C if a lane comes up short.
