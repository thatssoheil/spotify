#!/usr/bin/env python3
"""Tempo/key fetch from trackify.am with a per-worker cache (BPM_CACHE env).

Run three of these over disjoint ranges of one ids file, then merge:

    for n in 0 1 2; do
      BPM_CACHE=fc_$n.json python3 bpm_worker.py ids.txt \
        --start $((n*CH)) --end $(((n+1)*CH)) > bpm_$n.log 2>&1 &
    done

Merge keeps whichever entry actually carries a tempo, so workers cannot clobber
each other:

    python3 - <<'PY'
    import json, glob
    main = json.load(open('features_cache.json'))
    for f in glob.glob('fc_*.json'):
        for k, v in json.load(open(f)).items():
            if v.get('tempo') and not (main.get(k) or {}).get('tempo'):
                main[k] = v
            elif k not in main:
                main[k] = v
    json.dump(main, open('features_cache.json', 'w'))
    PY

~1.6 s/track at three-way parallelism; roughly half of the newest releases come
back `data: null` and must be treated as unverified.
"""
import sys, os, json, re, time, subprocess

SC = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.getcwd(), os.environ.get('BPM_CACHE', 'features_cache.json'))
PROXY = os.environ.get('SPOTIFY_PROXY', 'socks5h://127.0.0.1:10808')
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/141.0 Safari/537.36')

cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def fetch(tid):
    url = f'https://trackify.am/track/{tid}/tempo'
    try:
        html = subprocess.run(['curl', '-s', '-x', PROXY, '--max-time', '25', '-A', UA, url],
                              capture_output=True, text=True, timeout=40).stdout
    except Exception as e:
        return {'error': f'curl: {str(e)[:60]}'}
    m = re.search(r'id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return {'error': 'no __NEXT_DATA__ (blocked or 404)'}
    try:
        d = json.loads(m.group(1))['props']['pageProps']['data']
    except Exception as e:
        return {'error': f'parse: {str(e)[:50]}'}
    if not d:
        return {'error': 'data null'}
    return {'tempo': round(float(d.get('tempo') or 0), 1), 'key': d.get('key'),
            'mode': d.get('mode'), 'energy': d.get('energy'), 'valence': d.get('valence'),
            'danceability': d.get('danceability'), 'name': d.get('name'),
            'artists': d.get('artists'), 'duration_ms': d.get('duration_ms')}


if __name__ == '__main__':
    ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    start = int(sys.argv[sys.argv.index('--start') + 1]) if '--start' in sys.argv else 0
    end = int(sys.argv[sys.argv.index('--end') + 1]) if '--end' in sys.argv else len(ids)
    ok = miss = 0
    for tid in ids[start:end]:
        if (cache.get(tid) or {}).get('tempo'):
            ok += 1
            continue
        r = fetch(tid)
        cache[tid] = r
        ok += bool(r.get('tempo'))
        miss += not r.get('tempo')
        json.dump(cache, open(CACHE, 'w'))
        time.sleep(1.6)
    print(f'{os.environ.get("BPM_CACHE")} ok={ok} miss={miss} range={start}-{end}')
