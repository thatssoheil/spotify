import json

F = json.load(open('features_cache.json'))
p = json.load(open('plans/forge2-full-20261103.json'))

# the 17,990 hold is exactly the kind of record he told us to stop serving
p['tracks'] = [t for t in p['tracks'] if t['name'] != 'Hacker - Umwelt Remix']

tid = '0J0FhbUPbiddqk4xbrIDrh'  # Binary Finary - 1998 (Anfisa Letyago Remix)
f = F[tid]
p['tracks'].append({
    'id': tid,
    'bpm': round(float(f['tempo']), 2),
    'name': f['name'],
    'artist': ', '.join(f.get('artists') or []),
    'why': '259,949 — replaces a 17,990 hold; trance-rave propulsion, the shape a gym peak wants',
})
p['tracks'].sort(key=lambda x: x['bpm'])
p['notes'] = (p.get('notes', '') + ' | review 2026-11-04: cut SALOME "Hacker (Umwelt Remix)" '
              '(17,990) — a hold is not a licence to serve the cheap end he rejected.')

json.dump(p, open('plans/forge2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
import statistics as st
v = [F[t['id']]['pop'] for t in p['tracks']]
print(len(v), 'tracks | median', int(st.median(v)), '| min', min(v))
