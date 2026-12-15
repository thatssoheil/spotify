#!/usr/bin/env bash
# Spotify deck driver — runs the planner -> builder -> critic loop for every DUE lane.
#
# Called by the 08:00 job (spotify-daily-rotation) AFTER bin/rotate.sh --measure
# has measured (its output is saved at plans/deck-measure-<date>.txt, which the
# planner reads). The deck is the default model-routing seat shape on
# opencode-go/deepseek-v4.1-flash for all three seats (Soheil, 2026-12-14); the
# company planner seat gpt-6.2-sol is fenced to company work, so the planner here
# also runs deepseek-v4.1-flash. Every seat pins its own model on the command line
# and no company seat is ever resolved. tools/deck.json is the map; this script
# reads it, never hardcodes ids twice. Seats run as isolated one-shots.
#
#   bin/deck.sh            run the loop for each DUE lane
#   bin/deck.sh Deep       run the loop for one lane (manual / forced rounds)
#
# Loop per lane, at most loop.max_rounds rounds (tools/deck.json), planner once:
#   planner -> plans/deck-plan-<date>.md       (judgement only, zero API calls)
#   builder -> DRY build only (designed lanes iterate applier refusals inside
#              the arm; mechanical lanes run the deterministic builder --dry)
#   critic  -> plans/deck-critique-<date>.md   (blind read of artifact + dry out)
#   CLEAR   -> builder APPLY arm (read-back confirms; clock stamps via writer)
#   BLOCK   -> next round: builder fixes only the flagged part, re-dries
#   rounds exhausted on a BLOCK -> lane left unrotated (dry artifact restored /
#              plan parked as .blocked), finding quoted in the report.
#
# Hard fences (unchanged): full rotation, never pad, one write per lane per day,
# manual lanes are measured never written, no git. The daily budget cap binds
# SCHEDULED runs only; a manually commanded round (DECK_FORCE=1) ignores it
# (Soheil, 2026-12-13: "always ignore the budget cap when i directly command you
# to rotate or update a playlist") — the meter still counts, only the ceiling
# lifts, and the 429 cooldown still binds either way.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

HERMES="${HERMES:-$HOME/.local/bin/hermes}"
TODAY="$(date +%Y%m%d)"
CAP_RULE="scheduled — respect .state/api_budget.json; at the cap, stop and quote it."
if [ "${DECK_FORCE:-0}" = "1" ]; then
  export SPOTIFY_CAP_OVERRIDE=1
  CAP_RULE="DIRECT COMMAND — the daily cap is IGNORED for this round (Soheil, 2026-12-13); keep counting calls, never stop for the cap, and say so in your report."
fi

