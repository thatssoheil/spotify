# Quota and cadence — how every lane stays current without spending the shared key

Soheil, 2026-11-23: *"i want all recurated on a daily basis with proper quota management on the
spotify and composeio api so we dont face limitations"*.

## What the limit actually is

Spotify answers `429 QUOTA_EXCEEDED` and it is **not** a rolling rate limit you can wait out. Calls
are made through Composio's single Spotify app in development mode, so the allowance is shared with
every other Composio user and a burst can exhaust it for hours. `quota_probe.py` answers `FREE` or
`EXHAUSTED` in one call; run it before a heavy harvest rather than after a failed one.

Consequence: **a call is a spent resource, so the cadence is designed around calls, not around
ideas.** Any design that needs "read everything, decide, write" every day for seven lanes is the
design that gets you a 429.

## The meter (the one place calls are counted)

Every Spotify call in this workspace funnels through `execute()` in
`~/Music/spotify/skill/scripts/refresh_likes.py`. That function now meters:

- `.state/api_budget.json` — `{date, used, cap}`; resets at midnight; `cap` defaults to 50 from
  `SPOTIFY_DAILY_CAP` (30 until 2026-12-06, 40 for a few hours the same day).
- `.state/api_calls.log` — one line per call: local time, tool slug, running count. This is how you
  learn what a lane cycle really costs instead of guessing.
- `.state/quota_cooldown.json` — written automatically when an error body contains `429` or `QUOTA`.
  Every call refuses for 6 hours afterwards, with no exception, because a call during an exhausted
  window only wastes the window.
- `QuotaStop` — the exception a tool gets instead of a network request. Tools that do not catch it
  fail cleanly; the daily pass catches it and reports.

## What a lane cycle costs (measured, 2026-11-23)

| operation | calls |
|---|---|
| `store.py sync` — one read per lane playlist | 8 for 7 lanes |
| `registry_sync.py` — same shape, reads every lane | 7 for 7 lanes |
| `lane_report.py` — reads every lane, 50 per page | 7-9 for 7 lanes |
| `design_brief.py` — one lane read (degrades to "empty lane" offline) | 1 per brief |
| `apply_plan.py` — read holds, write, read back | 3 per lane written |
| `poll_plays.py` — recently-played | 1 per run (12/day at a 2-hour cadence) |
| `scripts/refresh_likes.py` — the likes snapshot | 8 per day at 363 saved — the saved-tracks read pages at 50, so cost it `ceil(total/50)`, never as one |
| `harvest.py` (scholar path) | 2 per artist — the expensive one, weekly at most |
| `vibe_harvest.py` (`artist:"X"`, 10 tracks per call) | 1 per artist — the discovery surface for a vibe lane |
| `quota_probe.py` | 1 per probe |
| `scripts/strict_check.py`, `plan_sweep.py`, `store.py audit-likes` | 0 — local caches and `taste.db` only |

A day therefore fits: **12 polling + 8 likes refresh + 4 verdict scan + 4 mechanical lanes (2 writes
+ 2 read-backs) + ~27 for a designed no-tempo set** = 55, and every fifth day Gilt's designed apply
adds 3 = 58. **Read the cap from `.state/api_budget.json`, not from this line** — it has moved twice
already (50 → 55 → 75), and a prose number is the first thing to go stale. The Trip number is
measured, not guessed: on 2026-12-06 its write and read-back took 27 of the day's calls, 12 of them
the one-per-id verification (`GET_SEVERAL_TRACKS` 403s on this account, so `GET_TRACK` is the only
path). A day that needs a re-cut needs room above 58, which is why the cap is not set to the bare day
figure.
The player poller runs `5 */2 * * *` in crontab. It was `*/30` (48 calls/day, more than the whole
budget) and nothing was gained: `played_at` comes from Spotify, so a two-hour window loses no play.

- **A design round costs zero calls if the child proves the plan offline.** `referee_local.py <plan>`,
  `plan_sweep.py` and `scripts/strict_check.py` judge against local caches and `taste.db`; only
  `apply_plan.py` (and its `--dry`) reads the playlist. Every delegation therefore says "prove `OK`
  offline, do not run `apply_plan.py` without `--dry`, do not touch Spotify", and the parent spends the
  metered calls on the apply alone — three per lane written. Two lanes and three rejected drafts then
  cost six calls, not six plus a dry run per round.

