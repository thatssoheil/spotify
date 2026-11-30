#!/usr/bin/env python3
"""Space-separated queries -> track candidates. Prints name/artists/album/dur/id."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, sys, time
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

def fmt_ms(ms):
    if not ms: return '?:??'
    s = ms // 1000
    return f'{s//60}:{s%60:02d}'

out = {}
for q in sys.argv[1:]:
    try:
        d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': q, 'type': ['track'], 'limit': 8})
    except Exception as e:
        print(f'\n## {q}\n  ERR {str(e)[:120]}')
        time.sleep(3)
        continue
    items = ((d or {}).get('tracks') or {}).get('items') or (d or {}).get('items') or []
    print(f'\n## {q}  ({len(items)})')
    for t in items:
        ar = ', '.join(a['name'] for a in t.get('artists', []))
        alb = (t.get('album') or {}).get('name', '')
        print(f"  {t['id']}  {fmt_ms(t.get('duration_ms'))}  {t['name'][:70]} — {ar[:50]} | {alb[:40]}")
        out.setdefault(q, []).append({'id': t['id'], 'name': t['name'], 'artists': ar,
                                      'album': alb, 'dur': t.get('duration_ms')})
    time.sleep(2.2)

import os
p = os.environ.get('WORKS_OUT', os.path.join(ROOT, '.tmp/classical_search_20261112.json'))
json.dump(out, open(p, 'w'), indent=1, ensure_ascii=False)
print('\nsaved ->', p)
