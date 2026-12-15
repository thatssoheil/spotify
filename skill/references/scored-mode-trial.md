# Scored mode — the listening trial (2026-12-15)

Reference for the `spotify` skill. Charter of record: `plans/trial-charter-20261215.md`.

## What scored mode is

Deep, Broken and Gilt declare `"scoring_v1": {"mode": "scored", ...}` in
`tools/lanes.json`.

- `tools/apply_plan.py` and `skill/scripts/strict_check.py` **report** taste
  gates as `WARN` (reach floor, valence, loudness, register band/median,
  energy jump/fall, window density, artist cap, track length) and ship the
  plan. Only **validity** hard-fails: missing/duplicate ids, live holds (full
  rotation), served inside the 3-day floor, `never_again` (owner cuts),
  compilation/radio renderings, count bounds, frozen/grow-only, read-back.
- Reach is a log prior, not a cliff. `tools/centroid.py` scores candidates
  inside the legal pool: vibe-distance to the lane centroid (built from kept +
  positively-played records in `feedback/lane-verdicts.jsonl`), plus
  log10(reach) and served-recency decay. Floor is one number in config:
  Deep 70,000 (set-median target ≥150,000), Gilt 110,000, Broken 30,000.
- Rest window is a 3-day floor plus decay (`repeat_days` ceiling).

## Traps that cost a day

- **The ≥120k prose floor is retired.** It lived in Deep's `_brief`/`_floor_note`
  and in `references/lane-identity-and-worlds.md` while `min_pop` said 70,000.
  The referee enforced 70k and the critic enforced 120k — a passing plan was
  BLOCKed. Never re-introduce it; keep the critic's copy on scored wording.
- **A starved critic is not a BLOCK.** `bin/deck.sh` budgets each lane from
  `tools/deck.json` → `lanes.<L>.lane_budget_s` (Deep 2700s, Broken/Gilt 1800s,
  Trip 2400s, default 1800s) AND caps each seat as a slice of it (planner ≤45%,
  builder ≤30%, critic ≤40%, passed to `arm()` as its 4th arg). Without the
  seat caps the planner + builder eat the whole lane budget and the critic is
  killed mid-read, printing "critic arm returned no verdict". Read that line as
  "no verdict was produced", never as refusal: check the critique file's mtime
  (it may still hold an older round's CLEAR/BLOCK), clear it, and finish the
  lane by running the critic seat standalone (see below).
- **Diagnose which gate blocked before acting.** `apply_plan.py --dry` and
  `strict_check.py` are the referees of record; when the critic's quoted
  numbers disagree with them, the conflict is in prose config, not in the plan.

## Forced rounds, fix rounds, standalone seats

**Force a rotation of lanes that are not DUE.** `bin/rotate.sh` is still the
first command — it refreshes likes, runs like-leads and `lane_verdicts.py
--rotation`; a full rotation erases the evidence, so the scan must happen
before any build. With nothing DUE it prints `ROTATE: none` / `nothing to
rotate` and exits 0 having written the ledger rows. Then hand the lanes to the
deck, comma-separated, cap overridden:

```
SPOTIFY_CAP_OVERRIDE=1 bash bin/rotate.sh                       # scan only
SPOTIFY_CAP_OVERRIDE=1 DECK_FORCE=1 bash bin/deck.sh Broken,Gilt # build + apply
```

**"Rotate all" means all lanes that are not already fresh.** A lane at 0d of
its cadence was applied minutes ago: re-cutting it retires ids that have not
been heard (full rotation) and destroys the listening evidence the trial
exists to collect. Rotate the stale lanes, state which ones you left and why.

**Fix round after a critic BLOCK.** Read the BLOCK line: it names one slot,
what is wrong and the one change that clears it. Run the builder seat one-shot
with a brief that quotes the BLOCK verbatim, says change ONLY the flagged id,
leaves every other id and position untouched, re-runs the lane applier's
`--dry` and pastes its output — then run a fresh blind critic read (round 2)
that states what was changed and asks to confirm the fix plus that the other
ids and order are unchanged. Only on CLEAR does the applier run without
`--dry`.

**Standalone seat invocation** (same shape as `arm()` in `bin/deck.sh`; read
provider/model/effort from `tools/deck.json` → `model_policy.seats.<seat>`,
never hardcode a model):

```
SPOTIFY_CAP_OVERRIDE=1 timeout 900 ~/.local/bin/hermes chat --oneshot -Q \
  --yolo --accept-hooks --provider <provider> -m <critic model> \
  --reasoning max --source tool --query-file <brief.md> --in <repo>
```

The brief pastes the applier's `--dry` output verbatim, names the plan
artifact, the planner card (`plans/deck-plan-<date>.md`), the brief and the
last verdict row, and ends with the one-line contract: write
`plans/deck-critique-<date>.md` containing exactly `CLEAR` or `BLOCK: …`, then
reply with that same line. Run it in the background and check the file after.

## Verification ritual (unchanged, still required)

`apply_plan.py <plan> --dry` → `strict_check.py <plan>` → critic seat (max
effort, blind) writing `CLEAR` or `BLOCK:` to `plans/deck-critique-<date>.md`
→ only on CLEAR run `apply_plan.py <plan>` (no `--dry`) → read-back
`VERIFY -> N tracks, N/N playable` → `python3 bin/rotate.py` shows the lane
at 0d of its cadence.

## What counts as evidence

Not gate PASS, critic CLEAR or pool size. Only his listening: cuts, adds,
likes, reorders, dwell-graded plays over a ≥7-day window (≥3 scored sets per
lane), judged against the pre-registered success/failure shape in the charter.
