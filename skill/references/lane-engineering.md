# Lane engineering — building a beat-matched lane

How the nine-lane system is actually built and refreshed: eight mined lanes, plus Signal, which
is filled from a cycle's leftovers rather than harvested. Lane names, bands and ids:
`templates/lanes.json`. Taste evidence and per-lane artist whitelists live in
`references/taste-profile.md`; this file is the mechanical procedure.

**Canonical code is `~/Music/spotify/tools/`** — the harvest and feature passes (`harvest.py`,
`tf_fetch.py`, `popularity.py`), the design cycle (`design_brief.py`, `stitch_plans.py`,
`apply_plan.py`), the builders (`build_lane.py`, `append_lane.py`, `signal_from_pools.py`), the
refresh chain and its registry sync (`chain.sh`, `registry_sync.py`), reporting (`lane_report.py`,
`store.py`), the one-pass referee mirror (`plan_sweep.py` — prints **every** breach against the lane's
own gates including the preview-loudness fallback, instead of stopping at the first like `apply_plan.py`),
the free measurement and discovery probes (`preview_loudness.py`, `floor_deciles.py`,
`label_dig.py`, `label_resolve.py`, `isrc_resolve.py`) and `lanes.json`. The `scripts/` copies
(`build_lane.py`, `bpm_worker.py`) are older fallbacks; prefer `tools/` and keep it there,
because scratch is pruned and the skill tree is not.

## DISCOVERY MODE — the gates are advisory, the vibe is the law (Soheil, 2026-11-23)

Verbatim, and this supersedes the "hard rules – a plan that breaks one is rejected" framing below
wherever the two disagree: *"get rid of rules that block you on discovering new tracks, dont put hard
limits on the discovery journey"* and *"music is all about the vibe, not hard constraints on bpm or
loudness cap and etc"*.

- **Every taste and mechanics gate is now reported, not enforced.** `apply_plan.py` gained `gate()`
  next to `fail()`: in a lane with `"discovery": true`, valence, energy jump/fall, track length,
  popularity floor, unscored picks, window minimum, artist cap, high-energy cap, register band and
  median, the loudness ceiling (cached *and* preview fallback), the tail-reach check, the BPM band,
  the 2.5 BPM step, non-descending order and compilation/radio renderings all print
  `WARN (discovery): …` with their measured number and the plan ships. A tally line reports how many
  fired. **Hard, still:** a missing id, a duplicate, a record already served in this lane, the
  frozen/grow-only lane rules, the track-count bounds, and the read-back after the write.
- **The pool is no longer the artist list.** `design_brief.py` in discovery mode drops the roster
  filter, the reach floor, the valence and loudness prefilters, widens the listing window by 4 BPM on
  each side, and tags every candidate outside the roster `·new`. It also stops refusing a brief for
  having fewer than 2× the target. Deep went from **57 to 422 candidates, 85 of them `·new`** the
  moment this landed — the roster plus the gates, not the catalogue, had been the limit: six cycles
  in eight days had left one legal record in a 93-name list.
- **Ask for discovery explicitly in the delegation**, or a designer will hand back twelve safe
  repeats: *at least N of the new picks must be `·new`*. Keep the holds fixed by dwell and let the
  rest of the set be new.
- **`·new` is a licence to leave the roster, not to cross lanes.** With the roster filter off a designer
  reaches for whatever the evidence block ranks highest, including another lane's signature artist — a
  Deep re-cut returned Jan Blomqvist, who is on that lane's "kept out on purpose" list exactly because
  he opens Gilt. Read every `·new` pick against the other lanes' charters and swap by hand: the referee's
  only cross-lane opinion is the served registry, and a signature artist is not in it.
- **A discovery-mode sweep must exempt holds.** `plan_sweep.py` builds its banned set from
  `_served.json`, which also lists what is currently live, so every hold printed "already served" and the
  real breaches sat underneath four false positives. Subtract the lane's live ids from the banned set
  (a live record is a hold, not a repeat) before reading the output, and re-run it after any config edit.
