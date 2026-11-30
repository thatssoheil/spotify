# Spotify playlist discovery — strategy (recon 2026-10-12)

Goal: make Soheil's public playlists discoverable via Spotify search to people with his taste; keep curation/taste intact; metadata as the door.

## Recon findings (live API, 2026-10-12)
- His 6 flagship playlists (Undercurrent, Blacklight, Cardini, The Read, Otherside, Daybreak): ALL public, **0 followers**, empty descriptions → invisible except exact-name matches.
- Exact-name proof: search "undercurrent" (market DE) → his playlist ranks **#1**. Exact title match works instantly; followers not needed for exact phrases.
- Niche competition (search 'playlist' type, market DE):
  - "dark disco" → top = small personal lists (followers: 3, 500); nobody owns the term → WEDGE.
  - "cosmic disco" → only ~3 results total → WEDGE.
  - "deep melodic techno" → SEO lists + labels; long-tail ("underground melodic techno") = smaller curators → entry via long-tail.
  - "melodic house" head terms = 78k–208k follower machines (Anjunadeep, HMWL, Soave) → do NOT fight head terms.
- Artist-name searches ("Alarico") return playlists with the artist name IN THE TITLE (e.g. "Alarico, Yanamaste" by Angelo); description mentions did not visibly surface → titles are the lever; descriptions = secondary + human/algorithmic context.
- Market note: account country = NG (pollutes default search with Afrobeats); run rank checks with market=DE/US/UK.
- Competitor benchmark: "Dark Disco" top = ~500 followers → ranking #1–3 in dark disco achievable with tens of follows + solid metadata.

## The system (proposed)
1. Titles: brand + searchable tail (his approval required): e.g. `Undercurrent · underground deep melodic techno`; `Blacklight · dark disco & indie dance`; cosmic series `· cosmic disco / playful electronica`. Evocative name first (preserves brand + exact-name rank), keyword tail second (genre searchers).
2. Descriptions: keyword cluster + vibe line + **mix-sequenced USP** (BPM-matched, transition-ready — unique in this space) + artist names (featuring …) + cadence (updated monthly). Hermes drafts, Soheil edits.
3. Cover art: consistent per-series branding (Hermes designs, he uploads).
4. Cadence: keep the same playlist, refresh monthly (freshness signal); occasional "Vol." spin-offs.
5. Growth engine: featured small artists/labels get a heads-up → they share (their fans = the exact audience); communities (r/TheOverload, r/Techno, Discords); cross-links between series; clean "follow for monthly updates" line (competitors use emoji CTA spam — stay cleaner).
6. Measurement: weekly tracker (Hermes builds): rank per target keyword (market-clean) + follower counts per playlist; iterate metadata on data (A/B renames).

## Guardrails
- Never SEO-trash titles ("Melodic Techno 2026 TOP 30") — that kills the taste moat. Differentiation = genuine curation + mix-correct sequencing.
- Monetization reality: Spotify pays curators nothing; asset = attention → artist/label promo partnerships (taste-gated), brand collabs, events (phase 2).
- Personal/exploratory lists stay as-is; public series = curated extensions of his worlds.

## Status
- **Flagship #1 Undercurrent: LIVE & RANKING #1 (2026-10-12)**. Applied title `Undercurrent · underground deep melodic techno` + mix-sequenced USP description. Read-back verified live.
  - **Rank results**: jumped to **#1 for "deep melodic techno"** in DE, US, and GB (outranking Anjunadeep 78k followers), and #1 for "underground deep melodic techno", "underground melodic techno", "melodic techno underground".
  - **Weekly tracker**: script `scripts/track_playlist_ranks.py` (copied to `~/.hermes/scripts/track_playlist_ranks.py`) appends to `~/Music/spotify/rank_log.jsonl`. Scheduled via cronjob `4a2ebb24bf67` every Monday 10am (`deliver='all'`).
  - **Next up**: seam (Cardini) + dark disco (Blacklight) + cosmic flagships metadata passes.

## Rank tracker: live lanes only (2026-11-16)

The weekly tracker drifted out of sync with the lane set and reported a fake collapse. Two fixes, both in
`scripts/track_playlist_ranks.py`:

1. **TARGETS must list only lanes with a live shell.** It still carried Room, Peak, Sun and Signal after they
   were retired and their playlists deleted, so each run logged twelve null rank rows and a `followers: None`
   that reads exactly like a rank collapse. Ground truth for what exists: `COMPOSIO_PROXY_EXECUTE` →
   `GET /me/playlists` (path without `/v1`). 2026-11-16 it returned six playlists — Haze, Broken, Deep, Drift,
   Trip, Classical — so TARGETS is now Haze, Broken, Deep, Drift, Trip (`LIVE_TARGETS`), and Trip got its
   first reading: followers 0, bare name #1 in DE/US/GB, 'colombian bolero' out of top-10.
2. **The 404 test never fired.** The connector answers a dead id with `successful:false` and Spotify's error
   nested inside an `error` **string**, so the old `data.data.status_code == 404` check never matched and the
   `{"type": "gone"}` row was never written. It now matches `'404' in json.dumps(response)`, and the summary
   table skips `type: gone` rows (they carry `keyword: None` and crashed the printer once detection worked).

Live baseline to compare against: every lane #1 for its bare name in DE/US/GB, followers 0 across the board,
and only 'deep house' ranks beyond the name (Deep, #9). Everything else — 'leftfield electronica',
'electro breaks', 'ambient drone', genre phrases generally — sits outside the top 10, which is the normal
state for a one-word brand name, not a regression.

## When the lane's world is not in the pool — owner seeds and a from-scratch harvest (2026-11-29, Trip)

Soheil emptied Trip and seeded it with two records from a world the pool had never held, then said
"curate the lane to a full length playlist". What actually worked:

- **Read the live playlist first, diff it against `taste.db`.** His own additions are the seeds and they
  outrank every stored reading of the lane: two records he put there replace a lane identity written three
  weeks ago. Build around them; never rotate them out.
- **Public playlist reads are 403 on this token.** `SPOTIFY_SEARCH_FOR_ITEM type=playlist` answers happily
  and returns ids, but `SPOTIFY_GET_PLAYLIST_ITEMS` on somebody else's playlist is refused, so
  playlist-mining is not a discovery channel here — a tool that searches playlists can never read them.
- **Discovery that does work:** `tools/vibe_harvest.py --out lanes/<lane>_candidates.txt "Artist" …` — one
  metered search (`artist:"X"`, limit 10) per name, served/live excluded, output tab-separated with the seed
  artist. Ten artists yielded 49 candidates over 13 distinct credits: exactly the headroom a 12-track,
  one-per-artist lane needs.
- **Features come from `tools/tf_fetch.py` (free), not from Spotify.** Trackify has no row for the newest
  singles — a 2026 pop release answers `data:null` and that is not a broken pipeline. For those, measure the
  official 30-second preview (`ffmpeg -af ebur128=peak=true` gives integrated LUFS) and say the rest is
  unknown; never write an energy you did not read. Record it in `.state/preview_loudness.json` so the
  sweep's loudness check has a real number.
- **The register has to follow the owner, not the archive.** His four-track sample spanned energy 0.30–0.78
  and −14.7 to −4.3 dB, while the lane's stored band was 0.10–0.55 at ≤−8 dB — it would have excluded his
  own neighbours. Re-cut the band from his sample, keep the old reading under `_prior_reading_<date>`, and
  say so in the reply.


Note: `SKILL.md` is at 100,412 chars against a 100,000 limit, so `skill_manage` refuses every patch to this
skill until prose is moved out into references. Trim before the next edit.

