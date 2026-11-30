#!/usr/bin/env python3
"""Attach a popularity score to every track we know, so curation can weigh reach.

Spotify no longer returns `popularity` through the connector, so the proxy is Deezer's
`rank` (0-1,000,000): a stream-weighted figure that still separates a track people
actually return to from one nobody has heard.

Results are cached in features_cache.json as `pop` / `pop_title` / `pop_artist`, so a
track is looked up once and every later design round sees the number.

usage:
  python3 popularity.py --ids-file ids.txt        # one id per line
  python3 popularity.py --lane Haze               # ids currently in a lane
  python3 popularity.py --all                     # every cached track (slow, ~2h)
  python3 popularity.py --report                  # distribution per lane from cache
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, re, unicodedata, urllib.parse, urllib.request
FEAT_PATH = os.path.join(ROOT, 'features_cache.json')
SERVED_PATH = os.path.join(ROOT, 'lanes/_served.json')
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0.0.0 Safari/537.36')


def norm(s):
    s = unicodedata.normalize('NFKD', str(s or ''))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r'\s*[\(\[].*?[\)\]]', ' ', s)          # drop (Remix), [Live]
    s = re.sub(r'\s*-\s*(remix|edit|mix|version|instrumental|extended)\b.*$', ' ', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return ' '.join(s.split())


def deezer(query, timeout=12):
    url = 'https://api.deezer.com/search?' + urllib.parse.urlencode({'q': query, 'limit': 8})
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r).get('data') or []


def lookup(name, artist):
    """Best Deezer match for a title+artist pair, or None."""
    if not name or not artist:
        return None
    want_t, want_a = norm(name), norm(str(artist).split(',')[0])
    try:
        rows = deezer(f'{name} {str(artist).split(",")[0]}')
    except Exception:
        return None
    best, best_score = None, 0.0
    for row in rows:
        t = norm(row.get('title'))
        a = norm((row.get('artist') or {}).get('name'))
        score = 0.0
        if t == want_t:
            score += 0.6
        elif want_t and (want_t in t or t in want_t):
            score += 0.35
        if a == want_a:
            score += 0.4
        elif want_a and (want_a in a or a in want_a):
            score += 0.2
        if row.get('rank') and score > best_score:
            best, best_score = row, score
    if best and best_score >= 0.5:
        return {'pop': int(best['rank']), 'pop_title': best.get('title'),
                'pop_artist': (best.get('artist') or {}).get('name')}
    return None


def fetch(ids, workers=6, pause=0.0):
    from concurrent.futures import ThreadPoolExecutor, as_completed
    import threading
    FEAT = json.load(open(FEAT_PATH))
    todo = [i for i in ids if i in FEAT and 'pop' not in FEAT[i]]
    print(f'{len(ids)} ids, {len(todo)} without a popularity score, {workers} workers')
    done = miss = 0
    lock = threading.Lock()

    def one(tid):
        f = FEAT[tid]
        arts = f.get('artists')
        first = arts[0] if isinstance(arts, list) and arts else str(arts or '').strip('[]').split(',')[0].strip("'\" ")
        for attempt in range(3):
            got = lookup(f.get('name'), first)
            if got is not None:
                return tid, got
            time.sleep(0.5 * (attempt + 1))
        return tid, None

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(one, t): t for t in todo}
        for n, fut in enumerate(as_completed(futs), 1):
            tid, got = fut.result()
            with lock:
                if got:
                    FEAT[tid].update(got); done += 1
                else:
                    FEAT[tid]['pop'] = None; miss += 1
            if n % 100 == 0:
                json.dump(FEAT, open(FEAT_PATH, 'w'), indent=1)
                print(f'  {n}/{len(todo)}  scored {done}  unmatched {miss}', flush=True)
    json.dump(FEAT, open(FEAT_PATH, 'w'), indent=1)
    print(f'done: {done} scored, {miss} unmatched')
    return FEAT


def report(FEAT):
    import statistics as st
    def stats(label, ids):
        v = [FEAT[i]['pop'] for i in ids if i in FEAT and isinstance(FEAT[i].get('pop'), int)]
        if not v:
            print(f'{label:22s} no data'); return
        v.sort()
        q = lambda p: v[min(len(v) - 1, int(len(v) * p))]
        print(f'{label:22s} n={len(v):4d}  median {st.median(v):8.0f}  p25 {q(.25):8.0f}  '
              f'p75 {q(.75):8.0f}  p90 {q(.9):8.0f}')
    for lane, cfg in LANES.items():
        stats(lane, cfg.get('_ids', []))
    if os.path.exists(os.path.join(ROOT, 'plays_ids.txt')):
        stats('played by him', open(os.path.join(ROOT, 'plays_ids.txt')).read().split())


if __name__ == '__main__':
    FEAT = json.load(open(FEAT_PATH))
    if '--report' in sys.argv:
        for lane, cfg in LANES.items():
            d = None
        import sqlite3
        db = sqlite3.connect(os.path.join(ROOT, 'taste.db'))
        for lane, cfg in LANES.items():
            try:
                cfg['_ids'] = json.load(open(os.path.join(ROOT, f'lanes/{lane.lower()}_ids.json')))
            except FileNotFoundError:
                pass
        report(FEAT)
        sys.exit(0)
    if '--ids-file' in sys.argv:
        ids = [x.strip() for x in open(sys.argv[sys.argv.index('--ids-file') + 1]) if x.strip()]
        fetch(ids); sys.exit(0)
    if '--all' in sys.argv:
        fetch(list(FEAT)); sys.exit(0)
    if '--lane' in sys.argv:
        lane = sys.argv[sys.argv.index('--lane') + 1]
        sys.path.insert(0, SKILL_SCRIPTS)
        from refresh_likes import execute
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS',
                    {'playlist_id': LANES[lane]['playlist_id'], 'limit': 50, 'offset': 0})
        ids = [(r.get('item') or {}).get('id') for r in d.get('items') or []]
        fetch([i for i in ids if i]); sys.exit(0)
    print(__doc__)
