# Listening trial charter — restrategize scored curation (2026-12-15)

Approved by Soheil 2026-12-15: "we need to test this through listening for a
valid period of time, this is not a type of job you can just decide on, its
music and art and need to be seen if it sits well inside my ear."

This doc is the trial's contract. Code/config changes implement it; this
charter defines what counts as evidence.

## What changes for the trial (implemented 2026-12-15)

- **Scored mode** (`scoring_v1.mode="scored"` in tools/lanes.json) on Deep,
  Broken, Gilt: taste gates (reach floor, valence, loudness, register band/
  median, energy jump/fall, window density, artist cap, tail) are REPORTED
  with measured numbers in `apply_plan.py` + `strict_check.py`, never veto.
  Validity stays hard: duplicate/missing ids, live holds (full rotation),
  served <3d, never_again (owner cuts), compilation/radio renderings,
  count bounds, frozen/grow-only, read-back.
- **Rest decay:** served 3..repeat_days ago is eligible again in scored
  lanes (reported), instead of a hard ban for the full window.
- **Floors (single source = lanes.json min_pop):** Deep 70,000 (120k prose
  superseded; set-median target ≥150,000), Gilt 110,000 (d3 of measured
  canon; was 120,000), Broken 30,000 unchanged.
- **Cadence (rotate_days):** Deep 3, Gilt 3, Broken 2, Trip 1 (Trip is
  discovery/manual-pool, unchanged). A set stands long enough to be heard.
- **Centroid scoring** (`tools/centroid.py`): lane centre from kept +
  positively-played records in feedback/lane-verdicts.jsonl; candidates
  ranked by vibe-distance + log-reach prior + recency decay. Ranked within
  the legal (roster/no-banned) pool — the world gate stays upstream.
- **Deck timebox** (`bin/deck.sh`): LANE_BUDGET_S=1500 default per lane;
  a lane parks on expiry instead of starving later lanes.

## Trial window & evidence

- **Window:** first scored sets go live 2026-12-15/16; judge after
  **7 days of listening (≥2026-12-22)** or ~3 scored sets per lane,
  whichever is later. No verdict before then — one session is not evidence.
- **Evidence = his behaviour, as before:** cuts / adds / reorders / likes /
  graded plays with dwell (`lane_verdicts.py` ledger), plus his verbal
  verdicts in chat ("sits well / doesn't sit"). Dwell past halfway and
  loops/replays outrank opener plays (play-from-top bias).
- **Success shape (pre-registered, so we cannot move goalposts):**
  - Sets ship without pool-starvation BLOCKs (Deep reachable at 70k prior;
    Gilt fills 10 without padding).
  - Cut rate on scored sets ≤ cut rate on the last hard-gated sets
    (Deep 2026-12-13: 10/20 cut; Gilt: 1/10 cut) — or cuts shift to
    defensible reasons (one bad record, not a wrong register).
  - No register collapse: scored sets still measure inside the lane's
    energy/valence character (median E within ±0.08 of centroid-implied
    band) — score must not drift into generic house.
  - He keeps ≥1 scored record per lane unprompted (kept shell / like /
    looped play).
- **Failure shape:** sets ship but measure off-register or get emptied by
  halves again → scoring weights/centroid are wrong, not the trial design;
  retune weights once, retest one window, then decide.
- **Explicitly not evidence:** critic CLEAR, gate PASS, pool size. Those
  prove the machinery runs. Only listening proves curation.

## Guardrails during the trial

- Direct-command cap override (2026-12-13) still applies to manual rounds;
  scheduled deck still respects the 75/day cap and per-lane timebox.
- never_again (owner cuts) is never softened by scoring.
- If a scored set measurably violates the lane world (festival/compilation
  rendering, bright topline in Deep), the critic BLOCK stands — scoring
  lifts arithmetic gates, not taste vetoes on named bans.
- Rollback: remove `scoring_v1` from a lane + restore rotate_days = 1;
  referees return to hard gates with no other code change. Backups:
  /tmp/lanes-backup-20261215.json etc. (git history is the durable copy).

## Supply work queued during trial (does not gate first sets)

- Label walks (`label_dig.py`) + grounds proposals per lane → measured
  quarantine → target ≥5× set-size scored pools. Gilt first.
- Essentia preview backfill for unmeasured ids (3,500 cache ids lack tempo)
  only after first scored sets are live and being listened to.
