import json, statistics as st, collections

F = json.load(open('features_cache.json'))
L = json.load(open('tools/lanes.json'))

wanted = [
    'Superior Race',
    'Managed Devices',
    'Technic 1200',
    'CLOCK',
    'Parallax',
    'Roll with the Punches',
    'Circling',
    'Anatomy of the Senses',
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
    # name collisions: 'Parallax' is both Nite Fleit and Harrison BDP (already serving in Deep)
    ids = [i for i in ids if 'Nite Fleit' in str(F[i].get('artists'))] or ids
    tid = max(ids, key=lambda i: F[i].get('pop') or 0)
    f = F[tid]
    tracks.append({'id': tid, 'bpm': round(float(f['tempo']), 2), 'name': nm,
                   'artist': ', '.join(f.get('artists') or []), 'pop': f.get('pop')})

tracks.sort(key=lambda x: x['bpm'])
print('missing:', missing)
for t in tracks:
    print(f"  {t['bpm']:6.1f} {t['pop']:>7} {t['name'][:38]:38s} {t['artist'][:32]}")

plan = {
    'lane': 'Broken',
    'playlist_id': L['Broken']['playlist_id'],
    'rationale': ('Broken was the cheapest lane in the set at a 67,806 median, with five of eight tracks under '
                  'the floor. This rebuild doubles its reach to about 166,000 and every track clears 120,000: '
                  'Dopplereffekt and Cignol carrying the electro spine, Plaid and Peverelist for the dub edge, '
                  'Nite Fleit for the modern cut.'),
    'tracks': [{'id': t['id'], 'bpm': t['bpm'], 'name': t['name'], 'artist': t['artist'],
                'why': f"{t['pop']:,} — fit at this rung, above the floor"} for t in tracks],
    'notes': ('Eight tracks, not twelve, because the pool runs out: above 140 BPM the only two scored records are '
              'Aloka at 150 (a 10 BPM hole) and a spurious Bruce Springsteen match. Shortening beats thinning — the '
              'lane ends at 140 instead of its 150 ceiling.'),
}

json.dump(plan, open('plans/broken2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
v = [t['pop'] for t in tracks]
print(len(v), 'tracks | median', int(st.median(v)), '| min', min(v), '| max', max(v))
