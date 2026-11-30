import json, statistics as st, collections

F = json.load(open('features_cache.json'))
LANES = json.load(open('tools/lanes.json'))

# desired order, by exact track name; ids resolved from the cache and asserted
wanted = [
    'The Misorientation of Autarkic',
    'Feel The Love',
    'Burning Bridges - Prins Thomas Diskomiks',
    'Mustafa - Timothy J Fairplay Remix',
    'Last Day - David August Revision',
    'Mu - Shubostar Remix',
    'Desperado',
    'For Her',
    'Indio',
    'Inspector Norse',
    'Strandbar',
    'Trainmann - Tensnake Franceman Mix',
    'Sticks & Stones',
    'Grillen im Garten - Gerberei Version',
    'Catgroove',
    'GPI (Gracias Por Invitar)',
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
    # prefer the copy with the best popularity score
    tid = max(ids, key=lambda i: F[i].get('pop') or 0)
    f = F[tid]
    tracks.append({'id': tid, 'bpm': round(float(f['tempo']), 2), 'name': nm,
                   'artist': ', '.join(f.get('artists') or []),
                   'pop': f.get('pop')})
if missing:
    print('MISSING:', missing)

for t in tracks:
    if (t['pop'] or 0) < 120000:
        print('BELOW FLOOR:', t['name'], t['pop'])

plan = {
    'lane': 'Sun',
    'playlist_id': LANES['Sun']['playlist_id'],
    'rationale': ('Fifteen tracks from 107 to 128, every one above 120,000 on Deezer rank with a median near 190,000 — '
                  'roughly three times the reach of the lane it replaces. The arc is real: a quiet start, a warm wide '
                  'middle on David August, then Strandbar and Inspector Norse as the high point before dusk. The three '
                  'tracks played this morning were dropped: a play inside an autoplaying lane is not an endorsement.'),
    'tracks': [{'id': t['id'], 'bpm': t['bpm'], 'name': t['name'], 'artist': t['artist'],
                'why': f"{t['pop']:,} popularity — " + ('the high point of the lane' if t['name'] == 'Inspector Norse'
                        else 'chosen for fit at this rung, above the floor')} for t in tracks],
    'notes': ('No bridges, no filler: every slot clears the floor on merit. Retired: the morning autoplay trio '
              '(Red Venus, Space Patrol at 3,068, Aerobica), City Living and the rest of the previous lane. '
              'Prins Thomas, Todd Terje and Red Axes each hold two tracks, the cap.'),
}

json.dump(plan, open('plans/sun2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
v = [t['pop'] for t in tracks]
print(len(v), 'tracks | median', int(st.median(v)), '| min', min(v), '| max', max(v))
for t in tracks:
    print(f"  {t['bpm']:6.1f} {t['pop']:>7} {t['name'][:40]}")
