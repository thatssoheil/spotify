# spotify

Seven curated playlists on one Spotify account, rebuilt daily from measured listening — and a
complete record of every decision that shaped them.

This is not a playlist dump. Each lane has a tempo band, an occasion and a rule set; a referee
decides what is due, what is resting and what may never come back; and every play, cut and
rejection is written to a diffable record. The rules the work obeys live in [`skill/`](skill/SKILL.md) —
that file is the method, this one is the map.

```
lanes 7 · catalogue 8,980 tracks · plays logged 1,405 · decisions recorded 222 files
```

## Contents

- [The lanes](#the-lanes)
- [How a day runs](#how-a-day-runs)
- [Quick start](#quick-start)
- [Repo map](#repo-map)
- [Data model](#data-model)
- [Operating it](#operating-it)
- [Troubleshooting](#troubleshooting)
- [Visibility and licence](#visibility-and-licence)

## The lanes

| Lane | Band (BPM) | Occasion |
|---|---|---|
| **Deep** | 118–127 | daily: warm rolling house; the flagship |
| **Haze** | 116–134 | daily: woozy leftfield, headphones |
| **Broken** | 126–142 | electro, cold and precise |
| **Drift** | 60–100 | ambient / downtempo, no drums to follow |
| **Gilt** | 120–130 | confident tech house / melodic techno, afternoon into evening |
| **Trip** | none | Colombian, in Spanish: bolero, vallenato, bullerengue + modern Bogotá |
| **Classical** | none | curated by work and recording, not by tempo |

`tools/lanes.json` is the only lane definition — rosters, tempo bands, reach floors, register
ceilings. A retired lane keeps its reason in `tools/lanes_retired.json`.

## How a day runs

```
06:40  daily_cycle.py    measure every lane from local play data, name what is DUE   0 API calls
       design round      a brief per block → a plan file in plans/                    0 API calls
       apply round       plan_sweep.py → apply_plan.py                                3 API calls
23:55  nightly.sh        export live state to data/, commit, push                     0 API calls
every 2h  poll_plays.py  append recently-played to taste.db (Spotify keeps only 50)  1 API call
```

Two rules are enforced by code, not by memory:

- **A re-cut replaces every track in the lane.** The version live now is never kept.
- **A record rests about a month before it may return; a record you cut yourself never returns.**
  `tools/served.py` decides this from `lanes/_served.json`.

The design rounds are driven by an agent that reads `skill/` — that is where the method lives:
what a lane is, how a brief is written, which failure modes already cost a cycle. Without an
agent you can still measure, referee and export; the briefs are then yours to write by hand.

## Quick start

### 1. Prerequisites

| | Why |
|---|---|
| `git`, `python3` (3.9+), `curl` | everything here is stdlib Python — no requirements file |
| a Spotify account | the playlists land on it |
| a [Composio](https://composio.dev) account | the API gateway; Spotify is reached through it |
| a Spotify developer app | Composio has **no** managed Spotify OAuth — you bring your own client |
| *(optional)* Hermes | the agent that runs the design rounds and the two scheduled jobs |

### 2. Clone and install

```bash
git clone git@github.com:thatssoheil/spotify.git ~/Music/spotify
cd ~/Music/spotify
bin/install.sh     # rebuild taste.db from data/, link the skill, add the play poller
bin/doctor.sh      # 11 checks — proves the clone is wired correctly
```

`bin/install.sh` is safe to re-run. It skips anything already in place, and it never overwrites a
live `taste.db`. If the clone lives somewhere else, export `SPOTIFY_HOME=/path/to/clone` — every
tool resolves its root through `tools/paths.py`, so nothing hardcodes a home directory.

### 3. Create the Spotify developer app

1. <https://developer.spotify.com/dashboard> → **Create app**.
2. Under **Redirect URIs**, add both of Composio's callbacks:
   ```
   https://backend.composio.dev/api/v3/toolkits/auth/callback
   https://backend.composio.dev/api/v1/auth-apps/add
   ```
3. Copy the **Client ID** and **Client Secret**.

Do not use the Soloist integration the dashboard promotes — these tools need the standard app's
client credentials.

### 4. Wire up Composio

Composio splits into two surfaces, and only one of them can do this job:

| Surface | Host | Auth header | Use |
|---|---|---|---|
| **Developer Platform** | `backend.composio.dev/api/v3.1` | `x-api-key: ak_…` | **this project** |
| Connect | `connect.composio.dev` | `x-consumer-api-key: ck_…` | no scopes editor — not usable |

1. **Project + key.** In the Developer Platform, create a project and copy its API key (`ak_…`).
2. **Auth config.** Add a Spotify auth config using **your own** Client ID/Secret from step 3.
   A fresh custom config carries only the 7 playback scopes; this project needs 14. Add them in
   the Auth Configs UI, or `PATCH /api/v3.1/auth_configs/{id}` with `credentials.scopes`:

   ```
   user-library-read              user-library-modify        user-read-email
   user-read-private              user-read-recently-played  user-read-playback-state
   user-modify-playback-state     user-read-currently-playing
   playlist-read-private          playlist-read-collaborative
   playlist-modify-public         playlist-modify-private
   streaming                      app-remote-control
   ```

   *(This is the exact set the live auth config carries — check yours with
   `GET /api/v3.1/auth_configs?toolkit_slug=spotify`.)*
3. **Connect.** Run the OAuth flow for the auth config and authorise your Spotify account. The
   connected account must reach `ACTIVE`.
4. **Re-consent after any scope change.** Editing scopes does *not* upgrade a live token — call
   `POST /api/v3.1/connected_accounts/{id}/refresh`, open the returned `redirect_url`, and wait
   for `ACTIVE` again. **This rotates the connected-account id**; re-list the accounts rather
   than reusing the old one. Skip it and every call fails `403 Insufficient client scope`.

The scripts resolve the ACTIVE Spotify connection themselves (`skill/scripts/refresh_likes.py`
talks to the REST API directly), so there is no connection id to configure.

### 5. Credentials

```bash
cp config/spotify.env.example config/spotify.env    # gitignored
$EDITOR config/spotify.env                          # COMPOSIO_API_KEY=ak_…
```

`config/spotify.env` is read first; `~/.hermes/.env` is the fallback for an agent-managed setup.
**A key never goes in a tracked file** — this repo is public.

### 6. Verify, layer by layer

```bash
bin/doctor.sh                              # local wiring: root, config, data, skill, poller
python3 bin/snapshot.py --check            # data/ matches the live db
python3 tools/pool_windows.py Deep         # referee works offline (no API)
python3 skill/scripts/refresh_likes.py     # Composio: prints TOTAL LIKES and the diff
```

If the last one prints a total, the whole chain is live. A `403 Insufficient client scope` means
step 4's re-consent was skipped.

### 7. Scheduling

```bash
# the play poller — install.sh adds this one for you
5 */2 * * * /usr/bin/python3 $HOME/Music/spotify/tools/poll_plays.py >> $HOME/Music/spotify/plays.log 2>&1
```

The two agent-side jobs live in Hermes' scheduler, not in this repo:

| Job | When | What |
|---|---|---|
| `spotify-daily-lanes` | 06:40 daily | measure, write the report, run the design round |
| `spotify-nightly-record` | 23:55 daily | snapshot → commit → push; silent unless it fails |

`bin/install.sh` prints the exact lines to recreate them. Without Hermes, run
`tools/daily_cycle.py` and `bin/nightly.sh` from your own cron — they are plain scripts.

## Repo map

| Path | What it holds |
|---|---|
| `tools/` | the pipeline: measure, brief, referee, apply, harvest, covers |
| `skill/` | the ruleset, loaded by the agent as the `spotify` skill |
| `plans/` | every design brief and plan — the decision record |
| `reports/` | the daily pass, one file per day |
| `docs/` | taste profiles, cycle decisions, playbooks |
| `lanes/` | `_served.json` (live / resting / never), harvest pools, per-lane stacks |
| `data/` | full-state CSVs exported from `taste.db` — the diffable record |
| `covers/` | lane art (1400², uploaded through the web player) |
| `bin/` | `nightly.sh`, `sync.sh`, `snapshot.py`, `import.py`, `install.sh`, `doctor.sh` |

## Data model

`taste.db` (SQLite) is the live working store — tracks, features, plays, verdicts, lane
membership. It mutates every two hours, so it is **not** in git. `data/*.csv` carries the same
content as full-state snapshots, rewritten nightly:

- `git diff data/plays.csv` → exactly the plays that landed that day
- `data/lanes.csv` → lane membership; `data/verdicts.csv` → every keep / cut / never
- `data/_manifest.json` → row counts, no timestamp (a quiet night commits nothing)

`features_cache.json` (tempo, energy, valence, reach per track) is a cache — `bin/import.py`
rebuilds it from `data/features.csv`. `.state/preview_loudness.json` **is** tracked: it decides
referee cuts and costs 946 downloaded previews to re-measure, so a clone reproduces the decisions
instead of re-deriving them.

## Operating it

| Task | Command |
|---|---|
| Today's pass, no writes | `python3 tools/daily_cycle.py --dry` |
| Which lanes are due, and why | `python3 tools/daily_cycle.py --dry` |
| Commit and push now | `bin/sync.sh` |
| Add a lane | edit `tools/lanes.json`, then `python3 tools/build_lane.py <Lane>` |
| Retire a lane | move its block to `tools/lanes_retired.json` **with the reason** |
| Refresh the likes canon | `python3 skill/scripts/refresh_likes.py` |

A lane is never deleted quietly: the reason is part of the record, the same way a cut track keeps
its verdict.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `403 Insufficient client scope` | scopes edited after connecting | re-consent — step 4.4; the account id rotates |
| `422` on every call | connection stuck in `INITIATED` | finish the OAuth in the `redirect_url` |
| `400` on a tool call | `user_id` missing from the payload | direct execute needs both `user_id` and `connected_account_id` |
| Playlist write "succeeded", nothing changed | empty-string fields are ignored | use `\u200b` to clear a field, then read back |
| Only 50 items returned | the connector caps `limit` at 50 | paginate by `offset`; `tools/lane_report.py` does it |
| Plays missing from the log | Spotify exposes only the last 50 | keep the 2-hourly poller alive |
| `git status` dirty after a quiet night | a cache leaked into the tree | `git check-ignore -v <file>`; only `data/` belongs in a nightly commit |

## Visibility and licence

This repo is **public by choice**. The play log, the likes snapshot, the plans and the ruleset are
readable by anyone, and the nightly job adds a day at a time. There are no credentials, no
location, no contacts and nothing about work here — it is a record of taste. The one third-party
file is `guest_plays.json`: it holds the windows when someone else used the account, so those
listeners' plays are in the public record too.

Deliberately not tracked: `.state/` audio previews (946 files, ~441 MB), logs, dated local backups, cover
drafts, the live `taste.db`, `features_cache.json`. Git history replaces the backups, `data/`
replaces the sqlite, and everything else is regenerable.

**Licence: none granted.** This is a personal record published to be read — all rights reserved.
