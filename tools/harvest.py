#!/usr/bin/env python3
"""Harvest candidate track ids for a lane (or an ad-hoc artist list).

Excludes everything already in the library: liked tracks, every lane's current contents,
the pre-reset archive, and the permanent served registry.

usage:
  python3 harvest.py Broken Leaning            # lane artists + extra names
  python3 harvest.py --artists "Cignol,Jeigo"  # ad-hoc
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = json.load(open(os.path.join(HERE, 'lanes.json')))
LANE_DIR = os.path.join(ROOT, 'lanes')
SERVED = json.load(open(os.path.join(LANE_DIR, '_served.json')))


def excluded():
    ex = set(SERVED.get('archive', []))
    for v in SERVED.get('lanes', {}).values():
        ex |= set(v)
    off = 0
    while True:
        d = execute('SPOTIFY_GET_USER_S_SAVED_TRACKS', {'limit': 50, 'offset': off})
        items = (d or {}).get('items') or []
        for r in items:
            t = r.get('track') or {}
            if t.get('id'):
                ex.add(t['id'])
        if len(items) < 50 or off >= 500:
            break
        off += 50
    return ex


def nz(s):
    return ''.join(ch for ch in str(s or '').lower() if ch.isalnum())


def matches(seed, track):
    """The search backend answers `artist:"X"` loosely — ADULT. pulls Adult DVD, Air pulls
    Jefferson Airplane, and a lane with Sync 24 also returns 'Sync24'. Those results are never
    legal picks, but they land in the harvest file and inflate every headroom count read from it,
    so they are dropped here rather than three tools later. Quota is the scarce resource."""
    s = nz(seed)
    if len(s) < 3:
        return True
    for x in (track.get('artists') or []):
        n = nz(x.get('name'))
        if len(n) < 3:
            continue
        if s in n or n in s:
            return True
    return False


def harvest(artists, tag, ex):
    out, seen, meta = [], set(), {}
    failed = 0
    for a in artists:
        for q in (f'artist:"{a}"', f'artist:"{a}" year:2021-2026'):
            try:
                d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': q, 'type': ['track'], 'limit': 10})
                tracks = (((d or {}).get('tracks') or {}).get('items') or [])
                failed = 0
            except Exception as e:
                msg = str(e)[:60]
                print('  err', a, msg); tracks = []; time.sleep(2)
                failed += 1
                if failed >= 4:
                    print('ABORT — the connector is refusing every call (4 in a row). '
                          'Nothing is written, the pool file keeps its old contents.')
                    if out:
                        open(os.path.join(LANE_DIR, f'{tag.lower()}_harvest.txt'), 'w').write('\n'.join(out))
                    sys.exit(2)
            for t in tracks:
                if not matches(a, t):
                    continue
                tid = (t.get('uri') or '').split(':')[-1]
                if not tid or tid in seen or tid in ex:
                    continue
                seen.add(tid)
                meta[tid] = {'name': t.get('name'),
                             'artists': [a.get('name') for a in (t.get('artists') or [])],
                             'duration_ms': t.get('duration_ms')}
                out.append(tid)
            time.sleep(1.05)
    path = os.path.join(LANE_DIR, f'{tag.lower()}_harvest.txt')
    open(path, 'w').write('\n'.join(out))
    json.dump(meta, open(os.path.join(LANE_DIR, f'{tag.lower()}_meta.json'), 'w'),
              ensure_ascii=False, indent=1)
    print(f'[{tag}] {len(out)} candidate ids -> {path}')
    return path


def main():
    args = sys.argv[1:]
    ex = excluded()
    print('excluded (never serve again):', len(ex))
    if args and args[0] == '--artists':
        artists = [a.strip() for a in args[1].split(',') if a.strip()]
        harvest(artists, 'adhoc', ex)
        return
    lane = args[0]
    extras = args[1:]
    artists = list(LANES[lane]['artists']) + extras
    harvest(artists, lane, ex)


if __name__ == '__main__':
    main()
