# Probe plan — 2026-12-14 (read from plans/deck-measure-20261214.txt)

## 1. Measured feedback pattern per lane

**Deep** — delivered 20, live 10: 10 cut (50%), 0 added, 10 reordered (10/10 live), 0 liked, 8 plays graded; lane score -6.79.
- Cuts share: no plays since delivery (10/10), and they sit in every arc band — opener 1, front third 5, middle 8/9/11, back third 14/17/18/19, closer 20 (10/20 positions). No single audio attribute explains them: E spans 0.44–0.99 around set 0.65 (both sides, 0.74 avg), BPM tight at 122–126, durations span 3.2–7.8 min vs 6.05 between the rest. Position and energy are not the discriminator; non-play is.
- Reorders share: 5 moved earlier (delivered #3,10,13,15,16; up to 6 spots, e.g. #13->#2, #15->#3) and 5 moved later (delivered #2,4,6,7,12; 1–6 spots, e.g. #4->#9, #6->#10). The earlier-moved tracks are the back-half ones (#10–16), the later-moved ones are front/mid (#2–12).
- Plays: 8 graded, all kept tracks; 3 loops (dwell 1.78–4.23 at #3,#10,#15), 5 through (dwell 0.82–0.92); zero plays on cut tracks.
- The file's two advice lines ("front too slow" and "front pushing too hard") point in opposite directions — both fired because movement went both ways, so they cannot be read as one arc rule.

**Broken** — delivered 16, live 8: 8 cut (50%), 0 added, 7 reordered (7/8 live), 0 liked, 8 plays graded; lane score -6.80.
- Cuts share: no plays since delivery (8/8), half the set, front-loaded — 3 of the first 4 positions cut (1, 2, 4) plus 7,8,9,10,12. Energy skews under the set: 5/8 below set 0.83 (0.71, 0.82, 0.76, 0.64, 0.63; cut mean 0.77 vs set 0.83), but 3/8 are at/above it (0.83, 0.92, 0.87), so it is a skew not a ceiling. BPM 126–142; durations both below and above 5.4 (3.8–4.1 and 7.0–7.3 listed on 5 of 8).
- Reorders share: 3 moved earlier, all from the back third (#14,15,16; 1–6 spots, #16->#1, #15->#1-adjacent #1/#3), and 4 moved later from front/mid (#3,6,11,13; 2–4 spots). Same direction as Deep.
- Plays: 8 graded; 1 loop (dwell 4.09, #16), 7 through (dwell 0.83–0.97), 1 short/negative (dwell 0.48, #3, cut).
- Same contradictory pair of advice lines as Deep (3 earlier, 4 later).

**Trip** — delivered 12, live 12: 0 cut, 0 added, 0 reordered, 0 liked, 9 plays graded; lane score +3.06.
- Nothing cut, nothing moved; plays all positive: 2 loops (#2 dwell 1.34, #7 dwell 2.98), 7 through (dwell 0.97–0.99). Clean set.

**Gilt** — delivered 10, live 9: 1 cut (10%), 0 added, 0 reordered, 0 liked, 4 plays graded; lane score -0.27.
- Only cut: pos 5/10 (middle), 124 BPM, E=0.72 vs set 0.69, 7.8 min vs 4.7. Plays: 1 loop (#1 dwell 3.68), 3 through (#2–4, dwell 0.81–0.97), no negative play.
- Advice: keep next set under E 0.72 (single cut at 0.72 vs kept median 0.66 — one observation).
- Rotation status: POOL SHORT — pool 6 vs set 10. Not a feedback pattern: the pool cannot fill the set.

## 2. Correction each set must apply

- **Deep**: apply the cut — the 10 cut records are out (never re-deliver; live pool is 10 and set size is 10, so record choice is fixed and only ordering is free). Apply the reorder direction as measured: pull the back-half tracks earlier and the front/mid tracks later. Do not apply the two advice lines as opposing arc rules — they cancel; the movement counts (5 earlier from #10–16, 5 later from #2–12) are the usable signal.
- **Broken**: apply the cut — the 8 cut records are out (live pool 16, set 8). Apply the reorder direction: back-third #14–16 earlier, front/mid #3,6,11,13 later. The energy skew (cut mean 0.77 vs set 0.83, 5/8 below) is a lean only; no ceiling is supported because 3 of 8 cuts sat at/above set energy — do not impose an E ceiling from it.
- **Trip**: nothing changes. 12/12 live, 0 cut, 0 move, +3.06.
- **Gilt**: nothing to correct in ordering (0 reordered) and only 1 cut; the only rule the file states is E < 0.72 for the next set, which rests on one cut — treat as a soft ceiling, not a measured law. Delivery must not happen: pool 6 < set 10, never pad, report POOL SHORT as the file says.

## 3. Unratified choices:

- Calling 50% (10/20 Deep, 8/16 Broken) "half the set" as a shared cut signature — the file gives counts but no threshold for what counts as a shared trait.
- Computing Broken's cut-energy mean 0.77 (vs set 0.83) and 5/8-below count myself; neither figure is printed in the file.
- Treating the cuts as permanent never_again for the next pool (Deep pool 10, Broken pool 16) — comes from the standard cut protocol, not from this file's text.
- Reading "back-half earlier, front/mid later" as the ordering direction from the raw #old->#new rows; the file only prints per-row moves, not that summary.
- Declaring Deep's/Broken's paired advice lines contradictory and discarding them in favour of the raw movement counts — my interpretation, not the file's.
- Restating Gilt's E<0.72 as a "soft ceiling based on one cut" and deciding that 1 cut does not ratify a rule.
- Treating Trip's positive score (+3.06) with 0 cuts/reorders as "nothing changes" rather than recommending any tune-up.
- Selecting lane score / play-dwell numbers as the evidence basis for "correction" (the file supplies them, but I chose which to quote as decisive).
- No choice made on track identity, playlist content, or any API/design action — none taken.