- **The status pre-flight is the biggest spender, and it runs before anyone has decided to write.**
  `lane_report` + `poll_plays` + `store.py sync` + `registry_sync` + a three-probe quota check is
  ~30 calls for seven lanes — the entire day — and it `QuotaStop`s the very `apply_plan` the reads were
  meant to prepare. Order it: read `taste.db`, `features_cache.json`, `lanes/_served.json` and the plan
  files first (all free), then spend API reads only on the lanes this cycle actually touches, and take
  the portfolio table from `lane_report` once, in the turn that answers the question — not again inside
  the write loop.
- **A directly commanded rotate/update bypasses the courtesy cap.** `DECK_FORCE=1` in the deck driver exports `SPOTIFY_CAP_OVERRIDE=1`: every call still counts, the 429 cooldown still binds, scheduled runs never set it, and a commanded round never stops at `used == cap`. Prove the switch in an isolated state dir (monkeypatch `_STATE`/`_BUDGET`/`_CALLS`/`_COOLDOWN` to a temp dir seeded at `used == cap`; expect `QuotaStop` without the override and a counted pass with it) — exercising `_meter()` against the real budget file spends phantom counts you then have to correct by hand. Deck loop stop rule: rounds exhausted on a critic BLOCK leave the lane unrotated; a background-process notice is not a user command and cannot restart it — only an explicit fresh command starts a new round. Routing authority: `tools/deck.json` `kind` first, then `lanes.json`; reclassify a lane in both configs and the driver together or `bin/deck.sh` and `bin/rotate.sh` silently disagree about designed-vs-mechanical.
- **Hitting the cap is not a 429, and the two need different responses.** A `QuotaStop` with
  `budget spent: 50/50` means this station's own guard fired; the provider may be perfectly happy
  (`quota_probe.py` answering FREE proves it). The sanctioned move for a cycle that is already designed
  is to raise `cap` in `.state/api_budget.json` (or set `SPOTIFY_DAILY_CAP`) for the rest of the day,
  record a one-line `_note` saying which write needed the room, and say it in the reply. A real 429 is
  different: it writes `quota_cooldown.json` and nothing may call for six hours, cap or no cap.
- **Standing rule (Soheil, 2026-12-13): always ignore the budget cap when he directly commands a
  rotate or update.** The cap binds scheduled work only (the 08:00 deck job, the daily cycle). A
  direct command — "build one rn", "rotate Deep now" — runs under `SPOTIFY_CAP_OVERRIDE=1`
  (`bin/deck.sh` with `DECK_FORCE=1` sets it): the meter still counts every call, the 429 cooldown
  still binds, only the courtesy ceiling lifts. Never stop a commanded round at the cap and never
  ask permission to pass it; say the spend in the reply instead.
- **Pay for the room in the same session, and name the payer.** Two lane writes plus a from-scratch
  harvest is roughly 2× the designed day, so the raise buys a specific amount of work: skip that day's
  player polls (the next poll re-reads the same `played_at`, so a skipped window loses nothing) and state
  both numbers in the reply — used, and the new cap. A raised cap with nothing given back is how the
  poller starves the write that mattered.
- **Before spending the first call, read `references/lane-identity-and-worlds.md`.** Whether a design
  round can even be built is decided by the in-world pool, and a round briefed against an exhausted or
  off-world pool costs a designer and a write for nothing.

## The daily pass — `tools/daily_cycle.py`

Runs at 06:40 daily (`spotify-daily-lanes` cron job, delivered to every home channel).

1. **Measure every lane locally** — reads `taste.db` only, zero API calls. Dwell per track over 21
   days: plays, gap to the next play, median. A record played for less than a third of its length
   (`DEAD_BELOW = 0.35`) is dead.
2. **Verdict per lane** — `ok`, `wearing` (a record or two cut short), `spent` (≥40% dead), `cold`
   (never entered), `fresh` (written today), plus the rotation clock from `lanes/_served.json` →
   `clocks[lane]`. **`cycles[lane]` is not that clock** — it doubles as the conservative served-stamp
   for undated legacy ids, so editing it re-stamps records that never played and moves no lane.
   - **A set written today is `fresh`, never `cold`.** A freshly replaced lane has no plays by
     definition, so a naive "no plays = never entered" verdict queues the lane it just rebuilt, one
     minute after the write. Any verdict that reads absence of evidence must check the write clock
     first.
   - **A lane with no rotation clock reads as due until it gets one.** That is the right default
     ("unknown age, treat as stale") but it makes every legacy lane shout at once; seed `cycles[lane]`
     with the write time where it is known and with now where it is not, and say which you did.
3. **Name what is due** — a spent or cold set, or one that has stood longer than the lane's
   `rotate_days` (5). The report ranks them and says which is next.
