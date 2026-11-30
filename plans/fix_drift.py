import json, statistics as st, sys, os

sys.path.insert(0, os.path.expanduser('~/.hermes/skills/media/spotify/scripts'))
from refresh_likes import execute

F = json.load(open('features_cache.json'))
L = json.load(open('tools/lanes.json'))

d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': L['Drift']['playlist_id'], 'limit': 50, 'offset': 0})
cur = [(r.get('item') or {}) for r in d.get('items') or []]

# the one cheap tail this lane can structurally fix: 6,910 -> a 400k record at the same seam
SWAP = {
    'In The Great Night My Heart Will Go Out': '6MB7zOLjSrtY06e5ykZVGw',  # Alva Noto - A Forest
}

def eff(b):
    ceiling = max(L['Drift']['bpm'])
    return b / 2 if (b > 1.35 * ceiling and ceiling <= 110) else b


tracks = []
for t in cur:
    name = t.get('name')
    if name in SWAP:
        tid = SWAP[name]
        f = F[tid]
        tracks.append({'id': tid, 'bpm': round(float(f['tempo']), 2), 'eff_bpm': round(eff(float(f['tempo'])), 2), 'name': f['name'],
                       'artist': ', '.join(f.get('artists') or []),
                       'why': 'replaces a 6,910 album cut at the same seam — 399,893 and it belongs in this lane'})
        continue
    f = F.get(t['id'], {})
    tracks.append({'id': t['id'], 'bpm': round(float(f.get('tempo') or 0), 2), 'name': name,
                   'artist': ', '.join(a.get('name') for a in (t.get('artists') or [])),
                   'why': 'held — already in the lane'})

tracks.sort(key=lambda x: eff(x['bpm']))

plan = {
    'lane': 'Drift',
    'playlist_id': L['Drift']['playlist_id'],
    'rationale': ('Drift already sat at a 203,000 median, so this is a repair, not a rebuild: the one '
                  'structurally replaceable cheap cut at the 93 BPM seam becomes Alva Noto at 399,893. '
                  'The three remaining sub-floor tracks are load-bearing — at 71.8, 81.1 and 95.0 BPM every '
                  'popular alternative in the pool jumps more than 2.5 BPM and would break the chain.'),
    'tracks': tracks,
    'notes': ('Structural residue, stated plainly: "Brushed Thoughts" (11,541), "Infinite Shore" (56,231) '
              'and "Something blue" (111,444) stay because no replacement inside their tempo window clears '
              'the floor without a seam failure. Fixing them needs a slow-lane harvest, which Spotify search '
              'and album endpoints are both refusing today (429 QUOTA_EXCEEDED).'),
}

json.dump(plan, open('plans/drift2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
v = [F[t['id']].get('pop') for t in tracks]
vv = [x for x in v if isinstance(x, int)]
print(len(tracks), 'tracks | median', int(st.median(vv)), '| min', min(vv), '| under120k', sum(1 for x in vv if x < 120000))
