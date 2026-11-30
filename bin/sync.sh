#!/usr/bin/env bash
# Manual record: snapshot, commit, push — and say what happened.
# Use this after a design/apply round so the day's work is in the history before the
# nightly job runs.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || { echo "repo root missing ($ROOT)"; exit 1; }

/usr/bin/python3 bin/snapshot.py || exit 3
git add -A
if git diff --cached --quiet; then
  echo "nothing to record — the tree matches the last commit"
  exit 0
fi
MSG="$(/usr/bin/python3 bin/commit_message.py)" || exit 4
git commit -q -m "$MSG" || exit 5
echo "$MSG"
echo
if git remote get-url origin >/dev/null 2>&1; then
  if git push -q origin main; then
    echo "pushed $(git rev-parse --short HEAD) → $(git remote get-url origin)"
  else
    echo "PUSH FAILED — commit $(git rev-parse --short HEAD) is local only"
    exit 6
  fi
else
  echo "no remote yet — commit $(git rev-parse --short HEAD) is local only"
fi
