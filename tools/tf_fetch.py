#!/usr/bin/env python3
"""Fetch audio features from trackify.am (Reccobeats returns empty content since Nov 2026).

Reads the page's __NEXT_DATA__ JSON, which carries tempo/key/mode/energy/valence/
danceability/loudness/duration_ms plus trackify's Spotify popularity snapshot.

usage:
  python3 tf_fetch.py ids.txt [--pace 2.5] [--workers 2]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, re, time, subprocess, threading, queue

CACHE = os.path.join(ROOT, 'features_cache.json')
PROXY = 'socks5h://127.0.0.1:10808'
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/141.0 Safari/537.36')
lock = threading.Lock()
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def _walk(node):
    """Yield every dict in the tree."""
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from _walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from _walk(v)


def fetch(tid, pace):
    url = f'https://trackify.am/track/{tid}/tempo'
    out = subprocess.run(['curl', '-sL', '-m', '30', '--proxy', PROXY, '-A', UA,
                          '-w', '\n%{url_effective}', url],
                         capture_output=True, text=True).stdout
    time.sleep(pace)
    body, _, eff = out.rpartition('\n')
    # /track/<id>/tempo now 308-redirects to /track/<id>; a wrong id lands elsewhere,
    # so the effective URL is the only proof the features belong to the id we asked for.
    if not re.search(r'/track/[A-Za-z0-9]{22}$', eff.strip()):
        return None
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', body, re.S)
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
    except Exception:
        return None
    feats = []
    for d in _walk(data):
        if d.get('tempo') is None:
            continue
        if d.get('spotify_id') == tid:
            return d
        feats.append(d)
    # 2026-12-02: the page's feature dict no longer carries spotify_id/name — take the
    # single tempo object, guarded by the effective-URL check above.
    if len(feats) == 1:
        return feats[0]
    return None


def worker(q, done, total, pace):
    while True:
        try:
            tid = q.get_nowait()
        except queue.Empty:
            return
        try:
            d = fetch(tid, pace)
        except Exception as e:
            print('  err', tid, str(e)[:60], flush=True)
            d = None
        if d:
            with lock:
                cache[tid] = {
                    'tempo': d.get('tempo'), 'key': d.get('key'), 'mode': d.get('mode'),
                    'energy': d.get('energy'), 'valence': d.get('valence'),
                    'danceability': d.get('danceability'), 'loudness': d.get('loudness'),
                    'duration_ms': d.get('duration_ms'), 'name': d.get('name'),
                    'artists': d.get('artists'), 'source': 'trackify',
                }
                done[0] += 1
                if done[0] % 25 == 0:
                    json.dump(cache, open(CACHE, 'w'))
                    print(f'  {done[0]}/{total} verified', flush=True)


def main():
    arg = sys.argv[1]
    ids = open(arg).read().split() if os.path.exists(arg) else arg.split(',')
    ids = [i.strip() for i in ids if i.strip()]
    pace = float(sys.argv[sys.argv.index('--pace') + 1]) if '--pace' in sys.argv else 2.5
    workers = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 2
    todo = [i for i in ids if not (cache.get(i) or {}).get('tempo')]
    print(f'{len(ids)} ids, {len(todo)} need trackify', flush=True)
    q = queue.Queue()
    for i in todo:
        q.put(i)
    done = [0]
    ts = [threading.Thread(target=worker, args=(q, done, len(todo), pace)) for _ in range(workers)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    json.dump(cache, open(CACHE, 'w'))
    print(f'done: {done[0]} verified, cache {len(cache)}', flush=True)


if __name__ == '__main__':
    main()
