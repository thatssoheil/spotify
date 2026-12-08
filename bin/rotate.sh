#!/usr/bin/env bash
# Daily rotation driver — run by the 08:00 job.
#
# It measures the lanes Soheil authorised for automatic rotation (tools/rotation.json) and
# rotates the ones that are due, using the builder that suits each lane:
#
#   a lane with a tempo band   -> tools/build_lane.py   (pool -> chain -> REPLACE -> read-back)
#   a lane without one         -> NEEDS DESIGN: no mechanical builder exists for a no-tempo
#                                 canon, and the skill is explicit that a sorter must not pick
#                                 those records. The job designs it, then applies with
#                                 tools/trip_colombia_apply.py.
#
# Every lane NOT in rotation.json is manual. This script never touches one.
#
#   bin/rotate.sh          rotate
#   bin/rotate.sh --dry    measure only, pass --dry to the builder
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

DRY=""
[ "${1:-}" = "--dry" ] && DRY="--dry"

# Likes first: a like is a vote on a delivered record and a lead for discovery, so the canon must
# be fresh before the scan reads it (1 metered call). A dry run leaves the snapshot alone.
if [ -z "$DRY" ]; then
  echo "== likes: refresh the canon before the verdict scan =="
  /usr/bin/python3 "$ROOT/skill/scripts/refresh_likes.py" \
    || echo "!! likes refresh failed — the ledger keeps the previous snapshot and names its age"
  echo
else
  echo "== likes: dry run, refresh skipped =="
  echo
fi

# Every channel, before the build. A full rotation replaces every track, so after the build his
# removals, his additions and his reorders look identical to our replacements. 1 metered call per
# rotation lane. A removal is still permanent, and still the strongest verdict.
echo "== verdicts: what he did to the last set =="
/usr/bin/python3 "$ROOT/tools/lane_verdicts.py" --rotation ${DRY:+--dry} \
  || echo "!! verdict scan failed — rotating anyway, but this run learns nothing from his edits"
echo

OUT=$(/usr/bin/python3 bin/rotate.py)
echo "$OUT"
echo

LIST=$(printf '%s\n' "$OUT" | sed -n 's/^ROTATE: //p')

case "$LIST" in
  ""|none) echo "nothing to rotate"; exit 0 ;;
esac

IFS=',' read -ra LANES <<< "$LIST"
FAILED=0
for L in "${LANES[@]}"; do
  L="$(echo "$L" | xargs)"
  [ -z "$L" ] && continue
  # A tempo grid, not merely a declared band: a no-tempo lane (allow_untempoed) carries a band only
  # so the tempo tools can read one, and a sorter must never choose its records. Trip went through
  # this branch on 2026-12-01 and came out a four-track stub with a 4 BPM seam. A `design: true`
  # lane is curated by register, not by BPM arithmetic: Gilt's first mechanical run picked a
  # workout-series edit and a MORTEN festival vocal that the brief bans (2026-12-08).
  if /usr/bin/python3 -c "import json,sys; c=json.load(open('tools/lanes.json')).get('$L',{}); sys.exit(0 if (c.get('bpm') and not c.get('allow_untempoed') and not c.get('design')) else 1)"; then
    echo "== $L: mechanical build =="
    /usr/bin/python3 tools/build_lane.py "$L" $DRY || { echo "!! $L build failed"; FAILED=1; }
  else
    echo "== $L: NEEDS DESIGN (curated register or no tempo band — the job designs this one) =="
  fi
  echo
done
exit $FAILED
