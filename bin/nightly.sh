#!/usr/bin/env bash
# Nightly record: export the live state to data/, commit it, push.
#
# Watchdog contract (this is what the scheduler job runs): silence means it worked.
# Anything that needs a human prints one line on stdout and exits non-zero; the rest
# of the run goes to logs/nightly-<date>.log.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || { echo "spotify nightly: repo root missing ($ROOT)"; exit 1; }

mkdir -p logs
LOG="logs/nightly-$(date +%Y%m%d).log"
exec 3>&1 1>>"$LOG" 2>&1          # fd 3 = the scheduler; stdout/stderr = the log
fail() { echo "spotify nightly: $*" >&3; exit 1; }

/usr/bin/python3 bin/snapshot.py || fail "snapshot failed — see $LOG"

git add -A
if git diff --cached --quiet; then
  echo "$(date -Is) no change"
  exit 0
fi

MSG="$(/usr/bin/python3 bin/commit_message.py)" || fail "commit message failed — see $LOG"
git commit -q -m "$MSG" || fail "commit failed — see $LOG"
SHA=$(git rev-parse --short HEAD)
echo "$(date -Is) committed $SHA"

if ! git remote get-url origin >/dev/null 2>&1; then
  echo "$(date -Is) no remote configured — commit kept locally"
  exit 0
fi
if ! git push -q origin main 2>>"$LOG"; then
  fail "committed $SHA but PUSH FAILED — it is local only; run bin/sync.sh"
fi
echo "$(date -Is) pushed $SHA"
exit 0
