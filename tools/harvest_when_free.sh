#!/bin/bash
# Harvest Broken/Forge/Drift the moment the Spotify connector's quota comes back.
#
# WHY: a full-replacement refresh emptied those three lanes' usable pools. Their rosters were
# widened (Broken 64->85, Forge 24->37, Drift 30->46 artists) and the harvest is the only thing
# blocking design. The connector is currently 429, so this waits instead of burning a tick.
#
# Prints something once (delivered to chat); silent on every tick that finds the quota still gone
# or the job already done.
set -u
cd "$(dirname "$(readlink -f "$0")")/.." || exit 0; ROOT="$(pwd)"; export SPOTIFY_HOME="$ROOT"
MARK=".state/harvest-wide-20261110.done"
[ -f "$MARK" ] && exit 0
mkdir -p .state

python3 tools/quota_probe.py -q || exit 0      # 2 = still limited, 1 = other error: both silent

setsid nohup bash tools/chain.sh 20261110d Broken Forge Drift >/dev/null 2>&1 &
echo "[$(date '+%H:%M')] Spotify quota is back — harvest started for Broken, Forge and Drift with the widened rosters (85 / 37 / 46 artists). Log: ~/Music/spotify/refresh_20261110d.log — designs will follow once 100% of the tempo/pop pass is done."
touch "$MARK"
