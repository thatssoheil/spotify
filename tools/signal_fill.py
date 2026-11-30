#!/usr/bin/env python3
"""Fill Signal with the tracks that had no home.

Everything verified, never-served and left over after the lanes were cut — preferred
when the artist already appears somewhere in his orbit, one per artist, tempo-ordered
so it still plays as a run rather than a pile.

usage: python3 signal_fill.py [--tracks 18]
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
BAN_ARTISTS = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow', 'adam beyer', 'monolink')

want = int(sys.argv[sys.argv.index('--tracks') + 1]) if '--tracks' in sys.argv else 18

banned = set(SERVED.get('archive', []))
for v in SERVED.get('lanes', {}).values():
    banned |= set(v)

affinity = set()
for lane, cfg in LANES.items():
    affinity |= {a.lower() for a in cfg.get('artists', [])}

rows = []
for tid, r in FEAT.items():
    if tid in banned or not r.get('tempo') or not r.get('name'):
        continue
    art = str(r.get('artists') or '')
    low = art.lower()
    if any(b in low for b in BAN_ARTISTS):
        continue
    if (r.get('duration_ms') or 0) < 150000:
        continue
    if any(x in low for x in ('drake', 'dj mix', 'karaoke', 'sped up', 'slowed')):
        continue
    rows.append({'id': tid, 'bpm': round(float(r['tempo']), 1), 'name': r['name'], 'art': art,
                 'near': any(a in low for a in affinity),
                 'E': r.get('energy') or 0})

near_rows = [r for r in rows if r['near']] or rows
near_rows.sort(key=lambda x: x['bpm'])
# stratify across the whole tempo range so Signal is a spread of leftovers, not one corner
out, seen_art = [], set()
step = max(1, len(near_rows) // want)
i = 0
while len(out) < want and i < len(near_rows):
    r = near_rows[i]; i += step
    a = r['art'].split(',')[0].strip().lower()
    if a in seen_art:
        continue
    seen_art.add(a); out.append(r)
if len(out) < want:               # top up if the stride ran out
    for r in near_rows:
        if len(out) >= want: break
        a = r['art'].split(',')[0].strip().lower()
        if a in seen_art: continue
        seen_art.add(a); out.append(r)

out.sort(key=lambda x: x['bpm'])
print(f'Signal candidates: {len(rows)} | picked {len(out)}')
for i, r in enumerate(out, 1):
    print(f'  {i:2d}. {r["bpm"]:6.1f} {str(r["name"])[:38]:38s} {str(r["art"])[:30]:30s} near={r["near"]}')
if '--dry' in sys.argv:
    sys.exit(0)

pid = LANES['Signal']['playlist_id']
print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS',
      {'playlist_id': pid, 'uris': ','.join(f'spotify:track:{r["id"]}' for r in out)}))[:70])
time.sleep(2)
got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
print('VERIFY ->', len(got.get('items') or []), 'tracks in Signal')
SERVED.setdefault('lanes', {})['Signal'] = sorted(set(SERVED['lanes'].get('Signal', [])) | {r['id'] for r in out})
json.dump(SERVED, open(os.path.join(LANE_DIR, '_served.json'), 'w'), indent=1)
