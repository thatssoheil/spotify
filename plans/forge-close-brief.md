# Design brief — Forge

Lane file: `plans/forge-close-20261103.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **4 tracks**
Working BPM window: 142.0–150.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (with measured tempo)

## Your block
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 23 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.

## The candidate pool (never served, measured tempo)

| bpm | track | artist | id |
|---|---|---|---|
| 142.9 | Hacker - Umwelt Remix | ['SALOME', 'Umwelt'] | `1S68zWyMoBRRdxNO8UdHGO` |
| 143.0 | Laser Dome - Dexorcist Remix | ['Local Group', 'Dexorcist'] | `4C2DoyECtHUNVNPqr53rh8` |
| 143.3 | Celestial Dub | ['Dax J'] | `7fAHNgW5xSu6NTcZ2CZDfG` |
| 144.0 | Femme Fatale | ['Dax J'] | `7wpixkoYBCLX7Q1rIzqLIi` |
| 144.0 | Not a Test | ['Assembler Code', 'Jensen Interceptor'] | `6PIwEzqOGnkGsDziZvG8H8` |
| 144.0 | Passing Clouds | ['Dax J'] | `1CzGMHN3IMg1kZlZwsTFWK` |
| 144.0 | Star Chart | ['DJ Stingray 313'] | `4YFokeZ7tpxzRYDL1uHFz0` |
| 145.0 | Get Right | ['Assembler Code'] | `0P7uwVCRXKFp7fUIY3aqTE` |
| 145.0 | Noise Theory | ['Assembler Code', 'Jensen Interceptor'] | `5NKnHlUns65CCwBn3r60R8` |
| 145.0 | Outer Trace | ['Assembler Code'] | `5aa9HwsSp2nqXX0jnJK38I` |
| 145.0 | Reshape the Future | ['Dax J'] | `4UN1LpIxsCLcfPmOwWmPan` |
| 145.0 | Ride - Dagga Remix | ['Jensen Interceptor', 'DJ Fuckoff', 'Dagga'] | `56ZEhTHvD8nGBZkvukGXTW` |
| 145.0 | Ride - Dagga Remix | ['Jensen Interceptor', 'DJ Fuckoff', 'Dagga'] | `5j1qRAU07KQGhuy8EhOqvR` |
| 145.0 | The Final Wavescape | ['Dax J'] | `5Xbgm5C7322aDgaosLgiW3` |
| 145.0 | The Monsters | ['DJ Controlled Weirdness', 'The Dexorcist'] | `7EKqmAPgp58uoIr2P5iGo6` |
| 145.0 | The Repo Man | ['Jensen Interceptor', 'Assembler Code'] | `7n4ptHyTR7SSGBmiii5mJG` |
| 145.0 | Thistle | ['Skrillex', 'Blawan', 'Mc Dricka', 'Randomer'] | `7bqe0mNTl2Ql9JwmM8nkFg` |
| 145.0 | You Got Me - Dj Love Mix | ['Mark Broom', 'DJ Love'] | `6wVyGo69Rb5lERWwxS7ncU` |
| 147.0 | Jommtones | ['Radioactive Man'] | `6qW1YKFqYHU0mQNa0BvrPQ` |
| 147.0 | Solitude | ['DJ Stingray 313'] | `0sKetSntl46Sb4SlZrJ7iv` |
| 147.0 | Two Perfect Machines | ['Randomer'] | `1bIIFavSzeXl9kUFuubQuR` |
| 148.0 | Home Invasion | ['Randomer'] | `2vG511LTlQMvFUg2bObF0b` |
| 150.0 | Ride | ['Jensen Interceptor', 'DJ Fuckoff'] | `40wLyX0fttU0IpajubVZoT` |

## Output contract
Write this JSON to `plans/forge-close-20261103.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```