#!/usr/bin/env python3
"""Fetch tempo/key/energy/valence for Spotify track ids and merge into the cache.

Source: Reccobeats (free audio-features mirror keyed on Spotify ids).
usage: python3 bpm.py <ids_file|id,id,id> [--workers N]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, threading, queue
import urllib.request

CACHE = os.path.join(ROOT, 'features_cache.json')
PROXY = 'socks5h://127.0.0.1:10808'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0 Safari/537.36'
lock = threading.Lock()
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def opener():
    import socks  # PySocks
    import socket
    socks.set_default_proxy(socks.SOCKS5, '127.0.0.1', 10808, rdns=True)
    socket.socket = socks.socksocket
    return urllib.request.build_opener()


def fetch(ids):
    import subprocess
    url = 'https://api.reccobeats.com/v1/audio-features?ids=' + ','.join(ids)
    out = subprocess.run(['curl', '-s', '-m', '25', '--proxy', PROXY, '-A', UA,
                          '-H', 'Accept: application/json', url],
                         capture_output=True, text=True).stdout
    return json.loads(out)


def worker(q, done, total):
    while True:
        try:
            batch = q.get_nowait()
        except queue.Empty:
            return
        try:
            d = fetch(batch)
            for c in d.get('content', []):
                href = c.get('href') or ''
                tid = href.rstrip('/').split('/')[-1] if href else c.get('id')
                if not tid:
                    continue
                with lock:
                    cache[tid] = {'tempo': c.get('tempo'), 'key': c.get('key'), 'mode': c.get('mode'),
                                  'energy': c.get('energy'), 'valence': c.get('valence'),
                                  'duration_ms': c.get('durationMs')}
                    done[0] += 1
                    if done[0] % 50 == 0:
                        json.dump(cache, open(CACHE, 'w'))
                        print(f'  {done[0]}/{total} verified', flush=True)
        except Exception as e:
            print('  batch failed:', str(e)[:80], flush=True)
        time.sleep(0.4)


def main():
    arg = sys.argv[1]
    ids = open(arg).read().split() if os.path.exists(arg) else arg.split(',')
    ids = [i.strip() for i in ids if i.strip()]
    todo = [i for i in ids if i not in cache or not cache[i].get('tempo')]
    print(f'{len(ids)} ids, {len(todo)} need verification')
    size = 20
    q = queue.Queue()
    for i in range(0, len(todo), size):
        q.put(todo[i:i + size])
    done = [0]
    ts = [threading.Thread(target=worker, args=(q, done, len(todo))) for _ in range(int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 4)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    json.dump(cache, open(CACHE, 'w'))
    print(f'done: {done[0]} verified, cache {len(cache)}')


if __name__ == '__main__':
    main()
