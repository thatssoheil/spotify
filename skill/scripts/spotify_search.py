#!/usr/bin/env python3
"""Search Spotify tracks via the Composio REST executor (standalone, no plugin).

Usage:
    python spotify_search.py "Ann Clue" "CIOZ & Eleonora" ...
    python spotify_search.py --playlists

Data path: COMPOSIO_API_KEY from ~/.hermes/.env; auto-resolves the ACTIVE
Spotify connected account (rotated ids OK). Saves raw results to
~/.hermes/cache/scratch/spot_search_results.json.

Gotchas (Oct 16, 2026):
- Args must be {'q': <str>, 'type': ['track'], 'limit': <=10}; long-form
  'query' returns 400 'missing q'; type as bare string 400s.
- 'popularity' (and some release metadata) comes back None through this
  executor - do not rely on it for underground gating.
- Market is polluted with the account's country (NG) - ignore off-world
  matches (Afrobeats noise on generic queries).
- Space queries >=1.1s; rapid-fire triggers empty results.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tools'))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, urllib.request, urllib.error

ENV = ENV_FILE
BASE = 'https://backend.composio.dev/api/v3.1'
OUT = os.path.expanduser('~/.hermes/cache/scratch/spot_search_results.json')
_ACCOUNT = None


def _key():
    for line in open(ENV):
        if line.startswith('COMPOSIO_API_KEY='):
            return line.split('=', 1)[1].strip()
    raise RuntimeError('COMPOSIO_API_KEY missing from ~/.hermes/.env')


def _api(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, method=method, data=data,
        headers={'x-api-key': _key(), 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{path} -> HTTP {e.code}: {e.read()[:300].decode("utf-8","replace")}')


def account():
    global _ACCOUNT
    if _ACCOUNT:
        return _ACCOUNT
    accs = (_api('GET', '/connected_accounts') or {}).get('items', [])
    spot = [a for a in accs if 'spotify' in json.dumps(a).lower()]
    act = next((a for a in spot if str(a.get('status', '')).upper() == 'ACTIVE'), None)
    if not act:
        raise RuntimeError('no ACTIVE spotify connected account in Composio')
    _ACCOUNT = (act.get('user_id'), act.get('id'))
    return _ACCOUNT


def execute(slug, arguments):
    uid, acc = account()
    b = _api('POST', f'/tools/execute/{slug}',
             {'user_id': uid, 'connected_account_id': acc, 'arguments': arguments})
    if not b.get('successful'):
        raise RuntimeError(f'{slug} failed: {str(b.get("error"))[:300]}')
    d = b.get('data') or {}
    return d.get('data', d) if isinstance(d, dict) else d


def search(query, limit=10):
    d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': query, 'type': ['track'], 'limit': limit})
    tracks = ((d.get('tracks') or {}).get('items')) or []
    return [{
        'artist': ', '.join(a['name'] for a in t.get('artists', [])),
        'title': t.get('name'),
        'album': (t.get('album') or {}).get('name'),
        'year': ((t.get('album') or {}).get('release_date') or '')[:4],
        'pop': t.get('popularity'),
        'uri': t.get('uri'),
    } for t in tracks]


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--playlists':
        d = execute('SPOTIFY_GET_CURRENT_USER_S_PLAYLISTS', {'limit': 50})
        for p in d.get('items', []):
            print(f"{p.get('name')}  |  {p.get('uri')}")
        sys.exit(0)
    results = {}
    for q in args:
        try:
            r = search(q)
            results[q] = r
            print(f'=== {q} ===')
            for t in r:
                print(f"  [{t['pop'] if t['pop'] is not None else '?'}] {t['year'] or '????'}  {t['artist']} - {t['title']}  [{t['album']}]")
                print(f"        {t['uri']}")
        except Exception as e:
            print(f'=== {q} === FAILED: {e}')
        time.sleep(1.3)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(results, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print(f'saved: {OUT}')