cfg() { python3 -c "
import json,sys
d=json.load(open('tools/deck.json'))
k=sys.argv[1].split('.'); x=d
for p in k: x=x[p]
print(x if not isinstance(x,(dict,list)) else json.dumps(x))" "$1"; }

PROVIDER="$(cfg model_policy.provider)"
ROUND_MAX="$(cfg model_policy.loop.max_rounds)"
P_MODEL="$(cfg model_policy.seats.planner.model)";  P_EFF="$(cfg model_policy.seats.planner.reasoning_effort)"
B_MODEL="$(cfg model_policy.seats.builder.model)";  B_EFF="$(cfg model_policy.seats.builder.reasoning_effort)"
C_MODEL="$(cfg model_policy.seats.critic.model)";   C_EFF="$(cfg model_policy.seats.critic.reasoning_effort)"
MEASURE="plans/deck-measure-${TODAY}.txt"
# Per-lane wall-clock budget (2026-12-15 restrategize trial): one lane's two
# rounds must not starve the rest of the day — the 2026-12-15 08:00 run hit
# the 3600s job timeout after Deep alone (08:00-09:02) and Broken/Trip never
# ran. Each lane gets LANE_BUDGET_S seconds across all its arms; on expiry
# the lane parks (.blocked / untouched) and the loop moves on.
LANE_BUDGET_DEFAULT_S="${LANE_BUDGET_DEFAULT_S:-1800}"
LANE_BUDGET_S=0
LANE_DEADLINE=0

# One seat arm. $1=model $2=effort $3=brief-file. Final text on stdout; the
# session id rides stderr (log file kept for the usage join).
# Bounded by the per-lane deadline: an arm that would overrun the lane
# budget is killed at the deadline and returns failure, so the loop parks
# the lane and moves to the next DUE lane instead of eating the day.
arm() {
  local model="$1" effort="$2" brief="$3" seat_cap="${4:-0}"
  local now_left=$(( LANE_DEADLINE - $(date +%s) ))
  if [ "$now_left" -le 0 ]; then
    return 124
  fi
  # Seat caps (2026-12-15): planner+builder used to eat the whole lane budget and
  # the critic was killed mid-read ("critic arm returned no verdict") on both Deep
  # and Trip. Each seat now has a slice of the lane budget so the critic always
  # has room to finish its blind read.
  local tmo=$now_left
  if [ "$seat_cap" -gt 0 ] && [ "$seat_cap" -lt "$tmo" ]; then tmo=$seat_cap; fi
  if [ "$tmo" -gt 2400 ]; then tmo=2400; fi
  timeout "$tmo" "$HERMES" chat --oneshot -Q --yolo --accept-hooks \
    --provider "$PROVIDER" -m "$model" --reasoning "$effort" --source tool \
    --query-file "$brief" --in "$ROOT" 2>"/tmp/deck-$$.log"
}

lane_kind() { python3 -c "
import json,sys
deck=json.load(open('tools/deck.json'))['lanes'].get(sys.argv[1])
if deck and deck.get('kind'):
    print(deck['kind']); sys.exit(0)
c=json.load(open('tools/lanes.json')).get(sys.argv[1])
if not c: sys.exit('lane not in lanes.json')
print('designed' if (c.get('design') or c.get('allow_untempoed')) else 'mechanical')" "$1"; }

lane_field() { python3 -c "
import json,sys
d=json.load(open('tools/deck.json'))
print(d['lanes'][sys.argv[1]].get(sys.argv[2],''))" "$1" "$2"; }

lane_artifact() { python3 -c "
import json,sys,re
d=json.load(open('tools/deck.json'))
a=d['lanes'][sys.argv[1]].get('plan_artifact','') or ''
a=a.replace('<YYYYMMDD>', sys.argv[2]) if '<YYYYMMDD>' in a else a
a=re.split(r'\s*\(', a)[0].strip()   # the field carries a prose note after the path
print(a)" "$1" "$2"; }

lane_cmd() { python3 -c "
import json,sys
d=json.load(open('tools/deck.json'))
s=d['lanes'][sys.argv[1]].get(sys.argv[2],'') or ''
s=s.replace('<YYYYMMDD>', sys.argv[3])
# stored strings carry 'dry | apply' pairs joined by ' | '; pick the half asked for
print(s.split(' | ')[0] if sys.argv[4]=='dry' else (s.split(' | ')[-1] if ' | ' in s else s))" "$1" "$2" "$3" "$4"; }

DUE=""
if [ -n "${1:-}" ]; then
  DUE="$1"
else
  OUT="$(/usr/bin/python3 bin/rotate.py)"
  DUE="$(printf '%s\n' "$OUT" | sed -n 's/^ROTATE: //p')"
fi
case "$DUE" in
  ""|none) echo "deck: nothing due"; exit 0 ;;
esac

ANY_FAILED=0
IFS=',' read -ra LANES <<< "$DUE"
for LNAME in "${LANES[@]}"; do
  L="$(printf '%s' "$LNAME" | xargs)"
  [ -z "$L" ] && continue
  KIND="$(lane_kind "$L")" || { echo "deck: $L — $KIND, skipped"; ANY_FAILED=1; continue; }
  BUILDER="$(lane_field "$L" builder)"
  APPLIER="$(lane_field "$L" applier)"
  SRC="$(lane_field "$L" brief_source)"
  ART="$(lane_artifact "$L" "$TODAY")"
  [ -n "$ART" ] || ART="$(lane_artifact "$L" "$(date +%Y%m%d)")"
  APPLY_DRY="$(lane_cmd "$L" applier "$TODAY" dry)"
  APPLY_RUN="$(lane_cmd "$L" applier "$TODAY" apply)"
  PLAN="plans/deck-plan-${TODAY}.md"
  CRIT="plans/deck-critique-${TODAY}.md"
  LOWER="$(printf '%s' "$L" | tr '[:upper:]' '[:lower:]')"

  echo "== deck: $L ($KIND) =="

  # per-lane budget from deck.json (designed lanes need planner+builder+critic);
  # the 2026-12-15 11:00 Deep run starved its critic with a flat 1500s.
  if [ -z "${LANE_BUDGET_S:-}" ] || [ "${LANE_BUDGET_OVERRIDE:-0}" != "1" ]; then
    LANE_BUDGET_S="$(python3 -c "
import json
d = json.load(open('$ROOT/tools/deck.json'))
print(int((d.get('lanes', {}).get('$L', {}) or {}).get('lane_budget_s') or d.get('model_policy', {}).get('lane_budget_default_s') or 1800))" 2>/dev/null || echo 1800)"
  fi
  LANE_DEADLINE=$(( $(date +%s) + LANE_BUDGET_S ))
  # measured 2026-12-15: planner 10-16 min, builder 9-11 min, critic 5-8 min.
  # A 30% builder cap (540s at 1800s) killed both Broken and Gilt builders.
  # observed 2026-12-15: planner 10-16 min, builder 10-20+ min (Broken/Gilt hit
  # an 18-min cap), critic 5-8 min. Caps only bound an arm; LANE_DEADLINE is the
  # real total. Give the builder the room it actually uses.
  SEAT_CAP_P=$(( LANE_BUDGET_S * 30 / 100 ))
  SEAT_CAP_B=$(( LANE_BUDGET_S * 55 / 100 ))
  SEAT_CAP_C=$(( LANE_BUDGET_S * 35 / 100 ))
  echo "deck: $L — lane budget ${LANE_BUDGET_S}s (planner≤${SEAT_CAP_P}s builder≤${SEAT_CAP_B}s critic≤${SEAT_CAP_C}s)"

  # Snapshot the artifact so a BLOCK-exhausted lane can be left exactly as found
  # (a mechanical --dry overwrites lanes/<lane>.json; a designed plan is new).
  BACKUP=""
  if [ -n "$ART" ] && [ -f "$ART" ]; then
    BACKUP="/tmp/deck-backup-${LOWER}-${TODAY}.json"
    cp "$ART" "$BACKUP"
  fi

  # ---- planner (once; fix rounds reuse this plan, the critic card directs fixes) ----
  PBRIEF="$(mktemp /tmp/deck-planner-$$.XXXXXX.md)"
  FCLK="$(python3 -c "
import json,sys
c=json.load(open('tools/lanes.json'))[sys.argv[1]]
print(f\"min_len {c.get('min_len')} max_len {c.get('max_len')} rotate_days {c.get('rotate_days')} repeat_days {c.get('repeat_days')}\")" "$L")"
  if [ "$KIND" = "designed" ]; then
    BUILD_LINES="2. Author-direction for the builder (you still do not pick tracks): constraints the set must satisfy — register bans by name, candidate pool, arc (opener/closer), valence shape, one record per lead artist, nothing live. The builder authors the plan JSON at $ART (shape in tools/deck.json lanes.$L.builder); each track carries a \`why\` argued from the record, not tempo arithmetic."
  else
    BUILD_LINES="2. The builder is mechanical: \`$BUILDER\`. You do not pick tracks. State the builder constraints (set size within bounds, \`--tracks N\` only if a smaller set is the fix) and the checks the critic must hold the dry build to (band span, floor/ceilings, remix share, lengths)."
  fi
  cat > "$PBRIEF" <<EOF
# Planner seat — Spotify rotation ($L, round 1)

You are the PLANNER. Judgement only: you never design tracks, never write a
playlist, never spend a Spotify API call. Name the seat, never a model — the
map in tools/deck.json is authoritative.

Read, in the repo you are already in:
- today's measurement: $MEASURE (verdict scan + like-leads, zero-API reads already spent)
- feedback/lane-verdicts.jsonl + feedback/like-leads.jsonl (last rows, history)
- the lane brief: $SRC
- the lane config: $FCLK (tools/lanes.json $L)
- the lane's last delivered set: $ART from the previous cycle, else lanes/${LOWER}.json
- tools/deck.json lanes.$L (kind, builder, fix rule) and model_policy.loop

Write $PLAN containing:
1. The measured feedback pattern: what last round's cuts / adds / reorders share
   (position, energy vs the kept median, length, remix), each with the number
   behind it. No invented taste judgements.
2. The correction this set applies because of that pattern (energy profile,
   span, remix share, lengths) — or plainly that nothing changes.
$BUILD_LINES
3. Register bans by name and the arc (opener/closer) the set must hold.
4. Every value you chose that the lane brief did not ratify, flagged under a
   heading "Unratified choices:" — an unflagged choice ships as a decision.

Reply with exactly:
DECK_PLAN_OK $L <set size>
EOF
  POUT="$(arm "$P_MODEL" "$P_EFF" "$PBRIEF" "$SEAT_CAP_P")" || POUT=""
  rm -f "$PBRIEF"
  if ! printf '%s' "$POUT" | grep -q "DECK_PLAN_OK"; then
    echo "deck: $L — planner arm failed (no DECK_PLAN_OK); lane left alone"
    ANY_FAILED=1; continue
  fi
  echo "deck: $L — planner done"

  # ---- builder (dry) -> critic, up to ROUND_MAX rounds; apply only on CLEAR ----
  VERDICT=""
  ROUND=1
  while [ "$ROUND" -le "$ROUND_MAX" ]; do
    BBRIEF="$(mktemp /tmp/deck-builder-$$.XXXXXX.md)"
    if [ "$KIND" = "designed" ]; then
      DRY_LINE="   - author/edit the plan JSON at $ART (shape per tools/deck.json lanes.$L.builder). FIRST generate the brief if it does not exist or predates today: \`python3 tools/design_brief.py $L --to ${TRACKS:-10} --label full --lo 118 --hi 127\` (Deep shows its working BPM window; pass --lo/--hi when lanes.json declares a band narrower than the live set's). The brief at plans/${LOWER}-full-brief.md is the ONLY legal source for ids — pool ids only, nothing live, nothing rested or cut. Then dry-run ONLY: \`$APPLY_DRY\`, plus the zero-call gate \`python3 skill/scripts/strict_check.py $ART\`. Iterate inside this arm until BOTH print clean (zero refusals, VERDICT OK) — a refusal is a bug in the plan; fix the plan (flagged part only on a fix round), never the applier. Paste BOTH outputs verbatim into your report."
    else
      DRY_LINE="   - dry-run ONLY: the builder command below with --dry (add the plan's --tracks constraint if the plan states one). A --dry still writes lanes/${LOWER}.json — that saved chain is the artifact the critic reads and the chain the apply arm re-runs; never hand-edit it."
    fi
    if [ "$ROUND" -eq 1 ]; then
      FIX_LINE="This is round 1: build exactly what the plan says."
    else
      FIX_LINE="This is round $ROUND (fix round). The critic card is at $CRIT — read it first. Change ONLY what it flags.
$([ "$KIND" = "designed" ] && echo "Edit only the flagged tracks in the plan; every other id stays untouched, in order." || echo "Re-run the builder with the planner's --tracks constraint from the plan; never hand-edit the chain.")"
    fi
    cat > "$BBRIEF" <<EOF
# Builder seat (DRY) — Spotify rotation ($L, round $ROUND)

You are the BUILDER. You implement exactly $PLAN, in the repo you are in.
$FIX_LINE

Build command (from tools/deck.json lanes.$L.builder): \`$BUILDER\`
$DRY_LINE

Do NOT apply. Do NOT write to any playlist. The critic judges the dry build
before anything is applied.

Hard rules: full rotation — nothing live in $L right now may appear in the new
set; never pad a thin pool; never touch a lane outside tools/rotation.json;
never commit or push. Budget rule this round: $CAP_RULE .state/api_budget.json is the counter — read it to know the spend, obey the rule above.

Report: the dry-run output VERBATIM (every line, including any refusal you
fixed and the final clean run). Reply ends with exactly:
DECK_DRY_OK $L
EOF
    BOUT="$(arm "$B_MODEL" "$B_EFF" "$BBRIEF" "$SEAT_CAP_B")" || BOUT=""
    rm -f "$BBRIEF"
    if ! printf '%s' "$BOUT" | grep -q "DECK_DRY_OK"; then
      echo "deck: $L — builder dry arm failed; lane left alone"
      ANY_FAILED=1; VERDICT="builder-failed"; break
    fi

    # ---- critic: blind read of the artifact + the builder's dry output ----
    CBRIEF="$(mktemp /tmp/deck-critic-$$.XXXXXX.md)"
    if [ "$KIND" = "designed" ]; then
      KIND_CHECKS="- register bans by name from the brief (workout-series edits, festival vocals, radio edits, pop singles where the brief bans them)
- valence shape, arc (opener/closer), one record per lead artist"
    else
      KIND_CHECKS="- band/span coverage against tools/lanes.json $L (min_pop floor, max_valence, max_track_minutes, max_high_energy)
- set size inside [min_len, max_len]; no span collapse to a couple of BPM"
    fi
    cat > "$CBRIEF" <<EOF
# Critic seat — Spotify rotation ($L, round $ROUND)

You are the CRITIC. Short blind read, findings only: you never edit a plan,
never run an applier, never spend a Spotify API call. You did not author this
set and you must not try to improve it — judge it.

Read:
- $PLAN (the planner's stated correction and constraints)
- the built artifact: $ART (read the file itself, not a summary of it)
- the builder's dry-run output, verbatim below
- the last $L row of feedback/lane-verdicts.jsonl (what the correction was for)
- the lane brief at $SRC

Builder dry output:
$BOUT

Checks that apply every round:
- the set honours $PLAN's stated correction (energy profile, span, remix share,
  lengths) — or the plan said nothing changes and the build matches the brief
- full rotation: nothing live in $L appears; no cut from the last verdict row
  reappears; no title returned in another version
- every \`why\` (designed lanes) argues from the record, not tempo arithmetic

Checks for this lane kind:
$KIND_CHECKS
- the dry-run output above shows zero refusals on its final run

Write $CRIT with exactly one verdict line, then stop:
  CLEAR
  or
  BLOCK: <track or slot> — <what is wrong, measured> — <the one change that clears it>

Stop at the first BLOCK; do not hunt for more. Reply with that same verdict line.
EOF
    COUT="$(arm "$C_MODEL" "$C_EFF" "$CBRIEF" "$SEAT_CAP_C")" || COUT=""
    rm -f "$CBRIEF"
    if printf '%s' "$COUT" | grep -q "^CLEAR"; then
      VERDICT="clear"
      echo "deck: $L — critic CLEAR (round $ROUND)"
      break
    elif printf '%s' "$COUT" | grep -q "BLOCK:"; then
      VERDICT="blocked"
      echo "deck: $L — critic BLOCK (round $ROUND): $(printf '%s' "$COUT" | grep -o 'BLOCK:.*' | head -1)"
    else
      VERDICT="critic-failed"
      echo "deck: $L — critic arm returned no verdict; lane left alone"
      ANY_FAILED=1; break
    fi
    ROUND=$((ROUND+1))
  done

  if [ "$VERDICT" = "blocked" ]; then
    # Leave the lane exactly as found: restore the pre-loop artifact (mechanical
    # --dry overwrites it) / park a designed plan where the delivered-set reader
    # (glob *.json) cannot mistake it for a delivery.
    if [ "$KIND" = "designed" ]; then
      [ -f "$ART" ] && mv "$ART" "${ART}.blocked"
    elif [ -n "$BACKUP" ] && [ -f "$BACKUP" ]; then
      cp "$BACKUP" "$ART"
    elif [ -n "$ART" ]; then
      rm -f "$ART"
    fi
    echo "deck: $L — rounds exhausted on a BLOCK; lane left unrotated. See $CRIT"
    ANY_FAILED=1
  elif [ "$VERDICT" = "clear" ]; then
    # ---- apply arm: only now does anything write to Spotify ----
    ABRIEF="$(mktemp /tmp/deck-apply-$$.XXXXXX.md)"
    if [ "$KIND" = "designed" ]; then
      APPLY_LINE="Run \`$APPLY_RUN\` (no --dry) — it replaces the playlist, reads it back, syncs the lane table and records served ids itself. Do not hand-roll any of that, and do not spend a second call re-reading a playlist the applier already read back."
    else
      APPLY_LINE="Re-run the builder WITHOUT --dry (same --tracks constraint the dry build used, if any): \`$BUILDER\` with --dry removed. It replaces the playlist, reads it back, syncs the lane table and records served ids itself — do not hand-roll any of that, and do not spend a second call re-reading a playlist the builder already read back."
    fi
    cat > "$ABRIEF" <<EOF
# Builder seat (APPLY) — Spotify rotation ($L)

You are the BUILDER, apply arm. The critic has CLEARed round $ROUND; the card
is at $CRIT. Apply exactly the cleared artifact — change nothing.

$APPLY_LINE

Then the clock: run \`python3 bin/rotate.py\` and confirm $L reads 0d of its
cadence, not DUE. If it still reads DUE, stamp through served.record(\"$L\", ids)
with the applied ids and re-run bin/rotate.py to prove it.

Hard rules: one write per lane per day; never touch a lane outside
tools/rotation.json; never commit or push. Budget rule this round: $CAP_RULE .state/api_budget.json is the counter — read it to know the spend, obey the rule above. If the write fails, stop and quote
the error verbatim.

Report: the apply output verbatim (including the read-back line) and the
rotate.py line proving the clock. Reply ends with exactly:
DECK_BUILD_OK $L
EOF
    AOUT="$(arm "$B_MODEL" "$B_EFF" "$ABRIEF" "$SEAT_CAP_B")" || AOUT=""
    rm -f "$ABRIEF"
    if printf '%s' "$AOUT" | grep -q "DECK_BUILD_OK"; then
      echo "deck: $L — applied (round $ROUND)"
    else
      echo "deck: $L — APPLY ARM FAILED after CLEAR; quote follows"
      printf '%s\n' "$AOUT" | tail -5
      ANY_FAILED=1
    fi
  fi
done

exit $ANY_FAILED
