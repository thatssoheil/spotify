#!/usr/bin/env python3
"""How deep into a set he actually gets — the correction for play-count evidence.

He plays a lane from the top and stops when he has had enough, so plays pile up on the opener
and the tail often gets none. Reading raw play counts as preference over-weights position 0 and
under-weights the end. This prints the distribution that says how much of a lane is really being
auditioned.

usage: python3 play_depth.py [--gap 25]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, sqlite3, datetime, collections, statistics
GAP = int(sys.argv[sys.argv.index('--gap') + 1]) if '--gap' in sys.argv else 25


def dt(s):
    return datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))


def main():
    c = sqlite3.connect(os.path.join(ROOT, 'taste.db'))
    rows = c.execute("""SELECT p.played_at, p.track_id, l.lane, l.position
                        FROM plays p JOIN lanes l ON l.track_id = p.track_id
                        ORDER BY p.played_at""").fetchall()
    if not rows:
        print('no position-matched plays yet — the lanes table only covers the current cycle')
        return 0

    hist = collections.Counter(r[3] for r in rows)
    top = max(hist.values())
    print(f'{len(rows)} position-matched plays\n')
    print('plays by position (0 = opener):')
    for p in range(0, max(hist) + 1):
        n = hist.get(p, 0)
        print(f'  {p:2d}  {n:4d}  {"#" * int(50 * n / top)}')

    sessions, cur = [], []
    for played, tid, lane, pos in rows:
        if cur and ((dt(played) - dt(cur[-1][0])).total_seconds() > GAP * 60 or cur[-1][2] != lane):
            sessions.append(cur)
            cur = []
        cur.append((played, tid, lane, pos))
    if cur:
        sessions.append(cur)
    multi = [s for s in sessions if len(s) >= 3]

    print(f'\nsessions (same lane, gaps <{GAP} min, ≥3 plays): {len(multi)}')
    for s in multi:
        deepest = max(x[3] for x in s)
        print(f"  {s[0][0][:16]}  {s[0][2]:7s} {len(s):2d} plays, positions {[x[3] for x in s]} "
              f"→ reached #{deepest}")
    if multi:
        deepest = [max(x[3] for x in s) for s in multi]
        print(f'\nmedian deepest position: {statistics.median(deepest)} of 12 '
              f'· reached halfway: {sum(1 for d in deepest if d >= 6)}/{len(multi)} '
              f'· reached the end: {sum(1 for d in deepest if d >= 10)}/{len(multi)}')
        print('\nread: opener plays are routine, not preference; a playless tail is an unreached tail, '
              'not a rejection; a play past the halfway point or a repeat anywhere is the real signal.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
