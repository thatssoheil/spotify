#!/usr/bin/env python3
"""Poll recently-played into taste.db every run. Cron-able.

Spotify only exposes the last 50 plays, so a 30-minute poll catches everything. This is the
missing signal: the old system judged taste from likes and hand-verdicts alone, which is why
"what he actually plays" could never accumulate.

cron: */30 * * * * /usr/bin/python3 ~/Music/spotify/tools/poll_plays.py >> ~/Music/spotify/plays.log 2>&1
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, sys, json, sqlite3, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SKILL_SCRIPTS)
import store
from refresh_likes import execute

c = store.conn()
d = execute('SPOTIFY_GET_RECENTLY_PLAYED_TRACKS', {'limit': 50})
new = 0
for it in (d or {}).get('items') or []:
    t = it.get('track') or {}
    tid = t.get('id')
    if not tid:
        continue
    at = it.get('played_at')
    if c.execute('SELECT 1 FROM plays WHERE track_id=? AND played_at=?', (tid, at)).fetchone():
        continue
    c.execute('INSERT INTO plays VALUES (?,?,?)', (tid, at, (it.get('context') or {}).get('uri')))
    c.execute('''INSERT INTO tracks(id,name,artists,duration_ms,first_seen) VALUES (?,?,?,?,?)
                 ON CONFLICT(id) DO UPDATE SET name=excluded.name, artists=excluded.artists''',
              (tid, t.get('name'), ', '.join(a['name'] for a in t.get('artists', [])),
               t.get('duration_ms'), datetime.datetime.now().isoformat(timespec='seconds')))
    new += 1
c.commit()
total = c.execute('SELECT COUNT(*) FROM plays').fetchone()[0]
print(datetime.datetime.now().isoformat(timespec='seconds'), f'+{new} plays (total {total})')
c.close()
