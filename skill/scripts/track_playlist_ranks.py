#!/usr/bin/env python3
"""Track Spotify search rank + follower counts for curated playlists.

Appends a JSONL record per (playlist, keyword, market) to
~/Music/spotify/rank_log.jsonl and prints a summary table.

Spotify/Composio rate-limit quirk: rapid consecutive searches return EMPTY
item lists — always retry on empty (5s waits) and keep >=1.2s between calls.

Usage: python3 track_playlist_ranks.py
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tools'))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, os, sys, time, uuid, urllib.request, datetime

ENV = ENV_FILE
MCP = 'https://backend.composio.dev/v3/mcp/e2379623-462c-4360-9a3a-a6926fec2c0d/mcp?user_id=pg-test-e5564c7b-9911-493f-8c05-6d421da7549e'
LOG = os.path.join(ROOT, 'rank_log.jsonl')

LIVE_TARGETS = {
    # Live lane playlists as of 2026-11-16 (verified against GET /me/playlists
    # through the proxy: the account holds exactly these five lanes plus
    # Classical). Room, Peak, Sun and Signal were retired and their playlists
    # deleted; tracking them logged weeks of null rows that read as a rank
    # collapse. Add a lane here only when it has a live shell.
    'Haze':      {'id': '5Da14GhMSe8MEtyzEUM9ul', 'keywords': ['haze', 'leftfield electronica']},
    'Broken':    {'id': '0YdYdYdm6bUtWOIRhplWZu', 'keywords': ['broken', 'electro breaks']},
    'Deep':      {'id': '4Wa8OJMKtLtdZV28nP9ir2', 'keywords': ['deep', 'deep house']},
    'Drift':     {'id': '54wT4k3eOBKOpH0gTRMEvY', 'keywords': ['drift', 'ambient drone']},
    'Trip':      {'id': '08045rJHF7CwPDhNm6AoKe', 'keywords': ['trip', 'colombian bolero']},
}
TARGETS = LIVE_TARGETS
MARKETS = ['DE', 'US', 'GB']


def read_key():
    for line in open(ENV):
        if line.startswith('COMPOSIO_API_KEY='):
            return line.split('=', 1)[1].strip().strip('"').strip("'")
    raise SystemExit('COMPOSIO_API_KEY not found in ~/.hermes/.env')


KEY = read_key()
sid = None


def _parse(raw):
    if not raw:
        return None
    try:
        return json.loads(raw)
    except Exception:
        pass
    for line in raw.splitlines():
        if line.startswith('data:'):
            try:
                return json.loads(line[5:].strip())
            except Exception:
                continue
    return None


def mcp(method, params=None, notify=False):
    global sid
    body = {'jsonrpc': '2.0', 'method': method}
    if params is not None:
        body['params'] = params
    if not notify:
        body['id'] = str(uuid.uuid4())
    headers = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream', 'x-api-key': KEY}
    if sid:
        headers['Mcp-Session-Id'] = sid
    last = None
    for _ in range(3):
        try:
            req = urllib.request.Request(MCP, data=json.dumps(body).encode(), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=60) as r:
                if 'Mcp-Session-Id' in r.headers:
                    sid = r.headers['Mcp-Session-Id']
                return _parse(r.read().decode())
        except Exception as e:
            last = e
            time.sleep(2)
    raise last


def call(name, args):
    r = mcp('tools/call', {'name': name, 'arguments': args})
    try:
        return json.loads(r['result']['content'][0]['text'])
    except Exception:
        return r


def dig(o, *path):
    for p in path:
        if isinstance(o, dict) and p in o:
            o = o[p]
        else:
            return None
    return o


def search_items(kw, market, limit=10):
    """Search playlists with retry-on-empty (rate-limit workaround).

    NOTE: Spotify search rejects limit>10 with 400 'Invalid limit' —
    keep limit=10; ranking is therefore top-10 based.
    """
    items = []
    for attempt in range(4):
        res = call('SPOTIFY_SEARCH_FOR_ITEM', {'q': kw, 'type': ['playlist'], 'limit': limit, 'market': market})
        dd = res.get('data') or {}
        dd = dd.get('data') or dd
        items = (dd.get('playlists', {}) or {}).get('items') or []
        if items:
            return items
        time.sleep(5)
    return items


def main():
    mcp('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'hermes-rank', 'version': '1.0'}})
    time.sleep(0.4)
    mcp('notifications/initialized', {}, notify=True)

    ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    rows = []
    for name, t in TARGETS.items():
        r = call('SPOTIFY_GET_PLAYLIST', {'playlist_id': t['id']})
        d = dig(r, 'data', 'data') or dig(r, 'data') or {}
        followers = dig(d, 'followers', 'total')
        # The connector reports a dead id as successful=false with the Spotify
        # error nested inside an "error" STRING, so the old check on
        # data.data.status_code never matched and dead lanes logged weeks of
        # nulls that read as a rank collapse (2026-11-16). Match the 404 anywhere.
        if followers is None and '404' in json.dumps(r):
            gone = {'ts': ts, 'type': 'gone', 'playlist': name, 'id': t['id'],
                    'playlist_name': None, 'keyword': None, 'market': None,
                    'position': None, 'n_seen': 0, 'followers': None}
            rows.append(gone)
            with open(LOG, 'a') as f:
                f.write(json.dumps(gone) + '\n')
            print(f'{name}: GONE (404 on {t["id"]}) - update TARGETS')
            continue
        for kw in t['keywords']:
            for market in MARKETS:
                items = search_items(kw, market)
                pos = None
                for i, p in enumerate(items, 1):
                    if p and p.get('id') == t['id']:
                        pos = i
                        break
                rec = {'ts': ts, 'playlist': name, 'keyword': kw, 'market': market,
                       'position': pos, 'n_seen': len(items), 'followers': followers}
                rows.append(rec)
                with open(LOG, 'a') as f:
                    f.write(json.dumps(rec) + '\n')
                time.sleep(1.5)
        print(f'{name}: followers={followers}')

    print()
    print(f"{'playlist':<13}{'keyword':<36}{'market':<7}{'rank':<6}{'seen':<5}")
    for r in rows:
        if r.get('type') == 'gone':
            continue
        pos = str(r['position']) if r['position'] else '—'
        print(f"{r['playlist']:<13}{r['keyword'][:34]:<36}{r['market']:<7}{pos:<6}{r['n_seen']:<5}")
    print()
    print('log appended ->', LOG)


if __name__ == '__main__':
    main()
