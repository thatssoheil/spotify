#!/usr/bin/env python3
"""Measure integrated loudness of a record from its 30s Deezer preview.

Why this exists: trackify cannot measure most of Trip's repertoire — 319 of 438 legal candidates have
no energy/loudness at all, and the ones it cannot measure are exactly the boleros this lane wants
(Alci Acosta, Helenita Vargas, Los Visconti). Integrated loudness is the objective test for the
"quiet luxury" register, so a way to get it without trackify is worth having.

Method: Deezer search (no Spotify quota) -> preview mp3 -> ffmpeg ebur128 -> integrated LUFS.
The preview is 30 s of the master, so its loudness tracks the record's; it is NOT the same number as
trackify's `loudness` (dBFS RMS-ish), and it is not comparable to it without a calibration.

USE: calibrate first against records trackify already measured (`--calibrate`), then treat the
ceiling as `preview_lufs - offset`. Never gate on the raw preview number.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
PROXY = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy') or 'http://127.0.0.1:10808'
CACHE = os.path.join(ROOT, '.state', 'preview_loudness.json')


def _get(url, tries=3):
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'lane-engineering/1.0'})
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode())
        except Exception:
            if a == tries - 1:
                return None
            time.sleep(1.5 * (a + 1))


def deezer_preview(name, artist):
    q = urllib.parse.quote(f'{artist} {name}')
    d = _get(f'https://api.deezer.com/search?q={q}&limit=5')
    if not d or not d.get('data'):
        return None, None
    for t in d['data']:
        if t.get('preview'):
            return t['preview'], t.get('title')
    return None, None


def lufs(url):
    """Integrated LUFS of a 30 s preview.

    Downloads first with curl (through the proxy) and measures the local file: handing ffmpeg the
    remote URL makes it retry inside its own network layer, and one stalled CDN read then burns the
    whole per-record timeout (it did, on the first run of this tool).
    """
    d = os.path.join(ROOT, '.state', 'previews')
    os.makedirs(d, exist_ok=True)
    h = re.sub(r'[^A-Za-z0-9]', '', url.split('/')[-1].split('?')[0])[:40]
    path = os.path.join(d, h + '.mp3')
    if not (os.path.exists(path) and os.path.getsize(path) > 40_000):
        rc = subprocess.run(['curl', '-sS', '--max-time', '40', '--retry', '2',
                             '-x', PROXY, '-o', path, url], capture_output=True, text=True)
        if rc.returncode != 0 or not os.path.exists(path) or os.path.getsize(path) < 40_000:
            return None
    out = subprocess.run(
        ['ffmpeg', '-hide_banner', '-nostats', '-t', '35', '-i', path,
         '-af', 'ebur128=peak=none', '-f', 'null', '-'],
        capture_output=True, text=True, timeout=90)
    tail = out.stderr[-4000:]
    vals = re.findall(r'I:\s+(-?\d+\.\d+)\s+LUFS', tail)
    if not vals:
        return None
    return float(vals[-1])


def measure(name, artist):
    url, hit = deezer_preview(name, artist)
    if not url:
        return None, None
    return lufs(url), hit


def load_cache():
    if os.path.exists(CACHE):
        try:
            return json.load(open(CACHE))
        except Exception:
            pass
    return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids-file', help='ids to measure (needs the feature cache for name/artist)')
    ap.add_argument('--calibrate', action='store_true',
                    help='measure the lane\'s live records and fit preview LUFS against trackify loudness')
    ap.add_argument('--lane', default='Trip')
    args = ap.parse_args()

    feats = json.load(open(os.path.join(ROOT, 'features_cache.json')))
    cache = load_cache()

    if args.calibrate:
        lanes = json.load(open(os.path.join(ROOT, 'tools', 'lanes.json')))
        ids = [l.strip() for l in open(os.path.join(ROOT, '.tmp', 'trip_current.txt')) if l.strip()]
        pairs = []
        for i in ids:
            r = feats.get(i) or {}
            if not r.get('name'):
                continue
            if i not in cache:
                lv, hit = measure(r['name'], (r.get('artists') or [''])[0]
                                  if isinstance(r.get('artists'), list) else str(r.get('artists')))
                cache[i] = {'preview_lufs': lv, 'hit': hit}
                json.dump(cache, open(CACHE, 'w'), indent=1)
            p = cache[i].get('preview_lufs')
            if p is not None and isinstance(r.get('loudness'), (int, float)):
                pairs.append((r['loudness'], p, r['name']))
        if len(pairs) < 3:
            print(f'only {len(pairs)} pairs — not enough to calibrate')
            return
        n = len(pairs)
        mx = sum(p[0] for p in pairs) / n
        my = sum(p[1] for p in pairs) / n
        cov = sum((p[0] - mx) * (p[1] - my) for p in pairs)
        vx = sum((p[0] - mx) ** 2 for p in pairs) ** 0.5
        vy = sum((p[1] - my) ** 2 for p in pairs) ** 0.5
        r_ = cov / (vx * vy) if vx and vy else 0
        offset = my - mx
        print(f'{"trackify dB":>12} {"preview LUFS":>13}  track')
        for a, b, nm in sorted(pairs):
            print(f'{a:12.1f} {b:13.1f}  {str(nm)[:40]}')
        print(f'\nn={n}  correlation r={r_:.2f}  offset (preview - trackify) = {offset:+.1f} dB')
        print(f'gate translation: trackify {args.lane} ceiling -10.0 dB -> preview {(-10.0 + offset):.1f} LUFS')
        return

    ids = [l.strip() for l in open(args.ids_file) if l.strip()] if args.ids_file else []
    out = []
    for n, i in enumerate(ids, 1):
        r = feats.get(i) or {}
        nm, ar = r.get('name'), r.get('artists')
        ar = ar[0] if isinstance(ar, list) and ar else str(ar or '')
        if not nm:
            continue
        if i in cache and cache[i].get('preview_lufs') is not None:
            lv = cache[i]['preview_lufs']
        else:
            lv, hit = measure(nm, ar)
            cache[i] = {'preview_lufs': lv, 'hit': hit, 'name': nm, 'artist': ar}
            json.dump(cache, open(CACHE, 'w'), indent=1)
            time.sleep(0.3)
        out.append({'id': i, 'name': nm, 'artists': ar, 'preview_lufs': lv})
        if n % 10 == 0:
            print(f'  {n}/{len(ids)}', file=sys.stderr)
    got = [o for o in out if o['preview_lufs'] is not None]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    print(f'\nmeasured {len(got)}/{len(out)}', file=sys.stderr)


if __name__ == '__main__':
    main()
