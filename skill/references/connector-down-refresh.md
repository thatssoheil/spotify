# Refreshing a lane while the connector is down

Condition: every `SPOTIFY_*` call — reads, search and writes alike — answers
`Active premium subscription required for the owner of the app. When the subscription status
changes, it can take a few hours before requests are allowed again.` (observed 2026-11-21 15:00
local; the 15:00 `poll_plays.py` tick was the first casualty, the 14:30 tick was clean).
The web player on the same account keeps working, which is what makes a rebuild possible.

## The four pieces

1. **Judge locally, not through the API.** `python3 tools/referee_local.py <plan.json> --live <ids>`
is a mirror of `apply_plan.py` that reads only `features_cache.json`, `lanes.json`,
`lanes/_served.json`, `taste.db` and `.state/preview_loudness.json`. It enumerates EVERY breach
in one pass (the real referee stops at the first), verifies that each id's cached name matches the
plan's name, and holds `full_refresh` against the live set you hand it. Exit 2 = rejected.
   Always pass `--live` when Spotify calls are forbidden; omitting it tries the connector. Use the
   owner's supplied live snapshot if the local lane table is stale. Run the sweep separately so a
   referee rejection does not short-circuit it.
   On `allow_untempoed` lanes, the local referee still checks raw BPM and 2.5 BPM steps, and
   `plan_sweep.py` can crash on null BPM. Quote the actual outcomes and independently check the
   explicit gates against the closed pool without editing the validators or caches. Preserve missing
   held features as null; recover only corroborated metadata such as duration. Bound the full-set
   median across possible values and report the range required of the missing energy to verify both
   adjacent steps. These checks are not clearance to apply.
2. **Read the live lane from the DOM**, never from memory: playlist page → header
`/(\d+)\s+songs?/` for the count (the row list is virtualised and appends recommendation rows, so
a 10-song lane reports 20 rows) → `a[href^="/track/"]` per row for the ids. Those ids are the live
set for the refresh check and the registry delta.
3. **Write through the player** — `web-player-rebuild.md` (remove-all, search, add via pointer
events on the flyout). Confirmed again 2026-11-21, plus the three ways a rebuild silently writes the
wrong playlist:
   - **A click that writes is an async request.** Navigate away sooner than ~4 s after clicking the
     lane and the write is cancelled while the click still returns success: ten adds reported
     `added`, two landed, and the survivors were the last of each batch. `time.sleep(4)` after the
     lane click, then the next navigation.
   - **One Spotify tab only.** With two open, `js()` and `goto_url()` bind to different tabs: reads
     show the other tab and `count()` returns `None` while adds are working perfectly.
   - **`goto_url` lands elsewhere once the session has several tabs** — set `location.assign` in the
     current tab and verify the href moved (`nav()` in `splib.py`).
   On a track page `main [data-testid="more-button"]` (the first one) opens the menu, `Add to
   playlist` must be hovered with `pointerover/pointerenter/mouseover/mouseenter/mousemove`, and the
   flyout is the SECOND `[role="menu"]` whose entries are `New playlist` + every lane by exact name.
   Adding by track id (`/track/<id>`) beats searching by name: the search result for "Starlight
   Model 500" is six records deep and the pool id is the *Album Edit*, not the plain title. If the
   menu has no `Add to playlist` item, the page is not a track page — check `location.href`, do not
   retry the click.
   Verify by reopening the playlist and comparing **ids and order** against the plan; the header
   count alone will not catch a wrong version or a shuffled order.
4. **Hand-write the registry** — `lanes/_served.json` (back up first) with the ids read back from
the DOM, because a player write records nothing. `registry_sync.py --apply` and `store.py sync`
wait until the connector is alive.

## A designer saying "impossible" is a claim to test, not a verdict

Two designers on 2026-11-21 returned "no legal 10-track set exists, max 9" and wrote nothing.
An exhaustive DFS over `pool_windows.legal(lane)` (tempo steps ≤ 2.5, energy rise ≤ 0.30 / fall
≤ 0.15, ≤ 2 per artist token, ≤ 2 unscored, window rule, band membership) found a 13-track chain
with 8 in register in under a second. Enumerate before re-briefing, and hand the chain back as a
feasibility proof, not as a plan — the second designer then delivered a clean 10-track set.

## What actually blocks a Broken refresh (measured 2026-11-21)

The binding gate is the quiet register, not tempo or reach. In band 126–142 with the window rule,
reach ≥ 40k, valence ≤ 0.5, loudness ≤ −10 dB and energy < 0.75, only 21 records are legal and 12
of those sit in 0.35–0.68. The 130–132 corridor has exactly one legal bridge (C to the Power of X,
Drexciya, 130.7 — nothing else exists at 130.5–131.9), and the artist cap then holds Drexciya to
two, so the in-register records reachable in one legal sequence are **8 with Mothra and 7 without**.
Mothra (Leon Vynehall) is the record he named as the wrong register on 2026-11-16, so the lane's
own gate cannot be met without reinstating it: at `register_in_band_min: 8` and `min_len: 10` the
honest answer is "this pool cannot refresh today", not a padded set.

- Widening is the fix, and it needs the tempo source as much as the ids: an artist-page walk in
the player collected 175 previously uncached ids from eight un-mined roster names (Sync 24, Mikron,
Illektrolab, Fleck ESC, Volsoc, Boris Divider, Scape One) and `tf_fetch.py` verified **13 of 175**
(7%) — `data: null` across whole catalogues, exactly the collapse the skill warns about. Ids alone
prove nothing; save them (`lanes/broken_widen_20261121.json`) and re-run tempo the day trackify
answers again.
- A rejection he stated in words must land in `lanes.json` → `avoid`, and `avoid` now matches the
title as well as the credits (`design_brief.py`). Mothra was left out of the 11-18 cycle "because
Soheil named it", but the reason lived only in a plan's `notes`, so today's designer re-picked it
legitimately. Proof the check works: the brief's pool went 42 → 41 and the title vanished.
