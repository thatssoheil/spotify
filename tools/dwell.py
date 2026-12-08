#!/usr/bin/env python3
"""Dwell ÷ length, and whose plays these are — the measurement every verdict rests on.

Why this module exists (2026-12-08): the same two measurements had drifted into three copies
with two different answers.

  * `daily_cycle.py` charged the gap AFTER a play to the track that just ended. `played_at` is
    the END of a play, so the gap before the stamp is the time this record actually held;
    charging the gap after it measures the next record's length (r=0.05 vs 0.38 over 605 pairs,
    measured 2026-11-16 — see `environment_profile.py`). The daily due/verdict pass therefore ran
    on the broken side of the only skip signal the system has.
  * `daily_cycle.py` did not drop guest plays (`guest_plays.json`) while `environment_profile.py`
    did, so a friend's afternoon could mark a lane `spent` or `cold`.

One function, one answer. `play_series()` returns every play with the dwell ratio charged to the
correct side and guest windows already removed; `by_track()` reduces it to the median per track.
Callers must not rebuild either step themselves — that is how the drift happened.

Bands (the documented classifier, `skill/references/reading-the-play-log.md`):

    < 0.1   nav click        he opened the playlist and clicked through; not a rejection
    < 0.6   cut
    < 0.77  short            below a full play but past a cut
    0.77-1.15  through
    > 1.15  looped

usage:
  python3 dwell.py selftest     # prove the side, the guest filter and the bands on synthetic data
"""
import datetime
import json
import os
import sqlite3
import statistics

OFFSET = datetime.timedelta(hours=3, minutes=30)   # local is +03:30
GUEST = None                                        # resolved lazily from paths
MAX_GAP = 60 * 60                                   # a gap beyond an hour is a break, not a play
MAX_RATIO = 12.0                                    # a 20-190x "dwell" is a left-open app


def _guest_path():
    global GUEST
    if GUEST:
        return GUEST
    try:
        from paths import ROOT
        GUEST = os.path.join(ROOT, 'guest_plays.json')
    except Exception:
        GUEST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                             'guest_plays.json')
    return GUEST


def _parse(stamp):
    """Played-at values are UTC; tz is dropped so a naive/aware mix cannot break a subtraction."""
    try:
        d = datetime.datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))
    except ValueError:
        return None
    if d.tzinfo is not None:
        d = d.astimezone(datetime.timezone.utc).replace(tzinfo=None)
    return d


def guest_windows(path=None):
    """Sessions somebody else used the account (Soheil, 2026-11-30).

    Windows are local time (+03:30), inclusive. A guest's plays are not taste evidence.
    """
    try:
        with open(path or _guest_path()) as f:
            data = json.load(f)
    except Exception:
        return []
    out = []
    for w in data.get('windows', []):
        try:
            out.append((datetime.datetime.fromisoformat(w['from']),
                        datetime.datetime.fromisoformat(w['to']),
                        w.get('reason', '')))
        except Exception:
            continue
    return out


def series(rows, windows=None):
    """(plays with dwell, guest plays dropped) from sorted `(tid, played_at, dur_ms, name, artists)`.

    Pure so the selftest can judge it without a database. The gap is charged BEFORE the stamp;
    the first play of the whole history has no predecessor and therefore no dwell.
    """
    windows = guest_windows() if windows is None else windows
    plays = []
    for tid, at, dur, name, artists in rows:
        ts = _parse(at)
        if ts is None:
            continue
        plays.append({'tid': tid, 'utc': ts, 'local': ts + OFFSET,
                      'dur': (dur or 0) / 1000.0, 'name': name, 'artists': artists})
    for i, p in enumerate(plays):
        if i == 0 or not p['dur']:
            continue
        gap = (p['utc'] - plays[i - 1]['utc']).total_seconds()
        if 0 <= gap <= MAX_GAP:
            p['dwell'] = min(gap / p['dur'], MAX_RATIO)

    if not windows:
        return plays, 0

    kept, dropped, prev_was_guest = [], 0, False
    for p in plays:
        if any(a <= p['local'] <= b for a, b, _ in windows):
            dropped += 1
            prev_was_guest = True
            continue
        if prev_was_guest:
            # The gap this play was charged belongs to the guest block, not to him.
            p.pop('dwell', None)
        prev_was_guest = False
        kept.append(p)
    return kept, dropped


