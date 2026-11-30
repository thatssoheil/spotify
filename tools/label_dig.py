#!/usr/bin/env python3
"""Walk record labels instead of searching artists — discovery with zero Spotify calls.

WHY: `harvest.py` discovers by artist name, two SEARCH_FOR_ITEM queries per roster entry. That is
the metered bucket (169 artists = 338 searches, a day's allowance in one morning), and it returns
whatever Spotify's relevance ranking thinks the artist is, including name collisions. This music is
catalogued by label and release, so walking a label's release list is both cheaper and better
targeted: MusicBrainz is free (1 req/s, 503 not 429) and Discogs allows 60/min authenticated.

Output is a candidate list, not a playlist: artist, title, year, label, format. Resolution to Spotify
URIs happens later, only for the finalists, at one search each.

usage:
  python3 tools/label_dig.py --labels Metroplex "Underground Resistance" Transmat --since 1994
  python3 tools/label_dig.py --lanes Broken --since 2015 --out .tmp/broken_labels.txt
"""
import sys, os, json, time, urllib.parse, urllib.request, urllib.error

ROOT = os.path.expanduser('~/.hermes/spotify')
UA = 'SoheilSpotifyLanes/1.0 ( personal lane curation; soheil.fakour@gmail.com )'
MB = 'https://musicbrainz.org/ws/2'

# Labels that actually define the lanes. Not exhaustive — a roster entry, not a rule.
LANE_LABELS = {
    'Broken': ['Metroplex', 'Underground Resistance', 'Transmat', 'Clone', 'CPU Records',
               'Frustrated Funk', 'Shipwrec', 'Solar One Music', 'Breakin\' Records',
               'Direct Beat', 'Electrix Records', 'Pandisc', 'Bunker Records', 'Viewlexx',
               'Murder Capital', 'Shipway', 'Trust', 'Zone Records'],
    'Deep': ['Innervisions', 'Anjunadeep', 'Bedrock Records', 'Lost & Found', 'Sudbeat',
             'Einmusika', 'Traum Schallplatten', 'Cocoon Recordings', 'Get Physical Music',
             'Mobilee', 'Parquet Recordings', 'Plattenbank', 'Vivrant', 'Oddity'],
}


def get(url, tries=3):
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read() or b'{}')
        except urllib.error.HTTPError as e:
            if e.code == 503 and n < tries - 1:      # MusicBrainz throttling, not a failure
                time.sleep(2 + 2 * n)
                continue
            raise
        except Exception:
            if n == tries - 1:
                raise
            time.sleep(1.5)


def label_id(name):
    q = urllib.parse.quote(f'label:"{name}"')
    d = get(f'{MB}/label/?query={q}&fmt=json&limit=5')
    labels = d.get('labels') or []
    if not labels:
        return None, None
    best = max(labels, key=lambda l: l.get('score', 0) or 0)
    return best.get('id'), best.get('name')


def releases(mbid, since, cap=300):
    out, offset = [], 0
    while offset < cap:
        d = get(f'{MB}/release?label={mbid}&fmt=json&limit=100&offset={offset}'
                f'&inc=artist-credits')
        batch = d.get('releases') or []
        if not batch:
            break
        for r in batch:
            date = (r.get('date') or '')[:4]
            year = int(date) if date.isdigit() else 0
            if year and year < since:
                continue
            for credit in (r.get('artist-credit') or []):
                nm = credit.get('name') or (credit.get('artist') or {}).get('name')
                if nm:
                    out.append({'artist': nm, 'title': r.get('title'), 'year': year,
                                'label': None, 'format': r.get('status'),
                                'id': r.get('id'), 'tracks': r.get('track-count')})
                    break
        offset += 100
        if len(batch) < 100:
            break
        time.sleep(1.05)                              # be a good citizen: ~1 req/s
        time.sleep(1.05)
    return out


def main():
    argv = sys.argv[1:]
    labels, since, lane = [], 1990, None
    out_path = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--labels':
            i += 1
            while i < len(argv) and not argv[i].startswith('--'):
                labels.append(argv[i]); i += 1
            continue
        if a == '--lanes':
            lane = argv[i + 1]; labels = LANE_LABELS.get(lane, []); i += 2; continue
        if a == '--since':
            since = int(argv[i + 1]); i += 2; continue
        if a == '--out':
            out_path = argv[i + 1]; i += 2; continue
        i += 1

    if not labels:
        print('no labels — pass --labels A B C or --lanes <Lane>'); return

    rows, seen = [], set()
    for name in labels:
        try:
            mbid, resolved = label_id(name)
        except Exception as e:
            print(f'  {name}: lookup failed ({e})'); continue
        if not mbid:
            print(f'  {name}: no MusicBrainz label match'); continue
        try:
            rel = releases(mbid, since)
        except Exception as e:
            print(f'  {resolved}: release walk failed ({e})'); continue
        for r in rel:
            key = (r['artist'].lower(), (r['title'] or '').lower())
            if key in seen:
                continue
            seen.add(key)
            r['label'] = resolved
            rows.append(r)
        print(f'  {resolved:<28} {len(rel):>4} releases since {since}')
        time.sleep(1.05)

    rows.sort(key=lambda r: (r['label'], r['year'], r['artist']))
    print(f'\n{len(rows)} unique artist/release candidates across {len(labels)} labels — '
          f'0 Spotify calls')
    for r in rows[:40]:
        print(f"  {r['year'] or '----'}  {r['artist'][:28]:28s} — {str(r['title'])[:44]:44s} "
              f"[{r['label']}]{'' if r['tracks'] is None else f' {r['tracks']}tr'}")
    if len(rows) > 40:
        print(f'  … {len(rows) - 40} more')

    if out_path:
        with open(out_path, 'w') as fh:
            for r in rows:
                fh.write(json.dumps(r) + '\n')
        print(f'\nwritten: {out_path}')


if __name__ == '__main__':
    main()
