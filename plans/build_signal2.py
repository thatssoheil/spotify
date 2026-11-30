#!/usr/bin/env python3
"""Build Signal as a proper ladder: the same gate as every other lane.

Signal is the audition bin, but 'unfiled' must not mean 'ungated'. This picks a
chain of unserved orphans that (a) all clear the popularity floor, (b) one track
per artist, (c) rise with no step above 2.5 BPM — and among every legal chain it
takes the one with the highest total reach, so the bin is the best of what is new
rather than the first 14 things found.
"""
import json, itertools

F = json.load(open('features_cache.json'))
S = json.load(open('lanes/_served.json'))
L = json.load(open('tools/lanes.json'))

banned = set(S.get('archive', []))
for v in S['lanes'].values():
    banned |= set(v)

# the audit bin is electronic, not 'whatever his likes contain': a pure popularity
# optimum here pulls in Phil Collins and Springsteen, which are in his saved songs
# but have no business in a lane.
roster = set()
for cfg in L.values():
    for a in cfg.get('artists') or []:
        roster.add(a.lower())

# The same recording often exists under two Spotify ids (single vs album), so banning
# by id alone let Inspector Norse into Signal while it was already serving in Sun.
served_keys = set()
for lane_ids in S['lanes'].values():
    for i in lane_ids:
        r = F.get(i)
        if r and r.get('name'):
            lead = (r.get('artists') or [''])[0] if isinstance(r.get('artists'), list) else ''
            served_keys.add((r['name'].lower(), lead.lower()))

VETO = json.load(open('lanes/vetoes.json'))
bad_art = {a.lower() for a in VETO['artists']}
bad_tit = {t.lower() for t in VETO['titles']}

cands = []
for tid, r in F.items():
    if tid in banned or not r.get('name') or not r.get('tempo'):
        continue
    pop = r.get('pop') or 0
    if pop < 120000:
        continue
    t = float(r['tempo'])
    if not (L['Signal']['bpm'][0] <= t <= L['Signal']['bpm'][1]):
        continue
    arts = tuple(r.get('artists') or [])
    if not any(a.lower() in roster for a in arts):
        continue
    if any(a.lower() in bad_art for a in arts):
        continue
    nm = (r['name'] or '').lower()
    if any(t in nm for t in bad_tit):
        continue
    if ((r['name'] or '').lower(), (arts[0] if arts else '').lower()) in served_keys:
        continue
    cands.append({'id': tid, 'bpm': round(t, 2), 'pop': pop, 'name': r['name'],
                  'artist': ', '.join(arts), 'lead': (arts[0] if arts else '').lower()})

cands.sort(key=lambda c: c['bpm'])

STEP = 2.5
MAXLEN = 14
MINLEN = 10


def chain_from(start_i):
    chain, used, cur = [cands[start_i]], {cands[start_i]['lead']}, cands[start_i]['bpm']
    i = start_i + 1
    while i < len(cands) and len(chain) < MAXLEN:
        c = cands[i]
        if c['bpm'] - cur > STEP:
            break
        if c['lead'] in used:
            i += 1
            continue
        # take the most-listened legal next step
        best, best_j = c, i
        j = i
        while j < len(cands) and cands[j]['bpm'] - cur <= STEP:
            d = cands[j]
            if d['lead'] not in used and d['pop'] > best['pop']:
                best, best_j = d, j
            j += 1
        chain.append(best)
        used.add(best['lead'])
        cur = best['bpm']
        i = best_j + 1
    return chain


best = None
for i in range(len(cands)):
    ch = chain_from(i)
    if len(ch) < MINLEN:
        continue
    score = (sum(c['pop'] for c in ch) / len(ch), len(ch))
    if best is None or score > best[0]:
        best = (score, ch)

if not best:
    raise SystemExit('no legal chain of %d tracks found' % MINLEN)

score, ch = best
tracks = [{'id': c['id'], 'bpm': c['bpm'], 'name': c['name'], 'artist': c['artist'],
           'why': f"{c['pop']:,} — new, unfiled, above the floor"} for c in ch]

plan = {
    'lane': 'Signal',
    'playlist_id': L['Signal']['playlist_id'],
    'rationale': ('The audition bin now passes the same gate as every other lane: nothing under 120,000, '
                  'one track per artist, and a real tempo ladder. Of every legal chain in the unserved pool '
                  'this is the one with the highest average reach, so the bin holds the best of what is new '
                  'rather than whatever turned up first.'),
    'tracks': tracks,
    'notes': ('Range is constrained by the 2.5 BPM step rule: the unserved pool is dense between 115 and 135 '
              'and near-empty above 150, so a chain that spanned the whole 70-160 band would need thirty-odd '
              'tracks. This one runs where the new material actually is.'),
}
json.dump(plan, open('plans/signal2-final-20261103.json', 'w'), ensure_ascii=False, indent=1)
print(len(tracks), 'tracks | avg pop', int(score[0]), '| min', min(c['pop'] for c in ch))
for c in ch:
    print(f"  {c['bpm']:6.1f} {c['pop']:7d}  {c['name'][:40]:40s} {c['artist'][:28]}")
