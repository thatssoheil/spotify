# spotify

A framework for discovering and expanding a music taste — built on measured listening rather than
mood. It records what you actually play, models what a track is, decides what comes next, and keeps
every decision on the record, so the system can change without losing the reasoning behind it.

Playlists are the output, not the point. The point is a loop you can improve: observe → model →
decide → apply → record → expand. Everything here is either an input to that loop, an output of it,
or the memory that keeps it honest.

## Contents

- [What this is](#what-this-is)
- [The loop](#the-loop)
- [Collections](#collections)
- [The referee](#the-referee)
- [Quick start](#quick-start)
- [Repo map](#repo-map)
- [Data model](#data-model)
- [Operating it](#operating-it)
- [Troubleshooting](#troubleshooting)
- [Visibility and licence](#visibility-and-licence)

## What this is

Taste is behaviour, not genre. What you skip, what you replay, how long you stay, and when you
listen — that is measurable, and it moves over months. A playlist built from labels goes stale
silently; one built from measured behaviour can be argued with, because the evidence is in the repo.

Three commitments shape the design:

- **Measure before deciding.** Every verdict is derived from plays, dwell and track features — not
  from a genre tag.
- **Nothing is deleted.** A cut track, a rejected record, a retired collection keeps its reason.
  The record is the product; the playlists are a snapshot of it.
- **Change is expected.** The method is meant to be revised — gates relaxed, rules added,
  collections retired. That is safe only because the record shows what was believed when.

## The loop

| Stage | What it does | What it leaves behind |
|---|---|---|
| **observe** | poll recently-played into a local store, because the API exposes only a short tail | the play log — every play, with a timestamp |
| **model** | per-track features (tempo, energy, valence, reach) and per-collection dwell, repeats, skips | the feature cache and the measured state |
| **decide** | a referee names what is due, what is resting and what may not return; a brief is written per collection | a brief and a plan file — the reasoning, before the change |
| **apply** | the plan is written to the playlist, then read back and verified | the live playlist, and the ids that went live |
| **record** | the live state is exported to diffable text, committed, pushed | `data/*.csv` — a day is a diff |
| **expand** | the pool widens from the artists, labels and tempo neighbours you already keep | harvest pools, new candidates |

The schedule is configuration, not doctrine — today an 08:00 rotation on the collections that run
themselves, an on-demand design round on the rest, a 14:00 export and a two-hourly poll. The stages
are what matter; the timings move.

The design rounds are driven by an agent that reads `skill/` — that file is the method: what a
collection is, how a brief is written, which failure modes already cost a cycle. Without an agent
you can still measure, referee and export; the briefs are then yours to write.

## Collections

A collection — a *lane* in the code — is a playlist plus a definition in `tools/lanes.json`:

| Field | What it means |
|---|---|
| `brief` | the register in plain words: what belongs, what reads cheap, what to avoid |
| `artists` | the roster the pool starts from |
| `bpm`, `halve_above` | the tempo band, and where a doubled reading should be halved |
| `min_pop`, `min_len`, `max_per_artist`, `max_minutes` | the tolerances: reach floor, shortest record, repetition, set length |
| `rotate_days`, `full_rotation` | how often a collection is re-cut, and whether the newest version may survive |
| `frozen`, `discovery` | how much the rules are allowed to bind: a frozen collection is not touched, a discovery collection treats its gates as advice |

`tools/lanes.json` is the only definition. The roster today is whatever that file says — this
README deliberately does not list it, because the whole point is that it changes. A retired
collection keeps its reason in `tools/lanes_retired.json`; nothing is deleted quietly.

`tools/rotation.json` decides which collections curate themselves daily. Everything it does not
list is manual: measured and reported, never written to unattended.

## The referee

Two rules are enforced by code, never by memory:

- **A re-cut replaces the set.** The version live now is not carried into the next one — the ears
  should not hear the same record twice in a row.
- **A record rests before it returns, and a record you cut yourself never returns.** The rest
  window is per collection; `tools/served.py` decides it from `lanes/_served.json`, not from habit.

## Quick start

### 1. Prerequisites

| | Why |
|---|---|
| `git`, `python3` (3.9+), `curl` | everything here is stdlib Python — no requirements file |
| a Spotify account | the playlists land on it |
| a [Composio](https://composio.dev) account | the API gateway; Spotify is reached through it |
| a Spotify developer app | Composio has **no** managed Spotify OAuth — you bring your own client |
| *(optional)* Hermes | the agent that runs the design rounds and the scheduled jobs |

### 2. Clone and install

```bash
git clone git@github.com:thatssoheil/spotify.git ~/Music/spotify
cd ~/Music/spotify
bin/install.sh     # rebuild taste.db from data/, link the skill, add the play poller
bin/doctor.sh      # proves the clone is wired correctly
```

`bin/install.sh` is safe to re-run. It skips anything already in place and never overwrites a live
`taste.db`. If the clone lives somewhere else, export `SPOTIFY_HOME=/path/to/clone` — every tool
resolves its root through `tools/paths.py`, so nothing hardcodes a home directory.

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
   A fresh custom config carries only the playback scopes; this project needs library, playlist and
   history access on top. Add them in the Auth Configs UI, or `PATCH /api/v3.1/auth_configs/{id}`
   with `credentials.scopes`:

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
   for `ACTIVE` again. **This rotates the connected-account id**; re-list the accounts rather than
   reusing the old one. Skip it and every call fails `403 Insufficient client scope`.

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
python3 tools/pool_windows.py <Collection> # referee works offline (no API)
python3 skill/scripts/refresh_likes.py     # Composio: prints TOTAL LIKES and the diff
```

If the last one prints a total, the whole chain is live. A `403 Insufficient client scope` means
step 4's re-consent was skipped.

### 7. Scheduling

```bash
# the play poller — install.sh adds this one for you
5 */2 * * * /usr/bin/python3 $HOME/Music/spotify/tools/poll_plays.py >> $HOME/Music/spotify/plays.log 2>&1
```

Two jobs keep the repo alive on its own:

| when | what | how |
|---|---|---|
| 08:00 | rotate the collections in `tools/rotation.json` | `bin/rotate.sh` — the mechanical builder per collection, plus a designed set where no builder may choose |
| 14:00 | export, commit, push | `bin/nightly.sh` |

They live in the scheduler, not in this repo; `bin/install.sh` prints the lines to recreate them.
Without a scheduler, run `bin/rotate.sh` and `bin/nightly.sh` from your own cron — they are plain
scripts, and both stay silent when there is nothing to do.

**The rotation job runs the model-routing deck (Soheil, 2026-12-14).** The rotation job is pinned to `deepseek-v4.1-flash` on `opencode-go`
(model and provider set on the job, not inherited from the scheduler default) and holds the
`terminal` toolset only. It delegates nothing: its pre-agent script runs the planner → builder →
critic loop as isolated one-shots pinned by `tools/deck.json` (all three seats on `deepseek-v4.1-flash`
on `opencode-go`; the planner uses `max` because the company planner seat `gpt-6.2-sol` is fenced to
company work), looping until each DUE lane is CLEARed or the rounds run out. This is personal
curation, not task development: no company ticket gate, review tier or kanban rides along, and a set
the critic still blocks is left unrotated.

**A removal is feedback — and now the whole edit is (Soheil, 2026-12-06 / 2026-12-08).** Taking a
track out of a collection is the clearest statement the system gets, so `bin/rotate.sh` refreshes
the likes canon (1 call) and then reads the live playlists *before* it rotates (a full rotation
erases the evidence). `tools/lane_verdicts.py` turns that read into one ledger row per lane: a
vanished id is a permanent cut, an id he added is a +1 for the lane, a delivered id he liked is a
+1 for his taste (not lane proof), a reorder carries the arc, and a new like outside every set is a
discovery lead. The daily report names the pattern when the cuts share one. Why it works this way:
`skill/references/feedback-language.md`; the audit behind it: `docs/feedback-rework-20261208.md`.

## Repo map

| Path | What it holds |
|---|---|
| `tools/` | the pipeline: measure, brief, referee, apply, harvest, covers |
| `skill/` | the ruleset, loaded by the agent as the `spotify` skill |
| `plans/` | every design brief and plan — the decision record |
| `reports/` | the daily pass, one file per day |
| `feedback/` | the verdict ledger — one row per lane per day, every channel he used |
| `docs/` | taste profiles, cycle decisions, playbooks |
| `lanes/` | `_served.json` (live / resting / never), harvest pools, per-collection stacks |
| `data/` | full-state CSVs exported from `taste.db` — the diffable record |
| `covers/` | collection art |
| `bin/` | `rotate.py` + `rotate.sh` (the daily rotation), `nightly.sh`, `sync.sh`, `snapshot.py`, `import.py`, `install.sh`, `doctor.sh` |

## Data model

`taste.db` (SQLite) is the live working store — tracks, features, plays, verdicts, collection
membership. It mutates constantly, so it is **not** in git. `data/*.csv` carries the same content as
full-state snapshots, rewritten nightly:

- `git diff data/plays.csv` → exactly the plays that landed that day
- `data/lanes.csv` → collection membership; `data/verdicts.csv` → every keep / cut / never
- `data/_manifest.json` → row counts, no timestamp (a quiet night commits nothing)

`features_cache.json` (tempo, energy, valence, reach per track) is a cache — `bin/import.py`
rebuilds it from `data/features.csv`. `.state/preview_loudness.json` **is** tracked: it decides
referee cuts and costs a large batch of downloaded previews to re-measure, so a clone reproduces the
decisions instead of re-deriving them.

## Operating it

| Task | Command |
|---|---|
| What the 08:00 job would rotate | `bin/rotate.py` (zero API calls) |
| Rotate the daily collections now | `bin/rotate.sh` · `--dry` to see the sets first |
| Today's pass, no writes | `python3 tools/daily_cycle.py --dry` |
| What he did to the last set | `python3 tools/lane_verdicts.py --rotation` (1 call per lane) · `--dry` to look |
| Commit and push now | `bin/sync.sh` |
| Add a collection | a block in `tools/lanes.json`, then `python3 tools/build_lane.py <Name>` |
| Retire a collection | move its block to `tools/lanes_retired.json` **with the reason** |
| Loosen the gates | set `discovery: true` on the collection — every taste gate becomes advice |
| Refresh the likes canon | `python3 skill/scripts/refresh_likes.py` |

A collection is never deleted quietly: the reason is part of the record, the same way a cut track
keeps its verdict.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `403 Insufficient client scope` | scopes edited after connecting | re-consent — step 4.4; the account id rotates |
| `422` on every call | connection stuck in `INITIATED` | finish the OAuth in the `redirect_url` |
| `400` on a tool call | `user_id` missing from the payload | direct execute needs both `user_id` and `connected_account_id` |
| Playlist write "succeeded", nothing changed | empty-string fields are ignored | use `\u200b` to clear a field, then read back |
| Only 50 items returned | the connector caps `limit` at 50 | paginate by `offset`; `tools/lane_report.py` does it |
| Plays missing from the log | the API exposes only the last 50 | keep the poller alive |
| `git status` dirty after a quiet night | a cache leaked into the tree | `git check-ignore -v <file>`; only `data/` belongs in a nightly commit |

## Visibility and licence

This repo is **public by choice**. The play log, the likes snapshot, the plans and the ruleset are
readable by anyone, and the nightly job adds a day at a time. There are no credentials, no location,
no contacts and nothing about work here — it is a record of taste. The one third-party file is
`guest_plays.json`: it holds the windows when someone else used the account, so those listeners'
plays are in the public record too.

Deliberately not tracked: `.state/` audio previews, logs, dated local backups, cover drafts, the
live `taste.db`, `features_cache.json`. Git history replaces the backups, `data/` replaces the
sqlite, and everything else is regenerable.

**Licence: none granted.** This is a personal record published to be read — all rights reserved.
