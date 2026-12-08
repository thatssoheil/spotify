#!/usr/bin/env python3
"""Single source of truth for the Spotify library — SQLite, replacing a pile of JSON files.

Why: the old architecture kept features in one cache, verdicts in a served registry, plays
nowhere, and lane membership only on Spotify. That is why quality decayed at the tail — there
was no single place to ask "have I heard this, did he like it, and what else do I know about
that artist?". Everything now lands in one database with provenance.

Tables
  tracks      id, name, artists, album, release, popularity, duration_ms, first_seen
  features    id, tempo, key, mode, energy, valence, source, verified_at
  plays       track_id, played_at, context            (append-only, polled)
  verdicts    track_id, lane, verdict, reason, at      (keep | reject | like | note)
  lanes       lane, track_id, position, added_at, cycle
  candidates  lane, track_id, score, reason, at        (harvest pool, scored)

usage:
  python3 store.py init                 # create + import everything on hand
  python3 store.py sync                 # refresh tracks/features/lanes from current files+API
  python3 store.py audit-likes [--write] # classify likes, optionally write the report
  python3 store.py stats
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, sys, json, sqlite3, time, datetime
DB = os.path.join(ROOT, 'taste.db')
LANES = json.load(open(os.path.join(ROOT, 'tools/lanes.json')))
sys.path.insert(0, SKILL_SCRIPTS)
BAN = ('malibu music', 'freddie gibbs', 'drake', 'hotmood', 'jack harlow', 'adam beyer', 'monolink')
SCHEMA = """
CREATE TABLE IF NOT EXISTS tracks(id TEXT PRIMARY KEY, name TEXT, artists TEXT, album TEXT,
  release TEXT, popularity INTEGER, duration_ms INTEGER, first_seen TEXT);
CREATE TABLE IF NOT EXISTS features(id TEXT PRIMARY KEY, tempo REAL, key INTEGER, mode INTEGER,
  energy REAL, valence REAL, source TEXT, verified_at TEXT);
