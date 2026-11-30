#!/usr/bin/env python3
"""Validate and apply a Classical-lane refresh plan.

The Classical lane has no tempo band, no reach floor and no artist cap: it is curated by
work and recording. So the referee here checks what that charter actually promises:
exact count, unique ids, ids drawn from the brief's verified candidate table or the lane's
current contents, real runtimes, at most two works per composer, at most three choral
tracks, and the survivor/rotation contract. Then it writes, reads back, and updates
tools/classical.json so the next cycle starts from the truth.

usage:
  python3 classical_apply.py plans/classical-refresh-20261112.json --dry
  python3 classical_apply.py plans/classical-refresh-20261112.json
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, re, time, collections

sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute
LANE_PATH = os.path.join(ROOT, 'tools/classical.json')
BRIEF_GLOB = 'plans/classical-refresh-brief-*.md'   # newest brief wins; older ones stay legal repertoire
TARGET = 12
MIN_MIN, MAX_MIN = 85, 100
MAX_PER_COMPOSER = 2
MAX_VOICES = 3


def fail(msg):
    print('REFUSED —', msg)
    sys.exit(1)


def allowed_ids():
    """Every id the designer was given: the brief's tables plus whatever is in the lane now."""
    ids = set()
    for w in json.load(open(LANE_PATH))['works']:
        ids.add(w['id'])
    # Every classical brief ever written stays legal repertoire: a work that appeared in a
    # previous cycle's candidate table is a verified recording, so rotating it back in is not
    # an improvisation. Hard-coding one dated filename silently refused the next cycle.
    import glob
    for b in glob.glob(os.path.join(ROOT, BRIEF_GLOB)):
        text = open(b, encoding='utf-8').read()
        ids |= set(re.findall(r'\b([0-9A-Za-z]{22})\b', text))
    return ids


def main():
    path = sys.argv[1]
    dry = '--dry' in sys.argv
    plan = json.load(open(path))
    lane = json.load(open(LANE_PATH))
    cur_ids = {w['id'] for w in lane['works']}

    tracks = plan.get('tracks') or []
    if len(tracks) != TARGET:
        fail(f'{len(tracks)} tracks, expected {TARGET}')
    if [t.get('position') for t in tracks] != list(range(TARGET)):
        fail('positions are not 0..11 in order')
    ids = [t['id'] for t in tracks]
    if len(set(ids)) != len(ids):
        fail('duplicate id in plan')

    ok_ids = allowed_ids()
    bad = [t for t in tracks if t['id'] not in ok_ids]
    if bad:
        fail('id(s) outside the verified candidate table: ' + ', '.join(f"{t['id']} ({t.get('work')})" for t in bad))

    # runtimes: trust the plan's minutes only if they parse, and recompute the total
    total = 0
    for t in tracks:
        m = re.fullmatch(r'(\d+):([0-5]\d)', str(t.get('minutes', '')))
        if not m:
            fail(f"unparseable runtime for {t.get('work')}: {t.get('minutes')!r}")
        total += int(m.group(1)) * 60 + int(m.group(2))
    if not (MIN_MIN <= total / 60 <= MAX_MIN):
        fail(f'total runtime {total/60:.0f} min is outside {MIN_MIN}-{MAX_MIN}')

    comp = collections.Counter(t.get('composer', '') for t in tracks)
    over = [c for c, n in comp.items() if n > MAX_PER_COMPOSER]
    if over:
        fail('more than two works by ' + ', '.join(over))

    voices = [t for t in tracks
              if 'choir' in str(t.get('performer', '')).lower()
              or 'upshaw' in str(t.get('performer', '')).lower()
              or 'chor' in str(t.get('performer', '')).lower()]
    if len(voices) > MAX_VOICES:
        fail(f'{len(voices)} vocal tracks, cap is {MAX_VOICES}')

    survivors = [t for t in tracks if t['id'] in cur_ids]
    if not (4 <= len(survivors) <= 8):
        fail(f'{len(survivors)} tracks carry over from the current lane; the charter says about half')
    statuses = collections.Counter(t.get('status') for t in tracks)
    if set(statuses) - {'survive', 're_recording', 'new'}:
        fail(f'bad status values: {dict(statuses)}')

    print(f'OK Classical: {len(tracks)} tracks, {total/60:.0f} min, '
          f'{len(survivors)} carried over ({statuses.get("survive",0)} same recording, '
          f'{statuses.get("re_recording",0)} re-recorded), {statuses.get("new",0)} new works, '
          f'{len(comp)} composers')
    for t in tracks:
        mark = '=' if t['id'] in cur_ids else '+'
        print(f"  {t['position']:2d}{mark} {t['minutes']:>5}  {t.get('work','')[:44]:46s} "
              f"{t.get('composer','')[:18]:20s} {t.get('performer','')[:38]}  [{t.get('status')}]")
    if dry:
        print('(dry run — nothing written)')
        return

    pid = plan.get('playlist_id') or lane['playlist_id']
    uris = ','.join(f'spotify:track:{t["id"]}' for t in tracks)
    print('REPLACE ->', str(execute('SPOTIFY_UPDATE_PLAYLIST_ITEMS', {'playlist_id': pid, 'uris': uris}))[:70])
    time.sleep(2)
    got = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': pid, 'limit': 50, 'offset': 0})
    rows = [r.get('item') or {} for r in (got.get('items') or [])]
    if len(rows) != len(tracks):
        fail(f'read-back returned {len(rows)} tracks, expected {len(tracks)}')
    got_ids = [r.get('id') for r in rows]
    if got_ids != ids:
        fail(f'read-back order differs; got {got_ids[:3]}… expected {ids[:3]}…')
    live = sum(1 for r in rows if r.get('is_playable'))
    print(f'VERIFY  -> {len(rows)} tracks in order, {live}/{len(rows)} playable')

    lane['works'] = [{k: t[k] for k in ('work', 'composer', 'performer', 'id', 'minutes')} for t in tracks]
    lane['cycle'] = plan.get('cycle')
    lane['survive_next_cycle'] = plan.get('survive_next_cycle') or [
        t['work'] for t in tracks if t.get('status') in ('re_recording',)][:6]
    lane['last_refresh'] = time.strftime('%Y-%m-%d')
    json.dump(lane, open(LANE_PATH, 'w'), indent=1, ensure_ascii=False)
    print('lane file updated:', LANE_PATH)
    print('plan applied:', path)


if __name__ == '__main__':
    main()
