#!/usr/bin/env bash
# Prove the repo is self-contained and wired the way it claims.
#
# Every line is something that has actually broken or could break silently:
# a path that still points at the old home, a skill link that dangles, a data/
# export that stopped matching the database, a poller that left crontab.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
fails=0
ok()   { printf '  PASS  %s\n' "$*"; }
bad()  { printf '  FAIL  %s\n' "$*"; fails=$((fails+1)); }
warn() { printf '  WARN  %s\n' "$*"; }

echo "spotify doctor — $ROOT"

# 1. the resolver
resolved=$(/usr/bin/python3 -c "import sys; sys.path.insert(0,'tools'); import paths; print(paths.ROOT)" 2>/dev/null)
[ "$resolved" = "$ROOT" ] && ok "root resolves here ($resolved)" || bad "root resolves to '$resolved', not '$ROOT'"

# 2. config parses
/usr/bin/python3 - <<'PY' && ok "lanes.json parses" || bad "lanes.json broken"
import json, sys, os
sys.path.insert(0, 'tools')
from paths import ROOT
d = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
assert isinstance(d, dict) and d, 'no lanes'
bad = [k for k, v in d.items() if not isinstance(v, dict) or len(str(v.get('playlist_id', ''))) != 22]
if bad:
    print('lanes without a 22-char playlist id:', bad); sys.exit(1)
PY

/usr/bin/python3 -c "import json,os,sys; sys.path.insert(0,'tools'); from paths import ROOT; json.load(open(os.path.join(ROOT,'lanes','_served.json')))" \
  && ok "_served.json parses" || bad "_served.json broken"

# 3. data export matches the database
if [ -f taste.db ]; then
  /usr/bin/python3 bin/snapshot.py --check >/dev/null 2>&1 && ok "data/ matches taste.db" \
    || warn "data/ is behind taste.db (bin/snapshot.py refreshes it)"
else
  [ -f data/_manifest.json ] && ok "no live db; data/ carries the record" || bad "no taste.db and no data/"
fi

# 4. the skill
LINK="$HOME/.hermes/skills/media/spotify"
if [ -L "$LINK" ] && [ "$(readlink -f "$LINK")" = "$ROOT/skill" ]; then ok "skill linked into the agent store"
elif [ -d "$LINK" ]; then warn "skill exists as a directory at $LINK (not linked — a clone there would diverge)"
else bad "skill not linked at $LINK"; fi
grep -q '^name: spotify' skill/SKILL.md && ok "SKILL.md frontmatter intact" || bad "SKILL.md frontmatter broken"

# 5. no code still points at the old home (this file is skipped: it is the check itself)
leftovers=$(grep -rl --include='*.py' --include='*.sh' '\.hermes/spotify' tools skill bin 2>/dev/null | grep -v '\.bak' | grep -v 'bin/doctor.sh' || true)
[ -z "$leftovers" ] && ok "no code references the old path" || bad "old path still in: $leftovers"

# 6. everything compiles
if /usr/bin/python3 - <<'PY'
import compileall, sys
sys.exit(0 if compileall.compile_dir('tools', quiet=2) and compileall.compile_dir('skill/scripts', quiet=2) else 1)
PY
then ok "tools compile"; else bad "tools do not compile"; fi

# 7. credentials
if /usr/bin/python3 -c "
import sys; sys.path.insert(0,'tools')
from paths import get_secret
sys.exit(0 if get_secret('COMPOSIO_API_KEY') else 1)"; then ok "COMPOSIO_API_KEY resolves"; else warn "COMPOSIO_API_KEY not found (config/spotify.env or ~/.hermes/.env)"; fi

# 8. the poller
crontab -l 2>/dev/null | grep -qF "$ROOT/tools/poll_plays.py" && ok "crontab polls plays" || warn "crontab has no play poller (bin/install.sh adds it)"

# 9. the git side
git rev-parse --git-dir >/dev/null 2>&1 && ok "git repo present" || bad "not a git repo"
if git remote get-url origin >/dev/null 2>&1; then ok "remote: $(git remote get-url origin)"; else warn "no git remote yet"; fi

echo
if [ "$fails" -eq 0 ]; then echo "doctor: green"; else echo "doctor: $fails FAIL"; exit 1; fi
