#!/usr/bin/env python3
"""Export the live sqlite into readable, diffable CSVs under data/.

Why: taste.db is a binary that mutates every two hours, so git cannot show what
changed. The CSVs are full-state snapshots — overwritten each run, so `git diff`
answers "which tracks entered a lane, which plays landed, which verdict changed"
for any day in the history.

    python3 bin/snapshot.py            # write data/
    python3 bin/snapshot.py --check    # exit 1 if data/ is behind the live db
"""
import csv
import json
import os
import shutil
import sqlite3
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from paths import ROOT  # noqa: E402

DATA = os.path.join(ROOT, "data")
DB = os.path.join(ROOT, "taste.db")
FEATURES_CACHE = os.path.join(ROOT, "features_cache.json")

# table -> (columns in export order, ordering that makes diffs stable)
TABLES = {
    "tracks": (["id", "name", "artists", "album", "release", "popularity", "duration_ms", "first_seen"],
               "id"),
    "plays": (["track_id", "played_at", "context"], "played_at, track_id"),
    "verdicts": (["track_id", "lane", "verdict", "reason", "at"], "at, track_id"),
    "lanes": (["lane", "track_id", "position", "added_at", "cycle"], "lane, position"),
    "candidates": (["lane", "track_id", "score", "reason", "at"], "lane, at"),
    "keeps": (["lane", "track_id", "added_at", "name", "artists"], "lane, track_id"),
}

# The features cache is the toolkit's read path for tempo/energy/valence; export it whole
# so a clone can rebuild it byte-for-byte instead of re-measuring 9k tracks.
FEATURE_COLS = ["id", "tempo", "key", "mode", "energy", "valence", "danceability", "loudness",
                "name", "artists", "duration_ms", "pop", "pop_title", "pop_artist", "source", "verified_at"]


def _cell(v):
    if v is None:
        return ""
    if isinstance(v, (list, dict)):
        return json.dumps(v, ensure_ascii=False)
    return v


def export_table(conn, table, cols, order, out_dir):
    path = os.path.join(out_dir, f"{table}.csv")
    try:
        rows = conn.execute(f"SELECT {', '.join(cols)} FROM {table} ORDER BY {order}").fetchall()
    except sqlite3.OperationalError as e:
        print(f"skip {table}: {e}", file=sys.stderr)
        return 0
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in rows:
            w.writerow([_cell(v) for v in r])
    os.replace(tmp, path)
    return len(rows)


def export_features(out_dir):
    if not os.path.exists(FEATURES_CACHE):
        print("features_cache.json missing — data/features.csv not refreshed", file=sys.stderr)
        return 0
    cache = json.load(open(FEATURES_CACHE, encoding="utf-8"))
    path = os.path.join(out_dir, "features.csv")
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(FEATURE_COLS)
        for tid in sorted(cache):
            rec = cache[tid] or {}
            w.writerow([_cell(tid if c == "id" else rec.get(c)) for c in FEATURE_COLS])
    os.replace(tmp, path)
    return len(cache)


def main():
    check = "--check" in sys.argv
    if not os.path.exists(DB):
        print("no taste.db — nothing to export (run bin/import.py on a fresh clone)", file=sys.stderr)
        return 1
    os.makedirs(DATA, exist_ok=True)
    out_dir = DATA
    if check:
        # --check is read-only: it must never rewrite data/, or asking "is the export
        # current?" would itself change the answer (and dirty the tree).
        out_dir = tempfile.mkdtemp(prefix="spotify-snapshot-")
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True, timeout=10)
    counts = {}
    for table, (cols, order) in TABLES.items():
        counts[table] = export_table(conn, table, cols, order, out_dir)
    conn.close()
    counts["features"] = export_features(out_dir)

    # One manifest the import step and the human both read. No timestamp: this file is
    # tracked, and a clock in it would commit every night even when nothing moved — the
    # commit date already records when the export ran.
    if not check:
        with open(os.path.join(DATA, "_manifest.json"), "w", encoding="utf-8") as fh:
            json.dump({"counts": counts}, fh, indent=1)
            fh.write("\n")

    if check:
        stale = []
        for name, n in counts.items():
            path = os.path.join(DATA, f"{name}.csv")
            if not os.path.exists(path):
                stale.append(f"{name}: missing")
                continue
            with open(path, encoding="utf-8") as fh:
                have = sum(1 for _ in fh) - 1
            if have != n:
                stale.append(f"{name}: csv {have} vs db {n}")
        shutil.rmtree(out_dir, ignore_errors=True)
        if stale:
            print("data/ is behind the live db: " + "; ".join(stale))
            return 1
        print("data/ matches the live db")
        return 0

    print("exported " + " · ".join(f"{k} {v}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
