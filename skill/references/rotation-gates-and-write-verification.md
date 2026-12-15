# Rotation gates: floor conflicts, and proving a lane did or did not rotate

Depth notes for the daily rotation / deck report. Zero API calls for everything here.

## The reach floor is declared twice — read both before believing a BLOCK

Two artefacts govern a lane's reach floor and they can disagree:

| where | what it holds | who reads it |
|---|---|---|
| `tools/lanes.json` → `min_pop` | number the applier enforces | `apply_plan.py --dry`, `strict_check.py`, `lane_report.py`, `pool_audit.py`, `pool_windows.py`, `design_brief.py` |
| `lanes.json` → `_brief` / `_floor_note` prose | sentence like "reach >=120k" | the planner brief and the critic's read |

Failure shape: the config field was raised or left at an earlier figure while the prose was updated (or vice versa). A plan whose picks sit between the two numbers passes `apply_plan.py --dry` and `strict_check.py` at the config floor and is still BLOCKed by the critic quoting the prose floor; when the post-rest, in-band pool holds fewer records above the prose floor than the set needs, the lane stays unrotated for the day and the block reads as pool depth when it is really a mismatch.

Procedure when a critic reports a reach BLOCK:

1. Print `tools/lanes.json` `<Lane>.min_pop`, `<Lane>._floor_note` and the `reach` sentence inside `<Lane>._brief`.
2. Run the plan through both mechanical gates anyway (`tools/apply_plan.py <plan> --dry`, `skill/scripts/strict_check.py <plan>`). If they pass at the config floor, the disagreement is part of the finding, not a surprise.
3. Re-derive each pick's `pop` from `features_cache.json` (plans omit or mis-state reach).
4. Report the blocker as: prose floor figure vs config floor figure, which picks fall between them, and that the fix is a harvest or a ratified decision on which figure holds — never a silent edit of one side to match the other.

## Proving whether a lane rotated — local evidence, zero API calls

A real write leaves a trail in the repo; a stalled deck does not:

- `.state/api_calls.log` — look for a `UPDATE_PLAYLIST_ITEMS` row dated today (the connector write). Absence of any write row = nothing was applied.
- `lanes/_served.json` mtime — moves only when a lane's set changes; a timestamp from before the run proves the live sets are unchanged.
- `bin/rotate.py` (read-only due output) — a lane still printed DUE means the runner never saw it applied. The `ROTATE:`/`POOL SHORT:` lines are the quickest read of what is still owed.

Interpretation for the report:

- DUE lane + planner draft in `plans/` + no critic artifact + unchanged `_served.json` → the deck stopped mid-loop (e.g. the pre-agent script hit its timeout); say the loop stopped, do not call it a critic BLOCK.
- DUE lane + blocked artifact (`*.blocked`) + critic text naming a gate → a real BLOCK; quote the critic finding.
- DUE lane + `POOL SHORT` → the pool cannot fill the set; never padded by design.
