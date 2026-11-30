---
name: refresh-playlists
description: Use when refreshing all nine Spotify lanes in one cycle.
---

# Refresh every playlist — the nine-lane cycle

One run = every lane emptied and refilled with tracks that have never been in it. Eight steps,
one gate between each. No step skipped because the last cycle looked fine.

Tools: `~/.hermes/spotify/tools/`. Why the rules are what they are: the `spotify` skill and
`references/lane-engineering.md`. This file is the order of operations and its gates.

## Step 1 — pre-flight (all of it, ~10 min)

    cd ~/.hermes/spotify
    python3 tools/lane_report.py             # baseline: what is live right now
    python3 tools/store.py sync              # DB in step with the lanes
    ss -lntp | grep 10808                    # tempo + search both ride this proxy

    python3 - <<'PY'                         # search quota probe
    import sys, os; sys.path.insert(0, os.path.expanduser('~/.hermes/skills/media/spotify/scripts'))
    from refresh_likes import execute
    execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': 'Bicep Glue', 'type': ['track'], 'limit': 2})
    print('search OK')
    PY

    python3 tools/registry_sync.py --apply   # union live lane contents into the ban list

Tempo probe: one id through trackify must return `"tempo":<float>`. A tempo source that answers
empty prints `done: 0 verified` and exits 0 — count verifications, never exit codes.

Gate: baseline table printed · search not 429 · tempo probe non-zero · registry delta reported.

## Step 2 — harvest chain, all lanes, background (~2 h)

`bash tools/chain.sh <stamp>` — per lane, in order of need:
copy `lanes/<l>_harvest.txt` aside → `harvest.py <Lane>` → union old+new → `tf_fetch.py` on ids
without tempo → `sleep 200`. Popularity pass over every pool afterwards.
Lanes in one chain, never four harvests back to back.

Gate: every lane's `merged pool` line is larger than the pre-harvest copy; `done: N verified`
is non-zero per lane.

## Step 3 — headroom before anyone designs

Per lane: pool · fresh · tempo · in-band · pop≥120k · target · headroom.
Headroom = pop-scored in-band candidates ÷ target. Under ~2.5×, the lane either gets more
artists and a second harvest, or the target comes down. Never design against a thin pool.

Gate: a headroom number and a target for every lane, written down before Step 4.

## Step 4 — design round: one full-lane designer per lane

    python3 tools/design_brief.py <Lane> --to <target> --refresh --label full --lo <lo> --hi <hi>

`--refresh` means no holds: rule 1 is "pool ids only" and rule 1a is suspended, because a refresh
replaces every track. His clarification, in his words: *when i ask for refresh i want you to change
every track on the playlists, dont hold the old ones*.

Regenerate every brief *after* its harvest. One designer per lane, Sonnet, fresh context,
whole lane in one pass — blocks only when the pool is thin.

Each prompt carries, in these words:
- refresh: every track from the pool table, none from the current lane, not even the good ones
- no recency bias: "new" means new to this lane, never recently released
- the span to build: "from about 126 to about 140", not just the band
- the bridge budget: at most N unscored picks, only where a gap demands one, defended in `why`
- the tempo slots the neighbours occupy, so replacements stay legal
- the reach floor, and that `?` means unproven, not cheap
- cap two per lead artist across the whole plan
- the ids already claimed by other lanes
- write the plan, run `apply_plan.py <plan> --dry`, re-run until it prints OK

Gate: every plan exists and its own dry-run printed `OK <lane>: N tracks, lo -> hi BPM`.

## Step 5 — claim diff before any write

    python3 tools/check_batch.py --date <stamp> --keep Haze=4,Deep=4,Room=3,…

One script, four checks, exits 1 and refuses the batch: held counts against the brief, cross-lane
duplicate ids, the same recording under two ids (`(name.lower(), lead artist.lower())`), sub-floor
strangers, and the per-artist cap. It also writes `plans/_claimed_ids.json` on success.
`apply_plan.py` only bans what is already applied, so it cannot see the other seven plans — the
referee is the wrong place to dedupe.

Repair the lane with the weaker claim, slot by slot: the replacement must hold the same tempo
neighbours, so no seam moves. Send the repair back to the designer, never edit a plan by hand.

Gate: zero duplicate ids and zero duplicate (name, lead artist) across the batch.

## Step 6 — apply sequentially, referee only

    for L in …; do python3 tools/apply_plan.py plans/$L.json; sleep 3; done
    python3 tools/store.py sync

Nobody edits a plan by hand at this point and nobody edits `apply_plan.py`. A rejection goes
back to the designer once, with the rejection text.

Gate: `VERIFY -> N tracks, N/N playable` per lane, read back from Spotify.

## Step 7 — Signal from this cycle's leftovers

    python3 tools/signal_from_pools.py --tracks 12 --floor 150000

Verified orphans, one per artist, stratified across the range, reach-floored. Not a dump.

## Step 8 — report from live playlists, not from plans

    python3 tools/cycle_report.py --json plans/_report-<stamp>.json

Per lane: count, minutes, median reach, lowest reach, how many under the floor, artist count,
BPM span, and the release mix (≤2018 / 2019-23 / 2024+), which comes from `album.release_date` in
the playlist payload — no extra calls. The mix is how the blend rule gets checked against what
actually landed rather than against the plans.

Gate: the table, plus one line per lane that came back short and why.

## Failure modes this cycle produced

- Tempo source answering empty: 286 ids, `done: 0 verified`, exit 0. Count verifications.
- Popularity pointed at ids not yet in `features_cache.json`: `done: 0 scored`, exit 0.
- `harvest.py` rewrites the pool file: union with the copy taken before it ran.
- Parallel designers pick the same records: the referee only knows what is already applied.
- "Prefer reach, limit bridges" collapses a designer into the densest 1.6 BPM window: state the
  span, and if it still happens, hand it the scored candidate list and the arc you want.
- A lane whose own proven material is wiped has nothing left above the floor: widen its roster
  and re-harvest rather than shipping five tracks or thinning them.

## Done means

Every lane read back live, every row at or above the floor (or the residual named), Signal
rebuilt, `store.py sync` run, and the table produced from the playlists — not from the plans.