def play_series(con, since=None, windows=None):
    """Read taste.db and return (plays with dwell, guest plays dropped).

    `since` is a date string; ISO stamps sort lexicographically, so a plain `>=` is the filter.
    """
    q = """select p.track_id, p.played_at, t.duration_ms, t.name, t.artists
             from plays p left join tracks t on t.id=p.track_id"""
    args = ()
    if since:
        q += " where p.played_at >= ?"
        args = (since,)
    q += " order by p.played_at"
    rows = con.execute(q, args).fetchall()
    return series(rows, windows)


def by_track(plays):
    """Median dwell ratio per track over the series (tracks with no measurable play are absent)."""
    ratios = {}
    for p in plays:
        if 'dwell' in p:
            ratios.setdefault(p['tid'], []).append(p['dwell'])
    return {k: statistics.median(v) for k, v in ratios.items()}


def band(r):
    """The documented classifier. A missing ratio is `unplayed`, never a verdict."""
    if r is None:
        return 'unplayed'
    if r < 0.1:
        return 'nav'
    if r < 0.6:
        return 'cut'
    if r < 0.77:
        return 'short'
    if r <= 1.15:
        return 'through'
    return 'loop'


def selftest():
    # two records: A at t=0 (5:00), B 100s later (3:20) -> B's dwell is 100/200 = 0.5, a cut.
    # A has no predecessor, so it must carry no dwell at all.
    rows = [('A', '2026-12-01T10:00:00Z', 300000, 'A', 'x'),
            ('B', '2026-12-01T10:01:40Z', 200000, 'B', 'y'),
            ('C', '2026-12-01T10:06:00Z', 240000, 'C', 'z')]      # 260s later -> 1.08 through
    plays, dropped = series(rows, windows=[])
    assert dropped == 0
    assert 'dwell' not in plays[0], plays[0]
    assert abs(plays[1]['dwell'] - 0.5) < 1e-9, plays[1]
    assert abs(plays[2]['dwell'] - 260 / 240) < 1e-9, plays[2]
    # a 2-hour gap is a break: no dwell, not a 36x loop
    rows2 = [('A', '2026-12-01T10:00:00Z', 200000, 'A', 'x'),
             ('B', '2026-12-01T12:00:00Z', 200000, 'B', 'y')]
    plays2, _ = series(rows2, windows=[])
    assert 'dwell' not in plays2[1], plays2[1]
    # guest window: the guest play goes, and the play that follows loses the gap the guest owned
    w = [(datetime.datetime(2026, 12, 1, 13, 30), datetime.datetime(2026, 12, 1, 13, 45), 'friend')]
    rows3 = [('A', '2026-12-01T10:00:00Z', 200000, 'A', 'x'),      # local 13:30 -> guest
             ('B', '2026-12-01T10:05:00Z', 200000, 'B', 'y'),      # local 13:35 -> guest
             ('C', '2026-12-01T10:10:00Z', 200000, 'C', 'z')]      # local 13:40 -> guest
    plays3, dropped3 = series(rows3, windows=w)
    assert dropped3 == 3 and not plays3, (dropped3, plays3)
    w2 = [(datetime.datetime(2026, 12, 1, 13, 30), datetime.datetime(2026, 12, 1, 13, 35), 'friend')]
    plays4, dropped4 = series(rows3, windows=w2)
    # 13:30 and 13:35 are both inside the inclusive window; C is the first play after it.
    assert dropped4 == 2 and len(plays4) == 1, (dropped4, plays4)
    assert 'dwell' not in plays4[0], 'the play after a guest block must lose its dwell'
    # bands
    assert band(None) == 'unplayed'
    assert [band(x) for x in (0.05, 0.4, 0.65, 0.8, 1.1, 1.5)] == \
           ['nav', 'cut', 'short', 'through', 'through', 'loop']
    print('dwell selftest ok — gap-before (0.50/1.08), hour break ignored, guest block dropped,'
          ' bands match the doc')


if __name__ == '__main__':
    import sys
    if 'selftest' in sys.argv:
        selftest()
    else:
        from paths import ROOT  # noqa: E402
        con = sqlite3.connect(os.path.join(ROOT, 'taste.db'))
        ps, dropped = play_series(con)
        med = by_track(ps)
        print(f'{len(ps)} plays, {len(med)} tracks with a measurable dwell, {dropped} guest plays dropped')
        for b in ('nav', 'cut', 'short', 'through', 'loop'):
            n = sum(1 for r in med.values() if band(r) == b)
            print(f'  {b:8} {n}')
