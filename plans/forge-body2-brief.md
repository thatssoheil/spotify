# Design brief — Forge

Lane file: `plans/forge-body2-20261103.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **4 tracks**
Working BPM window: 136.0–142.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (with measured tempo)

## Your block
Whole-lane design.

## Quality floor — read this before you pick
- The pool below holds 43 candidates. Headroom needed: 2.5x the slots.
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
| 136.0 | Default Mode Network | ['Client_03'] | `074QcaL1dOTcTWBUjybynd` |
| 136.0 | Simulant | ['Assembler Code'] | `1DGJVIfaCJYiWNi8eOdPDR` |
| 136.0 | Speedball | ['Dax J'] | `7j6Luic6Dj7jjjlErUe4PY` |
| 136.0 | Unity | ['Ben Sims'] | `5TclE5ZVt4Awf4oH6w88Cy` |
| 136.2 | Electrobotic | ['Bass Junkie'] | `7bJDU50fxFZU6gyPsk9QZE` |
| 137.0 | Bodega (Blenk Remix) | ['Truncate', 'Blenk'] | `7lg7soqTmctbA6gMftpvpD` |
| 137.0 | Body Control - Truncate Remix | ['DJ Rush', 'Eric Sneo', 'Truncate'] | `48vBcBduzHOvo7LQzIQkHj` |
| 137.0 | Brighter Days - Dexorcist Remix | ['False Persona', 'Dexorcist'] | `5R5vpEtga5dfWeQaerwmVA` |
| 137.0 | Dubs 3 | ['Ben Sims'] | `5AV4vIwIoJPLgXvibSohmX` |
| 137.0 | Mr Kinney | ['DeFeKT', 'Jensen Interceptor'] | `321kCjhtI2r4gzGodTCBJ0` |
| 137.6 | Trespasser | ['Radioactive Man'] | `1iTzckA5goBvgfPXIoIjxP` |
| 138.0 | Devotion - Truncate Remix | ['Planetary Assault Systems', 'Truncate'] | `76LwFrhVO1Se6W5Ex7M1WH` |
| 138.0 | First Phase | ['Truncate'] | `2EC7yv4bfSNdCh6YWfhr8P` |
| 138.0 | From the Future - Dexorcist Remix | ['Robodroid', 'Dexorcist'] | `3yKAffyBHr4EHYmS7akYKh` |
| 138.0 | Hardgroove 4 Life - Ben Sims Remix | ['Mark Broom', 'Ben Sims'] | `7yG12cjtKxBOczgmwhnjFo` |
| 138.0 | Knucklehead - Original Mix | ['Ansome'] | `1unn141x8Sjzn466OGuZsK` |
| 138.0 | Matter of Time | ['DJ Hyperactive', 'Truncate'] | `5GGrZZCV9K7HCNgZlz5s2g` |
| 138.0 | Neuromancer | ['Assembler Code', 'Jensen Interceptor'] | `1sY6G7vvQeJZ5GEc1TsN6T` |
| 138.0 | Rage Signal | ['Dexorcist'] | `4DAvYwLZtip2RW54eBmYnj` |
| 138.0 | The Formula - Assembler Code Remix | ['Hedchef', 'Assembler Code'] | `7DClNa6AY5GZioxZJ7W0hE` |
| 138.0 | User 7 - Drumcell Remix | ['Truncate', 'Drumcell'] | `2hiTIxWk8KvPdAx7R8Z5Bc` |
| 139.7 | Tricky Traxx | ['Umwelt'] | `1Ul5tjUFE0gPOVbZuKgsgg` |
| 139.8 | Cobotic Manipulators | ['Dexorcist'] | `5Zz8AG1DPCLsuBuzczdvlG` |
| 139.8 | The Hellgramite Method | ['Umwelt', 'Nite Fleit'] | `6T4lVEiHrcqASYXOg0nPrN` |
| 139.9 | Dead Eyes Society | ['Umwelt'] | `3RSEk8vMSQK73oKbak3f2c` |
| 139.9 | NRG LVLS | ['Assembler Code', 'Jensen Interceptor'] | `5jlufHkY4ik6pSRizBV7BE` |
| 140.0 | 1nce Again | ['Client_03'] | `3vdfXbnOa3rhDd0Quq4p4y` |
| 140.0 | Cryptic | ['DJ Stingray 313'] | `3ivYsyzVjfR9llXYa5tUkC` |
| 140.0 | General Data Standard | ['Sync 24', 'Privacy'] | `0720bxZxj5x9JJkNh5BTKh` |
| 140.0 | Gi Mi Keys Back | ['Blawan'] | `16i94QP7ZKmdtbW5tIsm28` |
| 140.0 | Nazareth - Original Mix | ['Ansome'] | `6m9lptc0oZlEnxwSXvUbQS` |
| 140.0 | Sunrise in Kyiv | ['Dax J'] | `4LyXyDSSFe7epD2bx22iNB` |
| 140.0 | Universal Function | ['DJ Hyperactive', 'Truncate'] | `0BeKYK6tCydo8mZ6TF5I2Z` |
| 140.0 | Universe Of 90's Techno Parties - Randomer Remix | ['AIROD', 'Randomer'] | `5jOzCLCwDcc2rZfQbuxCvr` |
| 140.0 | Yew Got 2 B Yew | ['Radioactive Man'] | `44UwJOz8Ls8tw4bEF0V1dA` |
| 140.6 | A New Order of Intelligence | ['Bass Junkie'] | `03SNVuxrzSksyOn8E1N7aT` |
| 141.0 | Ain't No Thang | ['Mark Broom'] | `4ZBC0P4zD3lmgIA90K3QMM` |
| 141.0 | Funky Sounds | ['Mark Broom'] | `1m6fADx3gdzxJuZFFTtSA8` |
| 141.0 | Late Night Rave Muncher | ['Mark Broom'] | `0d76EMn3ikhZEcxcjYh9sb` |
| 141.0 | Light The Fuse - Firecracker Mix | ['Ben Sims'] | `5F6hdqwSWfYHk6RGFDEHSH` |
| 141.0 | Real Bad - Original Mix | ['Mark Broom'] | `6WJqnBFSMczfNfcAmNGGNC` |
| 142.0 | Futuros | ['The Exaltics', 'Helena Hauff'] | `3UFnBcMSsdnyDFr1xpXnQq` |
| 142.0 | The Stalker | ['Controlled Weirdness vs Dexorcist'] | `3oLh52ZerOlct7iNyEisCr` |

## Output contract
Write this JSON to `plans/forge-body2-20261103.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```