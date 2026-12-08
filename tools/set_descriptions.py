#!/usr/bin/env python3
"""Set the sleeve-note description on every lane.

Rules: no BPM, no track counts, no process words. Two sentences at most, sensory not
technical, and each lane has to sound different from its neighbours — a listener
skimming the nine should be able to tell Room from Peak from Forge by the writing alone.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import json, sys, os, html
sys.path.insert(0, SKILL_SCRIPTS)
from refresh_likes import execute

L = json.load(open('tools/lanes.json'))

DESC = {
    'Haze': "Voices half-heard through a wall. Warm bass, soft edges, melodies that surface and sink again — "
            "headphones, late hours, the walk home.",
    'Deep': "Melodic house with the hooks left in. Warm, patient, and built around a line you will still be "
            "humming two days later — the long way home, on purpose.",
    'Drift': "Nothing to follow. Air, dust and slow chords for working, reading, and the way down.",
    'Broken': "Drums that snap instead of settle. Cold bass, sparks of static, a groove that keeps changing "
              "its mind.",
    'Room': "Concrete and pressure. Nothing to hum, everything to feel — sound built to move a room rather "
            "than decorate it.",
    'Peak': "Wide leads, long drops, hands up. The loudest hour of the night, when everything is bigger "
            "than it should be.",
    'Sun': "Sunlight on chrome. Playful basslines, arpeggios that shimmer, no hurry anywhere in it. "
           "Rooftop music.",
    'Signal': "New arrivals with no home yet — one track per artist, first listen. Some of these will "
              "graduate.",
    'Forge': "Built for the set, not the floor. A hard pulse that keeps time so you don't have to, lifting "
             "every few minutes to carry you through the next one.",
    'Gilt': "Glossy, expensive tech house and melodic techno, built on a hook rather than a drop. Basslines "
            "with money in them — daylight on a terrace, with somewhere better to be later.",
}

# One lane named on the command line is an explicit edit: skip the pre-read (one call) and let the
# read-back after the write decide. A bare run still compares every lane first and writes only the
# ones that differ.  Budget: 2 calls per lane written, 1 per lane already correct.
ONLY = (sys.argv[1] if len(sys.argv) > 1 else None)

for lane, text in DESC.items():
    if ONLY and lane.lower() != ONLY.lower():
        continue
    assert len(text) <= 300, (lane, len(text))
    pid = L[lane]['playlist_id']
    before = None if ONLY else (execute('SPOTIFY_GET_PLAYLIST', {'playlist_id': pid}) or {}).get('description')
    if before == text:
        print(f'{lane:8s} unchanged'); continue
    execute('SPOTIFY_CHANGE_PLAYLIST_DETAILS', {'playlist_id': pid, 'description': text})
    after = (execute('SPOTIFY_GET_PLAYLIST', {'playlist_id': pid}) or {}).get('description')
    ok = 'ok' if html.unescape(after or '') == text else f'READ-BACK MISMATCH: {after!r}'
    print(f'{lane:8s} {ok}  ({len(text)} chars)')
