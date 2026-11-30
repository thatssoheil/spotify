#!/usr/bin/env python3
"""Refresh liked-songs snapshot for Soheil's Spotify and diff against previous.

Standing curation loop (requested 2026-10-06): before generating ANY new
recommendation batch, run this to see what the user saved since last snapshot.
New likes are the ground-truth vote on delivered batches.

Usage:
    source ~/.hermes/hermes-agent/activate >/dev/null 2>&1
    python ~/.hermes/skills/media/spotify/scripts/refresh_likes.py [--plays]

Snapshot file: ~/.hermes/spotify/likes_snapshot.json (overwritten on success).
"""
import sys, os, json, collections

SNAP = os.path.expanduser('~/.hermes/spotify/likes_snapshot.json')

def get_all(c, path, cap=5000):
    items, offset, limit = [], 0, 50
    while True:
        data = c.request('GET', path, params={'limit': limit, 'offset': offset})
        batch = data.get('items', [])
        items.extend(batch)
        total = data.get('total') or 0
        if offset + limit >= total or not batch or len(items) >= cap:
            break
        offset += limit
    return items

def _load_spotify_client():
    """SpotifyClient from wherever the plugin currently lives.

    Oct 2026: the plugin moved out of core into the user plugins dir
    (~/.hermes/plugins/spotify) with renamed modules. Load it as a synthetic
    package (the same trick plugins/plugin_loader.py uses) so its relative
    imports work, and fall back to the legacy core location.
    """
    sys.path.insert(0, os.path.expanduser('~/.hermes/hermes-agent'))
    pkg_dir = os.path.expanduser('~/.hermes/plugins/spotify')
    if os.path.isfile(os.path.join(pkg_dir, 'spotify_client.py')):
        import importlib.util as _ilu
        import importlib.machinery as _ilm
        spec = _ilm.ModuleSpec('hermes_spotify_plugin', None, is_package=True)
        spec.submodule_search_locations = [pkg_dir]
        if 'hermes_spotify_plugin' not in sys.modules:
            sys.modules['hermes_spotify_plugin'] = _ilu.module_from_spec(spec)
        from hermes_spotify_plugin.spotify_client import SpotifyClient
        return SpotifyClient
    from plugins.spotify.client import SpotifyClient  # legacy core layout
    return SpotifyClient


def main():
    SpotifyClient = _load_spotify_client()
    c = SpotifyClient()

    saved = get_all(c, '/me/tracks')
    rows = []
    for it in saved:
        t = it.get('track') or {}
        rows.append({
            'added': (it.get('added_at') or '')[:10],
            'name': t.get('name', ''),
            'artists': ', '.join(a.get('name', '') for a in (t.get('artists') or [])),
            'album': (t.get('album') or {}).get('name', ''),
            'uri': t.get('uri', ''),
        })

    old = []
    if os.path.exists(SNAP):
        try:
            data = json.load(open(SNAP))
            old = data.get('all', data if isinstance(data, list) else [])
        except Exception:
            old = []

    old_uris = {r.get('uri') for r in old if r.get('uri')}
    old_keys = {(r.get('name'), r.get('artists')) for r in old}
    new_uris = {r['uri'] for r in rows if r['uri']}
    new_keys = {(r['name'], r['artists']) for r in rows}

    new = [r for r in rows
           if not (r['uri'] in old_uris or (r['name'], r['artists']) in old_keys)]
    removed = [r for r in old
               if not (r.get('uri') in new_uris or (r.get('name'), r.get('artists')) in new_keys)]

    print(f"TOTAL LIKES: {len(rows)} (was {len(old) if old else 'no snapshot'})")
    if old:
        print(f"NEW LIKES ({len(new)}):")
        for r in new:
            print(f"  + {r['added']}  {r['name']} — {r['artists']} [{r['album']}]  {r['uri']}")
        print(f"REMOVED ({len(removed)}):")
        for r in removed:
            print(f"  - {r.get('added','')}  {r.get('name')} — {r.get('artists')}")
    else:
        print('baseline saved (no previous snapshot to diff).')

    years = collections.Counter(r['added'][:4] for r in rows)
    print('BY-YEAR:', dict(sorted(years.items())))

    if '--plays' in sys.argv:
        try:
            rp = c.request('GET', '/me/player/recently-played', params={'limit': 50})
            items = rp.get('items', [])
            seq = []
            for it in items:
                tr = it.get('track') or {}
                seq.append((it.get('played_at', '')[5:16].replace('T', ' '),
                            tr.get('name', ''),
                            ', '.join(a.get('name', '') for a in (tr.get('artists') or []))))
            out = []
            for ts, nm, ar in seq:
                if out and out[-1][1] == nm and out[-1][2] == ar:
                    out[-1] = (out[-1][0], nm, ar, out[-1][3] + 1)
                else:
                    out.append((ts, nm, ar, 1))
            print(f'--- RECENT PLAYS (last {len(items)}, consecutive dupes collapsed) ---')
            for ts, nm, ar, n in out[:25]:
                print(f"  {ts}  {nm} — {ar}" + (f'  (x{n})' if n > 1 else ''))
        except Exception as e:
            print('plays fetch failed:', str(e)[:120])

    os.makedirs(os.path.dirname(SNAP), exist_ok=True)
    json.dump({'fetched_at': __import__('datetime').datetime.now().isoformat(),
               'total': len(rows), 'all': rows},
              open(SNAP, 'w'), ensure_ascii=False, indent=1)
    print(f'snapshot updated: {SNAP}')

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('FAILED:', str(e)[:300])
        sys.exit(1)
