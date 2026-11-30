#!/usr/bin/env python3
"""Fill Signal (the audition bin) from verified orphans that already carry a reach score.

Leftovers from every lane's harvest pool that no plan took: tempo-verified, never served,
Deezer reach above the floor (so the bin is not a dump for obscurities), one track per
artist, stratified across the tempo range so it plays as a run rather than a pile.

usage: python3 signal_from_pools.py [--tracks 12] [--floor 150000] [--dry]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
SERVED = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
BAN = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow', 'adam beyer',
       'monolink', 'karaoke', 'sped up', 'slowed', 'dj mix')

want = int(sys.argv[sys.argv.index('--tracks') + 1]) if '--tracks' in sys.argv else 12
floor = int(sys.argv[sys.argv.index('--floor') + 1]) if '--floor' in sys.argv else 150_000

banned = set(SERVED.get('archive', []))
for v in SERVED.get('lanes', {}).values():
    banned |= set(v)


def _lead(r):
    """Lead artist, normalised — the cache stores `artists` as a list OR a stringified list."""
    a = r.get('artists') or ''
    if isinstance(a, list):
        a = a[0] if a else ''
    txt = str(a).strip().strip('[]').replace("'", '').replace('"', '')
    return txt.split(',')[0].strip().lower()


# The same recording carries two Spotify ids (single vs album), so an id-level ban lets a track
# already serving in another lane come back through Signal under its twin — 'You Are In My
# System' sat in Deep and was re-picked here as the Faster Horses mix. Ban the (title, lead)
# pair as well as the id.
banned_names = {((FEAT[i].get('name') or '').strip().lower(), _lead(FEAT[i]))
                for i in banned if i in FEAT}

def artists_of(raw):
    """The harvest pools carry search collisions (a query for 'Privacy' returns Eminem),
    so affinity is matched per artist token, never as a substring of the whole string."""
    txt = str(raw).strip().strip('[]').replace("'", "").replace('"', '')
    return [a.strip().lower() for a in txt.split(',') if a.strip()]

pool = set()
for f in os.listdir(os.path.join(ROOT, 'lanes')):
    if f.endswith('_harvest.txt'):
        pool |= {l.strip() for l in open(os.path.join(ROOT, 'lanes', f)) if l.strip()}

affinity = set()
for lane, cfg in LANES.items():
    affinity |= {a.lower() for a in cfg.get('artists', [])}

rows = []
for tid in pool:
    r = FEAT.get(tid) or {}
    if tid in banned or not r.get('tempo') or not r.get('name'):
        continue
    if ((r.get('name') or '').strip().lower(), _lead(r)) in banned_names:
        continue
    if not isinstance(r.get('pop'), int) or r['pop'] < floor:
        continue
    if (r.get('duration_ms') or 0) < 150_000:
        continue
    art = str(r.get('artists') or '')
    toks = artists_of(art)
    if any(b in art.lower() for b in BAN):
        continue
    rows.append({'id': tid, 'bpm': round(float(r['tempo']), 1), 'name': r['name'],
                 'art': art, 'pop': r['pop'], 'near': any(t in affinity for t in toks)})

near = [r for r in rows if r['near']] or rows
near.sort(key=lambda x: (x['bpm'], -x['pop']))
step = max(1, len(near) // max(1, want))
out, seen = [], set()
i = 0
while len(out) < want and i < len(near):
    r = near[i]
    i += step
    a = r['art'].split(',')[0].strip().lower()
    if a in seen:
        i += 1
        continue
    seen.add(a)
    out.append(r)
out.sort(key=lambda x: x['bpm'])
print(f'candidates {len(rows)} | picked {len(out)} | floor {floor:,}')
for i, r in enumerate(out, 1):
    print(f"  {i:2d}. {r['bpm']:6.1f}  {str(r['name'])[:40]:40s} {r['art'][:34]:34s} pop {r['pop']:,}")
if '--dry' in sys.argv or len(out) < 4:
    sys.exit(0)

pid = LANES['Signal']['playlist_id']
print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS',
      {'playlist_id': pid, 'uris': ','.join(f"spotify:track:{r['id']}" for r in out)}))[:70])
time.sleep(2)
got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
n = len(got.get('items') or [])
print('VERIFY ->', n, 'tracks in Signal')
if n != len(out):
    print('MISMATCH — not recording the registry')
    sys.exit(2)
SERVED.setdefault('lanes', {})['Signal'] = sorted(set(SERVED['lanes'].get('Signal', [])) | {r['id'] for r in out})
json.dump(SERVED, open(os.path.join(ROOT, 'lanes/_served.json'), 'w'), indent=1)
print('registry updated')
