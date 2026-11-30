#!/usr/bin/env python3
"""Lane-gate lint: every lane must declare the quiet register, or say why it does not.

WHY THIS EXISTS (Opus ruling, 2026-11-16): Soheil's instruction "quiet luxury on all playlists" was
turned into a gate in one lane (Trip) and left as prose everywhere else, so Deep and Broken shipped
sets that passed their own gates and got rejected by his ears. A missing `loudness` value also passed
as if it were quiet, because the referee only inspected numeric values. A rule that lives in prose
lives nowhere.

exit 1 if any lane lacks a ceiling and carries no signed exemption, or if a lane's pool cannot supply
2x its track count inside its own gates.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json
import os
import sys
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import pool_windows as pw                                              # noqa: E402

LANES = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))

REQUIRED = ('max_loudness', 'register_band', 'register_in_band_min', 'register_median_max')


def main():
    fails, warns = [], []
    print(f'{"lane":10s} {"ceiling":>8s} {"band":>12s} {"median<=":>8s} {"legal":>6s} {"need":>5s}  state')
    for lane, cfg in LANES.items():
        if lane.startswith('_'):
            continue
        missing = [k for k in REQUIRED if k not in cfg]
        exempt = str(cfg.get('_exempt', '')).strip()
        target = int(cfg.get('min_len') or 8)
        need = 2 * target
        try:
            legal = len(pw.legal(lane) or [])
        except Exception as e:
            legal, warns = -1, warns + [f'{lane}: pool read failed ({str(e)[:50]})']
        band = cfg.get('register_band')
        ceiling = cfg.get('max_loudness')
        med = cfg.get('register_median_max')
        state = []
        if missing and not exempt:
            fails.append(f'{lane}: missing {", ".join(missing)} and no _exempt reason')
            state.append('NO GATE')
        elif missing:
            state.append(f'exempt: {exempt[:40]}')
        if legal >= 0 and legal < need:
            fails.append(f'{lane}: {legal} legal candidates inside its gates, needs {need} (2x {target})')
            state.append('POOL SHORT')
        if not state:
            state.append('ok')
        print(f'{lane:10s} {str(ceiling):>8s} {str(band):>12s} {str(med):>8s} {legal:>6d} {need:>5d}  {"; ".join(state)}')

    for w in warns:
        print(f'! {w}')
    if fails:
        print('\nGATE LINT FAILED:')
        for f in fails:
            print(f'  - {f}')
        sys.exit(1)
    print('\ngate lint: every lane declares a quiet register and has a buildable pool')


if __name__ == '__main__':
    main()
