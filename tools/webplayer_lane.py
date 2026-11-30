#!/usr/bin/env python3
"""Web-player lane writes over CDP — the fallback while the Spotify connector cannot write.

    import sys; sys.path.insert(0, '/home/thatssoheil/.hermes/spotify/tools')
    import webplayer_lane as wpl
    wpl.bind(js, goto_url, wait_for_load)          # the browser_exec helpers
    wpl.open_playlist('<playlist id>'); print(wpl.count())
    wpl.remove_all('<playlist id>'); wpl.add_plan('<plan.json>', 'Deep')
    print(wpl.verify_plan('<plan.json>'))          # position-by-position id check

Why it exists: the connector answers `403`/`429`/`Active premium subscription required for the owner
of the app` while the web player, a different client on the same account, still edits playlists. The
whole 2026-11-21 Deep restore (11 removed, 10 added, order verified) ran through this file.

Rules learned the hard way — see references/web-player-rebuild.md:
  * every function here takes the playlist id explicitly; nothing is cached between calls, because a
    CDP session can time out mid-sweep (`Page.navigate timed out after 5s`) and the run resumes from
    whatever the page shows.
  * `count()` is the header's `N songs`; a scrollable row list is virtualised and appends
    recommendation rows, so rows are never a count. An EMPTY playlist carries no `N songs` at all and
    returns None — never read that as zero without rows also being empty.
  * adds append, so a mid-list insertion is impossible; rebuild the tail instead.
  * the UI writes nothing into `lanes/_served.json` — the caller must (see `record_served`).
"""
import json
import time

_js = _goto = _wait = None


def bind(js, goto_url, wait_for_load):
    global _js, _goto, _wait
    _js, _goto, _wait = js, goto_url, wait_for_load


def count():
    """Live track count from the playlist header, or None (an empty playlist has no 'N songs')."""
    m = _js("""(() => { const m = document.body.innerText.match(/(\\d+)\\s+songs?/); return m ? m[1] : null; })()""")
    return int(m) if m else None


def live_rows(n=None):
    """Rendered rows as [{id,title,text}], capped at the header count when it is known."""
    n = count() if n is None else n
    rows = _js("""(() => {
      const out = [];
      document.querySelectorAll('[data-testid="tracklist-row"]').forEach(r => {
        const a = r.querySelector('a[href^="/track/"]');
        if (!a) return;
        out.push({href: a.getAttribute('href'), id: a.getAttribute('href').split('/track/')[1],
                  title: a.innerText.trim(),
                  text: r.innerText.split('\\n').map(s => s.trim()).filter(Boolean).join(' | ')});
      });
      return out;
    })()""")
    return rows[:n] if (n is not None and len(rows) > n) else rows


def open_playlist(pid):
    _goto("https://open.spotify.com/playlist/" + pid)
    _wait()
    time.sleep(4)


def remove_all(pid, cap=40):
    """Empty the playlist row by row. Returns (final_count, [(title, result), ...])."""
    open_playlist(pid)
    removed = []
    for _ in range(cap):
        n = count()
        rows = live_rows(n)
        if n == 0 or (n is None and not rows):
            break
        ok = _js("""(() => {
          const r = document.querySelector('[data-testid="tracklist-row"]');
          const b = r && r.querySelector('button[aria-label^="More options"], [data-testid="more-button"]');
          if (!b) return 'no button';
          b.click(); return 'menu';
        })()""")
        time.sleep(1.0)
        res = _js("""(() => {
          const items = [...document.querySelectorAll('[role="menuitem"]')];
          const it = items.find(x => /remove from this playlist/i.test(x.innerText || ''));
          if (!it) return 'no item: ' + items.map(x => (x.innerText || '').split('\\n')[0]).join(',');
          it.click(); return 'removed';
        })()""")
        removed.append(((rows[0]['title'] if rows else '?'), res))
        time.sleep(1.6)
        if str(res).startswith('no item') or ok != 'menu':
            open_playlist(pid)      # a removal sweep can stall after one removal; reload and go on
            time.sleep(1.5)
    return count(), removed


def add_track(tid, lane):
    """Open the track page and add it to `lane` via the overflow menu. Returns the menu result."""
    _goto("https://open.spotify.com/track/" + tid)
    _wait()
    time.sleep(7)
    opened = _js("""(() => {
      const b = document.querySelector('main [data-testid="more-button"]');
      if (!b) return 'no more-button';
      b.click(); return 'menu';
    })()""")
    if opened != 'menu':
        return opened
    time.sleep(1.0)
    hov = _js("""(() => {
      const it = [...document.querySelectorAll('[role="menuitem"]')]
        .find(x => /add to playlist/i.test(x.innerText || ''));
      if (!it) return 'no add-item';
      for (const t of ['pointerover','pointerenter','mouseover','mouseenter','mousemove'])
        it.dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window}));
      return 'hovered';
    })()""")
    if hov != 'hovered':
        return hov
    time.sleep(1.2)
    script = """(function(lane){
      const menus = [...document.querySelectorAll('[role="menu"]')];
      for (const m of menus.slice(1)) {
        const it = [...m.querySelectorAll('[role="menuitem"]')]
          .find(x => (x.innerText || '').split('\\n')[0].trim().toLowerCase() === lane.toLowerCase());
        if (it) { it.click(); return 'added'; }
      }
      return 'lane not in flyout: ' + menus.slice(1).map(m => m.innerText.replace(/\\n/g, ',')).join(' / ');
    })(""" + json.dumps(lane) + ")"
    return _js(script)


def add_plan(plan_path, lane, pause=1.0):
    """Append every track of a plan json in plan order. Returns [(id, result), ...]."""
    plan = json.load(open(plan_path))
    out = []
    for t in plan['tracks']:
        out.append((t['id'], add_track(t['id'], lane)))
        time.sleep(pause)
    return out


def verify_plan(plan_path, pid=None):
    """Read the live playlist and compare ids with the plan, position by position.

    Scrolls the row area first: the list is virtualised, so a long lane renders only its head.
    """
    plan = json.load(open(plan_path))
    if pid:
        open_playlist(pid)
    for i in range(6):
        _js("""(() => { const el = document.querySelector('[data-testid="playlist-tracklist"], [data-overlayscrollbars-viewport]') || document.scrollingElement; el.scrollTop = el.scrollHeight * %s; return el.scrollTop; })()""" % ((i + 1) / 6))
        time.sleep(0.6)
    _js("""(() => { const el = document.querySelector('[data-testid="playlist-tracklist"], [data-overlayscrollbars-viewport]') || document.scrollingElement; el.scrollTop = 0; return true; })()""")
    time.sleep(0.8)
    rows = live_rows()
    want = [t['id'] for t in plan['tracks']]
    got = [r['id'] for r in rows]
    return {'count': count(), 'rendered': len(rows), 'match': got == want,
            'pairs': list(zip(want, got))}


def record_served(served_path, lane, restored_ids, retired_ids):
    """Point the registry at what the UI just wrote (the connector cannot learn it while it is down).

    Restored ids leave the lane's ban list so a later cycle may hold them; retired ids join it.
    Caller backs the file up first.
    """
    S = json.load(open(served_path))
    ban = set(S.setdefault('lanes', {}).get(lane, []))
    ban -= set(restored_ids)
    ban |= set(retired_ids)
    S['lanes'][lane] = sorted(ban)
    json.dump(S, open(served_path, 'w'), indent=1)
    return len(S['lanes'][lane])
