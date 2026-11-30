#!/usr/bin/env bash
# Refresh chain: harvest -> tempo -> (later) popularity, one lane at a time, paced for search quota.
#
# Per lane: copy the pool aside, harvest, union old+new (harvest.py rewrites the file, and an id
# that was already paid for is still valid because never-served is the only thing that bans it),
# then measure tempo on anything without one. Lanes are spaced so search does not 429 mid-chain.
#
# usage: bash chain.sh <stamp> [lane …]
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; export SPOTIFY_HOME="$ROOT"
T="$ROOT/tools"
LANE_DIR="$ROOT/lanes"
STAMP="${1:?usage: chain.sh <stamp> [lane …]}"; shift
LANES=("$@")
[ ${#LANES[@]} -eq 0 ] && LANES=(Deep Peak Sun Broken Haze Forge Room Drift)
OUT="$ROOT/refresh_${STAMP}.log"
BK="$ROOT/backups/refresh-${STAMP}/harvest"
mkdir -p "$BK" "$ROOT/.tmp"

log() { echo "[$(date +%H:%M:%S)] $*" | tee -a "$OUT"; }

for LANE in "${LANES[@]}"; do
  L=$(echo "$LANE" | tr '[:upper:]' '[:lower:]')
  log "=== $LANE harvest start ==="
  cp -f "$LANE_DIR/${L}_harvest.txt" "$BK/${L}_harvest.before.txt" 2>/dev/null
  cp -f "$LANE_DIR/${L}_meta.json"   "$BK/${L}_meta.before.json"  2>/dev/null

  /usr/bin/python3 "$T/harvest.py" "$LANE" >> "$OUT" 2>&1
  RC=$?
  log "$LANE harvest exit=$RC raw=$(wc -l < "$LANE_DIR/${L}_harvest.txt" 2>/dev/null)"
  if [ "$RC" -ne 0 ]; then
    log "ABORT — $LANE harvest failed (exit $RC), so the rest of the chain would design against a stale pool. Stopping."
    exit "$RC"
  fi

  /usr/bin/python3 - "$LANE" "$BK/${L}_harvest.before.txt" "$LANE_DIR/${L}_harvest.txt" <<'PY' >> "$OUT" 2>&1
import sys, os
lane, before, now = sys.argv[1], sys.argv[2], sys.argv[3]
cur = [l.strip() for l in open(now) if l.strip()] if os.path.exists(now) else []
old = [l.strip() for l in open(before) if l.strip()] if os.path.exists(before) else []
merged = list(dict.fromkeys(cur + old))
open(now, 'w').write('\n'.join(merged) + '\n')
print(f'{lane}: merged pool {len(merged)} (new {len(cur)}, carried {len(old)})')
PY

  /usr/bin/python3 - "$LANE" <<'PY' >> "$OUT" 2>&1
import sys, os, json
lane = sys.argv[1].lower()
root = os.environ['SPOTIFY_HOME']
cache = json.load(open(os.path.join(root, 'features_cache.json')))
ids = [l.strip() for l in open(os.path.join(root, 'lanes', f'{lane}_harvest.txt')) if l.strip()]
todo = [i for i in ids if not (cache.get(i) or {}).get('tempo')]
open(f'{root}/.tmp/todo_{lane}.txt', 'w').write('\n'.join(todo))
print(f'{lane}: {len(todo)} ids need tempo')
PY

  # Reccobeats (bpm.py) answers {"content":[]} and fails silently; trackify via tf_fetch is the source.
  /usr/bin/python3 "$T/tf_fetch.py" "$ROOT/.tmp/todo_${L}.txt" --pace 2.2 --workers 2 >> "$OUT" 2>&1
  log "$LANE features exit=$?"

  sleep 200
done

log "=== popularity pass on every lane pool ==="
for LANE in "${LANES[@]}"; do
  L=$(echo "$LANE" | tr '[:upper:]' '[:lower:]')
  /usr/bin/python3 - "$LANE" <<'PY' >> "$OUT" 2>&1
import sys, os, json
lane = sys.argv[1].lower()
root = os.environ['SPOTIFY_HOME']
cache = json.load(open(os.path.join(root, 'features_cache.json')))
ids = [l.strip() for l in open(os.path.join(root, 'lanes', f'{lane}_harvest.txt')) if l.strip()]
todo = [i for i in ids if cache.get(i, {}).get('tempo') and not cache.get(i, {}).get('pop')]
open(f'{root}/.tmp/pop_{lane}.txt', 'w').write('\n'.join(todo))
print(f'{lane}: {len(todo)} need pop')
PY
  /usr/bin/python3 "$T/popularity.py" --ids-file "$ROOT/.tmp/pop_${L}.txt" >> "$OUT" 2>&1
done

log "=== chain complete ==="
