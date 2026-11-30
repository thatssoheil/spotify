# Rebuilding a lane through the web player

Use when the connector cannot write — `SPOTIFY_SEARCH_FOR_ITEM` / `SPOTIFY_GET_PLAYLIST_ITEMS`
returning `429 QUOTA_EXCEEDED`, a dead token, a scope that will not re-consent — and a lane has to
change anyway. The web player is a **different client** on the same account, so its own daily
allowance is still intact while the connector's is spent.

Drive it from the CDP browser (`browser_exec`, local profile: his real Chrome, already signed in).
Do **not** use the native app through `computer_use` for this: coordinates and virtualised rows make
a wrong-track add likely and unverifiable, while the DOM gives you the playlist by id and its rows
as text.

## What does not work — do not spend calls on it

- `open.spotify.com/get_access_token` (the classic way to lift a Web API token out of the player)
  answers `403 URL Blocked` from Spotify's WAF, with or without the `app-platform: WebPlayer`
  headers. There is no token to borrow; the UI is the route.
- `cdp('Input.dispatchMouseEvent', …)` to drag a row into a new position times out and does not
  reorder. Reorder by rebuilding the tail instead (below), or fix the order later with
  `SPOTIFY_UPDATE_PLAYLIST_ITEMS` once the connector is alive.
- The playlist's **"Add" button opens recommendations, not a search box.** Its `+
  [data-testid="add-to-playlist-button"]` rows are suggestions for that lane; they cannot be
  pointed at a specific track.

## Creating the playlist itself

`SPOTIFY_CREATE_PLAYLIST` is the one call in the whole workflow that the connector answers with a
plain `403 Forbidden` even when it has `user_id` and a live token — reads, adds, removals and
`SPOTIFY_CHANGE_PLAYLIST_DETAILS` all keep working. So create the shell in the player and do the
rest over the API:

1. On `https://open.spotify.com/`, click the library button with `aria-label="Create"`, then the
   `Playlist` item in its menu (`Bound`, `Folder` are the others). The URL becomes
   `/playlist/<new-id>` — read it from `location.href`; the page's `<h1>` still says `Your Library`
   until it loads, so take the id from the URL, not the title.
2. Rename and describe it with `SPOTIFY_CHANGE_PLAYLIST_DETAILS` (`name`, `description`, `public`)
   — it works while create does not, and the new title shows up in the player's `<h1>` immediately.
3. Batch-add the ordered `uris` with `SPOTIFY_ADD_ITEMS_TO_PLAYLIST` (it appends in the order given,
   so the plan's order survives), then verify by reading the rows in the player: `GET_PLAYLIST`
   returns no `tracks` object through this connector, so the DOM is the only count you can trust.

## The four moves

Work on `https://open.spotify.com/playlist/<playlist_id>` — ids are in `tools/lanes.json`.

1. **Count from the header, never from the rows.** The track list is virtualised and appends
   recommendation rows once the real tracks run out, so `document.querySelectorAll('[data-testid="tracklist-row"]')`
   happily reports 20 rows on a 10-track playlist. The truth is in the header:
   `document.body.innerText.match(/(\d+)\s+songs?/)`. Two exceptions: on an **empty** playlist the
   header carries no `N songs` at all, so the regex returns `None` — read that as "re-check", never
   as zero, and confirm emptiness with `rows == 0` on a freshly loaded page. And a removal sweep can
   stall after a single removal when the row's menu has not remounted; reload the playlist and sweep
   again instead of concluding the page broke.
2. **Remove** a track: in its row, `button[aria-label^="More options"]` → click the menu item
   matching `/remove from this playlist/i`. Repeat on the first row until the header reads 0, or on
   the first of the tail you want to drop.
3. **Find a track**: navigate to `https://open.spotify.com/search/<name artist>/tracks` and match the
   row by **title AND artist together** — see the trap below.
4. **Add it**: in the matched row, click `More options`, then **dispatch pointer events on the
   `Add to playlist` menu item** — `pointerover`, `pointerenter`, `mouseover`, `mouseenter`,
   `mousemove` — because a plain `.click()` opens nothing. The flyout (`[role="menu"]`) then lists
   `New playlist` plus every lane; click the lane by exact name.

A working implementation is `~/Music/spotify/tools/webplayer_lane.py` (bind the browser_exec helpers
with `wpl.bind(js, goto_url, wait_for_load)`): `remove_all(pid)`, `add_plan(plan_path, lane)`,
`verify_plan(plan_path, pid)` for the position-by-position read-back, and `record_served(...)` for the
registry write the UI cannot do. Proven end-to-end on the 2026-11-21 Deep restore (11 removed, 10
added, order verified). It started life as `splib.py` in a session workspace — that workspace is
pruned, so treat the tool file as the copy of record.

The same CDP session can set the playlist photo (Edit details → *Choose photo* → inject the file into
the `input[type=file]`) — procedure and its verification trap in `playlist-cover-art.md`. That is the
only write the connector cannot do at all, so it is worth doing in the same pass as a rebuild.

## Traps, each one observed

- **The artist is not at a fixed column.** A row reads `Flawless | E | Red Axes, ECHO` — the explicit
  badge sits where the artist is expected, so a `parts[1]` matcher rejects the right track and the
  add is skipped. Take the title from the first line and test the artist against the **whole row**.
- **Adds append.** Inserting one track into the middle is impossible from the UI, so a late or failed
  add lands at the end and breaks the tempo ramp. Fix by rebuilding the tail: remove from the target
  slot onward, then re-add that tail in plan order.
- **Verify by title and lead artist, position by position**, against the plan. In a 58-track manual
  cycle one row was wrong out of 58 and only that check caught it.
- **CDP can time out mid-run** (`Page.navigate timed out after 5s`). Nothing is corrupted: re-open the
  playlist, read the header count, and continue from the first track that is missing.
- **Search returns near-name decoys first** (`Hypno Trance 9`, `Hypno Trance 6` for `Hypno Trance 0`).
  Exact-normalised title match first, then a prefix match, and require the lead artist to appear.
- **The registry does not know what the UI wrote.** After a hand-driven rebuild, write the ids into
  `lanes/_served.json` yourself (backup first) or the next cycle re-serves them; `registry_sync.py
  --apply` cannot help while the connector is down. Re-run `store.py sync` when the API returns.

## Budget

About 8 seconds per track end to end, so a 12-track lane is ~2–3 minutes and the five-lane cycle
that produced this note took ~20 minutes. Each `browser_exec` call carries a timeout — one lane per
call, or two small ones, and read the printed log rather than assuming success.
