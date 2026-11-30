#!/usr/bin/env python3
"""Append never-served tracks to a lane, continuing from the tempo of its last track.

Used when a lane has passed (or when he has hand-edited it) and should grow without
disturbing the opening he approved.

usage: python3 append_lane.py Broken --tracks 5 [--dry]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = json.load(open(os.path.join(HERE, 'lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANE_DIR = os.path.join(ROOT, 'lanes')
SERVED = json.load(open(os.path.join(LANE_DIR, '_served.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  rest window, not a permanent ban


def camelot(k, m):
    MAJ = {0:'8B',1:'3B',2:'10B',3:'5B',4:'12B',5:'7B',6:'2B',7:'9B',8:'4B',9:'11B',10:'6B',11:'1B'}
    MIN = {0:'5A',1:'12A',2:'7A',3:'2A',4:'9A',5:'5A',6:'11A',7:'6A',8:'1A',9:'8A',10:'3A',11:'10A'}
    if k is None or m is None:
        return None
    return (MAJ if m == 1 else MIN).get(int(k))


def kdist(a, b):
    if not a or not b:
        return 0
    return min((int(a[:-1]) - int(b[:-1])) % 12, (int(b[:-1]) - int(a[:-1])) % 12) + (0 if a[-1] == b[-1] else 1)


def main():
    lane = sys.argv[1]
    want = int(sys.argv[sys.argv.index('--tracks') + 1]) if '--tracks' in sys.argv else 5
    dry = '--dry' in sys.argv
    cfg = LANES[lane]
    pid = cfg['playlist_id']

    cur = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in cur.get('items') or []]
    have = [t.get('id') for t in rows if t.get('id')]
    last = None
    for t in reversed(rows):
        f = FEAT.get(t.get('id') or '')
        if f and f.get('tempo'):
            last = f; anchor = t; break
    if not last:
        print('cannot read any tempo in this lane — abort'); sys.exit(1)
    bpm0 = float(last['tempo'])
    print(f'[{lane}] current {len(have)} tracks, anchor {str(anchor.get("name"))[:34]} at {bpm0} bpm')

    banned = served.banned(cfg=cfg) | set(have)
    arts = [a.lower() for a in cfg['artists']]
    pool = []
    for tid, r in FEAT.items():
        if tid in banned or not r.get('tempo') or not r.get('name'):
            continue
        art = str(r.get('artists') or '').lower()
        if arts and not any(a in art for a in arts):
            continue
        if any(x in art or x in str(r.get('name') or '').lower() for x in cfg.get('avoid', [])):
            continue
        t = float(r['tempo'])
        if t > cfg.get('halve_above', 400):
            t /= 2
        if not (bpm0 - 1 <= t <= bpm0 + 8):
            continue
        pool.append({'id': tid, 'bpm': round(t, 1), 'cam': camelot(r.get('key'), r.get('mode')),
                     'name': r['name'], 'art': r.get('artists'),
                     'dur': (r.get('duration_ms') or 0) / 60000})
    pool.sort(key=lambda x: x['bpm'])
    print(f'[{lane}] {len(pool)} unserved candidates between {bpm0 - 1} and {bpm0 + 8} bpm')

    out, used_count, cur_bpm, cur_cam = [], {}, bpm0, last and camelot(last.get('key'), last.get('mode'))
    for tr in pool:
        if len(out) >= want:
            break
        a = str(tr['art']).split(',')[0].strip().lower()
        if used_count.get(a, 0) >= 1:
            continue
        if tr['bpm'] - cur_bpm > 3:
            continue
        if kdist(cur_cam, tr['cam']) > 2:
            continue
        out.append(tr); used_count[a] = 1; cur_bpm = tr['bpm']; cur_cam = tr['cam']

    if not out:
        print('nothing left to append — harvest more artists'); return
    for i, t in enumerate(out, 1):
        print(f'  +{i}. {t["bpm"]:6.1f} {str(t["name"])[:34]:34s} {str(t["art"])[:26]}')
    if dry:
        print('(dry run)'); return
    print('APPEND ->', str(execute('SPOTIFY_ADD_ITEMS_TO_PLAYLIST',
          {'playlist_id': pid, 'uris': ','.join(f'spotify:track:{t["id"]}' for t in out)}))[:70])
    time.sleep(2)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    print('VERIFY ->', len(got.get('items') or []), 'tracks total')
    SERVED.setdefault('lanes', {})[lane] = sorted(set(SERVED['lanes'].get(lane, [])) | {t['id'] for t in out})
    json.dump(SERVED, open(os.path.join(LANE_DIR, '_served.json'), 'w'), indent=1)
    print(f'[registry] {lane} bans {len(SERVED["lanes"][lane])} tracks')


if __name__ == '__main__':
    main()
