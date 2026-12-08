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

## Decided (2026-12-08)

1. **A reorder that also breaks a seam gets one weight.** My call: the seam break is our design
   fault, not his statement. It is recorded as `seam_break` evidence and fixed next set; a second
   weight would double-count one action.
2. **A like is a taste lead, not lane alignment.** His words: likes go *"onboard overall"*, they
   *"doesn't necessarily all align together"*, and *"a track out of your rotation work is also a lead
   and should be considered."* So a like scores +1 at taste scope; a like outside every set becomes a
   `leads` entry; a like on a record he previously cut is a `rescue` flag, never a silent un-ban.
3. **Refresh likes before the 08:00 pass.** Approved. One metered call; the daily total moves from
   46 to 47 against the 50 cap.

## Built (pass 2)

`tools/lane_verdicts.py` replaces the removal scan in the pre-build slot. It diffs both ways, ranks
reorders inside the kept subset (an absolute position also shifts when he cuts a track above), reads
the likes snapshot for delivered likes and outside leads, and grades plays with `tools/dwell.py`.
It writes `feedback/lane-verdicts.jsonl` and keeps `removals.jsonl`, `never_again` and
`verdicts.reject` for cuts. `design_brief.py` prints the newest row under *"What he did to the last
set"*. `bin/rotate.sh` refreshes likes, then scans, then builds. `removal_scan.py` stays for a
manual `--lane` scan and shares `context()`, `cut_row()` and `reason()` with the ledger.

Verified: `--selftest` covers cut, add, like, lead, rescue, reorder, seam, play weights and the
replaced-set guard. A live `--dry` on Deep read 10 delivered / 10 live and found 0 cuts — today's
set is intact, which is the correct reading after the 08:00 build.
