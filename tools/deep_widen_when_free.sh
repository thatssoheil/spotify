#!/bin/bash
# Finish Deep's widening the moment the Spotify search quota comes back.
#
# WHY: Deep was held this cycle (2026-11-16). A full refresh could only have replaced a working
# mid-energy set with an 8-track/44-minute stub or a peak-time set, and the widening harvest that
# would open more register-correct material aborted on a 429 (SEARCH_FOR_ITEM QUOTA_EXCEEDED).
# The roster additions (18 names, openers 118-122 and body 122-125) are in lanes.json but unmeasured.
#
# This runs harvest -> union -> tempo -> popularity for Deep, once. Silent on every tick that finds
# the quota still gone or the job already done; prints one line when it fires.
set -u
cd "$(dirname "$(readlink -f "$0")")/.." || exit 0; ROOT="$(pwd)"; export SPOTIFY_HOME="$ROOT"
MARK=".state/deep-widen-20261116.done"
[ -f "$MARK" ] && exit 0
mkdir -p .state backups

python3 tools/quota_probe.py -q || exit 0      # still 429 or another error: stay silent

STAMP=$(date +%Y%m%d-%H%M)
cp -f lanes/deep_harvest.txt "backups/deep_harvest.before-widen-${STAMP}.txt"

setsid nohup bash -c '
  cd "$ROOT"
  python3 tools/harvest.py Deep >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
  rc=$?
  cp -f lanes/deep_harvest.txt ".tmp/deep_new_'"$STAMP"'.txt" 2>/dev/null
  python3 - <<PY >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
import os
root=os.environ["SPOTIFY_HOME"]
try: new=[l.strip() for l in open(f"{root}/.tmp/deep_new_'"$STAMP"'.txt") if l.strip()]
except Exception: new=[]
old=[l.strip() for l in open(f"{root}/backups/deep_harvest.before-widen-'"$STAMP"'.txt") if l.strip()]
merged=list(dict.fromkeys(new+old))
open(f"{root}/lanes/deep_harvest.txt","w").write("\n".join(merged)+"\n")
print("deep merged pool",len(merged),"(new",len(new),"carried",len(old),")")
PY
  python3 - <<PY >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
import json, os
root=os.environ["SPOTIFY_HOME"]
f=json.load(open(f"{root}/features_cache.json"))
ids=[l.strip() for l in open(f"{root}/lanes/deep_harvest.txt") if l.strip()]
todo=[i for i in ids if not (f.get(i) or {}).get("tempo")]
open(f"{root}/.tmp/todo_deep.txt","w").write("\n".join(todo))
print("deep:",len(todo),"ids need tempo")
PY
  python3 tools/tf_fetch.py .tmp/todo_deep.txt --pace 2.2 --workers 2 >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
  python3 - <<PY >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
import json, os
root=os.environ["SPOTIFY_HOME"]
f=json.load(open(f"{root}/features_cache.json"))
ids=[l.strip() for l in open(f"{root}/lanes/deep_harvest.txt") if l.strip()]
todo=[i for i in ids if (f.get(i) or {}).get("tempo") and not isinstance((f.get(i) or {}).get("pop"),int)]
open(f"{root}/.tmp/pop_deep.txt","w").write("\n".join(todo))
print("deep:",len(todo),"need pop")
PY
  python3 tools/popularity.py --ids-file .tmp/pop_deep.txt >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
  python3 tools/pool_windows.py Deep >> "logs/widen-deep-'"$STAMP"'.log" 2>&1
' >/dev/null 2>&1 &

echo "[$(date '+%H:%M')] Spotify search quota is back — Deep's widened harvest is running (81 artists, then tempo + popularity). Log: ~/Music/spotify/logs/widen-deep-${STAMP}.log. Deep's refresh can be designed once `pool_windows.py Deep` shows ≥10 register-correct candidates in the 118-121 opening windows."
touch "$MARK"
