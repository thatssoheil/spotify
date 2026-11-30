# spotify

A curation project, not a playlist dump. Seven named lanes on one Spotify account,
rebuilt on a daily cadence from measured listening — and a record of every decision
that shaped them.

The rules the work obeys are in [`skill/`](skill/SKILL.md): what a lane is, how a
design round runs, the failure modes that already cost a cycle. This file is the map
of the repo; the skill is the method.

## The lanes

| Lane | Band (BPM) | Occasion |
|---|---|---|
| Deep | 118–127 | daily: warm rolling house; the flagship |
| Haze | 116–134 | daily: woozy leftfield, headphones |
| Broken | 126–142 | electro, cold and precise |
| Drift | 60–100 | ambient / downtempo, no drums to follow |
| Gilt | 120–130 | confident tech house / melodic techno, afternoon into evening |
| Trip | none | Colombian, in Spanish: bolero, vallenato, bullerengue + modern Bogotá |
| Classical | none | curated by work and recording |

Lane config — rosters, tempo bands, reach floors, register ceilings — is
`tools/lanes.json`. A lane that has been retired (with the reason) is in
`tools/lanes_retired.json`. Nothing else defines a lane.

## The daily loop

```
06:40  daily_cycle.py     measure every lane from local play data, name what is DUE   (0 API calls)
       design round       a brief per block -> a plan file in plans/                   (0 API calls)
       apply round        plan_sweep.py -> apply_plan.py                                (3 API calls)
23:55  nightly.sh         export the live state to data/, commit, push                 (0 API calls)
every 2h  poll_plays.py   append recently-played to taste.db (Spotify keeps only 50)
```

A re-cut replaces every track in the lane; the version live now is never kept. A
record rests about a month before it may return, and a record you cut yourself never
returns. Both are enforced by `tools/served.py`, not remembered.

## Layout

| Path | What it holds |
|---|---|
| `tools/` | the pipeline: measure, brief, referee, apply, harvest, covers |
| `skill/` | the ruleset, loaded by the agent as the `spotify` skill |
| `plans/` | every design brief and plan — the decision record |
| `reports/` | the daily pass, one file per day |
| `docs/` | taste profiles, cycle decisions, playbooks |
| `lanes/` | `_served.json` (what is live, what rests, what is cut), harvest pools |
| `data/` | full-state CSVs exported from `taste.db` — the diffable record |
| `covers/` | lane art |
| `bin/` | entry points: `nightly.sh`, `sync.sh`, `snapshot.py`, `import.py`, `install.sh`, `doctor.sh` |

## Data model

`taste.db` (SQLite) is the live working store — tracks, features, plays, verdicts,
lane membership. It mutates every two hours, so it is **not** in git. `data/*.csv`
carries the same content as full-state snapshots, overwritten nightly: `git diff` on
`data/plays.csv` is exactly the plays that landed that day, and `data/lanes.csv` is
the lane membership.

`features_cache.json` (tempo, energy, valence, reach per track) is likewise ignored
as a cache — `bin/import.py` rebuilds it from `data/features.csv`.

## Setting up elsewhere

```bash
git clone <remote> ~/Music/spotify && cd ~/Music/spotify
bin/install.sh          # rebuilds taste.db from data/, links the skill, adds the poller
bin/doctor.sh           # proves the clone is wired correctly
```

`SPOTIFY_HOME` overrides the root when the clone does not live at the default path;
every tool resolves it through `tools/paths.py`, so nothing hardcodes a home
directory. Credentials come from `config/spotify.env` (gitignored; see
`config/spotify.env.example`), falling back to `~/.hermes/.env`.

The agent-side jobs (`spotify-daily-lanes` at 06:40, the weekly discovery tracker)
live in Hermes' own scheduler, not in this repo — `bin/install.sh` prints the two
lines needed to recreate them.

## This repo is public

By choice (2026-11-30). The play log, the likes snapshot, the plans and the skill are readable by
anyone, and the nightly job adds a day at a time. There are no credentials, no location, no
contacts and nothing about work in here — it is a record of taste. The one third-party file is
`guest_plays.json`, which holds the windows when someone else used the account: those listeners'
plays are in the public record too.

## What is deliberately not tracked

`.state/` (946 audio previews, ~436 MB), logs, dated local backups, cover drafts,
the live `taste.db` and `features_cache.json`. Git history replaces the backups;
`data/` replaces the sqlite; everything else is regenerable.
