#!/bin/bash
# Label-first discovery for one lane: labels -> Deezer reach -> ISRC -> Spotify ids -> features.
#
# WHY: artist search is the metered bucket and it returns relevance-ranked noise. A label walk is
# free (MusicBrainz ~1 req/s, Deezer per-IP), and only the records that survive the lane's reach
# floor are resolved against Spotify — one `isrc:` search each instead of two artist searches per
# roster entry.
#
# usage: bash tools/label_chain.sh Broken [--since 1994] [--floor 40000] [--labels "A" "B"]
set -uo pipefail
cd "$(dirname "$(readlink -f "$0")")/.." || exit 1; ROOT="$(pwd)"; export SPOTIFY_HOME="$ROOT"

LANE="${1:?usage: label_chain.sh <Lane> [--since YYYY] [--floor N]}"
shift || true
SINCE=1994
FLOOR=""
EXTRA=()
while [ $# -gt 0 ]; do
  case "$1" in
    --since) SINCE="$2"; shift 2 ;;
    --floor) FLOOR="$2"; shift 2 ;;
    --labels) shift; while [ $# -gt 0 ] && [ "${1:0:2}" != "--" ]; do EXTRA+=("$1"); shift; done ;;
    *) shift ;;
  esac
done

STAMP=$(date +%Y%m%d-%H%M)
OUT=".tmp/${LANE,,}_labels-${STAMP}.jsonl"
LOG="logs/label-${LANE,,}-${STAMP}.log"
mkdir -p .tmp logs .state

set -- --lanes "$LANE" --since "$SINCE" --out "$OUT"
[ -n "$FLOOR" ] && set -- "$@" --floor "$FLOOR"
[ ${#EXTRA[@]} -gt 0 ] && set -- "$@" --labels "${EXTRA[@]}"

echo "[$(date '+%H:%M:%S')] === ${LANE} label walk start (labels -> Deezer reach, 0 Spotify calls) ==="
python3 tools/label_resolve.py "$@" > "$LOG" 2>&1
rc=$?
tail -3 "$LOG"
if [ $rc -ne 0 ] || [ ! -s "$OUT" ]; then
  echo "[$(date '+%H:%M:%S')] label walk produced nothing (exit $rc) — stopping before any Spotify call"
  exit $rc
fi

echo "[$(date '+%H:%M:%S')] === resolving ISRCs to Spotify ids (one search per candidate) ==="
python3 tools/isrc_resolve.py --in "$OUT" --lane "$LANE" 2>&1 | tail -6

echo "[$(date '+%H:%M:%S')] === tempo + reach for anything new in the pool ==="
python3 - <<PY
import json, os
root = os.environ['SPOTIFY_HOME']
f = json.load(open(f'{root}/features_cache.json'))
ids = [l.strip() for l in open(f'{root}/lanes/{LANE.lower()}_harvest.txt') if l.strip()]
todo = [i for i in ids if not (f.get(i) or {}).get('tempo')]
open(f'{root}/.tmp/todo_{LANE.lower()}.txt', 'w').write('\n'.join(todo))
print(f'{LANE}: {len(todo)} ids still need tempo')
PY
[ -s ".tmp/todo_${LANE,,}.txt" ] && python3 tools/tf_fetch.py ".tmp/todo_${LANE,,}.txt" --pace 2.2 --workers 2 2>&1 | tail -3
python3 tools/popularity.py 2>&1 | tail -3
echo "[$(date '+%H:%M:%S')] === pool after the label walk ==="
python3 tools/pool_windows.py "$LANE" 2>&1 | head -12
echo "[$(date '+%H:%M:%S')] === done · log $LOG · shortlist $OUT ==="
