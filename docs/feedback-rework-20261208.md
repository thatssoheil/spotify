# Feedback rework — what the daily curation reads, and the ledger it should read (2026-12-08)

Soheil: *"lets rework the spotify playlist rotation feedback system. so far you know that i remove the
tracks i dont like from the playlist, what other signals you analyze for your daily curation?"*

A removal is one channel. This pass audited the rest, fixed three places where a signal was measured
wrong, and agreed the ledger that replaces the one-way removal scan.

## What the daily path actually reads today

| Signal | Where | What it can say |
|---|---|---|
| removal | `removal_scan.py` → `never_again`, `verdicts.reject`, `feedback/removals.jsonl` | explicit, permanent |
| plays | `plays` (polled every 2h) | the occasion, not the preference |
| dwell ÷ length | `tools/dwell.py` → `daily_cycle` verdict, `environment_profile` | cut / through / loop |
| position | `play_depth.py`, `design_brief` evidence | opener plays are routine |
| sessions | `play_depth.py` (gap >25 min) | lived-in vs sampled |
| hour / setup | `environment_profile.py` | when a lane gets used |
| guest windows | `guest_plays.json` → `dwell.py` | whose plays these are |
| track features | `lanes.json` gates, `build_lane`, `apply_plan` | tempo, key, energy, valence, duration, reach, remix |
| rest window | `served.py` | timing, not taste |
| rotation clock | `rotate.py`, `daily_cycle` | when, not what |
| rejects | `design_brief.evidence()` | "never design near these" |

Seen but **not** read (verified 2026-12-08): hand-additions (`live − delivered`), reordering,
likes as per-batch votes (`likes_snapshot.json` is read by no curation tool and was 8 days stale),
`plays.context`, and the dwell of the plays counted at removal time (`plays_since` is a raw count).

## Fixed in pass 1 (this change)

1. **Dwell was measured on the wrong side.** `daily_cycle` charged the gap *after* a play to the
   track that just ended; `environment_profile` documents that side as wrong (r=0.05 vs 0.38 over
   605 pairs). Both now call `tools/dwell.py` — gap before the stamp, median per track.
2. **Guest plays leaked into the daily verdict.** Only `environment_profile` filtered
   `guest_plays.json`; `daily_cycle` counted every play, so a friend's afternoon could mark a lane
   `spent` or `cold`. The series and the per-lane play count now come from the same guest-filtered
   implementation (14 plays in 4 windows today).
3. **`plays.context` was always NULL.** `poll_plays.py` and `store.py` read `context` from the track
   object; it belongs to the play item. Verified end-to-end on the first poll after the fix:
   `spotify:playlist:4Wa8OJMKtLtdZV28nP9ir2` (Deep) is the first non-null context in the history.

Effect on today's report: verdicts unchanged (Deep ok, Broken ok, Trip cold, Classical wearing,
Gilt ok); the counted-through figures corrected (Deep 9→7 of 10 entered; Classical 2→3 cuts).
`ok` now says "entered", which is what the number always measured.

No migration was done for the 1,782 historical rows: their context is unrecoverable, and the
dwell of every historical play is recomputed from the same rows each pass.

## Agreed for pass 2 — the lane verdict ledger

One row per lane per day, five channels, one weight ladder. Both explicit positive channels carry
the same weight (Soheil, 2026-12-08):

| channel | weight | statement |
|---|---|---|
| cut (delivered id gone) | −1.0, permanent | does not belong here |
| hand-add (live id not delivered) | +1.0 | wanted — build near it |
| like (delivered id liked after delivery) | +1.0 | wanted, quieter |
| reorder (same set, order changed) | ±0.5 by position delta | keep, change the arc |
| play | −0.6 (cut) … +0.75 (loop at depth) | graded by dwell × position |

`removal_scan.py` becomes `lane_verdicts.py` in the same pre-build slot, diffs **both ways**, joins
the likes delta (refreshed before the pass) to the delivered ids, and writes
`feedback/lane-verdicts.jsonl`. `design_brief` gets a `## What he did to the last set` block; the
daily report keeps the rule that it must state what the next set does differently.
`never_again` stays permanent and only cuts go into it.

## Open questions for pass 2

- Weight of a reorder that pairs with an energy/tempo change (e.g. moved up *and* the seam broke) —
  one number or two?
- Whether a like of a *non-delivered* track that appears in a lane's world is a +1 for the artist
  or only a like for the record. Default: only the record.
- Likes refresh cadence: daily before the 08:00 pass (1 call) so the delta is never stale.
