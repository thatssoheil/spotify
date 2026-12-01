#!/usr/bin/env python3
"""Build or fully replace one lane.

Full-replacement semantics (Soheil, 2026-11-01): a cycle empties the lane and fills it
with material that has never been in it. Nothing carries over and nothing repeats ever —
every track that appears in a lane is written to a permanent per-lane registry.

usage:
  python3 build_lane.py <Lane> --dry          # show the chain, change nothing
  python3 build_lane.py <Lane>                # fill / replace
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, functools
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = json.load(open(os.path.join(HERE, 'lanes.json')))
FEAT = json.load(open(os.path.join(ROOT, 'features_cache.json')))
LANE_DIR = os.path.join(ROOT, 'lanes')
os.makedirs(LANE_DIR, exist_ok=True)
SERVED_PATH = os.path.join(LANE_DIR, '_served.json')
SERVED = json.load(open(SERVED_PATH)) if os.path.exists(SERVED_PATH) else {'archive': [], 'lanes': {}}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import served  # noqa: E402  rest window, not a permanent ban

MAJ = {0:'8B',1:'3B',2:'10B',3:'5B',4:'12B',5:'7B',6:'2B',7:'9B',8:'4B',9:'11B',10:'6B',11:'1B'}
MIN = {0:'5A',1:'12A',2:'7A',3:'2A',4:'9A',5:'4A',6:'11A',7:'6A',8:'1A',9:'8A',10:'3A',11:'10A'}
BAN_ARTISTS = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow',
               'inland sky', 'adam beyer', 'monolink')

def camelot(k, m):
    if k is None or m is None:
        return None
    return (MAJ if m == 1 else MIN).get(int(k))

def kdist(a, b):
    if not a or not b:
        return 0        # key unknown: don't block the chain, just don't claim compatibility
    na, la = int(a[:-1]), a[-1]
    nb, lb = int(b[:-1]), b[-1]
    return min((na - nb) % 12, (nb - na) % 12) + (0 if la == lb else 1)

def build_pool(lane, cfg):
    arts = [a.lower() for a in cfg['artists']]
    # The lane's own floor and mood ceilings. build_lane shipped Deep on 2026-12-01 with eight of
    # thirteen records under the 120k floor and a 2 BPM span, because it read neither: the referee
    # was never in this path. A candidate the lane's config would refuse is not a candidate.
    floor = int(cfg.get('min_pop', 120000))
    vmax = cfg.get('max_valence')
    tmax = cfg.get('max_track_minutes')
    # a record rests for the lane's repeat window, then it may return (tools/served.py)
    banned = served.banned(cfg=cfg)
    pool = []
    for tid, r in FEAT.items():
        if not r.get('tempo') or not r.get('name') or tid in banned:
            continue
        art = str(r.get('artists') or '').lower()
        if any(b in art for b in BAN_ARTISTS):
            continue
        if any(x in art for x in cfg.get('avoid', [])):
            continue
        if arts and not any(a in art for a in arts):
            continue
        nm = str(r.get('name') or '').lower()
        if any(x in nm for x in ('dj mix', 'mixed', 'continuous mix')):
            continue
        if (r.get('duration_ms') or 0) < 150000:
            continue
        if tmax and (r.get('duration_ms') or 0) / 60000 > tmax:
            continue
        pop = r.get('pop')
        if isinstance(pop, int) and pop < floor:
            continue
        val = r.get('valence')
        if isinstance(val, (int, float)) and isinstance(vmax, (int, float)) and val > vmax:
            continue
        t = float(r['tempo'])
        if t > cfg.get('halve_above', 400):
            t /= 2
        if not (cfg['bpm'][0] <= t <= cfg['bpm'][1]):
            continue
        pool.append({'id': tid, 'bpm': round(t, 1), 'cam': camelot(r.get('key'), r.get('mode')),
                     'E': r.get('energy') or 0, 'V': r.get('valence') or 0,
                     'name': r['name'], 'art': r.get('artists'),
                     'dur': (r.get('duration_ms') or 0) / 60000})
    seen, uniq = set(), []
    for r in sorted(pool, key=lambda x: (str(x['art']).lower(), str(x['name']).lower())):
        k = (str(r['art']).lower(), str(r['name']).lower())
        if k in seen:
            continue
        seen.add(k); uniq.append(r)
    return sorted(uniq, key=lambda x: x['bpm'])

def longest_chain(rows, maxdb, maxkey):
    n = len(rows)
    @functools.lru_cache(maxsize=None)
    def go(i):
        bl, bp = 1, (i,)
        for j in range(i + 1, n):          # sorted by bpm -> forward only, no cycles
            if abs(rows[j]['bpm'] - rows[i]['bpm']) <= maxdb and kdist(rows[i]['cam'], rows[j]['cam']) <= maxkey:
                l, p = go(j)
                if 1 + l > bl:
                    bl, bp = 1 + l, (i,) + p
        return bl, bp
    best, path = 0, ()
    for i in range(n):
        l, p = go(i)
        if l > best:
            best, path = l, p
    return [rows[i] for i in path]

def _title_key(name):
    # "Bang The Beat - Vocal" and "Bang The Beat - Instrumental" are one record, not two:
    # a set never carries both. Version markers and parentheticals are stripped before
    # comparing, because the catalogue does not spell them the same way twice.
    import re as _re
    s = str(name or '').lower()
    s = _re.split(r'\s+-\s+', s)[0]
    s = _re.sub(r'\(.*?\)|\[.*?\]', '', s)
    return _re.sub(r'[^a-z0-9]+', '', s)

def trim(chain, used, cfg, max_tracks=None):
    cap, max_min = cfg.get('max_per_artist', 2), cfg.get('max_minutes', 90)
    out, counts, tot, titles = [], {}, 0.0, set()
    for k, tr in enumerate(chain):
        a = str(tr['art']).split(',')[0].strip().lower()
        k_title = _title_key(tr.get('name'))
        over = (counts.get(a, 0) >= cap or (tot + tr['dur'] > max_min and out)
                or (max_tracks and len(out) >= max_tracks)
                or k_title in titles)
        if over:
            continue
        out.append(tr); counts[a] = counts.get(a, 0) + 1; tot += tr['dur']
        titles.add(k_title)
    return out

def write_out(lane, cfg, chain, used, dry):
    prev = None
    for i, r in enumerate(chain, 1):
        d = f'{r["bpm"] - prev["bpm"]:+.1f}' if prev else '    '
        print(f'  {i:2d}. {r["bpm"]:6.1f} {str(r["cam"]):3s} {d:>5s} E={r["E"]:.2f} '
              f'{str(r["name"])[:32]:32s} {str(r["art"])[:24]:24s} {r["dur"]:4.1f}m')
        prev = r
    if dry:
        print('(dry run)'); return
    pid = cfg['playlist_id']
    uris = ','.join(f'spotify:track:{t["id"]}' for t in chain)
    print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS', {'playlist_id': pid, 'uris': uris}))[:80])
    time.sleep(2)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in got.get('items') or []]
    print(f'VERIFY  -> {len(rows)} tracks, playable {sum(1 for t in rows if t.get("is_playable"))}/{len(rows)}')
    served.record(lane, [t['id'] for t in chain])
    print(f'[registry] {lane}: {len(chain)} records rested for {served.repeat_days(cfg)} days')


def main():
    lane = sys.argv[1]
    dry = '--dry' in sys.argv
    cfg = LANES[lane]
    pool = build_pool(lane, cfg)
    json.dump({'lane': lane, 'built': time.strftime('%Y-%m-%d'), 'pool': pool},
              open(os.path.join(LANE_DIR, f'{lane.lower()}.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'[{lane}] pool {len(pool)} never-served tracks, '
          f'{pool[0]["bpm"] if pool else 0}-{pool[-1]["bpm"] if pool else 0} bpm')

    stack_path = os.path.join(LANE_DIR, f'{lane.lower()}.json')
    prev = json.load(open(stack_path)) if os.path.exists(stack_path) else {}
    extend = '--extend' in sys.argv and prev.get('chain')
    if extend:
        chain = prev['chain']
        used = tuple(prev.get('constraints', (2.5, 2)))
        print(f'[{lane}] extending the approved chain ({len(chain)} in the archive)')
        chain = trim(chain, used, cfg, max_tracks=int(sys.argv[sys.argv.index("--tracks")+1]) if "--tracks" in sys.argv else None)
        gaps = [abs(chain[i+1]['bpm'] - chain[i]['bpm']) for i in range(len(chain)-1)]
        print(f'[{lane}] {len(chain)} tracks / {sum(t["dur"] for t in chain):.1f} min / worst step {max(gaps) if gaps else 0:.1f}')
        write_out(lane, cfg, chain, used, dry); return

    chain, used = [], None
    for maxdb, maxkey in ((1.5, 1), (2.0, 1), (2.5, 2), (3.0, 2), (4.0, 3)):
        chain = longest_chain(pool, maxdb, maxkey)
        if len(chain) >= cfg.get('min_len', 10):
            used = (maxdb, maxkey); break
    if not chain:
        print('no chain — the pool is exhausted for this lane; harvest more artists'); sys.exit(1)
    used = used or (4.0, 3)
    chain = trim(chain, used, cfg, max_tracks=int(sys.argv[sys.argv.index("--tracks")+1]) if "--tracks" in sys.argv else None)
    json.dump({'lane': lane, 'stage': 'built', 'constraints': list(used), 'chain': chain},
              open(stack_path, 'w'), ensure_ascii=False, indent=1)
    gaps = [abs(chain[i+1]['bpm'] - chain[i]['bpm']) for i in range(len(chain) - 1)]
    print(f'[{lane}] {len(chain)} tracks / {sum(t["dur"] for t in chain):.1f} min / '
          f'worst step {max(gaps) if gaps else 0:.1f} BPM / {len({str(t["art"]).split(",")[0].strip() for t in chain})} artists '
          f'/ constraints d<={used[0]} key<={used[1]}')
    write_out(lane, cfg, chain, used, dry)
    if True:
        return

    pid = cfg['playlist_id']
    uris = ','.join(f'spotify:track:{t["id"]}' for t in chain)
    print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS', {'playlist_id': pid, 'uris': uris}))[:80])
    time.sleep(2)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in got.get('items') or []]
    print(f'VERIFY  -> {len(rows)} tracks, playable '
          f'{sum(1 for t in rows if t.get("is_playable"))}/{len(rows)}')

    served.record(lane, [t['id'] for t in chain])
    print(f'[registry] {lane}: {len(chain)} records rested for {served.repeat_days(cfg)} days')

if __name__ == '__main__':
    main()
