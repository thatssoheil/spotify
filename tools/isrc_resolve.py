#!/usr/bin/env python3
"""Resolve a label shortlist to Spotify ids — one metered search per record, not per artist.

`label_resolve.py` produces rows carrying an ISRC and a Deezer rank. This turns each ISRC into a
Spotify track id with a single `SEARCH_FOR_ITEM` call (`q=isrc:...`), which is the cheapest possible
use of the metered bucket: it returns one specific record or nothing, never a relevance-ranked pile.

Append mode writes the new ids to `lanes/<lane>_harvest.txt` so the existing pipeline (tf_fetch ->
popularity -> pool_audit -> design) picks them up unchanged.

usage:
  python3 tools/isrc_resolve.py --in .tmp/broken_labels.jsonl --lane Broken [--limit N] [--dry]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, re
MAP = os.path.join(ROOT, '.state/isrc_map.json')
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute                       # noqa: E402


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', str(s or '').lower()).strip()


def load_map():
    try:
        return json.load(open(MAP))
    except Exception:
        return {}


def save_map(m):
    os.makedirs(os.path.dirname(MAP), exist_ok=True)
    json.dump(m, open(MAP, 'w'), indent=1, sort_keys=True)


def search_isrc(isrc):
    d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': f'isrc:{isrc}', 'type': ['track'], 'limit': 5})
    items = ((d or {}).get('tracks') or {}).get('items') or []
    return items


def pick(items, artist, title):
    """Accept a hit only if it resembles the row — an ISRC is exact, but covers/edits share none."""
    if not items:
        return None
    want_a, want_t = norm(artist), norm(title)
    best, best_score = None, -1
    for it in items:
        got_a = norm(' '.join(a.get('name', '') for a in it.get('artists') or []))
        got_t = norm(it.get('name'))
        score = 0
        if want_a and (want_a in got_a or got_a in want_a):
            score += 2
        if want_t and (want_t == got_t):
            score += 3
        elif want_t and (want_t in got_t or got_t in want_t):
            score += 1
        if score > best_score:
            best, best_score = it, score
    return best if best_score >= 2 else None


def main():
    argv = sys.argv[1:]
    src = argv[argv.index('--in') + 1] if '--in' in argv else None
    lane = argv[argv.index('--lane') + 1] if '--lane' in argv else None
    limit = int(argv[argv.index('--limit') + 1]) if '--limit' in argv else 10 ** 9
    dry = '--dry' in argv
    if not src or not lane:
        print('need --in <jsonl> --lane <Lane>'); return

    rows = [json.loads(l) for l in open(src) if l.strip()]
    rows = [r for r in rows if r.get('isrc')]
    m = load_map()
    todo = [r for r in rows if r['isrc'] not in m][:limit]
    print(f'{len(rows)} rows with ISRC, {len(todo)} to resolve against Spotify')

    hits, miss, calls = [], 0, 0
    for n, r in enumerate(todo, 1):
        try:
            items = search_isrc(r['isrc'])
            calls += 1
        except Exception as e:
            print(f'  {r["isrc"]}: search failed ({str(e)[:80]})')
            if 'QUOTA' in str(e):
                print('  quota is spent again — stopping here, nothing appended')
                break
            continue
        it = pick(items, r['artist'], r['title'])
        if it:
            m[r['isrc']] = {'id': it['id'], 'name': it.get('name'),
                            'artists': [a.get('name') for a in it.get('artists') or []],
                            'from': r.get('label'), 'rank': r.get('rank')}
            hits.append(it['id'])
        else:
            m[r['isrc']] = None
            miss += 1
        if n % 10 == 0:
            save_map(m)
            print(f'  … {n}/{len(todo)} · {len(hits)} hits · {miss} misses')
        time.sleep(0.25)
    save_map(m)

    print(f'\n{calls} Spotify searches · {len(hits)} resolved · {miss} misses')
    for r in todo:
        v = m.get(r['isrc'])
        if v:
            print(f"  {str(r['artist'])[:22]:22s} — {str(r['title'])[:38]:38s} -> {v['id']}")

    if hits and not dry:
        path = os.path.join(ROOT, f'lanes/{lane.lower()}_harvest.txt')
        have = {l.strip() for l in open(path)} if os.path.exists(path) else set()
        new = [i for i in hits if i not in have]
        if new:
            with open(path, 'a') as fh:
                fh.write('\n'.join(new) + '\n')
            print(f'\nappended {len(new)} ids to {path} — run tf_fetch, then popularity, then pool_audit')
        else:
            print('\nnothing new for the pool')
    elif hits:
        print('\n--dry: nothing appended')


if __name__ == '__main__':
    main()