- **The numbers still print, and they are still the compass.** Low valence, restrained energy, deep
  low end and a motif are the register he named ('premium feeling, quiet luxury, smells like money,
  sorrow seasoning, rock hard and in full confidence'); reach is still how you tell a record other
  people loved from a record nobody found. Advisory means "say it out loud and decide", not "ignore".
- **`plan_sweep.py` follows the same rule**: in a discovery lane its breaches print as `WARN` and it
  exits 0, except the structural three (no tempo, already served, appears twice).

## The design pipeline — current procedure for any lane refresh

**If the connector is down** (`Active premium subscription required for the owner of the app`,
429 QUOTA_EXCEEDED, a dead token) the lane can still be read, judged and rebuilt tonight:
`references/connector-down-refresh.md` — `tools/referee_local.py` judges a plan with no API call,
the DOM gives the live ids, the player performs the write.

Six rounds, a file between each, no model doing two jobs. `build_lane.py` stays for one-off ad-hoc
chains; lane refreshes go through this. The schedule that drives it — what is due, the rotation clock
(`lanes/_served.json` → `cycles[lane]`), the call budget and `tools/daily_cycle.py` — lives in
`references/quota-and-cadence.md`; the daily pass measures and names the lane, it never writes.

1. **Check headroom before designing.** Target slots × 2.5 = the pool you need. Bucket
   `features_cache.json` by BPM inside the lane's band, filtered by the lane's artist whitelist and
   the served registry. Under headroom, do not design — grow the pool (step 2).
2. **Grow the pool**: add artists to `tools/lanes.json`, then
   `python3 tools/harvest.py <Lane> "Artist" …` → `python3 tools/bpm.py lanes/<lane>_harvest.txt --workers 3`
   → **merge the metadata**: `bpm.py` stores only tempo/key/energy, so a freshly verified track has
   no name or artists and every builder skips it. `harvest.py` writes `lanes/<lane>_meta.json`; copy
   `name`, `artists`, `duration_ms` from it into `features_cache.json` for ids that lack them, then
   recount. (A pool that looks small after a harvest is usually nameless, not empty.)
3. **Brief and design in reverse, one block at a time** — close → body 2 → body 1 → open:
   `python3 tools/design_brief.py <Lane> --label close|body|open --lo X --hi Y --to N --join-lo A --join-hi B --exclude "Artist,Artist" --out plans/<lane>-<block>.json`.
   Each brief is generated *after* the block above it exists and quotes its real tempo. Opus designs
   the close (or any block where the question is what the lane is); Sonnet designs constrained blocks.
   - **Do the seam arithmetic before briefing, not after stitching.** A 3-track block bridges at most
     5.0 BPM (2 × the 2.5 ceiling), so joining 112.1 to 122.0 in one block is impossible however good
     the designer is — the pool would need two tracks at exactly +2.5 steps. When the joints are more
     than 5 BPM apart relative to the pool's boundary tempos, change the shape: make that block four
     tracks, or move the neighbouring block's first track down, or shorten. Never relax the 2.5 step
     to make a block fit; the step ceiling is what makes the lane mixable.
   - **Cascade the exclusions, don't rediscover them.** After each block lands, read its artists out
     of the plan JSON and pass them all to the next brief's `--exclude`, together with any artist
     already at the two-track cap. Doing this block by block is why a ten-block lane can come out with
     twelve distinct artists and zero referee rejections.
4. **Stitch**: `python3 tools/stitch_plans.py --lane <Lane> --out plans/<lane>.json <blocks…>` —
   merges in tempo order, refuses duplicate ids, unverified tempos and inter-block gaps > 2.5 BPM.
5. **Adversarial review by a different model than the designer**, asking for the weakest link, vocal
   risk on the critical transition, whether the ending still shares a character with the opening, and
   whether any track belongs to another lane. Cuts go back to the designer, or shorten the lane.
   - **Test every pick's justification, not just its legality.** A `why` that is only tempo arithmetic
     ("lowest pool track at the floor", "only candidate under 114.6") is an elimination pick: the slot
     was filled, the music was not chosen. Cut it and take the shorter lane. A pick whose rationale
     contradicts its own position in the list is the same failure with better prose.
   - **Ask what the lane is FOR before accepting its last third.** A patient headphone lane carried to
     the top of its band by the ascending rule ends on a dancefloor track; the fix is to end the lane
     lower, not to find a slower closer that does not exist.
   - **A clean referee run is not a design.** The referee only checks tempo, step, artist cap, floor,
     window density and tail reach; it has no opinion about register, so a plan can print `OK` and
     still be the wrong lane. Before accepting one, print the plan's energy, valence and duration in
     position order from `features_cache.json` and read the envelope against the **live set's** — the
     current contents are the register baseline, so measure them the same way rather than arguing from
     the lane note. Then state the bound and hold the plan to it: in a lane whose charter is mid-band
     energy, four records at 0.85+ is peak-time whatever the lane says; a fall of more than ~0.10
     mid-set is a sawtooth, not an arc; and the lift belongs in the last third. Hand the designer the
     numbers, not the adjective.
   - **Reject compilation and set-rendering titles by name in any lane that wants arrangements** —
     `Mixed`, `ABGT`/radio-show numbering, `radio edit`, `extended mix` of a vocal single. They pass
     every numeric gate, carry a festival edit's shape, and are exactly what a pool-starved designer
     reaches for to fill a tempo slot.
   - **Close ON the peak, do not descend after it.** With a rising band, "design the end first" tempts a
     designer to put its three strongest high-reach records in the tail and then let the last one be the
     gentlest of them — a 0.18 fall into the closer, legal on tempo and illegal on `max_energy_fall`.
     The shape that survives: the final record is the strongest and most energetic, and any landing lives
     inside the descent limit of the record before it.
   - **Price a critic's cut with one cheap external check before executing it.** A blind critic judges
     vocals and cheapness from titles and credits, so its cut list is a hypothesis, not a finding: label
     copy and a lyric lookup confirmed two cuts in one pass (a record whose own label copy advertises
     "a brighter turn … playful vocoded vocals", and one whose lyric is its own title) at zero cost. Run
     that check, then decide. **A hold with dwell evidence outranks a blind inference** — a flag on a
     record he looped twice is answered with the dwell number, not with a cut — and a flag nobody can
     verify either way should not cost a slot.
   - **A blind critic's cut list does not outrank an artist he named.** When the anchor record he asked
     for is on the critic's cut list, keep it and quote the dissent verbatim in the delivery ("it wants
     slot 6 out, and here is why"); a lane that excludes its own named anchor to satisfy an internal
     register rule is the wrong trade, and a cut executed silently is a trust loss. If the anchor's canon
     has no verifiable tempo, say how many of her records survived measurement instead of lowering the
     verification gate to admit her.
   - **Put the weight where a session ends.** The highest-reach record belongs at positions 8–10, not
     at the opener: sessions end early, so the best-returning record is the one that has to survive
     people leaving — an opener carrying the pool's top reach spends it on nobody.
   - **Two tracks by one lead artist in adjacent slots is a lazy seam** even when the cap of two
     allows it, and **run time is a design parameter in both directions**: a 10-track set landing 20
     minutes under the lane's `max_minutes`, when the live set sat near the cap, is a pool failure
     wearing a design's clothes — send it back rather than shipping the short set. The other edge is
     quieter and worse: a set well OVER the cap is a set whose tail nobody hears, because he starts
     from the top and rarely passes slot 8, so a 90-minute lane spends its last thirty on an empty
     room. Cut records — the two longest, the live take, the second version of a track another lane
     already holds — and do not backfill with two short ones: shortening the run is the fix, not
     re-filling the slot count.
   - **Re-measure the designer's own numbers before the parent accepts them.** Median valence, the
     energy sequence, run time, the unscored count and the register counts (how many records sit
     inside `register_band`) are all one script away; a child's summary of its plan is a claim, and
     the extra measurement has caught more than one "median 0.30" that was 0.14 only because half the
     picks had no valence at all — and an "9 of 10 in band" that measured 8, stated with equal
     confidence. Re-count before repeating any figure onward; a referee's accept is not a substitute
     for the number.
6. **Execute**: `apply_plan.py <plan> --dry`, then — when a day carries more than one lane's plan —
   `check_batch.py --date <stamp>` to prove no id is claimed by two lanes and to see each lane's
   held/new split before anything is written. Then `apply_plan.py <plan>`; the parent re-reads the
   playlist before reporting. Re-running the batch check after one lane is already applied is
   harmless: an applied lane reports its tracks as `held`.
   - **The referee does not check pool membership, so put it in your own sweep.** `apply_plan.py` bans
     what is served and applies the floor, the window rule and the tempo checks; it never asks
     `id in lanes/<lane>_harvest.txt`, which is what "legal" means in `pool_audit.py`, `pool_windows.py`
     and every brief. A designer reading `features_cache.json` will return a roster-affine id harvested
     for a different lane, in good faith, and the plan prints `OK`. Membership is the one violation the
     referee cannot see.
   - **Build a repair table from the referee's bounds, inclusive.** A hand-cut candidate table that
     filtered `tempo >= band_lo + 0.5` to keep the edges tidy dropped the opener sitting at 120.03, and
     the designer substituted a different first record without being asked. Slice with the band's own
     numbers (`band_lo <= tempo <= band_hi`) and check that every id the rejected plan used is still on
     the table you hand back.

**No one in this pipeline can hear the audio.** Designers and reviewers judge from titles, artists,
tempo and the evidence block. Treat every claim about a hook, a vocal, or a build-drop as an
assumption: cut the track that cannot be verified in the slot where being wrong costs most (the
first track, the transition into the peak, the closer), rather than bidding on it.

**After any lane write**: `python3 tools/store.py sync` (refreshes tracks/features/lane membership in
`taste.db`) so the next brief's evidence block is current. A sync that ran *before* the apply is
worse than none: the `lanes` table keeps the retired membership while the playlist has already
changed, so every position-matched read attributes plays to the wrong set and a refresh can look
unapplied when it shipped. Sync after the write, and re-sync before any behavioural read. `tools/poll_plays.py` runs on a 30-minute
cron and is what makes `plays` accumulate; without it every brief is blind again.

## Why chains, not ladders

A smooth rise across the whole set is not the goal and was explicitly rejected as hypnotic.
The goal is that **any two adjacent tracks can be mixed**: small tempo steps and compatible
keys, with the variety coming from texture and events inside the tracks.

## Procedure, per lane

1. **Harvest a pool** — for each artist in the lane whitelist, search
   `artist:"<Name>" year:2021-2026` and `artist:"<Name>"`, take up to 8, drop ids already in
   the de-dupe baseline (`library_ids.json`), pause ~1 s between queries. Confirm the artist
   name actually appears in the result's artist string.
2. **Measure tempo and key** — `~/Music/spotify/tools/bpm.py <ids.txt> --workers 4` asks
   Reccobeats for the whole feature vector over `curl` through the local proxy
   (`socks5h://127.0.0.1:10808`) and merges into `~/Music/spotify/features_cache.json`.
   Shell out to curl — the same request through urllib + PySocks times out. When it comes back
   `done: 0 verified`, the source returned an empty batch: rerun the same ids through
   `tools/tf_fetch.py <ids.txt> --pace 2.2 --workers 2`, which parses trackify's `__NEXT_DATA__`
   JSON (tempo, key, mode, energy, valence, danceability, loudness, name) and is the reliable path
   as long as the browser UA is sent through the proxy. `scripts/bpm_worker.py` is the oldest of
   the three and only kept as a last resort.
3. **Correct the doubling** — trackify reports broken-beat tracks at double tempo. Anything
   above ~150 in a leftfield/downtempo lane is halved before it is allowed near a chain
   (a 93 BPM track reads 186, a 98 reads 196, an 83 reads 166). Techno/electro lanes set
   `halve_above` past their ceiling so nothing is halved.
4. **Chain it** — `scripts/build_lane.py <Lane>`: longest ascending path over the bpm-sorted
   pool, where each step is `|ΔBPM| ≤ maxdb` and Camelot distance `≤ maxkey`; constraints
   relax (1.5/1 → 2.0/1 → 2.5/2 → 3.0/2 → 4.0/3) only until `min_len` tracks are reached.
5. **Trim to a lane** — cap two tracks per artist and ~95 minutes, but never at the cost of a
   join: a track is only dropped if its neighbours still connect.
6. **Fill, name, describe, verify** — one `SPOTIFY_UPDATE_PLAYLIST_ITEMS` (URIs, comma
   separated) replaces the whole set; `SPOTIFY_CHANGE_PLAYLIST_DETAILS` sets name and sleeve
   note; then read back and assert count, playability, and the printed worst step.

## Reading the output

A lane is only as good as its worst step and its artist spread. Ship with both numbers in
front of you: `worst step ≤2.0` is mixable, `3.0–4.0` is a warning that the pool is too thin,
and a lane whose chain repeats one artist four times is a label showcase, not a lane. Fix
either by harvesting more artists — never by relaxing the constraint.

Ambient lanes are the exception: with no grid to clash, joins are chosen on key and the
`ΔBPM` cap can sit at 4 without hurting anything. Push that further when choosing the window:
in a beatless lane tempo is a constraint, not a mood, so put the band where the ambient material
actually sits (often 85–96, not the top of the declared range) and order by texture. A close above
the lane's existing material only earns its bridge if the tracks between are music of the same kind.

## Pitfalls

- **A brief that prints only rounded tempo and reach makes the designer stop, and it is right to.**
  `design_brief.py` printed `120.0` for four holds whose raw tempos are 119.98 / 120.00 / 120.02 / 120.02, with no
  energy, valence or length anywhere, and said "strictly ascending" while the holds tie. A designer cannot verify
  the 2.5 BPM cap on rounded figures, cannot check `register_in_band_min` without energy, and cannot see a track
  break `max_track_minutes` — so it refused to write the plan and asked for the cache, which costs a whole round
  and a Plus call. Both tables (current contents and pool) now carry raw two-decimal tempo, energy, valence and
  length, and the tie is stated as legal: **a 0.0 BPM step is a legal step; "non-descending", never "strictly
  ascending**". When a designer reports a blocker, read the brief as it does before re-briefing it.
  **Never round a number a gate compares.** The same brief printed `7m39` as `8m39` because it formatted
  length as `int(round(ms/60000))` — minutes rounded instead of floored — and the designer rejected a
  legal 7-minute record for breaking an 8-minute cap. Format `f"{ms//60000}m{(ms//1000)%60:02d}"` and
  audit every other `round()` on a value that also appears in a gate; a display bug in the brief looks
  exactly like a defect in the plan.
- **Holds are the parent's decision, not the designer's, once dwell data exists.** The brief lets a designer choose
  which N to keep, and it has no way to see that a track was cut at 0.40× its length twice. Compute dwell per
  position first (`gap to next play ÷ duration_ms`), hand the hold ids in the delegation, and say which tracks were
  excluded on evidence. On Deep 2026-11-23 the same set read as "8 of 10 played" by count and "6 of 10 held" by
  dwell — the count hides both a double cut and a 66% cut.
- **Re-sorting a returned plan by tempo destroys the order it was designed in.** A deliberate 1 BPM dip or a
  same-tempo seam is invisible to `sort(key=bpm)`, and one parent cleanup pass moved the opener and flattened the
  dip in a single line. Preserve the designer's index order when you only mean to swap records in, and if you do
  reorder, state the new shape on purpose — a mechanical sort must never be the thing deciding the arc.
- **A lane whose pool is spent cannot be re-cut at all, and the referee's first-failure message hides it.**
  Deep on 2026-11-23: six cycles in eight days left 26 legal records, and once reach, register, valence, length and
  the `max_loudness` ceiling were applied together, **one** unserved record passed (Safe - Joris Voorn Remix). The
  lane minimum is 10 and it already holds 10 with four proven-dead tracks, so no legal re-cut exists — the honest
  output is "this lane is locked until the pool is widened or a gate is relaxed", which is a decision for Soheil,
  not a reason to keep redrawing. Run `plan_sweep.py` on any candidate plan before believing a gate count: the
  referee stops at the first breach, so a plan that dies at #2 can hide three more failures behind it.
- **The loudness ceiling is checked on the preview, not on trackify, when trackify has no number.**
  `apply_plan.py` falls back to `preview_lufs` at `lmax - 4.8` (calibrated -4.3 dB offset plus 0.5 dB margin), so a
  record with no cached loudness is still judged and usually rejected: previews are mastered hot. Reach measured
  -9.4 LUFS, All I Ever Wanted -9.2, Relentless -10.0 against a -12.8 cut. Two records at -7.7 and -7.9 dB under a
  -8.0 ceiling were blocked by 0.1-0.3 dB — less than the gate's own margin — which is the kind of ruling to put to
  Soheil rather than quietly work around.
- **The DP must walk strictly forward** (`for j in range(i + 1, n)` over a bpm-sorted pool).
  Allowing equal-BPM neighbours in both directions recurses forever — the first attempt died
  with `RecursionError: maximum recursion depth exceeded`.
- **Artist matching is substring matching, and it lies.** `malibu` pulls *Malibu Music*,
  `inland` pulls *Inland Sky*, `adam beyer` pulls a Drumcode collab that does not belong in a
  functional-techno lane. Keep a ban list and extend it every time a wrong artist lands.
- **Drop mix excerpts and snippets**: names containing `dj mix` / `mixed` / `continuous mix`,
  and anything under 2:30, otherwise a 60-second DJ-set fragment lands in the chain and no
  amount of tempo verification saves it.
- **Parallel workers need separate caches.** Each worker writes the whole dict, so two workers
  sharing one cache file clobber each other's results; give each `BPM_CACHE` and merge after,
  keeping the entry that actually has a tempo.
- **Never `pkill -f '<script> <args>'` from inside the same shell string** — the pattern matches
  the running shell and kills the command that is doing the killing. Kill by pid, or match a
  narrower pattern.
- **`~/.hermes/cache/scratch` is pruned after a day.** Scripts written there (the builder, the
  tempo fetcher, `library_ids.json`) vanish between sessions; that is why the working versions
  live in this skill's `scripts/` and are copied out, not written from scratch each time.
- **A renamed old shell stays buried in the library.** Spotify sorts by recency and duplicate
  names are legal, so a lane living in an old shell can sit under dozens of same-named rows.
  Always hand over the direct link instead of saying "it's in your library".

## Refresh loop — full replacement, never rotation

A refresh empties the lane and refills it with material that has never been in it. Nothing
carries over, not even a track he liked; the only fixed things are the name, the cover and the
sleeve note. He wants the turnover itself — "my whole library into thin air" — so do not soften
it into a 3–5 track rotation.

1. **Harvest before you can fill.** A full swap burns a pool in one go, so run
   `tools/harvest.py <Lane> [extra artists…]` (skips likes, live lane contents and the whole
   registry), then measure **every** id in the result. Reccobeats can answer `{"content": []}`
   for a whole batch and Spotify's own audio-features/audio-analysis endpoints are 403, so an
   unmeasurable pool is usually the source, not the pool: measure with `tools/tf_fetch.py
   <ids.txt> --pace 2.2 --workers 2` (trackify `__NEXT_DATA__`; it writes the name and artists
   too, so step 2 of the per-lane procedure below loses its metadata merge). Never invent a
   tempo to fill the gap.
   - **Probe the file you are about to enrich, not ids you already know.** `tf_fetch` prints its first
     progress line only after 25 verified ids, so a pass that will verify nothing reads exactly like a
     working one (`4352 ids, 4352 need trackify`, then silence). Before launching it over a harvest file,
     curl `https://trackify.am/track/<id>/tempo` for five **random** ids drawn from that file: a famous
     record is one the cache already has, and its hit proves nothing about a freshly harvested tail whose
     rate can be zero while the general run is 60%. Kill a dead pass instead of letting it burn — the
     cache is written every 25 verified ids and on exit, so a kill loses nothing and the log ends on
     `0 verified`, which is itself the finding.
   - **Copy the pool file aside before re-harvesting and union it afterwards.** `harvest.py`
     rewrites `lanes/<lane>_harvest.txt` from scratch, so ids an earlier pass already paid to
     verify but this query set did not return are lost — and they are still valid, because
     never-served is the only thing that bans a track. The pool is the union of every pass.
   - **Sequence tempo → popularity, never the reverse.** `popularity.py` only looks up ids that
     are already in `features_cache.json`; pointed at a fresh pool it prints `done: 0 scored`
     and exits 0, which reads like success while every candidate stays unscored.
   - **One lane per pass, driven by `bash tools/chain.sh <stamp> <Lane> …`.** Per lane it copies
     the pool aside, harvests, unions old+new, runs `tf_fetch.py` over the ids still without a
     tempo, then sleeps ~200 s; one popularity pass over every pool follows at the end. A
     ~65-artist roster is ~7–8 minutes of harvesting plus a few minutes of tempo, and four
     harvests back to back is what gets search 429-blocked mid-cycle — let the script carry the
     spacing instead of hand-sequencing it.
   - **Order the chain by what he actually plays first.** The lanes it cannot reach when the quota
     dies are the tail, so daily lanes (Haze, Deep, Drift) and anything with a booked occasion go
     ahead of the situational ones.
   - **`429 QUOTA_EXCEEDED` is Spotify's development-mode quota, not a rate limit.** Spotify counts
     it per **developer account** — requests through development-mode apps of one developer share
     quota buckets, separately from the rolling 30-second rate limit — and every call through
     `refresh_likes.execute()` lands in Composio's single app, so the allowance is shared with every
     other Composio user. Hence the shape of the failure: a block on a day you searched only a few
     hundred times, every endpoint refused at once (album walks included), no `Retry-After` because
     the connector strips it, and nothing clearing in 30 seconds.
   - **A personal developer app was ruled out by Soheil (2026-11-16): "really limited and not worth
     it".** He is right — dev mode caps at 5 authenticated users, its quota numbers are unpublished,
     and the endpoints that would replace trackify (audio features, recommendations, related artists)
     are closed to new apps. It buys a private bucket for the one call type we should not be
     spending on, so the answer is fewer searches (label walks), not a bigger bucket.
   - **Harvest on the audit's verdict, never on a widened roster.** `harvest.py` spends two searches
     per artist, so an 80-artist widening is 160 searches before a tempo pass starts. Harvest only
     the lane whose honest maximum from `pool_audit.py` is under its slot count; harvesting one
     already at 2.5× headroom spends the allowance the starved lane needed.
   - **A watcher must not spend the allowance it is waiting for.** Every blocked probe is still one
     metered search — every 30 minutes is ~48 a day. Poll hourly, and require several spaced
     successes (`quota_probe.py --need 3`) before a watcher may fire the harvest.
   - **Recount in-band, above-floor candidates per lane after the pass** — the pool that matters is
     the one with tempo *and* reach, not the raw harvest count.
2. **Cut a test version first**: `tools/build_lane.py <Lane> --tracks 5`. It writes the full
   ordered chain to `~/Music/spotify/lanes/<lane>.json` and fills only the head, so the
   approved opening can be grown later without re-chaining.
3. **On approval, extend the same chain**: `build_lane.py <Lane> --extend --tracks 12`. The
   first N tracks are identical to what he approved — extension adds a tail, it does not
   replace the opening.
4. **Growing a lane he has already edited** is `tools/append_lane.py <Lane> --tracks N`: it
   anchors on the tempo of the last *verified* track (walking backwards past unverified ones),
   keeps his order intact, and only appends. Never re-run `build_lane` over a lane he has
   touched unless he asked for a full replacement.
5. **Sync the registry after every fill or hand-edit.** A build records only the tracks it
   wrote, so anything he added himself stays unbanned and can come back in the next cycle.
   Re-read every lane's live contents into `_served.json` before building again —
   `python3 tools/registry_sync.py --apply` does exactly that, backing the file up first.

### A refresh may not overrule a register he has just confirmed (2026-11-21)

A full refresh is a legitimate instruction only while the lane's register is *unsettled*. When he has
called the current set good in the last few days, the next refresh is not turnover — it is a
re-audition of a settled sound, judged against a set he already loves, and it usually loses.

Measured on Deep: the 11-18 "character" cut drew **39 plays in 63 hours, all ten records played, five
of them 4–6×**, and he called it *"really great"* at 11:27. A no-holds full refresh landed at 11:45;
by 15:46 it had **4 plays in one hour** (slots 0-1-2 and one replay of slot 0) and the verdict was
*"absolute trash"*. The register arithmetic was unchanged — median energy 0.58 → 0.56, 9/10 → 8/11
inside 0.45–0.72, valence 0.32 → 0.23 — so **no gate can catch this**: the old set was warm and
song-shaped (Peia's chant, Saiz hypnosis, Böhmer, Hraach's cello, Schwarz's classical-club Melody,
Monkey Safari vocals), the replacement was cold and restrained (two Recondite dread records,
Gerber/Dixon, Wiedemann arps) — back toward the quiet-luxury reading he had rejected four days earlier.

So before running a full refresh: if the confirm is recent, the cycle keeps the **sound** and replaces the
**records** — the register is the constraint, not the pick list. **A refresh is never a revert** (his ruling,
2026-11-21 15:50: *"refresh always means new material"*). A bad refresh is answered by a fresh cut inside the
confirmed register, never by restoring the previous set: the old plan file is evidence of what the register
sounds like, not an answer key. Restoring is legal only when he asks to go back by name (`plans/deep-revert-*`).

1. Copy `plans/<lane>-<old date>.json` into a revert plan (`refresh` omitted, rationale states it is a
   restore and quotes the play record on both sides).
2. Un-ban the restored ids from `lanes/_served.json` (back it up) and add the ids just retired —
   `webplayer_lane.record_served` does both in one call.
3. Write it with the web player while the connector is down (`tools/webplayer_lane.py`, procedure in
   `web-player-rebuild.md`), verify position-by-position from the live DOM, then update `taste.db`
   `lanes` by hand — `store.py sync` needs the API.

**A full refresh also erases the lane's play attribution.** Removed ids drop out of lane membership, so
`environment_profile.py` reports the lane as nearly unplayed (Deep read "4 plays" after a refresh that
followed 39) and every older play of those records falls into "no lane". Read a post-refresh lane's
play count as *since the refresh*, never as the lane's record.

**The restore procedure (only when he asks to go back).** Copy the previous cycle's plan into a revert plan
(`refresh` omitted, rationale quoting the play record on both sides), keep its ids in the lane's ban list so
they stay out of new designs, and write it with the web player while the connector is down. That is what
produced `plans/deep-revert-20261121.json` — kept as the worked example, not as a default.

## When a lane's pool is exhausted (measured on Deep, 2026-11-18)

After ~6 full replacements in eight days a lane's own harvest file stops yielding: Deep measured
26 legal candidates / honest max ~6 tracks, with one served registry of 1,948 ids behind it. Three
moves recovered a 9-track cycle, in this order of cost:

1. **Union every lane's harvest file into the starved lane's pool before concluding anything.**
   Legality is `id in lanes/<lane>_harvest.txt` + a roster-token match, so a Deep-roster record found
   by Haze's harvest is legal for Deep but invisible to `pool_windows.py`. Union took Deep 883 →
   8,270 ids and honest max 6 → 8, at zero quota. Back the old pool up first (`backups/`).
2. **Widen the roster with `grounds.py <Lane> --top N`, then harvest only the new names ad-hoc**
   (`harvest.py --artists "A,B,..."`), never the whole roster again. On Deep the twelve new names
   verified tempo at 67/101 (66%) while the exhausted roster's fresh harvest verified 24/269 (9%) —
   trackify's coverage collapses on deep cuts, not on catalogue an artist's followers actually play.
   Roster growth is the lever that also raises *verification rate*, so a thin pool reads as a
   discovery problem before it reads as a taste problem.
3. **Then re-run `pool_windows.py` and regenerate the brief.** Editing `lanes.json` without
   regenerating the brief ships a designer a table from the old pool (the brief embeds the pool).

## When a lane is *unrefreshable* (Broken, 2026-11-18)

The failure this guards: a lane whose register rules and pool have become mutually exclusive, so every
design round returns a short plan that only *looks* like padding failure. Diagnose it with your own
exhaustive search before accepting any designer's "impossible", and report the number, not the verdict:

- `pool_windows.py`'s "honest max" counts windows only. It ignores the register band, the artist cap and
the energy-step rule, so it said Broken held ~10 tracks while **zero** chains of 8 satisfied
  `register_in_band_min`. Always re-run the search against the referee's real gates
  (`apply_plan.py` lines ~236-310: band + count, upper-median energy, loudness/preview, tail).
- Typical shape of the dead end: a hole in the in-band stock of one 2-BPM window (Broken had nothing
  in-band at 130-131, so the arc broke at 129.2 → 132.7 = 2.7 BPM against a 2.5 cap) combined with an
  artist cap that eats the island on the other side (Drexciya credited on six in-band records).
- **The fix is always new names, never a lower gate.** Widening with 18 electro names (grounds.py +
  `harvest.py --artists`) took Broken 42 → 53 legal candidates, the 130-131 window 3 → 8, and
  register-legal chains 0 → 6,144. Two rounds of names cost ~10 minutes; a gate change costs the
  owner's trust in the register he just ruled on.
- A re-walk of `artist_catalogue.py` is usually wasted work: check `set(catalogue_ids) - set(pool)`
  first (Broken's Nov-16 walk was 1,946/1,946 already in the pool). The real unmeasured stock is the
  pool ids with no tempo, and trackify's hit rate on those is ~2% (2 of 299) against 59-66% on names
  harvested fresh from grounds. Measure the new names, not the old tail.
- Soft records *below* the band can legalize a 13-track chain that is precisely the shape the owner
  rejected (Broken: the `0.25-0.33` soft half). Cap sub-band picks explicitly in the brief ("at most
  one, and say what it bought"), because the referee is happy to pass it.

### A hole in the window map is answered by a corridor, not a bridge

When the 2-BPM window map has a gap — a window holding fewer legal records than the minimum, or too few
to cross it inside the 2.5 BPM step — no full-band set exists. The temptation is to bridge the gap with
one legal-looking record from another world, and that bridge is the defect: it is the record he hears as
"this is not the lane", and no gate can see it.

- **Map the windows before briefing, then brief the corridor.** Print legal-candidate counts per 2-BPM
  window across the band and hand the designer the sub-band that carries the lane's material with an
  explicit "nothing below X / above Y". A band can hold two corridors of different worlds with a thin
  seam between them — one quiet and dub-flavoured, one dry and hard — and the honest set is built inside
  the one that is the lane, not climbed end to end through the seam.
- **`min_len` is a claim about the lane, and it can be lowered — once, with its reason written down.** A
  corridor that supports 8–9 honest tracks is a lane whose `min_len` was written for a deeper pool. Set
  it to what the corridor defends, add a dated `_min_len_note` in `lanes.json` naming the window that
  forced it and what would raise it again, back the file up first, and say it in the delivery. This is a
  lane-shape correction, not a gate waiver: the taste gates stay exactly as they are. It is still a
  parameter, so give it a ruling's cover — the measured reason plus the reverse condition.
- **Say which half of the lane survived.** A corridor set changes the character of the lane: a dry
  Detroit-techno corridor is not the electro lane, and naming that ("this is the machine-funk half;
  pure electro is exhausted in the pool") is what stops the next cycle re-deriving the same finding. A
  corridor that drops a lane's signature half is a lane that needs new names before it drops the caveat.

## The kept shell — AGREED 2026-11-18, RETIRED 2026-11-30

Soheil deleted both shells (`Velvet Hours` = Deep, `Cold Current` = Broken) a fortnight after agreeing
to them, and said why: *"i got rid of the 2 spotify playlists … i realized that i need new music everyday
and not much of a fan of relistening to records i have already listened to unless a good while has passed
on, like a month or so."* A favourites playlist is an instrument for relistening, so it was the wrong
instrument for a listener who does not relisten — he kept nothing in twelve days, and `keeps` stayed
empty. Do not propose another favourites shell, and do not describe the model as "kept-anchored".

What replaced it as the taste anchor: **likes** (`/me/tracks`, 12 new in the last week — the one signal
he emits without being asked), **dwell ÷ length** (played-through vs cut), and **position** (never read an
opener's play as a like). `keeps.py` still works and still honours `kept_playlist_id` if a shell ever
returns; the two pins were cleared, and `detect()` now ignores a pin whose playlist the account no longer
lists — a dead pin otherwise reads as an empty shell and quietly wipes that lane's keeps.

Why the mechanism was good when it existed, recorded so a future rebuild knows what it bought: every
other signal is inference — a play means the queue reached it, a skip is a guess at intent, reach is
other people's taste — and a playlist filled by hand is the owner pointing at a record. If he ever asks
for it back, the pinned-id + cover-art + inject-a-keep pipeline in "Naming and dressing a kept shell"
still applies.
- `design_brief.py` prints a **“What he has KEPT in this lane”** section with his kept profile (median
  tempo/energy/valence/reach/length) and three instructions: design around the keeps, say what each pick
  owes to one of them, and include at least one artist he has never had in the lane.

Cycle order becomes: `keeps.py` → `poll_plays.py` → `chain.sh` → `design_brief.py` → design → apply.

Two rules for the tooling: **Hermes never writes to a kept shell** (if a write seems needed, the answer
is a plan file), and detection is by name (`<Lane> kept`, or any of keep/kept/liked/loved/faves/favourites)
with `kept_playlist_id` in `lanes.json` as the pin when he renames one. A playlist is created by `refresh_likes.create_playlist(name, description)`
(201, id in the response; it passes the real Spotify user id, which is what the old 403 was about).
`COMPOSIO_PROXY_EXECUTE` 404s on `/tools/execute` and on the platform MCP server, so it is unreachable from scripts and from codex; it exists only as an agent-side tool on the Composio connector MCP. Raw-endpoint reads therefore stay an agent move, and playlist creation goes through `refresh_likes.create_playlist()`. Editing an existing playlist works through the connector: `SPOTIFY_CHANGE_PLAYLIST_DETAILS`,
`POST /playlists/{id}/items`, `DELETE` the same path.



## Lane shape lives in config, never in a constant (2026-11-18)

Three lanes' identities were rewritten in one day (Trip re-identified, Classical promoted, Haze and Drift
frozen) and every one of them was blocked by the referee encoding a *club set's* shape as a literal:

- `4 <= len(tracks) <= 20` rejected a 24-track recital before any lane rule was read. Now
  `min_tracks`/`max_tracks` per lane (defaults 4/20, Classical 20-40).
- The preview-loudness cut was pinned at **-14.8 LUFS**, which is the calibrated transcription of a
  **-10 dB** ceiling. A lane that declares -8 dB was therefore judged 3 dB stricter than its own rule:
  39 of 112 boleros passing instead of 66, salsa excluded wholesale. Derive it per lane:
  `max_loudness - 4.8` (offset 4.3 + 0.5 margin), identical to the old constant at -10 dB.
- A hardcoded unscored bridge cap (2) is meaningless where the canon predates streaming. It is already
  waived when the lane has no reach floor — check that before widening the cap.

Gates that should be switchable are: `register_band`/`register_in_band_min`/`register_median_max`/
`max_high_energy` (set `null` for a recital), `max_loudness: null` (classical masters run from -30 to
-10 dB and dynamic range is the point), and `no_tail_check: true` (a recital has no closer to defend).

**Two lane modes beyond rotation:**

- `frozen: true` — the owner says a lane works but needs more life before it is touched (Haze, Drift).
  The referee refuses any plan for it unless the plan carries `"unfreeze": true`. A refresh retires
  records forever; freezing is how that cost is deferred rather than paid by accident.
- `grow_only: true` — the recital appends, it never rotates (Classical). The plan is the *complete*
target set; every record already live must still be in it or the plan is rejected, so an extension can
  never become a refresh in disguise. Pair it with `min_tracks`/`max_tracks` and no register machinery.

Both guards were proven by feeding them a legal plan that should fail (a Haze plan, a Classical plan
dropping one record) and watching the referee reject it — the check exists only if it has been seen to fail.

## Pitfalls specific to full replacement

- **`_served.json` is append-only and permanent.** Adding a track to a lane is a one-way door:
  the next cycle excludes it, and `never_again` marks what he cut. Do not "clean" the registry
  to free material — harvest wider instead.
- **A thin pool is not a reason to shrink the lane quietly.** Say which lane came up short and
  why (unmeasurable releases, narrow whitelist) rather than shipping a five-track lane as if it
  were a full one.
- **`register_band` is compared on raw `energy`, not on `(energy+valence)/2`.** Reading it as a
  composite makes a legal plan look like 4/8 in band when the referee counts 8/8, and sends you off
  re-cutting a set that already passes. `register_in_band_min` is an absolute count (8), so any plan
  shorter than 8 tracks fails the rule outright — a lane whose pool cannot support 8 does not get a
  5-track cycle, it gets a widened roster.
- **A designer's "honest maximum" is a self-report like any other — re-derive it with your own
  longest-path search before accepting a short plan.** Deep's designer returned 8 tracks and argued
  the fall cap (0.10) walled the arc at 120 BPM; an exhaustive search over the same 36 candidates
  under the referee's real rules (step ≤2.5, rise ≤0.28, fall ≤0.10, window ≥4, ≤2 unscored, cap 2
  per credited name, band ≥8, median energy ≤0.55) found chains of 10-11. The parent's one legal
  insertion (a 394k record at #8, 0.96 BPM step, 0.026 rise) took the cycle from 8 to 9 tracks.
- **The referee counted one recording credited with a repeated name as two appearances.**
  `features_cache` carries credits like `"['Dominik Eulberg', 'Dominik Eulberg']"` (trackify doubles
  the name on some releases), so that artist hit the two-track cap on a single track and the referee
  refused a legal 9th pick. `apply_plan.py` now dedupes identical names within one credit; the cap is
  about how many *records* a name carries. Same normalisation is needed in any hand count.
- **A pool that can only be refreshed by repeating one record is a structural fact, not a design
  slip.** Broken's only legal 10 played `At Les` and `At Les (Christian Smith's Hypnotica Remix)` in
  one set: the 126-127 window held exactly one in-band record under energy 0.52 that was neither live
  nor sub-0.35, and dropping it pushed the upper-median energy past the 0.58 ceiling. Say it in the
  reply as a choice with its alternative (a 9-track set starting at the band floor), never as a
  detail buried in `notes`.
- **The tail rule's arithmetic decides borderline cases.** `cut = 0.6 * len`, tail = positions above
  the cut, and both sides take the *upper* median; a 10-track plan is therefore judged on positions
  7-10 against 1-6. Swapping one tail record can flip a plan from 0.81 to 0.65 without touching energy,
  which is why a substitution that looks harmless on tempo can fail.
- **Signal is filled by stratification, not by tempo-sorting.** Sorting the leftovers and taking
  the first N gives one corner of the range; stride through the sorted list so the audition lane
  is a spread he can judge.

## Two gates the referee did not have (2026-11-21)

A Deep refresh passed the referee twice over while breaking the lane's two most basic claims. Both are now
checks in `apply_plan.py`, and both were proven by feeding them the plan that had passed without them.

1. **Band membership, not just the step.** The referee checked `abs(bpm - prev) <= 2.5` between neighbours
   and never whether a record was inside the lane's own band. A set closing at **128.0 BPM in a lane that
   declares 118–127** passed clean, because the step from 126.0 to 128.0 is legal. Now every record is
   tested against `cfg_lane['bpm']` with a 0.5 BPM tolerance — enough for detector noise, not enough to
   smuggle in a different tempo (127.998 against a 127 ceiling is 128, not a rounding error).
2. **Full rotation is a standing rule, not a flag a plan declares.** Every lane carries
   `full_rotation: true` in `lanes.json`, and the referee reads the live playlist and fails any plan
   that keeps an id from the version standing now, whether or not the plan calls itself a refresh. A
   plan-declared flag was the first version of this and it is the wrong shape: a designer short of
   material simply omits it. Two guards, because the live read can fail: the referee also refuses a
   plan whose tracks carry `"held": true`, which is visible offline. Records from older versions may
   return after a rest; the newest version never does.

**A band that contradicts its own live set is wrong, not the set.** Adding the membership check
immediately rejected Broken at 126.021, because the band was written as 128–142 while the set he approved
opens on a 126.0 Detroit record. The fix was to correct the band to 126 (and record why in `_brief`), not
loosen the check: config describes the canon, it does not legislate it.

**The 82-row brief table is not the universe.** When a designer reports "nothing else fits", enumerate the
legal set yourself before believing it: never-served, reach floor, in band, in register. That query returned
**571** records where the brief listed 82, and five of them sat exactly on the seam the set needed. The
brief's pool is a curated view under the window rule; the universe is much wider, and an exhausted-pool
claim made from the table alone is the single most expensive kind of wrong.

## Naming and dressing a kept shell (2026-11-18)

The dedicated create tool 403ed only because the Composio placeholder `pg-test-…` was passed as `user_id`; with the real Spotify user id it returns 201 (`refresh_likes.create_playlist()`). `COMPOSIO_PROXY_EXECUTE` is not callable from the repo helper or from codex: it 404s on `/tools/execute` and on the platform MCP server, and exists only as a Hermes agent tool on the Composio connector MCP (`mcp__composio__COMPOSIO_PROXY_EXECUTE`) — so raw-endpoint reads stay an agent-side move, never a scripted one. Changing a playlist: `SPOTIFY_CHANGE_PLAYLIST_DETAILS` for name/description and the item tools for contents. **Cover art cannot be set through the connector, and the reason is a scope, not a payload shape.** Spotify's `PUT /playlists/{id}/images` takes `{"image": "<base64 jpeg>"}` as JSON — the proxy sends it fine — but the connected app's token lacks `ugc-image-upload`, so Spotify answers `403 Insufficient client scope`. (Measured 2026-12-09 through `tools/upload_cover_mcp.py`, which drives the connector MCP directly so the image never enters a model context. Watch the proxy's payload ceiling too: ~314 k base64 chars is rejected as "too large", 42 k goes through.) Until the Spotify connection is re-authorised with `ugc-image-upload`, a cover goes in by hand in the player — or the browser route, when the player loads:

1. `new_tab("https://open.spotify.com/playlist/<id>")` in the **local** browser (the agent-browser profile
   holds the login).
2. Click the button whose text is `Choose photo` — it mounts a `input[type=file]` that does not exist
   before the click.
3. `cdp('DOM.getDocument')` → `DOM.querySelector` for `input[type=file]` → `DOM.setFileInputFiles` with
   the absolute path. A `Save` button appears; click it.
4. Verify against the API, not the page: `SPOTIFY_GET_PLAYLIST_COVER_IMAGE` must show a **new** image id.
   The `<img>` on the page keeps the old URL after a successful save.

Spotify caps the artwork at 640 px (a 1400 px file is accepted and downscaled).

**Names are the owner's, ids are ours.** A shell named `Deep kept` is found by name; anything more
characterful (`Velvet Hours`, `Cold Current`) is only found by pinning `kept_playlist_id` in
`lanes.json`. Pin every shell whether or not the name matches — a rename he does later in the app must
not silently unhook the taste model.

**Prove the read path with a live keep, then remove it.** An empty shell renders no section, so the
first cycle looks identical whether the wiring works or not: insert one real track into `taste.db`
`keeps` (`lane, track_id, added_at, name, artists`), regenerate the brief, confirm `## What he has KEPT
in this lane` appears with that record and its profile line, then delete the row. The guard fires in
the same second, or the wiring is dead and nobody learns until he has added twenty records to a shell
nothing reads.

## Re-identifying a lane ("switch the mood")

**The identity lives in `lanes.json` `_brief`, not in `design_brief.py`'s `LANE_NOTE`.** The brief
prefers the config field when present, so a re-identification is a data edit and takes effect on the next
brief — the source file only keeps the historical notes (Trip's Colombian survey still sits there). An
identity written into the .py instead is a second source of truth that a later cycle will contradict.

Worked example — Trip, 2026-11-18, "trip hasnt found me yet, lean toward latina mafia vibe … secrecy and
high status like the environment pictured in the narcos series, while preserving quiet luxury and class":
49 names replaced wholesale (the Colombian cumbia survey out, bolero/ranchera torch, salsa dura, Cuban son
and a three-record modern edge in), `max_per_artist` 1, band 0.10-0.55, median ceiling 0.42, ceiling -8 dB,
sequenced by feel. The result is 12 records in 47 minutes that read as a room rather than a survey — and
the tell that it worked is that the opener is a bare voice, not the strongest groove.

A lane he says is *wrong* is usually wrong in its **roster**, not its tracklist. Track selection
cannot rescue a pool built from cheap names: a lane whose roster is half festival house will read
as festival house however carefully the twelve are chosen, and every cycle spent re-cutting it is
wasted. Before designing anything, read `lanes.json`'s artist list and ask which names contradict
the register he is asking for — that is the finding to report, not "the last plan was bad".

1. **Back up first**: `cp tools/lanes.json backups/lanes.before-<change>-<date>.json`. The old
   roster is the rollback, so nothing is deleted — it is replaced and restorable from one copy.
2. **Change the four things together, in one edit**: `bpm` band, `min_pop` floor, `artists`, and
   the identity note. A re-identification that changes the roster but leaves the band pointing at
   the old register produces a starved pool that looks like a taste problem.
3. **Patch `LANE_NOTE` in `tools/design_brief.py` in the same pass.** That hardcoded dict — not
   `lanes.json`'s `brief` field — is the sentence a designer trusts about what the lane is for.
   Leave it and every brief describes the lane you just retired, in the old register, while the
   pool underneath is new. Keep to the script's quoting style: one stray apostrophe inside a
   single-quoted string breaks the file, and the failure surfaces as a `SyntaxError` from whichever
   tool reads it next rather than at edit time. `design_brief.py` also defaults to `--to 8`; pass
   the lane's real slot count.
4. **Enrich before judging the pool.** `harvest.py` writes ids with no features and
   `popularity.py` scores only ids already in `features_cache.json`, so a fresh harvest always
   reads as starved: `python3 tools/tf_fetch.py lanes/<lane>_harvest.txt --pace 2.2 --workers 2`,
   then `python3 tools/popularity.py --ids-file lanes/<lane>_harvest.txt`, then `pool_audit.py`.
   A "starved" verdict taken before those two passes is a verdict about the cache, not about the
   register.
5. **A canon lane needs its own floor, and a floor cannot conjure tracks.** Measure the defining
   artists' best reach before lowering anything (dub techno lands at 40–110k just as trip techno
   did), set `min_pop` to sit just under the canon, and state the risk: low-reach records return
   less often, so the play log is the test. A lower floor only changes *which* candidates win —
   if the in-band pool is under ~1.5× the slots, widen the band or the roster instead, or the
   designer fills the gaps with elimination picks.
6. **Design, then re-verify the identity yourself.** The referee checks tempo, step, cap and
   floor; it has no opinion about whether the twelve names belong to the new lane. Read them as a
   set before applying and swap the one or two off-register picks from the pool by hand — a single
   swap, re-sorted by tempo, validates clean far more often than a re-brief.
7. **Archive the identity you are removing, not just the tracks.** Move the old roster into
   `lanes_retired.json` under a dated key that names the identity (`Trip (training trip, …)`) with
   `_retired` holding his reason in his words and `_roster` holding the artist list — the retired
   entry is what stops a later session from rebuilding what he asked to remove. The playlist id stays
   in `lanes.json`, because the lane is not retired, only its register.
8. **The sleeve is part of the identity.** Write a new generator for the new register instead of
   editing the old lane's script, keep the family frame, and re-check at 150 px before upload. A lane
   whose cover still shows the retired identity is a half-done re-identification.
9. **When the new register has no tempo grid** (a regional repertoire, a songbook, a national scene),
   the tempo pipeline does not apply: no `tf_fetch` pass, no reach floor, a hand-written brief, and a
   lane-specific applier. Full recipe: `lane-no-tempo.md`. The Classical lane is the other special case —
   curated by work and recording, half surviving each cycle, with its own brief/applier: `classical-lane.md`.
7. **Report the register, not the diff.** One line on the diagnosis (the names that made it read
cheap), one on the new world, one on what would make you reverse it. The old roster lives in the
backup, so the change is reversible on his word.

## Curation parameters are ruled, not asked

Never put a curation question to him — not a valence ceiling, not a track count, not where an energy
gate starts. Gather the measured evidence and hand it to an `opus` child; implement its ruling.

- The evidence pack is the parent's job and must be **measured**: live shapes read from the
  playlists, per-lane floors, gate-aware pool counts, session-depth data, and the previous cycle's
  plans (they encode the last judgement even when they were never applied).
- Ask for rulings on named parameters, one line each, each with the evidence for the value and what
  the opposite choice would have let in.
- A ruling that contradicts the hand-off's own premise is the valuable part. Re-measure before
  rejecting it, and never quietly implement a variant.
- The child writes the ruling document; the parent makes the config, tool and note edits from its
  checklist. Judgment is delegated, implementation never is.

## What is actually live, and what he actually heard

Both reads go wrong the same way: they answer from a cache instead of the artifact.

- **Live membership comes from the playlist.** `SPOTIFY_GET_PLAYLIST` nests tracks under
  `items.items[].track` (or `.item`); not `tracks.items`, not a bare list — a probe written for the
  wrong shape dies on `'str' object has no attribute 'get'`. A plan file is a proposal and `taste.db`
  is a cache of the last sync, so compare ids position by position against the plan before claiming
  a refresh shipped or did not, and before "refreshing" a set that is already live.
- **Dwell is measured from the gap before the stamp.** `played_at` records when a track *ended*, so
  `heard = (stamp_k − stamp_k−1) / length_k`. Uninterrupted plays read 0.77–0.90, cuts read ≲ 0.6;
  the naive `next_stamp − this_stamp` correlates with the *following* track's length and charges the
  ratio to the wrong record. Judge a lane on dwell ÷ length and session depth, never on raw play
  counts — the opener always plays, and an unplayed tail was unreached, not rejected. **A ratio above
  ~4 is a paused session, not a loop**: a 24-minute gap after a 4-minute record is the player stopped,
  so read it as unproven and say so, rather than as 6× dwell. Real replay evidence reads 1.3–2.7, and
  a record played two or three times across days is stronger evidence than any single ratio.
- **A zero in the middle is a skip; a zero at the end is a gap.** The two look identical in a raw
  count and mean opposite things. When slots 3–7 hold 0–2 plays while slots 8–10 hold 5–6, sessions
  went *past* those records: they are the strongest negative evidence in the file and the first
  candidates to rotate out. Tail zeros just mean the session ended before the set did. Compare clock
  positions rather than slot numbers when set length changes, so the comparison stays honest.
- **A previous session's note is evidence, not current state.** Pool counts, floors and "thin"
  verdicts were true when written; re-run `pool_audit.py` and `pool_windows.py` before quoting them.

### Quiet luxury is the standing register, not a per-lane mood

Soheil's instruction (2026-11-16): *"i want quality and music smooth on the ear"*, on **every** lane. Treat
it as a gate, not a taste note:

- **Integrated loudness is the objective test.** `loudness` (dBFS from trackify) is what the master actually
  is, and it cannot be argued with the way an energy score can. A lane that declares `max_loudness` fails any
  record above it; Trip's ceiling is −10 dB, which rejects the −4.8 dB cumbia stomp that opened the set and
  the −6.4 dB 90s rock anthem in the middle.
- **Energy is the second test.** A median above ~0.5 is a loud lane whatever the genre. Declare
  `register_band`, `register_in_band_min` and `register_median_max` per lane rather than trusting prose.
- **Bright valence is a smell, not a defect.** A Colombian bolero lane whose records score 0.92–0.96 valence
  is a party, not a lane; sorrow is seasoning and the number should stay under ~0.65 where the charter says so.
- When a lane's canon predates streaming and trackify cannot measure a record, that is a **measurement gap,
  not permission** — say how many picks are unmeasured and keep the majority measured, so the gate still bites.
  For a repertoire lane, measure the missing axis with `tools/preview_loudness.py` and cap how much of the set
  rests on it (calibration, its single failure mode and the margin rule: `lane-no-tempo.md`).

Trip's own charter says this already ("quiet luxury rather than a genre exercise… restraint and expense…
rejects bright pop toplines, diva vocals, party anthems"); the failure was that no gate enforced it, so the
referee passed a set with a 0.98-energy opener.

### A rule that lives in prose lives nowhere

Three times in one night the same defect appeared: a constraint was stated in a lane's charter, agreed in
discussion, and never enforced. A 0.98-energy party record, a −4.8 dB brickwalled closer, and two records
with **no loudness value at all** all shipped into sets the owner then rejected — each time because the
check only inspected numeric values and skipped the rest.

- **A missing measurement is a failure, not a pass.** If a lane declares a ceiling, a record without that
  number is illegal. The bug is always `if isinstance(x, (int, float)) and x > ceiling` — it silently
  accepts everything unmeasured.
- **Every tool that counts candidates must apply the same gate.** `pool_windows.legal()`, `design_brief.py`
  and `apply_plan.py` disagreed by 3.5× (102 vs 28 candidates on one lane), so a brief offered records the
  referee would refuse and the "honest maximum" was fiction. One predicate, three callers.
- **Lint the lane config, not only the plan.** `tools/gate_lint.py` fails when a lane lacks a ceiling, or
  when its pool cannot supply 2× its track count, or when it has neither and carries no signed exemption.
  Per-plan checks cannot see a lane whose gate was simply never written (Haze and Drift sat that way for
  weeks until it indicted them).

### Read the play data before redesigning

The same rejection text covered two different failures, and only the play counts separated them:

| pattern | meaning | response |
|---|---|---|
| plays run 1..k then stop dead | **register break at position k** — look at what that record jumps to in loudness/energy | fix the shape, keep the records he liked |
| every track exactly one play, no repeats | **wrong register throughout** — nothing earned a second listen | change the material, not the order |

Do not "fix the order" when the pattern is a play-through. Do not discard records he replayed when the
pattern is a mid-set stop — the first half is evidence of what works.

### Discover by label, not by artist name

Artist search is the metered bucket **and** the weakest signal: two queries per roster entry, results
ranked by Spotify's relevance, name collisions included. This music is catalogued by label, and label
walking is free — `tools/label_dig.py` reads MusicBrainz label release lists (~1 req/s, throttling with
503, not 429) and `tools/label_resolve.py` adds Deezer reach per track. Measured 2026-11-16 on Broken:
17 labels → 1239 releases, **zero Spotify calls**.

The lane's reach figure is Deezer `rank`, which also needs no Spotify call, so the reach floor can be
applied before anything is metered. Only the survivors are resolved: `tools/isrc_resolve.py` turns a
Deezer ISRC into a Spotify id with one `q=isrc:` search, caches it in `.state/isrc_map.json` and
appends the id to `lanes/<lane>_harvest.txt`, so `tf_fetch` → `popularity` → `pool_audit` are unchanged.
That is one metered call per record actually wanted, instead of ~2 per artist name.

`tools/label_chain.sh <Lane>` runs the whole sequence. **Measured yield, 2026-11-16, Broken:** 335
shortlisted (293 genuinely new), 35 resolved with 35 searches, toolable tempo for only **10 of 35**
(~29%), and **one** record surviving band + valence + register into the pool. The names coming through
are right (I-F, Underground Resistance, Drexciya, Aril Brikha, Gesloten Cirkel) — the wall is
measurement, not discovery.

Three limits found the hard way. **A label name is not an identifier**: MusicBrainz resolved "Bunker
Records" to a French children's label, so 40 nursery rhymes outranked the electro (and "Shipway" has
no match at all) — check the MBID by sampling its artists before trusting a walk. **Deezer's `bpm`
field exists but is empty in practice**, so tempo stays with trackify. **Deezer's busy signal is error
code 4, not 429**, and it costs seconds of backoff per call — a global ~8 req/s pacer made the walk
~3× faster than retrying. **MusicBrainz browse returns no artist credits unless you ask for them**:
`/ws/2/release?label=<mbid>` needs `&inc=artist-credits`, or `artist-credit` comes back as an empty
array and a label with dozens of releases walks to zero rows — a silent zero, not an error, which reads
exactly like a label with no catalogue.

**A label list is a roster, so it is ruled, not remembered.** The labels seeded into `label_dig.py`
from genre memory will include a few that belong to a different register (a melodic-house giant is not
a Deep label) and a few that resolve to the wrong entity entirely. Build the list from the labels the
pools you already play were actually released on, and treat additions the way roster additions are
treated: a curation parameter for the Opus ruling, evidenced by which labels the current records came
from.

**Filter the walk before spending a single resolution, and filter on the label's contents, not its
name.** A mis-resolved label and a novelty/compilation series both arrive ranked like hits, so drop
rows matching nursery, karaoke, tribute, cover-version and children's terms, and check a label's MBID
by sampling a page of its artists before walking it. Discovery and the filter are free; resolution is
metered, so every junk row in the batch is a search not spent on a record the lane could use.

**The walk's rows already carry reach — write it into the cache instead of looking it up again.**
`label_resolve` records Deezer `rank` per ISRC, so `.state/isrc_map.json` is a direct source for
`pop`: backfill `pop` / `pop_title` / `pop_artist` from it for any resolved id still unscored, rather
than running another `popularity.py` pass that has to re-match titles by fuzzy search and may return
nothing at all.

**Verify a cached reach against the recording, not the title alone.** Compare `pop_artist` and
`pop_title` with the selected track's credits. When the artist differs, find the exact Deezer release,
resolve the track from `api.deezer.com/album/<id>` and confirm its version, duration, and contributors
at `api.deezer.com/track/<id>` before reporting `rank`; a same-title hit can belong to someone else.
In a read-only design task, put the verified rank and Deezer id in the plan notes without editing the cache.

**Local BPM from the 30-second preview does not work yet.** A pure-Python spike (ffmpeg → 8 kHz mono,
100 fps energy envelope, onset first-difference, autocorrelation over 60–200 BPM) agreed with trackify
on **8 of 11 records (73%) octave-folded**, and several of those "hits" were half-time — a 120 reported
as 60 lands in Drift's band, not Deep's. Not gate-grade for a 2-BPM window. It would need octave
choice by lane band, a comb filter over 2–6 beat spans, and validation over 100+ records. Park it
unless tempo coverage is what is starving a lane.

### Gate-aware counting — a pool the referee will refuse is not a pool

Legality in `pool_audit.py`, `pool_windows.legal()` and `design_brief.py` must apply the lane's
`max_valence` alongside the roster and the reach floor. Counting candidates the aesthetic gate will
reject inflates the headroom and the honest maximum, and the shortfall reappears as elimination picks
at the bottom of the set. Unscored ids need the same treatment: an unscored pick otherwise skips both
the floor and the window check, which is how a record from a three-candidate window ships — cap
unscored bridges at two per plan and window-check them too.

An aesthetic exemption must be **bounded and loud**. "The opener may lift" became
`opener_lift_cap`: track 2 may exceed the climb limit only if it lands at energy ≤ 0.85, and the
referee prints a `WARN` instead of passing silently. Any gate that says "except here" needs its
boundary in `lanes.json` and a line in the referee's output.

### Register is not arc — gate the envelope, not just the step

`max_energy_jump` polices a climb; it says nothing about a set that vaults twice and falls back
(0.49, 0.61, 0.79, 0.62, 0.86, 0.76, 0.90, 0.93). A lane whose identity is *mid-band* needs the
envelope itself: `max_high_energy` (how many records may sit at `high_energy_above`),
`max_energy_fall` (a sawtooth is not an arc) and `no_compilation_mixes` (a radio/ABGT edit is a
festival rendering, not the long original). Judge a dip against the lane's own history before
gating it: Broken's sets dip 0.25–0.38 by design, Deep's never drop more than ~0.15.

Bound the **distribution**, not only the top: `register_band` (the lane's own middle), 
`register_in_band_min` (how many of the set must sit inside it) and `register_median_max` (the ceiling
on the middle value). A set can clear every step rule and still be a peak-time set — four records at
0.85+ is the symptom, a median above the lane's middle is the cause. Put all of them in `lanes.json`
and have `design_brief.py` print them into the brief: a gate the brief never mentions is a gate the
designer discovers by being rejected, and a wasted design round costs more than the sentence.

These bound the top and the middle; they do **not** buy contrast. A flat shelf (everything within a
0.55–0.73 window for ten records) passes every one of them and is still not an arc — say the low and
the high you want out loud ("one record at or below 0.52, one at or above 0.75, every step inside the
climb and descent limits") and hold the plan to that as a craft requirement, not a gate.

**Prove each new gate fails on the plan that motivated it** before trusting it — the rejected attempt
is the fixture. A gate that has never been seen to reject is decoration.

**The band is a membership test, not only a step limit.** The referee checked every adjacent tempo step
and never whether a record was *inside* the lane's declared `bpm` range, so a 128.0 BPM closer shipped
into a lane declaring 118–127 — the one gate a designer breaks without any arithmetic noticing. Check
membership per record with a 0.5 BPM tolerance (that is detector noise; 127.998 against a 127 ceiling is
a different tempo, not a measurement error), and print the band in the rejection so the designer learns
which number it crossed.

**When a membership gate turns on, reconcile the config against the canon — never the gate against
history.** The new check immediately indicted a live, approved lane: it declared 128–142 while the set
the owner had accepted opens at 126.0, and the genre's canon genuinely reaches that low. The band was
the stale artifact, so the fix was `bpm: [126, 142]` with the correction recorded in `_brief` — not a
wider tolerance that would have kept a wrong number alive. On the turn such a gate is added, measure
every lane's live span against its declared band (`min`/`max` of `eff_bpm` over live items) and treat a
record outside as evidence about the *band* first and the record second; a band narrower than the lane's
own accepted records describes an aspiration, and an aspiration enforced as a gate is how a working lane
gets rejected for being itself.

**Audit declared keys against read keys, and count every credited artist.** A knob in `lanes.json`
that the referee never reads is worse than no knob: it reads as enforced in the lane config and
silently is not. `max_per_artist: 1` sat in a lane for a whole cycle while the check hardcoded
"more than twice" *and* looked only at the first credited artist, so a duet credit could hide a
repeat and a one-per-artist lane had no cap at all. Read the lane's own number, count **every**
credited name (split lists and comma/ampersand strings), and prove it with a deliberately duplicated
artist — `PLAN REJECTED: artist "el búho" appears 2 times — the lane allows 1`.

**Scope every gate to the lane class it was written for.** A rule keyed on a property one lane class
lacks fires on all of them: the unscored-bridge cap (at most two picks without a reach figure) blocks
any lane declaring `min_pop: 0`, because every record there is unscored by construction — the lane
could not be planned at all until the check was conditioned on `floor > 0`. After adding a gate to the
referee, run the currently-applied plans of every other lane through `--dry` and read the output, not
just the target lane's.

### Craft rules no gate enforces — the parent owns them, not the designer

Numeric gates cover energy, valence, tempo and reach. The rules that decide whether a set sounds like
the lane are not numeric, and no referee will catch their violation:

- **A named singer in the credit is banned by name, whatever the valence.** A vocal-heavy record can
  sit at 0.04 valence and sail through every gate; the lane note bans the credit, not the brightness.
  Check the artist list of every pick yourself — `features_cache.json` records artists, not roles, so
  a designer reading titles cannot reliably tell a vocalist from a producer, and will say so in its
  report if it is honest ("I judged this from the artist names alone"). Two picks with singers in the
  credit passed a clean referee run in one cycle; the fix is the parent reading the credits.
- **Contrast and placement are craft, not gates.** A flat shelf and a peak spent on position 1 both
  pass every check. State the low, the high and where the peak belongs, then hold the plan to it.
- **A brand is a veto the numbers cannot outvote.** Both picks that had to be replaced by hand were
  numerically excellent: an orchestral cover of a club record (0.83 energy, 595k reach neighbour) and a
  tasteful remix of a festival-EDM act (0.74, 339k). Provenance is the gate — who the act is and what the
  version exists for — so read artist credits and the release's reason for existing before the energy
  column, and swap a brand pick even when every number clears.

### The pool runway is a first-class measurement

A full refresh bans every record it removes, so the pool is a *depleting* resource: the lane's best
records are exactly the ones a refresh spends. Before designing a refresh, count how many records
remain in the lane's own register **after** subtracting the current set — not just how many legal
candidates exist. When the answer is fewer than the target, the honest options are: ship the honest
maximum if it still runs as long as his sessions, or hold the lane and widen the roster first.
Refreshing a working set into a worse one is a loss even when every gate passes.

`tools/floor_deciles.py` derives the reach floor from the lane's own reach deciles (3rd decile,
rounded to 5k for a wide canon) instead of inheriting one from another canon.

### A harvest that aborts still writes its file

## When two register gates are mutually exclusive (Deep, 2026-11-21)

A pool can make two gates of one register unsatisfiable **together** while each is satisfiable alone.
Measured on Deep: 61 legal candidates, 17 in 0.45–0.72, only 6 of those scored, bridges capped at 2 —
so in-band ≥8 needs all 6 scored plus both bridges. Exhaustive search over tempo/artist/bridge/hot/fall:
`register_in_band_min: 8` alone → a 12-track plan exists (median 0.66); `register_median_max: 0.60`
alone → max 8 tracks with only 5 in band, the low slots filled by dread; **both → zero sets of any
length**. Run that three-way search before blaming the designer: if each gate alone admits a set and
together they admit none, the pool or the register is the constraint, and no amount of designing fixes it.

**The fix was the ceiling, not the floor.** The 0.60 median was written as a proxy for "not quiet-luxury
wallpaper", but the warm sub-0.60 records that once satisfied it (Mori Shej 0.585, Moments 0.524, Of
Muses 0.485, The Melody 0.491) are retired, so the ceiling could only be met by pulling below-band dread
(Recondite 0.29, YokoO 0.27–0.37, Stavroz 0.32) into the low slots — which is exactly the set he called
"absolute trash". It never discriminated anyway: the loved 11-18 set measured 0.58 and the rejected 11-21
set 0.56. Ruling (critic seat, evidence pack): **register_median_max 0.60 → 0.68**, in-band floor stays 8,
hot cap 2 @ 0.75 and fall 0.15 unchanged; quiet-luxury drift is held by the 0.45 band floor plus the band
top. Reverse if a 0.66–0.68 set reads as a treadmill, or if warm sub-0.60 records return to the pool.
Every ruling of this kind goes in the lane's `_register_note`, with its reverse condition.

### Widening the pool with no Spotify at all

When discovery is dead (Free account, search 403), two local levers still work and both were needed:
1. **Union every `lanes/*_harvest.txt` into the starved lane's** — legality is "id in the lane's harvest
   file + roster artist", so a Deep-roster record another lane found is legal for Deep (8,270 → 9,275).
2. **Measure the reach/loudness the union unlocks** — `preview_loudness.py --ids-file` (Deezer previews,
   no Spotify) filled 29 of 32 missing loudness values; the brief drops any candidate lacking loudness, so
   without this step the union shows up in `pool_windows` but not in the designer's pool.

Trackify is **not** a fallback for tempo on this material: it 200s the page but carries no tempo for deep
cuts (0 of 100 unmeasured Deep ids verified), so a missing tempo stays missing until Spotify search returns.

### The referee must implement the applier's waivers

`referee_local.py` rejected a plan on `max_track_minutes` while `apply_plan.py` accepts the same record
when `plan['length_notes'][id]` justifies it — the referee was stricter than the referee of record, so a
legal plan read `PLAN REJECTED`. Fixed: the referee now takes the identical `length_notes` waiver and
reports it as a WARN. When the two disagree on any gate, the applier is the one that defines the lane.

`harvest.py` overwrites `<lane>_harvest.txt` on the way out, including on the 4-consecutive-failure
abort path. A `chain.sh`-style `&&` sequence then skips the union and the pool silently shrinks (610
→ 159 ids on one 429). Always copy the pool aside first and union from the copy regardless of the
harvest's exit code.

### Verifying a plan against its brief (designer-side, offline)

Before a designer claims a plan is written, it checks the artifact against the brief — the two live
sections (what is in the lane now, the candidate pool) are parsed *separately*, and **ids are the
key, never titles**: a title match passes for the wrong recording more often than it fails.

- exact track count; every id present in the candidate table; no duplicate; none from the live table;
  every `held` false under full rotation.
- names and artist credits copied character for character; a reviewer reads the credit line.
- tempo compared as **text**, not as float: the brief prints two decimals precisely because the
  referee compares two-decimal values, and `124.0 == 124.00` in float while `"124.0" != "124.00"` in
  the file a human reads. `json.loads(..., parse_float=Decimal)` then `str(...)` catches a lost
  trailing zero that float equality cannot.
- vetoed renderings flagged by title, because the id carries no hint that the version is a radio edit.

This verifies the local artifact only. The referee (`apply_plan.py`) is the authority on what Spotify
will accept, and the parent runs it; a designer that skips its own read-back hands back a plan nobody
checked.
