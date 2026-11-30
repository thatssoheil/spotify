#!/usr/bin/env python3
"""Turn a label walk into a ranked shortlist without spending a single Spotify search.

Stage 1 (label_dig): MusicBrainz label -> releases -> (artist, title, year, label). Free, ~1 req/s.
Stage 2 (this file): Deezer album lookup per release -> tracks with ISRC, duration and `rank`.

`rank` is the same 0-1,000,000 stream-weighted figure `popularity.py` stores as `pop`, so the lane's
reach floor can be applied *before* anything touches Spotify. Whatever survives is what gets
resolved to a Spotify id, one `isrc:` search per record instead of one artist search per roster name.

Output is JSONL: {artist, title, album, year, label, isrc, deezer_track, deezer_album, rank, duration}.

usage:
  python3 tools/label_resolve.py --lanes Broken [--since 1994] [--floor 40000] [--out .tmp/x.jsonl]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, threading, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import label_dig

DZ = 'https://api.deezer.com'

# Deezer's published ceiling is ~50 requests / 5 s per IP, but the *error* it returns when busy is
# code 4, which costs seconds of backoff — far more than pacing properly. Hold a global ~8 req/s.
_LOCK = threading.Lock()
_NEXT = [0.0]
RATE = 8.0


def _permit():
    with _LOCK:
        now = time.monotonic()
        wait = _NEXT[0] - now
        if wait > 0:
            time.sleep(wait)
            now += wait
        _NEXT[0] = now + 1.0 / RATE


def dz(path, tries=3):
    for n in range(tries):
        _permit()
        try:
            req = urllib.request.Request(f'{DZ}{path}', headers={'User-Agent': label_dig.UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.loads(r.read() or b'{}')
            if isinstance(d, dict) and d.get('error'):
                code = (d['error'] or {}).get('code')
                if code == 4 and n < tries - 1:          # quota: back off
                    time.sleep(2 * (n + 1)); continue
                return None
            return d
        except urllib.error.HTTPError as e:
            if e.code == 429 and n < tries - 1:
                time.sleep(2 * (n + 1)); continue
            return None
        except Exception:
            if n < tries - 1:
                time.sleep(1); continue
            return None


def norm(s):
    import re
    return re.sub(r'[^a-z0-9]+', ' ', str(s or '').lower()).strip()


def resolve_release(rel):
    """Deezer album -> its tracks, best match by title."""
    q = urllib.parse.quote(f'artist:"{rel["artist"]}" album:"{rel["title"]}"')
    d = dz(f'/search/album?q={q}&limit=5')
    albums = (d or {}).get('data') or []
    if not albums:
        q2 = urllib.parse.quote(f'{rel["artist"]} {rel["title"]}')
        albums = ((dz(f'/search/album?q={q2}&limit=5') or {}).get('data') or [])
    if not albums:
        return []
    want_t, want_a = norm(rel['title']), norm(rel['artist'])

    def score(a):
        s = 0
        if norm(a.get('title')) == want_t: s += 3
        elif want_t and want_t in norm(a.get('title')): s += 1
        if norm((a.get('artist') or {}).get('name')) == want_a: s += 3
        return s

    albums.sort(key=score, reverse=True)
    best = albums[0]
    if score(best) < 3:
        return []
    tr = dz(f'/album/{best["id"]}/tracks?limit=100')
    out = []
    for t in (tr or {}).get('data') or []:
        out.append({'artist': (t.get('artist') or {}).get('name') or rel['artist'],
                    'title': t.get('title'), 'album': rel['title'], 'year': rel['year'],
                    'label': rel['label'], 'isrc': t.get('isrc'),
                    'deezer_track': t.get('id'), 'deezer_album': best['id'],
                    'rank': t.get('rank'), 'duration': t.get('duration'),
                    'preview': t.get('preview')})
    return out


def main():
    argv = sys.argv[1:]
    labels, since, floor, out_path, lane = [], 1990, 0, None, None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--labels':
            i += 1
            while i < len(argv) and not argv[i].startswith('--'):
                labels.append(argv[i]); i += 1
            continue
        if a == '--lanes':
            lane = argv[i + 1]; labels = label_dig.LANE_LABELS.get(lane, []); i += 2; continue
        if a == '--since':
            since = int(argv[i + 1]); i += 2; continue
        if a == '--floor':
            floor = int(argv[i + 1]); i += 2; continue
        if a == '--out':
            out_path = argv[i + 1]; i += 2; continue
        i += 1
    if not labels:
        print('pass --lanes <Lane> or --labels A B C'); return

    # stage 1 — labels, free
    releases = []
    for name in labels:
        mbid, resolved = label_dig.label_id(name)
        if not mbid:
            print(f'  {name}: no MusicBrainz match'); continue
        rel = label_dig.releases(mbid, since)
        for r in rel:
            r['label'] = resolved
        releases += rel
        print(f'  {resolved:<26} {len(rel):>4} releases since {since}')
        time.sleep(1.05)
    print(f'\nstage 1: {len(releases)} releases, 0 Spotify calls')

    # stage 2 — Deezer, free (per-IP limits, no daily bucket)
    tracks = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for n, batch in enumerate(ex.map(resolve_release, releases), 1):
            tracks += batch
            if n % 50 == 0:
                print(f'  … {n}/{len(releases)} releases looked up, {len(tracks)} tracks')
    seen, uniq = set(), []
    for t in tracks:
        k = t['isrc'] or f'{norm(t["artist"])}|{norm(t["title"])}'
        if k in seen:
            continue
        seen.add(k); uniq.append(t)
    print(f'stage 2: {len(uniq)} unique tracks with reach, 0 Spotify calls')

    ranked = [t for t in uniq if isinstance(t.get('rank'), int)]
    ranked.sort(key=lambda t: -t['rank'])
    if floor:
        pass_floor = [t for t in ranked if t['rank'] >= floor]
        print(f'\nreach >= {floor:,}: {len(pass_floor)} of {len(ranked)} ranked '
              f'({100 * len(pass_floor) / max(1, len(ranked)):.0f}%)')
        for t in pass_floor[:25]:
            print(f"  {t['rank']:>8,}  {str(t['artist'])[:22]:22s} — {str(t['title'])[:38]:38s} "
                  f"[{t['label']}] {t.get('isrc') or 'no-isrc'}")
        if out_path:
            with open(out_path, 'w') as fh:
                for t in pass_floor:
                    fh.write(json.dumps(t) + '\n')
            print(f'\nwritten: {out_path}  ({len(pass_floor)} rows)')
    else:
        for t in ranked[:20]:
            print(f"  {t['rank']:>8,}  {str(t['artist'])[:22]:22s} — {str(t['title'])[:38]:38s} "
                  f"[{t['label']}]")
        if out_path:
            with open(out_path, 'w') as fh:
                for t in ranked:
                    fh.write(json.dumps(t) + '\n')
            print(f'\nwritten: {out_path}  ({len(ranked)} rows)')


if __name__ == '__main__':
    main()
