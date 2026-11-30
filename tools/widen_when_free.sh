#!/bin/bash
# Widen a lane's pool the moment the Spotify search quota comes back.
#
# WHY: widening a roster costs one SEARCH_FOR_ITEM per artist-query, and Spotify's development-mode
# quota is a shared bucket that 429s without a Retry-After (2026-11-16: it died mid-harvest twice).
# A widening that aborts leaves the roster longer but the pool unmeasured, which is the worst of both
# states — so instead of babysitting a stuck harvest, this probes the quota on a timer and does the
# whole job (harvest -> merge -> tempo -> popularity -> recount) in one pass when it is free.
#
# usage: widen_when_free.sh <Lane> "<Artist One,Artist Two,...>" <marker-tag>
set -u
cd "$HOME/.hermes/spotify" || exit 0
LANE="${1:?lane}"; ARTISTS="${2:?comma-separated artists}"; TAG="${3:?marker tag}"
MARK=".state/widen-${TAG}.done"
[ -f "$MARK" ] && exit 0
mkdir -p .state backups logs

python3 tools/quota_probe.py -q || exit 0      # still 429: stay silent

STAMP=$(date +%Y%m%d-%H%M)
LOW=$(echo "$LANE" | tr '[:upper:]' '[:lower:]')
LOG="logs/widen-${LOW}-${STAMP}.log"
cp -f "lanes/${LOW}_harvest.txt" "backups/${LOW}_harvest.before-widen-${STAMP}.txt"

setsid nohup bash -c "
  cd \"\$HOME/.hermes/spotify\"
  {
    echo '--- harvest (widening roster only) ---'
    python3 tools/harvest.py --artists '$ARTISTS'
    python3 - <<PY
import os
root=os.path.expanduser('~/.hermes/spotify')
low='$LOW'
old=[l.strip() for l in open(f'{root}/lanes/{low}_harvest.txt') if l.strip()]
try:
    new=[l.strip() for l in open(f'{root}/lanes/adhoc_harvest.txt') if l.strip()]
except Exception:
    new=[]
merged=list(dict.fromkeys(old+new))
open(f'{root}/lanes/{low}_harvest.txt','w').write('\n'.join(merged)+'\n')
open(f'{root}/.tmp/widen_{low}_new.txt','w').write('\n'.join([i for i in new if i not in set(old)]))
print(f'pool {len(old)} -> {len(merged)} (+{len([i for i in new if i not in set(old)])} new)')
PY
    echo '--- tempo ---'
    python3 - <<PY
import json, os
root=os.path.expanduser('~/.hermes/spotify')
low='$LOW'
f=json.load(open(f'{root}/features_cache.json'))
ids=[l.strip() for l in open(f'{root}/.tmp/widen_{low}_new.txt') if l.strip()]
todo=[i for i in ids if not (f.get(i) or {}).get('tempo')]
open(f'{root}/.tmp/todo_widen_{low}.txt','w').write('\n'.join(todo))
print(len(todo),'new ids need tempo')
PY
    python3 tools/tf_fetch.py .tmp/todo_widen_${LOW}.txt --pace 2.0 --workers 3
    echo '--- popularity ---'
    python3 - <<PY
import json, os
root=os.path.expanduser('~/.hermes/spotify')
low='$LOW'
f=json.load(open(f'{root}/features_cache.json'))
ids=[l.strip() for l in open(f'{root}/.tmp/widen_{low}_new.txt') if l.strip()]
todo=[i for i in ids if not isinstance((f.get(i) or {}).get('pop'),int)]
open(f'{root}/.tmp/pop_widen_{low}.txt','w').write('\n'.join(todo))
print(len(todo),'new ids need pop')
PY
    python3 tools/popularity.py --ids-file .tmp/pop_widen_${LOW}.txt
    echo '--- recount ---'
    python3 tools/pool_windows.py $LANE
  } >> '$LOG' 2>&1
  touch '$MARK'
" >/dev/null 2>&1 &

echo "[$(date '+%H:%M')] Spotify search quota is back — widening $LANE ($ARTISTS). Log: ~/.hermes/spotify/$LOG"
