#!/usr/bin/env python3
"""Upload a playlist cover through Composio's connector MCP, byte-clean.

The image never enters an LLM context: this script reads the JPEG from disk, base64s it,
opens a streamable-HTTP MCP session against connect.composio.dev and calls
COMPOSIO_PROXY_EXECUTE -> PUT /playlists/{id}/images. Tokens are read from Hermes' token
store and never printed.
"""
import base64
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import urllib.error

HOME = os.path.expanduser('~')
TOK = os.path.join(HOME, '.hermes/mcp-tokens/composio.json')
META = os.path.join(HOME, '.hermes/mcp-tokens/composio.meta.json')
CLI = os.path.join(HOME, '.hermes/mcp-tokens/composio.client.json')
MCP = 'https://connect.composio.dev/mcp'


def load():
    return json.load(open(TOK)), json.load(open(CLI))


def refresh(tok, cli):
    meta = json.load(open(META))
    ep = meta['token_endpoint']
    data = urllib.parse.urlencode({
        'grant_type': 'refresh_token',
        'refresh_token': tok['refresh_token'],
        'client_id': cli['client_id'],
    }).encode()
    req = urllib.request.Request(ep, data=data, headers={'Content-Type': 'application/x-www-form-urlencoded'})
    with urllib.request.urlopen(req, timeout=30) as r:
        new = json.load(r)
    new.setdefault('refresh_token', tok['refresh_token'])
    new['expires_at'] = time.time() + new.get('expires_in', 3600) - 60
    json.dump(new, open(TOK, 'w'))
    os.chmod(TOK, 0o600)
    return new


def token():
    tok, cli = load()
    if tok.get('expires_at', 0) < time.time() + 30:
        tok = refresh(tok, cli)
        print('token refreshed')
    return tok['access_token']


def rpc(url, token, payload, session=None):
    h = {'Content-Type': 'application/json',
         'Accept': 'application/json, text/event-stream',
         'Authorization': f'Bearer {token}',
         'MCP-Protocol-Version': '2025-06-18'}
    if session:
        h['mcp-session-id'] = session
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=h)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read().decode()
            return r.status, dict(r.headers), body
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode()


def parse(body):
    for line in body.splitlines():
        if line.startswith('data: '):
            try:
                return json.loads(line[6:])
            except Exception:
                pass
    try:
        return json.loads(body)
    except Exception:
        return {}


def main(playlist_id, image_path):
    t = token()
    status, headers, body = rpc(MCP, t, {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize',
                                         'params': {'protocolVersion': '2025-06-18',
                                                    'capabilities': {},
                                                    'clientInfo': {'name': 'hermes-cover', 'version': '1'}}})
    session = headers.get('mcp-session-id') or headers.get('Mcp-Session-Id')
    print('init', status, 'session', bool(session))
    if status != 200:
        print(body[:300]); return 1
    rpc(MCP, t, {'jsonrpc': '2.0', 'method': 'notifications/initialized'}, session)

    b64 = base64.b64encode(open(image_path, 'rb').read()).decode()
    print('image bytes', os.path.getsize(image_path), 'b64 chars', len(b64))
    call = {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/call',
            'params': {'name': 'COMPOSIO_PROXY_EXECUTE',
                       'arguments': {'toolkit_slug': 'spotify',
                                     'endpoint': f'/playlists/{playlist_id}/images',
                                     'method': 'PUT',
                                     'body': {'image': b64}}}}
    status, headers, body = rpc(MCP, t, call, session)
    print('call', status)
    res = parse(body)
    txt = json.dumps(res)[:600]
    print(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
