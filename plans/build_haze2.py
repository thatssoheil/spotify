import json, statistics as st, collections

F = json.load(open('features_cache.json'))
L = json.load(open('tools/lanes.json'))

wanted = [
    'Plucked From the Ground, Towards the Sun',
    'Ultimate Lovestory Fantasy',
    'I Neva Seen',
    'Dreams',
    'By My Side',
    'Yamaha',
    'Something',
    'Time to Move Close',
    'Bodies Meld Together',
    'Soared Straight Through Me',
    'Yellow Acid - Octa & Eris 303 Mix',
    'Acheless VIP',
]

by_name = collections.defaultdict(list)
for tid, r in F.items():
    if r.get('name') and r.get('tempo'):
        by_name[r['name']].append(tid)

tracks, missing = [], []
for nm in wanted:
    ids = by_name.get(nm) or []
    if not ids:
        missing.append(nm); continue
    tid = max(ids, key=lambda i: F[i].get('pop') or 0)
    f = F[tid]
    tracks.append({'id': tid, 'bpm': round(float(f['tempo']), 2), 'name': nm,
                   'artist': ', '.join(f.get('artists') or []), 'pop': f.get('pop')})

print('missing:', missing)
for t in tracks:
    print(f"  {t['bpm']:6.1f} {t['pop']:>7} {t['name'][:38]:38s} {t['artist'][:32]}")

plan = {
    'lane': 'Haze',
    'playlist_id': L['Haze']['playlist_id'],
    'rationale': ('Haze was carrying seven records under 120,000 and a 97,000 median. It now runs 116 to 130 with every '
                  'track above the floor and a median near 168,000 — the woozy, vocal-fragment end of the lane his likes '
                  'point at (Aleksandir, Jeigo, Octo Octa, Huerco S., Palmbomen II) rather than the crate-digging end. '
                  'No harvest was needed once the floor replaced the old reach for the obscure.'),
    'tracks': [{'id': t['id'], 'bpm': t['bpm'], 'name': t['name'], 'artist': t['artist'],
                'why': f"{t['pop']:,} — fit at this rung, above the floor"} for t in tracks],
    'notes': ('The slow opening below 115 BPM could not survive: its best records (Headache 436,000, Huerco S. 294,000) '
              'sit at 100-102 and the pool has nothing legal between 104 and 115, so the lane starts where the chain '
              'holds rather than where it would like to. Loidis stayed banned — hookless dub, rejected twice.'),
}

json.dump(plan, open('plans/haze2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
v = [t['pop'] for t in tracks]
print(len(v), 'tracks | median', int(st.median(v)), '| min', min(v), '| max', max(v))