CREATE TABLE IF NOT EXISTS plays(track_id TEXT, played_at TEXT, context TEXT);
CREATE TABLE IF NOT EXISTS verdicts(track_id TEXT, lane TEXT, verdict TEXT, reason TEXT, at TEXT);
CREATE TABLE IF NOT EXISTS lanes(lane TEXT, track_id TEXT, position INTEGER, added_at TEXT, cycle TEXT);
CREATE TABLE IF NOT EXISTS candidates(lane TEXT, track_id TEXT, score REAL, reason TEXT, at TEXT);
CREATE INDEX IF NOT EXISTS idx_plays ON plays(played_at);
CREATE INDEX IF NOT EXISTS idx_lane ON lanes(lane, position);
"""


def conn():
    c = sqlite3.connect(DB)
    c.executescript(SCHEMA)
    return c


def now():
    return datetime.datetime.now().isoformat(timespec='seconds')


def sync_features(c):
    f = json.load(open(os.path.join(ROOT, 'features_cache.json')))
    n = 0
    for tid, v in f.items():
        c.execute('INSERT OR REPLACE INTO features VALUES (?,?,?,?,?,?,?,?)',
                  (tid, v.get('tempo'), v.get('key'), v.get('mode'), v.get('energy'),
                   v.get('valence'), v.get('source') or 'reccobeats', now()))
        if v.get('name'):
            c.execute('''INSERT INTO tracks(id,name,artists,duration_ms,first_seen) VALUES (?,?,?,?,?)
                         ON CONFLICT(id) DO UPDATE SET name=COALESCE(excluded.name, name),
                           artists=COALESCE(excluded.artists, artists)''',
                      (tid, v.get('name'), str(v.get('artists')), v.get('duration_ms'), now()))
        n += 1
    return n


def sync_served(c):
    s = json.load(open(os.path.join(ROOT, 'lanes/_served.json')))
    n = 0
    for tid, why in (s.get('never_again') or {}).items():
        c.execute('INSERT INTO verdicts VALUES (?,?,?,?,?)', (tid, None, 'reject', str(why), now()))
        n += 1
    return n


def sync_likes(c):
    p = os.path.join(ROOT, 'backups/likes-2026-11-03.json')
    if not os.path.exists(p):
        return 0
    recs = json.load(open(p))
    for r in recs:
        c.execute('''INSERT INTO tracks(id,name,artists,album,release,popularity,duration_ms,first_seen)
                     VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET
                     album=excluded.album, release=excluded.release, popularity=excluded.popularity''',
                  (r['id'], r.get('name'), ', '.join(r.get('artists') or []), r.get('album'),
                   (r.get('release') or '')[:10], r.get('popularity'), r.get('duration_ms'),
                   r.get('added_at')))
    return len(recs)


def sync_lanes(c):
    from refresh_likes import execute
    n = 0
    for lane, cfg in LANES.items():
        c.execute('DELETE FROM lanes WHERE lane=?', (lane,))
        d = execute('SPOTIFY_GET_PLAYLIST_ITEMS', {'playlist_id': cfg['playlist_id'], 'limit': 50, 'offset': 0})
        for i, r in enumerate(d.get('items') or []):
            t = r.get('item') or {}
            if not t.get('id'):
                continue
            c.execute('INSERT INTO lanes VALUES (?,?,?,?,?)',
                      (lane, t['id'], i, r.get('added_at'), datetime.date.today().isoformat()))
            c.execute('''INSERT INTO tracks(id,name,artists,duration_ms,first_seen) VALUES (?,?,?,?,?)
                         ON CONFLICT(id) DO UPDATE SET name=excluded.name, artists=excluded.artists''',
                      (t['id'], t.get('name'), ', '.join(a['name'] for a in t.get('artists', [])),
                       t.get('duration_ms'), now()))
            n += 1
    return n


def sync_plays(c):
    from refresh_likes import execute
    d = execute('SPOTIFY_GET_RECENTLY_PLAYED_TRACKS', {'limit': 50})
    n = 0
    for it in (d or {}).get('items') or []:
        t = it.get('track') or {}
        if not t.get('id'):
            continue
        at = it.get('played_at')
        if c.execute('SELECT 1 FROM plays WHERE track_id=? AND played_at=?', (t['id'], at)).fetchone():
            continue
        # `context` belongs to the play item, not the track object (bug until 2026-12-08: every
        # row in `plays` carried a NULL context, so "played from this lane" vs "from Liked Songs"
        # was never distinguishable).
        c.execute('INSERT INTO plays VALUES (?,?,?)',
                  (t['id'], at, (it.get('context') or {}).get('uri')))
        n += 1
    return n


def cmd_init(c):
    print('features:', sync_features(c))
    print('rejections:', sync_served(c))
    print('likes:', sync_likes(c))
    print('lane items:', sync_lanes(c))
    print('plays:', sync_plays(c))
    c.commit()


def cmd_sync(c):
    print('features:', sync_features(c), '| plays:', sync_plays(c), '| lane items:', sync_lanes(c))
    c.commit()


def classify(c):
    likes = json.load(open(os.path.join(ROOT, 'backups/likes-2026-11-03.json')))
    live = {r[0] for r in c.execute('SELECT track_id FROM lanes')}
    rejected = {r[0] for r in c.execute("SELECT track_id FROM verdicts WHERE verdict='reject'")}
    played = {r[0] for r in c.execute('SELECT track_id FROM plays')}
    feat = {r[0]: r[1] for r in c.execute('SELECT id, tempo FROM features')}
    out = []
    seen_sig = {}
    for r in likes:
        sig = ((r.get('name') or '').lower().strip(), (r.get('artists') or [''])[0].lower().strip())
        dup = seen_sig.get(sig)
        seen_sig.setdefault(sig, r['id'])
        art = ' '.join(r.get('artists') or []).lower()
        if r['id'] in rejected:
            cat, why = 'reject', 'you rejected this track'
        elif any(b in art for b in BAN):
            cat, why = 'ban', 'artist on the ban list'
        elif dup:
            cat, why = 'duplicate', f'duplicate of {dup}'
        elif r['id'] in live:
            cat, why = 'live', 'currently in a lane'
        elif r['id'] in played:
            cat, why = 'played', 'in your recent play history'
        elif r['id'] in feat:
            cat, why = 'measured', 'tempo known, never played'
        else:
            cat, why = 'unknown', 'no data yet'
        out.append({**r, 'cat': cat, 'why': why})
    return out


def cmd_audit(c, write=False):
    rows = classify(c)
    from collections import Counter
    cnt = Counter(r['cat'] for r in rows)
    for k, v in cnt.most_common():
        print(f'{k:10s} {v:4d}')
    print('total', len(rows))
    if write:
        p = os.path.join(ROOT, 'backups/likes-audit-2026-11-03.json')
        json.dump(rows, open(p, 'w'), ensure_ascii=False, indent=1)
        print('report ->', p)
    return rows


def cmd_stats(c):
    for t in ('tracks', 'features', 'plays', 'verdicts', 'lanes', 'candidates'):
        print(f'{t:11s}', c.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0])


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'stats'
    c = conn()
    if cmd == 'init':
        cmd_init(c)
    elif cmd == 'sync':
        cmd_sync(c)
    elif cmd == 'audit-likes':
        cmd_audit(c, write='--write' in sys.argv)
    else:
        cmd_stats(c)
    c.close()
