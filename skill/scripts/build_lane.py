#!/usr/bin/env python3
"""Build (or refresh) one lane: beat-matched chain from its verified stack.

    cp <skill>/templates/lanes.json ./lanes.json     # once, then edit ids/artists
    python3 build_lane.py Haze --dry                 # inspect the chain
    python3 build_lane.py Haze                       # fill + rename + describe + verify

Reads `lanes.json` and the tempo cache from the working directory (override with
LANE_DIR). Writes the lane's stack to ~/Music/spotify/lanes/<lane>.json so later
refreshes are rotations rather than re-harvests.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tools'))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, functools

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_SCRIPTS = HERE if os.path.exists(os.path.join(HERE, 'refresh_likes.py')) \
    else SKILL_SCRIPTS
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute  # noqa: E402

SC = os.environ.get('LANE_DIR', os.getcwd())
LANES = json.load(open(os.path.join(SC, 'lanes.json')))
FEAT = json.load(open(os.path.join(SC, 'features_cache.json')))
STACK_DIR = os.path.join(ROOT, 'lanes')
os.makedirs(STACK_DIR, exist_ok=True)

MAJ = {0: '8B', 1: '3B', 2: '10B', 3: '5B', 4: '12B', 5: '7B',
       6: '2B', 7: '9B', 8: '4B', 9: '11B', 10: '6B', 11: '1B'}
MIN = {0: '5A', 1: '12A', 2: '7A', 3: '2A', 4: '9A', 5: '4A',
       6: '11A', 7: '6A', 8: '1A', 9: '8A', 10: '3A', 11: '10A'}
# substring artist matching produces false positives — keep extending this
BAN_ARTISTS = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow',
               'inland sky', 'adam beyer', 'monolink')
BAD_NAME = ('dj mix', 'mixed', 'continuous mix')


def camelot(k, m):
    if k is None or m is None:
        return None
    return (MAJ if m == 1 else MIN).get(int(k))


def kdist(a, b):
    if not a or not b:
        return 9
    return min((int(a[:-1]) - int(b[:-1])) % 12,
               (int(b[:-1]) - int(a[:-1])) % 12) + (0 if a[-1] == b[-1] else 1)


def build_pool(lane):
    cfg = LANES[lane]
    arts = [a.lower() for a in cfg['artists']]
    pool = []
    for tid, r in FEAT.items():
        if not r.get('tempo') or not r.get('name'):
            continue
        art = str(r.get('artists') or '').lower()
        if any(b in art for b in BAN_ARTISTS):
            continue
        if not any(a in art for a in arts):
            continue
        if any(x in str(r['name']).lower() for x in BAD_NAME):
            continue
        if (r.get('duration_ms') or 0) < 150000:   # mix excerpts / snippets
            continue
        t = float(r['tempo'])
        if cfg.get('halve_above') and t > cfg['halve_above']:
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
        seen.add(k)
        uniq.append(r)
    return sorted(uniq, key=lambda x: x['bpm'])


def longest_chain(rows, maxdb, maxkey):
    n = len(rows)

    @functools.lru_cache(maxsize=None)
    def go(i):
        best, path = 1, (i,)
        # strictly forward over a bpm-sorted pool: equal-BPM neighbours both ways
        # would recurse forever
        for j in range(i + 1, n):
            if abs(rows[j]['bpm'] - rows[i]['bpm']) <= maxdb \
                    and kdist(rows[i]['cam'], rows[j]['cam']) <= maxkey:
                l, p = go(j)
                if 1 + l > best:
                    best, path = 1 + l, (i,) + p
        return best, path

    best, path = 0, ()
    for i in range(n):
        l, p = go(i)
        if l > best:
            best, path = l, p
    return [rows[i] for i in path]


if __name__ == '__main__':
    lane = sys.argv[1]
    dry = '--dry' in sys.argv
    cfg = LANES[lane]
    pool = build_pool(lane)
    json.dump({'lane': lane, 'built': time.strftime('%Y-%m-%d'), 'pool': pool},
              open(os.path.join(STACK_DIR, f'{lane.lower()}.json'), 'w'),
              ensure_ascii=False, indent=1)
    print(f'[{lane}] verified pool: {len(pool)} tracks, '
          f'{pool[0]["bpm"] if pool else 0}-{pool[-1]["bpm"] if pool else 0} bpm')

    chain, used = [], None
    for maxdb, maxkey in ((1.5, 1), (2.0, 1), (2.5, 2), (3.0, 2), (4.0, 3)):
        chain = longest_chain(pool, maxdb, maxkey)
        if len(chain) >= cfg.get('min_len', 12):
            used = (maxdb, maxkey)
            break
    if not chain:
        print('no chain — harvest more artists for this lane')
        sys.exit(1)
    used = used or (4.0, 3)

    # a lane, not a label showcase: cap repeats and runtime, but never break a join
    cap = cfg.get('max_per_artist', 2)
    max_min = cfg.get('max_minutes', 95)
    trimmed, counts, tot_min = [], {}, 0.0
    for k, tr in enumerate(chain):
        a = str(tr['art']).split(',')[0].strip().lower()
        nxt = chain[k + 1] if k + 1 < len(chain) else None
        pruned = trimmed[-1] if trimmed else None
        connect_ok = (nxt is None or pruned is None or
                      (abs(nxt['bpm'] - pruned['bpm']) <= used[0]
                       and kdist(pruned['cam'], nxt['cam']) <= used[1]))
        over = counts.get(a, 0) >= cap or (tot_min + tr['dur'] > max_min and trimmed)
        if over and (connect_ok or not trimmed):
            continue
        trimmed.append(tr)
        counts[a] = counts.get(a, 0) + 1
        tot_min += tr['dur']
    chain = trimmed

    gaps = [abs(chain[i + 1]['bpm'] - chain[i]['bpm']) for i in range(len(chain) - 1)]
    artists = len({str(t['art']).split(',')[0].strip() for t in chain})
    print(f'[{lane}] worst step {max(gaps) if gaps else 0:.1f} BPM | artists {artists}')
    print(f'[{lane}] chain {len(chain)} tracks / {sum(x["dur"] for x in chain):.1f} min '
          f'/ constraints d<={used[0]} key<={used[1]}')
    prev = None
    for i, r in enumerate(chain, 1):
        d = f"{r['bpm'] - prev['bpm']:+.1f}" if prev else '    '
        kd = f'k{kdist(prev["cam"], r["cam"])}' if prev else '  '
        print(f"  {i:2d}. {r['bpm']:6.1f} {str(r['cam']):3s} {d:>5s} {kd:3s} "
              f"E={r['E']:.2f} {str(r['name'])[:32]:32s} {str(r['art'])[:24]:24s} {r['dur']:4.1f}m")
        prev = r
    json.dump({'lane': lane, 'constraints': used, 'chain': chain},
              open(os.path.join(SC, f'chain_{lane.lower()}.json'), 'w'), indent=1)
    if dry:
        print('(dry run — nothing written to Spotify)')
        sys.exit(0)

    pid = cfg['playlist_id']
    uris = ','.join(f"spotify:track:{t['id']}" for t in chain)
    print('UPDATE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS',
                                   {'playlist_id': pid, 'uris': uris}))[:100])
    time.sleep(1.5)
    print('META   ->', str(execute('SPOTIFY_CHANGE_PLAYLIST_DETAILS',
                                   {'playlist_id': pid, 'name': lane,
                                    'description': cfg['description']}))[:100])
    time.sleep(1.5)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = got.get('items', [])
    name = execute('SPOTIFY_GET_PLAYLIST', {'playlist_id': pid}).get('name')
    playable = sum(1 for r in rows if (r.get('item') or {}).get('is_playable'))
    print(f'VERIFY -> name={name!r} count={len(rows)} playable={playable}/{len(rows)}')
