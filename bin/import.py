#!/usr/bin/env python3
"""Rebuild the working state from data/*.csv — the other half of a clone.

A fresh clone has no taste.db and no features_cache.json: both are ignored because
one mutates every two hours and the other is a 2 MB cache. The CSVs carry their
content, so this rebuilds exactly what the toolkit reads.

    python3 bin/import.py             # build taste.db + features_cache.json if absent
    python3 bin/import.py --force     # overwrite an existing live db (asks nothing)
"""
import csv
import json
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from paths import ROOT  # noqa: E402

DATA = os.path.join(ROOT, "data")
DB = os.path.join(ROOT, "taste.db")
FEATURES_CACHE = os.path.join(ROOT, "features_cache.json")

SCHEMA = """
CREATE TABLE tracks(id TEXT PRIMARY KEY, name TEXT, artists TEXT, album TEXT,
  release TEXT, popularity INTEGER, duration_ms INTEGER, first_seen TEXT);
CREATE TABLE features(id TEXT PRIMARY KEY, tempo REAL, key INTEGER, mode INTEGER,
  energy REAL, valence REAL, source TEXT, verified_at TEXT);
CREATE TABLE plays(track_id TEXT, played_at TEXT, context TEXT);
CREATE TABLE verdicts(track_id TEXT, lane TEXT, verdict TEXT, reason TEXT, at TEXT);
CREATE TABLE lanes(lane TEXT, track_id TEXT, position INTEGER, added_at TEXT, cycle TEXT);
CREATE TABLE candidates(lane TEXT, track_id TEXT, score REAL, reason TEXT, at TEXT);
CREATE TABLE keeps (lane TEXT, track_id TEXT, added_at TEXT, name TEXT, artists TEXT,
  PRIMARY KEY (lane, track_id));
CREATE INDEX idx_plays ON plays(played_at);
CREATE INDEX idx_lane ON lanes(lane, position);
"""

TABLE_COLS = {
    "tracks": ["id", "name", "artists", "album", "release", "popularity", "duration_ms", "first_seen"],
    "plays": ["track_id", "played_at", "context"],
    "verdicts": ["track_id", "lane", "verdict", "reason", "at"],
    "lanes": ["lane", "track_id", "position", "added_at", "cycle"],
    "candidates": ["lane", "track_id", "score", "reason", "at"],
    "keeps": ["lane", "track_id", "added_at", "name", "artists"],
}
FEATURE_COLS = ["id", "tempo", "key", "mode", "energy", "valence", "danceability", "loudness",
                "name", "artists", "duration_ms", "pop", "pop_title", "pop_artist", "source", "verified_at"]
# the cache keeps these; the sqlite features table does not
CACHE_ONLY = ("danceability", "loudness", "name", "artists", "duration_ms", "pop", "pop_title", "pop_artist")


def _num(s):
    if s == "":
        return None
    try:
        f = float(s)
        return int(f) if f.is_integer() and "." not in s else f
    except ValueError:
        return s


def read_csv(name):
    path = os.path.join(DATA, f"{name}.csv")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main():
    force = "--force" in sys.argv
    if not os.path.isdir(DATA):
        print("no data/ directory — nothing to import", file=sys.stderr)
        return 1
    if os.path.exists(DB) and not force:
        print(f"taste.db exists ({os.path.getsize(DB) // 1024} KB) — use --force to rebuild it", file=sys.stderr)
        return 0

    if os.path.exists(DB) and force:
        os.replace(DB, DB + ".pre-import")
    conn = sqlite3.connect(DB)
    conn.executescript(SCHEMA)
    counts = {}
    for table, cols in TABLE_COLS.items():
        rows = read_csv(table)
        if rows is None:
            counts[table] = "missing"
            continue
        conn.executemany(
            f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
            [tuple(_num(r.get(c, "")) for c in cols) for r in rows],
        )
        counts[table] = len(rows)

    feats = read_csv("features")
    if feats:
        conn.executemany(
            "INSERT INTO features (id, tempo, key, mode, energy, valence, source, verified_at)"
            " VALUES (?,?,?,?,?,?,?,?)",
            [(r["id"], _num(r["tempo"]), _num(r["key"]), _num(r["mode"]), _num(r["energy"]),
              _num(r["valence"]), r.get("source") or None, r.get("verified_at") or None) for r in feats],
        )
        counts["features"] = len(feats)
    conn.commit()
    conn.close()

    if feats and (force or not os.path.exists(FEATURES_CACHE)):
        cache = {}
        for r in feats:
            rec = {}
            for c in FEATURE_COLS[1:]:
                if c in CACHE_ONLY or c in ("tempo", "key", "mode", "energy", "valence", "source"):
                    v = r.get(c, "")
                    if v == "":
                        continue
                    if c == "artists":
                        try:
                            v = json.loads(v)          # a JSON list, as the cache stores it
                        except ValueError:
                            pass                        # a plain name stays a plain name
                    else:
                        v = _num(v)
                    rec[c] = v
            cache[r["id"]] = rec
        with open(FEATURES_CACHE, "w", encoding="utf-8") as fh:
            json.dump(cache, fh)
        counts["features_cache"] = len(cache)

    print("imported " + " · ".join(f"{k} {v}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