4. **Ready the brief** (`--brief`) for the top lane, so starting a design round costs nothing.
5. **Writes nothing.** This is the important part: under full rotation (below) there is no such
   thing as a small automatic repair, because a top-up that keeps nine records breaks the rule. The
   write stays a separate step — designer → `plan_sweep.py` → `apply_plan.py` (3 calls).

## Rotating on demand — "the rotation, now" is a clock edit, not a rerun

A lane is due only when its `clocks[lane]` is a day old, so `bin/rotate.py` answers `ROTATE: none` on
a lane delivered this morning and rerunning the job reproduces that answer instead of rotating
anything. When the owner asks for the rotation now:

1. Copy `lanes/_served.json` to `.state/_served.bak.<reason>-<timestamp>`, then set `clocks[lane]`
   to yesterday for exactly the lanes asked for — leave `cycles` alone (above).
2. Run `python3 bin/rotate.py` and read `DUE` for those lanes before spending anything else; it is
   free and it is the check that the force took.
3. Run the round. A successful build re-stamps the clock to today through `served.record()`, so the
   cadence heals itself — verify it afterwards, and read a lane still on yesterday as a failed build,
   never as "rotated".
4. Cost it before promising it: a full four-lane round measured **61 metered calls** (8 likes pages,
   4 lane reads, then per-lane reads, writes and read-backs, plus per-track verification on each
   designed lane). The cap is a courtesy ceiling, not Spotify's: when the owner overrides it, raise
   `cap` and write the reason into `_override` in the same turn. The date roll resets it to the
   default, so an override cannot leak into tomorrow.
5. Replacing a set delivered hours earlier is legitimate only because the feedback scan runs first —
   the cuts, plays and likes from that short life are in the ledger before the build overwrites it.
   Say so in the report, and never rotate a lane whose last set was never scanned.

**Judge the build on its numbers, not on a green apply.** A mechanical round can land half the set on
one BPM and a large energy jump between adjacent slots: that is the selector obeying a lane config
with no `max_energy_jump`, and a success line never shows it. Print the span, the repeated tempos and
the worst slot-to-slot delta, then offer a single-lane re-cut with the gate added — never loop
repairs inside the round.

## Full rotation — a re-cut replaces the whole set

Soheil, 2026-11-23: *"i always want the new recuration to fully replace tracks, you can use tracks
from previous versions but avoid keeping a track from the latest version so my ears dont get bored"*.

- Every lane carries `full_rotation: true` in `tools/lanes.json`, and `apply_plan.py` **fails** a plan
  that keeps any id from the version currently live — it reads the live playlist first and refuses by
  name. The check used to key off a plan-level `full_refresh` flag; a flag a designer can forget is
  not a rule.
- `design_brief.py` is a full-rotation brief by default now; `--blend` is the only way back to holds,
  and it exists to reproduce an old brief, not for routine work.
- **`--dry` printing OK is not the write gate.** The referee answers for tempo legality, the step cap,
  the floor and the registry; the lane's own register and shape limits get printed as `WARN` and the
  write proceeds anyway — which is how a live set ended up one track short of its `min_len`, above its
  `register_median_max`, with three steps over 2.5 BPM and a descending run in the middle. Before any
  write, run the strict one-pass gate on the plan and read it as a refusal list, not advice:
  `python3 ~/Music/spotify/skill/scripts/strict_check.py plans/<lane>-<date>.json` (zero API
  calls, every breach at once, `FAIL` on any of them). Prove it can fail by pointing it at the set that
  is live right now.
- A dropped record **rests, it does not die** — and since 2026-11-30 the rest is a *measured window*,
  not a permanent ban: *"i need new music everyday and not much of a fan of relistening to records i
  have already listened to unless a good while has passed on, like a month or so."* `lanes/_served.json`
  gained a `dates` map (id → the day it went live) and `tools/served.py` is its only reader:
  `banned(cfg)` returns what is still inside `repeat_days` (default 30, per lane), `record(lane, ids)`
  stamps a write, and `never_again` (records he cut) stays permanent. Undated ids fall back to the
  lane's `cycles` stamp so nothing comes back early; the `archive` predates 2026-10-31 and is free.
  The live set is still never kept: full rotation refuses it before the window is even consulted, so a
  record may return in a *later* version, never the next one.
- **That window is what makes a daily cadence affordable.** Measured 2026-11-30 with zero API calls:
  Deep 116 legal / honest max ~12 tracks (was 26 / ~6), Broken 40 / ~12 (was starved at 5), Gilt 87 /
  ~10, Haze 24 / thin, Trip 0 / starved. Two lanes that were failing on arithmetic are designable
  again; the rest still need harvest, which stays weekly behind `quota_probe.py`.
