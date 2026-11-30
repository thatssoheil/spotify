"""Resolve this project's root once, so a clone runs wherever it is put.

Nothing in the toolkit hardcodes a home directory any more: every script imports
ROOT from here. Order of resolution:

  1. $SPOTIFY_HOME, if set (a cron job or a wrapper can pin it)
  2. the directory above this file — tools/ lives at the project root

A clone at ~/Music/spotify, /opt/spotify or ~/work/spotify-mirror behaves the same.
"""
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.environ.get("SPOTIFY_HOME") or os.path.dirname(_HERE))

# The skill ships inside the repo and its scripts/ is imported by several tools.
SKILL_SCRIPTS = os.path.join(ROOT, "skill", "scripts")

# Credentials: the repo-local file wins, the Hermes env is the fallback.
ENV_CANDIDATES = (
    os.path.join(ROOT, "config", "spotify.env"),
    os.path.expanduser("~/.hermes/.env"),
)
ENV_FILE = next((p for p in ENV_CANDIDATES if os.path.exists(p)), ENV_CANDIDATES[0])


def load_env(path=None):
    """KEY=VALUE from the first env file that exists (config/spotify.env first)."""
    out = {}
    for line in open(path or ENV_FILE):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def get_secret(name):
    """Env var, else the repo-local config, else the Hermes .env."""
    if os.environ.get(name):
        return os.environ[name]
    try:
        return load_env().get(name)
    except OSError:
        return None
