# Restrategize curation — 2026-12-15

Diagnosis first, then industry practice, then the new pipeline. Nothing here
changes a live playlist until Soheil ratifies §5.

## 1. Why we hit a dead end (measured today)

The music is not scarce. `features_cache.json` holds **9,226** ids.
`pool_audit.py` (reach floor only) calls Deep "ok" (195 usable) and Broken
"ok" (299). The honest pools — after roster, rest window, tempo verification,
energy band, valence, loudness, window rule and length, per
`pool_windows.py` + `shutil` funnel below — are:

| Lane | Cache ids passing BPM+energy+pop (no roster/rest filter) | Legal pool (pool_windows) | Honest max | Needs |
|---|---|---|---|---|
| Deep | 386 @70k (301 unrested) | **58** (35 scored) | ~10 | 10 |
| Broken | 977 @30k | 103 | ~16 | 8 |
| Gilt | 431 @120k | **29** (19 scored) | **~6** | 10 |
| Trip | n/a (no floor) | candidates file only (244) | — | 12 |

Deep funnel (cache → legal): 9,226 → 1,654 in 118–127 BPM → 669 in energy
0.45–0.72 → 386 at ≥70k reach → roster + 10-day rest + valence/loudness/
window/length → **58 legal, 15 clean in-band, 4 of them ≤8 min**
(planner, 2026-12-15). At the brief's 120k prose floor only 3 are usable ≤8 min.
Gilt: 29 legal, honest max 6 vs 10 needed — permanently POOL SHORT.

Five structural causes, none of them "not enough music exists":

1. **Closed-world roster harvest.** `harvest.py` only searches artists already
   in `tools/lanes.json` (Deep 93, Broken 107, Gilt 31, Trip 20). When the
   roster is exhausted the lane is dry even though the genre is full. We
   already built the exits — `tools/grounds.py` (Deezer related-artists),
   `tools/label_dig.py` (MusicBrainz/Discogs label walks, zero Spotify calls),
   `tools/dig.py` (artist→album walks) — but they are one-off recovery tools,
   not the supply path. Harvest files are frozen in time: `deep_harvest.txt`
   Nov 21, `gilt_harvest.txt` 254 lines, `trip_candidates.txt` Dec 9.
2. **Conjunctive hard gates multiply to nothing.** Every gate is binary and
   must pass simultaneously: roster ∧ tempo-verified ∧ BPM band ∧ ≤2.5 BPM
   step ∧ energy band ∧ valence ceiling ∧ loudness ≤−8 ∧ reach floor ∧
   ≤8 min ∧ window ≥4 ∧ artist cap ∧ 10-day rest ∧ full rotation. Each gate
   alone is defensible; the conjunction is a near-empty set, and the deck's
   only move on failure is "leave unrotated" (stopping rule). Industry systems
   score and rank; they do not AND 15 predicates.
3. **Reach floor as a cliff, measured on a proxy.** Deezer `rank` is a
   stream-weighted popularity proxy, not quality. Deep's floor is incoherent:
   prose says 120k (`_brief`, `_floor_note` 2026-11-30), config `min_pop`
   says 70,000, `apply_plan.py` enforces 70k, the critic enforces 120k.
   Gilt's 120k floor on a glossy-tech-house canon is what makes it POOL SHORT
   forever. A floor should be a soft prior with bridges, not a veto.
4. **Rest window + full rotation burn the pool.** `repeat_days` 10 (Deep)
   with daily rotation means the lane needs ~10× its set size in fresh
   material per cycle-pair; served registry holds 176 Deep / 234 Broken /
   238 Trip ids resting. Daily full replacement is the most pool-hungry
   possible policy. Nobody else's system replaces 100% of a playlist daily.
5. **Single-source features, thin coverage.** Tempo/energy/valence come from
   Trackify scraping; only 5,705/9,226 ids have tempo, 5,390 have E/V.
   Unmeasured = unusable under hard gates, even when the record is right.
   Spotify killed Audio Features (Nov 2024) — the whole industry had to
   re-derive features; we are still gating on the scarcest source.

Plus today's operational blocker: the 08:00 deck hit its 3600s script
timeout after Deep's two rounds, so Broken/Trip never ran. One lane's
two rounds must not starve the rest of the day.

## 2. How the industry actually does it

### 2.1 Fetching vibe/feel (content understanding)

- **Spotify's own stack (3 layers):** collaborative filtering (user×track
  matrix — "people who played X looped Y"), content audio analysis, and NLP
  over web text about artists (reviews, blogs). Discover Weekly is
  candidates-from-neighbours → ranked by audio + cultural similarity →
  diversified. Saves weigh more than stream counts. Editorial playlists =
  human editors choose for mood/moment, personalization re-ranks per user.
- **Audio Features are dead upstream.** Spotify deprecated Audio Features /
  Analysis / Recommendations Nov 2024–Feb 2026. Replacements in 2026:
  self-hosted **Essentia** (open-source MIR: tempo, key, mood tags, danceability,
  loudness — runs on audio files/previews locally), **librosa** (Python DSP),
  or hosted APIs (MeloData, SoundStat) that re-derive equivalents.
  `tools/tf_fetch.py` (Trackify) is our current equivalent — keep it, but stop
  treating its absence as disqualification.
