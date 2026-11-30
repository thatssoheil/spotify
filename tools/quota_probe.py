#!/usr/bin/env python3
"""Exit 0 when the Spotify connector answers again, 2 when it is still rate-limited.

The toolkit's only hard dependency outside the machine is the Composio Spotify connector, and
when its daily quota is spent every search and write returns 429 QUOTA_EXCEEDED while local work
(cache, plans, gates) keeps running.

ONE successful call proves nothing: on 2026-11-10 a single search slipped through at 16:59 and
the watcher started a harvest that then sat retrying against 429 for half an hour. So this asks
`--need` (default 3) times, spaced, and only calls the connector free when all of them answer.

usage: python3 quota_probe.py [-q] [--need 3]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, time

sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute  # noqa: E402


def main():
    quiet = '-q' in sys.argv
    need = int(sys.argv[sys.argv.index('--need') + 1]) if '--need' in sys.argv else 3
    for i in range(need):
        if i:
            time.sleep(2)
        try:
            d = execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': 'artist:"Biosphere"', 'type': ['track'], 'limit': 1})
            items = ((d or {}).get('tracks') or {}).get('items') or []
            if not quiet:
                print(f'  probe {i + 1}/{need}: OK ({len(items)} item(s))')
        except Exception as e:
            msg = repr(e)
            if '429' in msg or 'QUOTA_EXCEEDED' in msg:
                if not quiet:
                    print(f'  probe {i + 1}/{need}: BLOCKED — 429 QUOTA_EXCEEDED')
                return 2
            if not quiet:
                print(f'  probe {i + 1}/{need}: ERROR — ' + msg[:160])
            return 1
    if not quiet:
        print(f'FREE — {need} consecutive calls answered')
    return 0


if __name__ == '__main__':
    sys.exit(main())
