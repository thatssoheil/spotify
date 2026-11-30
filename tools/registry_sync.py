#!/usr/bin/env python3
"""Union every lane's live contents into lanes/_served.json — the permanent ban list.

A fill only records what it wrote, so a track added by hand (or added by a client that
outran a partial write) stays unbanned and can be re-served by the next cycle. Run this
before every refresh, and after any hand-edit.

usage:
  python3 registry_sync.py            # report what is missing from the registry
  python3 registry_sync.py --apply    # back up, then add it
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, shutil, sqlite3
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
SERVED_PATH = os.path.join(ROOT, 'lanes/_served.json')
SERVED = json.load(open(SERVED_PATH))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  a dated registry: hand-added records rest 30 days from today
apply = '--apply' in sys.argv


def live(pid):
    out, off = [], 0
    while True:
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': off})
        b = (d or {}).get('items') or []
        out += [(r.get('item') or {}) for r in b]
        if len(b) < 50 or off >= 200:
            return [t for t in out if t.get('id')]
        off += 50


def kept_ids(lane):
    """Ids the owner has explicitly kept for this lane (his parallel 'kept' shell).

    A ban means "never serve this in this lane again" — it is a statement about the owner's taste
    that only the owner can overturn. The kept shell is him overturning it, one record at a time
    (mechanism agreed 2026-11-18). So a kept record is never added to the lane's ban list, even
    when it leaves the lane; keeps.py --unban repairs any that were banned before the shell existed.
    """
    db = os.path.join(ROOT, 'taste.db')
    if not os.path.exists(db):
        return set()
    try:
        con = sqlite3.connect(db)
        return {r[0] for r in con.execute('select track_id from keeps where lane=?', (lane,))}
    except sqlite3.Error:
        return set()


def main():
    total_added, total_live = 0, 0
    backup_dir = None
    if apply:
        # Back up BEFORE the first dated write: `served.record` saves per lane, so a later copy
        # would preserve a half-updated registry instead of the original.
        backup_dir = os.path.join(ROOT, 'backups', f'registry-{time.strftime("%Y%m%d-%H%M")}')
        os.makedirs(backup_dir, exist_ok=True)
        shutil.copy2(SERVED_PATH, os.path.join(backup_dir, '_served.before.json'))
    for lane, cfg in LANES.items():
        rows = live(cfg['playlist_id'])
        total_live += len(rows)
        known = set(SERVED.setdefault('lanes', {}).get(lane, []))
        keep = kept_ids(lane)
        missing = [t['id'] for t in rows if t['id'] not in known and t['id'] not in keep]
        spared = [t for t in rows if t['id'] in keep and t['id'] not in known]
        if spared:
            print(f'{lane:7s} spared from the ban list (kept by hand): '
                  + ', '.join(t.get('name', '?') for t in spared[:4]))
        if missing:
            total_added += len(missing)
            names = ', '.join(f"{t.get('name')} — {', '.join(a['name'] for a in t.get('artists') or [])}"
                              for t in rows if t['id'] in set(missing))
            print(f'{lane:7s} {len(rows):3d} live, {len(missing):3d} NOT in registry: {names}')
        else:
            print(f'{lane:7s} {len(rows):3d} live, registry complete')
        if missing and apply:
            # Dated, not just listed (2026-11-30): without a stamp a hand-added record inherits the
            # lane's old cycle date and can read as free while it is live.
            served.record(lane, missing)
    print(f'total: {total_live} live slots, {total_added} missing from registry')
    if apply and total_added:
        # The per-lane writes already landed via served.record (dated); do not dump the stale
        # in-memory copy over them.
        print(f'applied — backup in {backup_dir}')
    elif total_added:
        print('report only — re-run with --apply to add them')


if __name__ == '__main__':
    main()