- Because the whole set turns over, the pool has to be much deeper than a top-up needed. Discovery
  mode is what makes that possible (Deep 57 → 422 candidates, Broken 649).
- **A rule change is not retroactive — audit what is already live in the same session.** Lanes cut
  under the old rules keep their holds, and no metric will notice: their dwell reads `ok`, their
  rotation clock is fresh, and the daily pass has nothing to compare against. After changing what a
  plan may contain, list every lane and check its live set against the new rule before closing the
  turn (two lanes kept 6 and 5 records of the previous version and every verdict said `ok`).

## Cadence that keeps the pool alive

A full rotation of all seven lanes every day is not a cadence, it is a bonfire: ~70 records a day
would exhaust any pool and cost a Plus seat per lane. One lane a day is the rotation that keeps
every set under a week old.

- **daily**: measure, then name what is due (the pass writes nothing).
- **on decision**: a full rotation (`design_brief.py` → designer → `plan_sweep.py` →
  `apply_plan.py`) for whatever lane the daily report ranks first.
- **weekly at most**: pool top-up by harvest, behind `quota_probe.py`.

## Guards that keep the meter honest

- `apply_plan.py` updates `taste.db` `lanes` after a write. Before this the table went stale and the
  next pass measured a set the lane no longer had (Deep read 10 tracks two minutes after being
  rewritten to 12) — a top-up built on that reads the wrong dwell.
- Never trust "0 calls used": the meter counts from the moment it exists. A day that began before the
  meter was installed shows an undercount.
- When a call fails with `QUOTA`, do not retry with a different tool. Read `.state/api_calls.log`,
  wait out the cooldown, and cut the next cycle's ambition instead of its evidence.
- **Prove a guard can fail before you trust it.** A budget counter that never trips is indistinguishable
  from no counter at all: set `used = cap`, call once, expect `QuotaStop`; then write a cooldown and call
  again, expect the cooldown message; then restore the file. Two calls that never reach the network are
  cheaper than discovering the block is decorative on the day the allowance is already spent.
- **Give a structural rule two independent checks, and pick the one that survives a failed read.** The
  live-id check needs the playlist read to succeed; when the read fails it has nothing to compare and
  says `WARN` instead of refusing. So the referee also refuses a plan that *declares* a record `held`
  under full rotation — self-contradiction is visible offline, and one guard failing open is exactly
  when the other earns its place.

## A periodic taste read — the measurement order

He asks for this in his own words ("analyze and update your taste profile"), so the shape is fixed: the profile
is the artifact, the reply is the movement, and every number is recomputed in the turn.

1. **`poll_plays.py` first** — free (it reconciles `taste.db` from the plays log), and it is the only step whose
   absence reads as abandonment.
2. **`refresh_likes.py`** — the likes diff is the canon vote. It draws from the same daily meter as everything
   else, so on a busy day it can be the call that kills the rest of the chain (below).
3. **`environment_profile.py`** — free; hour buckets, dwell buckets, per-lane hold/cut/loop, and the guest-window
   filter.
4. **The four cuts that say what actually changed**, all from `taste.db`: the per-day in-lane curve (a week of
   `0/45` beside one `50/72` is the whole story); top tracks with play count and the per-track cut/loop split;
   sessions segmented on a >25-minute gap (a set replayed six times in one day is the strongest signal the data
   carries); and the likes diff mapped back to the sessions that produced it. A single long dwell is not love —
   weight repeats across days and cuts, never one number.
5. **Attribute lanes from files, not from a sync, when the budget is spent.** `store.py sync` dies at
   `daily budget spent: 30/30` mid-`sync_lanes` — after features and plays are written, before lanes are — so the
   `lanes` table keeps the previous cycle for every lane rewritten since (a re-identified lane reads
   `cycle: None`). Build membership as: `lanes` table rows for lanes whose newest plan predates the last sync,
   plus `plans/<lane>-<newest>.json` for every lane rewritten since. `plans/` is written before the apply, so
   pair it with the daily report's live count and say which one you trusted.
6. **Report the budget in the read.** A per-lane table built from plans is honest only when it says no live
   read-back ran in that pass.
7. **A read that changes a standing claim has to change the claim.** Write the new section at the top of
   `references/taste-profile.md` with its window and counts, and edit the older lines the new evidence
   contradicts — appending "UPDATE: actually…" under them leaves two answers in one file and the next session
   quotes the stale one. Where a correction removes a claim but the underlying records still exist, mark the
   old line contested rather than deleting it (rule in `lane-identity-and-worlds.md`).
