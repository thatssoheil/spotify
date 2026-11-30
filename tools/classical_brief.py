#!/usr/bin/env python3
"""Emit the Classical lane's design brief for one cycle.

The Classical lane is curated by work and recording, not by tempo or reach, so the generic
`design_brief.py` does not fit it: there is no pool of ids to walk, and half of every cycle
survives on purpose. This assembles the evidence pack a designer needs — the lane's charter,
what is in it now, which works survive, which rotate out, the verified candidate recordings
found by `search_works.py`, and the new end-first rule — and writes it as one document.

usage:
  python3 tools/classical_brief.py [--search .tmp/classical_search_20261115.json] [--cycle 2026-11-15]
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import sys, os, json, time, re
LANE = json.load(open(os.path.join(ROOT, 'tools/classical.json')))


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def mmss(ms):
    if not ms:
        return '?:??'
    s = int(ms) // 1000
    return f'{s // 60}:{s % 60:02d}'


def main():
    cycle = arg('--cycle', time.strftime('%Y-%m-%d'))
    search_path = arg('--search', os.path.join(ROOT, '.tmp', 'classical_search_20261115.json'))
    results = json.load(open(search_path)) if os.path.exists(search_path) else {}
    out = os.path.join(ROOT, 'plans', f'classical-refresh-brief-{cycle.replace("-", "")}.md')

    works = LANE['works']
    survive = set(LANE.get('survive_next_cycle') or [])
    L = []
    A = L.append
    A(f'# Design brief — Classical · cycle {cycle}')
    A('')
    A(f'Lane file: `{os.path.join(ROOT, "plans", f"classical-refresh-{cycle.replace(chr(45), chr(45))}.json")}`')
    A(f'Playlist id: `{LANE["playlist_id"]}`')
    A('')
    A('## The charter')
    A('')
    A('This lane is curated **by work and recording**, not by genre or tempo: no BPM band, no reach '
      'floor, no artist cap, no position-based sequencing rule. It is the room he works in when the '
      'work needs silence with structure — European sacred and slow modern, played front to back as '
      'a landing rather than a build.')
    A('')
    A(f'- Exactly **12 works**, total runtime **85–100 minutes**.')
    A('- At most **two works by the same composer**; at most **three with voices** (choir or solo voice).')
    A('- **Half the lane survives every cycle** — recordings rotate, works stay. Six stay, six rotate out.')
    A('- Works that rotate out are not banned: they may return in a later cycle. They may not '
      'appear twice in this one.')
    A('')
    A('## The lane right now (the six marked ★ are designated to survive)')
    A('')
    A('| # | work | composer | performer | min | id | |')
    A('|---|---|---|---|---|---|---|')
    for i, w in enumerate(works):
        mark = '★' if w['work'] in survive else ''
        A(f"| {i} | {w['work']} | {w.get('composer','')} | {w['performer']} | {w['minutes']} | `{w['id']}` | {mark} |")
    A('')
    A('## This cycle')
    A('')
    A(f'- **Keep the six ★ works.** Each may stay as its current recording (`status: "survive"`) or be '
      f'**re-recorded** by a rival reading of the same work (`status: "re_recording"`) — the second is '
      f'the device this lane exists for, not an exception.')
    A('- **Rotate the other six out.** Choose the six new works on merit, in the register of the room, '
      'using the verified candidate table below. A rotating work may not appear again this cycle.')
    A('- **At least one work must be heard as a second recording** somewhere in the set — the same '
      'notes by a different performer, and the pairing justified in `why`. The Goldberg 1955/1981 '
      'pairing is the template: when the performer is the point, the comparison *is* the work.')
    A('')
    if LANE.get('next_cycle_adds'):
        A('### Directions already identified for this cycle (from the lane file — evidence, not orders)')
        A('')
        A(f'> {LANE["next_cycle_adds"]}')
        A('')
    A('## Design the landing first — approved 2026-11-15')
    A('')
    A('He enjoys the head of a set and not all the way along. This lane is where that matters most, '
      'because it is played front to back while working. So:')
    A('')
    A('1. **Choose the last third before anything else.** It is a landing, not a build: after an hour '
      'of work the lane must end in stillness, not in a crescendo. Nothing in the final four may be a '
      'work he has to brace for.')
    A('2. **The strongest, most certain works belong at positions 8–10**, where a session that ends '
      'early still reaches them. Position 11 is the landing; position 0 is the thesis.')
    A('3. **No filler anywhere.** Twelve works is the target, not a quota: if the candidate table '
      'cannot supply six honest rotations in this register, say so in `notes` and design the set that '
      'is honest.')
    A('')
    A('## Verified candidate recordings (searched today; ids are legal)')
    A('')
    if results:
        A('| id | work | performer | runtime |')
        A('|---|---|---|---|')
        seen = set()
        for q, rows in results.items():
            for r in rows:
                if r['id'] in seen:
                    continue
                seen.add(r['id'])
                A(f"| `{r['id']}` | {r['name'][:70]} | {r['artists'][:52]} | {mmss(r.get('dur'))} |")
        A('')
        A(f'({len(seen)} distinct recordings. The current lane\'s own ids are legal too — see the table above.)')
    else:
        A('No search results file found — design only from the current lane and its designated '
          'survivors, and say so in `notes`.')
    A('')
    A('## Output contract')
    A('')
    A(f'Write this JSON to `plans/classical-refresh-{cycle.replace("-", "")}.json` and print nothing else:')
    A('')
    A('```json')
    A('{')
    A('  "lane": "Classical",')
    A('  "mode": "refresh",')
    A(f'  "playlist_id": "{LANE["playlist_id"]}",')
    A(f'  "cycle": "{cycle}",')
    A('  "total_minutes": 92,')
    A('  "tracks": [')
    A('    {"position": 0, "id": "<22-char spotify id>", "work": "...", "composer": "...",')
    A('     "performer": "...", "minutes": "3:04", "status": "survive|re_recording|new",')
    A('     "why": "one clause naming the evidence"}')
    A('  ],')
    A('  "survive_next_cycle": ["<the six works that should survive into the cycle after this one>"],')
    A('  "notes": "the shape of the arc and the landing, in prose"')
    A('}')
    A('```')
    A('')
    A('`positions` must be 0..11 in order. `minutes` must be `M:SS` and match the real runtime. '
      'Between four and eight ids must carry over from the current lane.')
    text = '\n'.join(L) + '\n'
    open(out, 'w').write(text)
    print(out)
    print(f'{len(works)} works in the lane, {len(survive)} designated to survive, '
          f'{sum(len(v) for v in results.values())} candidate recordings')


if __name__ == '__main__':
    main()
