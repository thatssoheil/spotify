#!/usr/bin/env bash
# Set this repo up on a machine: clone → bin/install.sh → done.
#
# What it does, in order, and why each part exists:
#   1. rebuild the working state from data/ if taste.db is absent (clone case)
#   2. link skill/ into the agent's skill store so the ruleset loads as `spotify`
#   3. register the play poller in crontab (every 2h — Spotify exposes only the last 50 plays)
#   4. print the two agent-side jobs, which live in Hermes' own scheduler
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
say() { printf '  %s\n' "$*"; }

echo "spotify — install at $ROOT"

# 1. working state
if [ -f taste.db ]; then
  say "taste.db present ($(du -h taste.db | cut -f1)) — left alone"
else
  say "no taste.db — rebuilding from data/"
  /usr/bin/python3 bin/import.py || { echo "import failed"; exit 1; }
fi
[ -f features_cache.json ] || /usr/bin/python3 bin/import.py >/dev/null 2>&1

# 2. the skill
SKILL_DIR="$HOME/.hermes/skills/media"
mkdir -p "$SKILL_DIR"
if [ -L "$SKILL_DIR/spotify" ] || [ -e "$SKILL_DIR/spotify" ]; then
  rm -rf "$SKILL_DIR/spotify"
fi
ln -s "$ROOT/skill" "$SKILL_DIR/spotify"
say "skill linked: $SKILL_DIR/spotify -> $ROOT/skill"

# 3. the play poller
LINE="5 */2 * * * /usr/bin/python3 $ROOT/tools/poll_plays.py >> $ROOT/plays.log 2>&1"
if crontab -l 2>/dev/null | grep -qF "tools/poll_plays.py"; then
  say "crontab already polls plays"
else
  (crontab -l 2>/dev/null; echo "$LINE") | crontab -
  say "crontab: added the 2-hourly play poller"
fi

# 4. agent-side jobs
cat <<EOF

  Agent-side jobs (Hermes scheduler — recreate them with `cronjob_manage`):
    · spotify-daily-rotation  0 8 * * *    script spotify-rotate.sh, workdir $ROOT
                                           (rotates only the lanes in tools/rotation.json)
    · spotify-daily-backup    0 14 * * *   script spotify-nightly.sh, no_agent
                                           (snapshot data/ -> commit -> push)
    · Spotify discovery       Mon 10am     script track_playlist_ranks.py
    The dispatcher stubs they call live in ~/.hermes/scripts/ and resolve
    SPOTIFY_HOME (default: \$HOME/Music/spotify).

  Credentials: copy config/spotify.env.example to config/spotify.env and set
  COMPOSIO_API_KEY (the toolkit falls back to ~/.hermes/.env when that file is absent).

EOF
/usr/bin/python3 bin/snapshot.py --check || true
echo "done."