- **Embeddings are the modern vibe unit.** CLAP / CLaMP 3 / Music2Latent-style
  models embed audio *and text* into one space: "query by vibe" ("cold,
  expensive, no topline, minor-key roller") and music→music nearest neighbours
  without hand-set thresholds. Valence/arousal (circumplex model: pleasant↔
  unpleasant × calm↔excited) remains the interpretable layer on top.
  Essentia's mood/genre tags + a small embedding index over the 9,226-id
  cache would give us neighbour search we cannot do with E/V/BPM boxes.
- **Editorial practice:** define the occasion/moment first ("self-inquiry
  instrument", "sad adrenaline"), anchor records second, trim a candidate
  pool third, structure an arc fourth. Mood descriptors (upbeat/chill/
  melancholy/empowering) are the working vocabulary — not gate constants.

### 2.2 Placing tracks together (sequencing)

- **Energy arc, not uniform band.** DJ practice shapes a curve: open settled,
  plateau, one crest, comedown close. A set where every track is 0.45–0.72
  is legal and lifeless; the arc is the design. Our planner briefs already
  gesture at this ("settled close", "crest at penultimate") — it should be a
  first-class scored objective, not prose.
- **Harmonic compatibility (Camelot wheel):** same key → ±1 step → relative
  major/minor are the compatible moves; +2 steps raises tension deliberately.
  We already store `key`/`mode` (5,390 ids) but never sequence on it. Cheap
  win: prefer Camelot-compatible neighbours inside the BPM walk.
- **Transition cost = multi-feature distance:** ΔBPM, Δenergy, Δvalence,
  Δloudness, key compatibility, timbre distance (embedding cosine when
  available). Sequence by greedy/beam search minimising total cost subject
  to an arc template — exactly what DJ auto-mix tools do — instead of a
  hard ≤2.5 BPM / ≤0.28 energy cliff per step.
- **Diversity & fatigue controls:** cap per artist/label, penalise sonic
  near-duplicates (too-similar neighbours read as one long track), enforce
  span (min/median/max energy, valence range) as distribution targets.
- **Human-in-the-loop ranking:** every serious system generates a candidate
  pool ~10× set size, scores, then a human (or critic seat) picks for world/
  names. We do the reverse: gate to ~1×, then argue about leftovers.

## 3. The restrategy: gates → scores, roster → supply graph

Principle: **hard gates only for validity; everything taste-related becomes
a scored, weighted, reported tradeoff.** This is already our own 2026-11-23
discovery ruling ("music is all about the vibe, not hard constraints") —
Deep/Broken/Gilt were carved out of it on 2026-12-13 after discovery-mode
sets measured off-register. The fix is not to restore binary gates; it is to
make the advisory layer *quantitative* so off-register sets lose on score
instead of needing a veto.

### 3.1 Supply (fix the closed world)

1. **Labels-first harvest as the default supply path.** `label_dig.py`
   (MusicBrainz/Discogs, zero Spotify quota) per lane label list; resolve
   finalists to Spotify ids at 1 search each. Roster becomes a *seed*, not a
   boundary: `grounds.py` proposals enter a quarantine list, auto-measured,
   promoted on evidence.
2. **Neighbour expansion:** from each lane's kept/loved records, pull
   Deezer related-artists + Spotify-search neighbours into the cache
   (measured by `tf_fetch.py` + `popularity.py`), tagged `source=neighbour`
   until a human promotes the artist. This mirrors collaborative filtering
   with our own plays/likes as the user profile.
3. **Quota discipline:** Spotify search is the metered bucket (75/day cap,
   429 QUOTA_EXCEEDED). Supply work runs on Deezer/MusicBrainz/Discogs
   (free); Spotify calls reserved for resolve + read-back + writes.
   `quota_probe.py --need 3` gating stays.

### 3.2 Vibe measurement (fix the feature stack)

1. Keep Trackify (`tf_fetch.py`) as primary; add **Essentia on 30s previews**
   for ids Trackify misses and for extra descriptors (danceability, mood
   tags, spectral centroid/brightness, vocal presence) — `songsee` skill
   already does mel/chroma/MFCC locally. Unmeasured≠excluded; it becomes a
   scoring penalty + a measurement task, queued automatically.
2. **Lane centroid in feature space:** each lane = centroid + covariance over
   (energy, valence, danceability, loudness, tempo-eff, brightness) computed
   from *kept/played/liked* records (verdicts ledger), not from prose.
   Candidate score = Mahalanobis-ish distance to centroid. This is the
   content-based half of Spotify's stack, fit to Soheil's actual behaviour.
3. **Text-vibe embeddings (phase 2):** CLAP-style audio↔text embedding index
   over previews; lane brief becomes a text query vector. Only if phase 1
   proves insufficient — do not build ML infra before the scoring fix lands.

### 3.3 Scoring & selection (fix the conjunction)

Replace promote-if-all-gates-pass with a transparent weighted score per
candidate (weights per lane, versioned in `lanes.json`):

`score = w_vibe·centroid_distance + w_reach·log(pop) prior + w_artist·roster_affinity
       + w_fresh·recency − penalties(length over target, remix/edit, served-recency)`

Rules:
- **Validity hard gates only:** id exists & playable in market, no duplicates,
  not live in a full rotation, count bounds, compilation/radio renderings
  (owner veto). Everything else scores.
- **Reach becomes a prior, not a cliff:** `log(pop)` term + bridge allowance
  already exists (≤2 unscored). Set each lane's floor from its own canon's
  measured deciles (`floor_deciles.py` exists) — Deep's canon median at 70k
  config is honest; the 120k prose must either become config or be deleted.
  One source of truth, enforced by `apply_plan.py`.
- **Rest window becomes decay, not ban:** served-recency penalty decaying
  over `repeat_days`, so a loved record can return after 4 days at a score
  cost instead of being invisible for 10. Full rotation (zero live ids)
  stays — it is Soheil's explicit rule and cheap.
- **Pool target: ≥5× set size scored candidates before design starts.**
  Below that, the job's output is a harvest task, not a playlist. (Today's
  Deep: 58 legal/35 scored for 10 slots *before* band/length cliffs — the
  design fought over scraps.)

### 3.4 Sequencing (fix placement)

1. **Arc template per lane** (ordered energy targets, e.g. Deep:
   settle→plateau→slight rise→comedown; Broken: pressure→crest→one-step-under
   close). Score candidate *sets* by arc fit, then order by beam search
   minimising transition cost (ΔBPM + ΔE + ΔV + Δloudness + Camelot penalty).
2. Camelot compatibility as a cost term using stored key/mode; missing key =
   neutral cost + measurement task.
3. Critic seat judges the *arc + names* (world gate stays human-readable);
   mechanics (step cliffs, window rule ≥4) become reported costs the planner
   must justify, not refusals — except validity gates above.

### 3.5 Cadence & operations (fix starvation)

1. **Stop daily 100% replacement as the default.** Rotate on a lane cadence
   that matches supply: Deep/Gilt/Broken every 2–3 days with rest-decay
   scoring (§3.3) drains pools ~3× slower than daily+10d-ban. Keep
   `rotate_days` per lane honest in config.
2. **Per-lane timebox:** deck budget per lane (e.g. 25 min) so one lane's
   two rounds cannot consume the day; failures park as `.blocked` and the
   next lane starts. Fix the 3600s timeout starvation directly.
3. **Measure-first dashboard:** each morning's report shows per-lane scored
   pool size, honest max, and supply tasks queued — pool health is a
   first-class output, not a surprise BLOCK.

## 4. What stays (proven, keep)

- Verdicts ledger feedback loop (`lane_verdicts.py`: cuts/adds/reorders/dwell)
  — this is our best signal and the industry-standard "saves > streams" idea.
- Dwell/play-depth weighting (plays past halfway = strong signal).
- Read-back verification after every write; never-again for owner cuts.
- Memory-context rule (2026-12-13): direct commands ignore the 75/day cap
  (meter still counts, 429 cooldown binds); scheduled runs respect it.
- Deck shape (planner→builder→critic, deepseek seats) — keep the seats,
  change what they optimise: planner sets weights/arc, builder maximises
  score, critic judges world+arc, not gate arithmetic.

## 5. Decisions needed from Soheil

1. **Deep floor:** ratify 70k (config) or 120k (prose)? Recommendation: 70k
   as a *soft prior* with median-reach target ≥150k per set; delete the
   conflicting prose note either way.
2. **Cadence:** accept 2–3 day rotation with rest-decay instead of daily
   full replacement? Recommendation: yes for Deep/Gilt; Broken can stay
   daily (pool 103, honest 16).
3. **Gilt:** widen roster via labels/grounds first, or lower floor to canon
   deciles? Recommendation: both — harvest Innervisions/Defected-adjacent
   glossy catalogues, floor from measured canon.
4. **Essentia phase:** approve local preview analysis (needs preview fetch +
   essentia installed) as the unmeasured-id backfill, before any embedding
   work? Recommendation: yes, small and measurable.

## 6. Migration order (each step shippable alone)

1. **Config truth:** single floor source; per-lane timebox in `bin/deck.sh`.
   (Unblocks today.)
2. **Scoring v1:** centroid distance + log-reach + recency decay in
   `design_brief.py` output; `apply_plan.py` reports scores, validity gates
   only hard-fail. Deep/Broken/Gilt back on scored selection.
3. **Supply sprint:** `label_dig` + `grounds` per lane → measured quarantine
   → target ≥5× pools. Gilt first (worst starved).
4. **Sequencing v1:** arc templates + transition-cost beam search + Camelot
   cost in the builder path.
5. **Essentia backfill** for unmeasured ids; embeddings only if v1 scores
   still miss his ears.
