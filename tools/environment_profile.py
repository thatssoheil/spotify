#!/usr/bin/env python3
"""Read the environment, not the genre.

Soheil's frame (2026-11-15): taste is the ability to analyse a *setup* — hour, light, activity,
state — and find the music proper to it. So the unit of measurement is not "which lane" but
"which material survived which setup". This prints, per local hour of day:

  - how many plays landed in that hour, and in which lane
  - the median dwell ratio: for each play, the gap between the PREVIOUS play's stamp and this
    one, divided by this track's own length. `played_at` marks when a track ended, so the gap
    before the stamp is the time this record was actually heard: a full play reads about
    0.77-0.95, a cut about 0.6 or lower, >1.15 looped/paused. Charging the gap AFTER the stamp
    to the current track measures the next record's length instead (r=0.05 vs 0.38 over 605
    pairs, measured 2026-11-16).
  - the median position within the lane (openers collect plays by default)

Played-at values are UTC; local is +3:30.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sqlite3, statistics, collections, datetime, json, os

DB = os.path.join(ROOT, 'taste.db')
GUEST = os.path.join(ROOT, 'guest_plays.json')
OFFSET = datetime.timedelta(hours=3, minutes=30)


def guest_windows():
    """Sessions that were somebody else using the account (Soheil, 2026-11-30).

    A friend's plays are not taste evidence, and a read that keeps them invents a listener he
    is not: one guest afternoon produced a whole 'Persian thread' in the 2026-11-30 profile.
    Windows are local time and inclusive; see ~/Music/spotify/guest_plays.json.
    """
    try:
        with open(GUEST) as f:
            data = json.load(f)
    except Exception:
        return []
    out = []
    for w in data.get('windows', []):
        try:
            out.append((datetime.datetime.fromisoformat(w['from']),
                        datetime.datetime.fromisoformat(w['to']), w.get('reason', '')))
        except Exception:
            continue
    return out


def load():
    c = sqlite3.connect(DB)
    lane_of = {tid: lane for lane, tid in c.execute('select lane, track_id from lanes')}
    rows = list(c.execute("""select p.track_id, p.played_at, t.name, t.artists, t.duration_ms
                             from plays p join tracks t on t.id = p.track_id
                             order by p.played_at"""))
    out = []
    for tid, when, name, artists, dur in rows:
        try:
            ts = datetime.datetime.strptime(when[:19], '%Y-%m-%dT%H:%M:%S')
        except Exception:
            continue
        out.append({'tid': tid, 'utc': ts, 'local': ts + OFFSET, 'name': name, 'artists': artists,
                    'dur': (dur or 0) / 1000.0, 'lane': lane_of.get(tid)})
    for i, r in enumerate(out):
        # Gap BEFORE the stamp, charged to this track: played_at is the end of a play, so this
        # is the time he actually spent on this record. Gap after the stamp answers a different
        # question (how long the next record ran).
        if i > 0 and r['dur']:
            gap = (r['utc'] - out[i - 1]['utc']).total_seconds()
            if 0 <= gap <= 60 * 60:
                r['dwell'] = gap / r['dur']

    windows = guest_windows()
    if not windows:
        return out
    kept, dropped, prev_was_guest = [], 0, False
    for r in out:
        if any(a <= r['local'] <= b for a, b, _ in windows):
            dropped += 1
            prev_was_guest = True
            continue
        if prev_was_guest:
            # The gap this play was charged belongs to the guest block, not to him.
            r.pop('dwell', None)
        prev_was_guest = False
        kept.append(r)
    if dropped:
        print(f'({dropped} guest plays excluded: {len(windows)} window(s) in guest_plays.json)\n')
    return kept


def bucket(h):
    if h < 6: return '00-06 night'
    if h < 10: return '06-10 morning'
    if h < 14: return '10-14 midday'
    if h < 18: return '14-18 afternoon'
    if h < 21: return '18-21 evening'
    if h < 24: return '21-24 late evening'
    return '24-03'


def main():
    plays = load()
    print(f'{len(plays)} plays, {sum(1 for p in plays if p["lane"])} of them inside a lane\n')

    print('== plays by local hour, with median dwell and which lanes were running')
    byhour = collections.defaultdict(list)
    for p in plays:
        byhour[bucket(p['local'].hour)].append(p)
    for b in ['06-10 morning', '10-14 midday', '14-18 afternoon', '18-21 evening', '21-24 late evening', '24-03', '00-06 night']:
        ps = byhour.get(b) or []
        if not ps:
            continue
        dwells = [p['dwell'] for p in ps if 'dwell' in p]
        lanes = collections.Counter(p['lane'] or 'no lane' for p in ps)
        cut = sum(1 for d in dwells if d < 0.6)
        full = sum(1 for d in dwells if 0.7 <= d <= 1.15)
        print(f'  {b:16} n={len(ps):>3}  dwell med={statistics.median(dwells):.2f}' if dwells else f'  {b:16} n={len(ps):>3}')
        print(f'  {"":16} cut {cut}/{len(dwells)} · played-through {full}/{len(dwells)} · lanes {dict(lanes.most_common(4))}')

    print('\n== by lane: what actually held, independent of hour')
    bylane = collections.defaultdict(list)
    for p in plays:
        bylane[p['lane'] or 'no lane'].append(p)
    for lane, ps in sorted(bylane.items(), key=lambda kv: -len(kv[1])):
        dwells = [p['dwell'] for p in ps if 'dwell' in p]
        pos = [p for p in ps]
        med = statistics.median(dwells) if dwells else 0
        print(f'  {lane:10} plays={len(ps):>3}  dwell med={med:.2f}  '
              f'cut={sum(1 for d in dwells if d<0.6)}  looped={sum(1 for d in dwells if d>1.15)}')

    print('\n== last 24 hours, in local time (the setup that rejected Drift)')
    now = max(p['utc'] for p in plays)
    for p in plays:
        if (now - p['utc']).total_seconds() < 36 * 3600:
            d = f"{p['dwell']:.2f}" if 'dwell' in p else '  - '
            print(f"  {p['local'].strftime('%a %H:%M')}  dwell {d}  {(p['lane'] or '-'):9} {p['name'][:38]:38} — {p['artists'][:24]}")


if __name__ == '__main__':
    main()
