#!/usr/bin/env python3
"""Backfill a lane to a target length with the best-fitting never-served tracks.

Standing rule (Soheil, 2026-11-02): any track he rejects is replaced by a new, better
fitting one — never just dropped. Replacements are inserted at the position that keeps
the lane's tempo arc ascending, not tacked on the end.

usage: python3 backfill.py Haze --to 11 [--dry]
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
BAN_ARTISTS = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow', 'adam beyer', 'monolink')


def main():
    lane = sys.argv[1]
    target = int(sys.argv[sys.argv.index('--to') + 1]) if '--to' in sys.argv else 11
    dry = '--dry' in sys.argv
    cfg = LANES[lane]
    pid = cfg['playlist_id']

    cur = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in cur.get('items') or []]
    have = [(t.get('id'), t.get('name'), FEAT.get(t.get('id'), {}).get('tempo')) for t in rows if t.get('id')]
    need = target - len(have)
    print(f'[{lane}] {len(have)} tracks, need {need} to reach {target}')
    if need <= 0:
        return

    banned = served.banned(cfg=cfg) | {h[0] for h in have}
    arts = [a.lower() for a in cfg['artists']]
    avoid = cfg.get('avoid', [])
    known = [float(h[2]) for h in have if h[2]]
    if known:
        lo, hi = min(known) - 2, max(known) + 2      # fit the lane as it actually sounds now
    else:
        lo, hi = cfg['bpm']

    pool = []
    for tid, r in FEAT.items():
        if tid in banned or not r.get('tempo') or not r.get('name'):
            continue
        art = str(r.get('artists') or '')
        low = art.lower()
        if any(b in low for b in BAN_ARTISTS) or any(x in low for x in avoid):
            continue
        if arts and not any(a in low for a in arts):
            continue
        t = float(r['tempo'])
        if t > cfg.get('halve_above', 400):
            t /= 2
        if not (lo <= t <= hi):
            continue
        pool.append({'id': tid, 'bpm': round(t, 1), 'name': r['name'], 'art': art,
                     'dur': (r.get('duration_ms') or 0) / 60000})
    if known:
        mid = sorted(known)[len(known) // 2]
        pool.sort(key=lambda x: abs(x['bpm'] - mid))   # closest to the lane's centre first
    else:
        pool.sort(key=lambda x: x['bpm'])
    print(f'[{lane}] {len(pool)} unserved candidates inside {lo}-{hi}')

    picks, used = [], set()
    for p in pool:
        if len(picks) >= need:
            break
        a = p['art'].split(',')[0].strip().lower()
        if a in used:
            continue
        used.add(a); picks.append(p)
    if not picks:
        print('nothing to backfill with — harvest more artists'); return

    for p in picks:
        print(f"  pick {p['bpm']:6.1f}  {p['name'][:36]:36s} {p['art'][:28]}")
    if dry:
        return

    for p in picks:
        # insert where it keeps the tempo order
        pos = len(have)
        for i, (tid, name, bpm) in enumerate(have):
            if bpm and p['bpm'] < float(bpm):
                pos = i
                break
        print(f'  insert {p["name"][:30]} at position {pos + 1}',
              str(execute('SPOTIFY_ADD_ITEMS_TO_PLAYLIST',
                  {'playlist_id': pid, 'uris': f'spotify:track:{p["id"]}', 'position': pos}))[:40])
        have.insert(pos, (p['id'], p['name'], p['bpm']))
        time.sleep(1.5)

    SERVED.setdefault('lanes', {})[lane] = sorted(set(SERVED['lanes'].get(lane, [])) | {p['id'] for p in picks})
    json.dump(SERVED, open(os.path.join(LANE_DIR, '_served.json'), 'w'), indent=1)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    print('VERIFY ->', len(got.get('items') or []), 'tracks')


if __name__ == '__main__':
    main()
