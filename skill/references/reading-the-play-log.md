# Reading the play log

Turning `taste.db` plays (and the last 50 of `/me/player/recently-played`) into taste evidence. Run
`tools/poll_plays.py` first, every time — a stale poll reads as abandonment.

## Dwell ÷ length is the signal; play counts are not

Gap to the next play ÷ duration, five bands:

| ratio | behaviour |
|---|---|
| < 0.1 | **navigation click** — he opened the playlist and clicked through; several sub-second stamps inside one minute is browsing, never N rejections |
| < 0.6 | cut |
| 0.77–0.95 | played, lightly attended |
| 0.95–1.15 | played through |
| > 1.15 | looped |

Clamp or ignore the extreme tail: a dwell of 20–190 means he left the app, not that the record held twenty
times. Rule 4's "long dwell is not love" still stands — most listening is background while working.

## One implementation: `tools/dwell.py`

`play_series()` charges the gap **before** the stamp and drops `guest_plays.json` windows (plus the
dwell of the first play after a guest block); `by_track()` reduces it to a median per track and
`band()` is the classifier in the table above. `daily_cycle.py` and `environment_profile.py` both
call it — do not rebuild the ratio in a tool. Until 2026-12-08 `daily_cycle` charged the gap *after*
the stamp (the side measured at r=0.05 vs 0.38) and counted guest plays, so the lane verdict that
forces a rotation ran on the wrong signal and could be triggered by a friend's session. The daily
pass also counts plays from this same series, so an unentered lane can no longer look entered.

## One play is not a vote

- He plays a set from the top, so the opener collects plays by default and a playless tail reads **not reached**,
  never rejected. A play past the halfway point, or a repeat anywhere, is the strong signal.
- A repeat **across days** is a vote; a single long dwell is not. Count loops per day before calling a track held.
- Name the cuts by artist and count them. Three cuts in five plays is a register verdict even when the artist
  sits on that lane's own roster (a named melodic-house producer he skips in thirty seconds is not a pass).
- `tools/play_depth.py` and `tools/environment_profile.py` print position and hour distributions; read those
  before forming a story, and test any mechanism you are about to claim with a counter over the cache.

## Attribution: `lanes` goes stale one lane at a time

- `plays` has no lane column; attribution joins `track_id` to `lanes`.
- `lanes.cycle` holds a date string for the lanes the last `store.py sync` wrote and `NULL` for the others, so
  `where cycle = '<date>'` silently drops those lanes and returns a confident **0 % in-lane** read. Join on
  `track_id` alone across every row, or build the map explicitly.
- When a lane was rewritten after the last sync, take its membership from the newest `plans/<lane>-*.json`.
  Plans are written before they are applied, so cross-check the count against the daily report's live figure and
  say in the answer which source you trusted.
- Say "no plays since the current set went live" (moment from `lanes.added_at`), never "this lane was never
  played" — the data cannot support the second claim.
- A spent API budget does not block a taste read: `poll_plays.py`, `environment_profile.py` and the plans are
  all local (`references/quota-and-cadence.md`).

## Shaping the answer

- The **day-level in-lane curve** is the read, not the weekly percentage — it names the day a set landed.
- Session boundaries (play gap > 25 min) distinguish a set lived in end to end from one sampled at the top.
- Dwell buckets over the whole window first (looped / through / cut), then the named tracks; a percentage with
  no names is not evidence.
- Movement first, then forward routes, each with a recommendation — never a menu of options to choose between.
