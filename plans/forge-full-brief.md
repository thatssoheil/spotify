# Design brief — Forge

Lane file: `/home/thatssoheil/.hermes/spotify/plans/forge-20261110.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **12 tracks**
Working BPM window: 126.0–147.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (measured tempo, reach)
-  126.0 BPM · pop  180198 — I Feel For You - Star B Remix — Bob Sinclar, Riva Starr, Mark Broom, Star B  `3IeCTI1sPQKF0fXUzMFGmH`
-  128.0 BPM · pop  168030 — Diffraction - Jonas Kopp Remix — Truncate  `4MTgjBAaR9473LpDHJBLoL`
-  130.0 BPM · pop       ? — Darkstar - The Hacker Remix — Morphology, The Hacker  `4Ov3X6U4cG7mLR4KaIE2xR`
-  131.9 BPM · pop  161657 — Are You There - 95 Remix — Josh Wink  `7CebZwTRKLsjqvnbsIAnhE`
-  134.0 BPM · pop  122759 — When The Sun Goes Down — Anthony Rother  `3BhPcVp2yFGF7O5hrm31rc`
-  135.0 BPM · pop  211940 — Bad To The Bone — Anthony Rother  `7AjZMA0nF1Hd5uJmPgZlNF`
-  137.0 BPM · pop  121800 — Dubs 3 — Ben Sims  `5AV4vIwIoJPLgXvibSohmX`
-  139.0 BPM · pop  160291 — Midnight Vigil — Dax J  `0ZLFcoaE0gtyeGfClVXWwd`
-  140.0 BPM · pop  131686 — Universe Of 90's Techno Parties - Randomer Remix — AIROD, Randomer  `5jOzCLCwDcc2rZfQbuxCvr`
-  142.0 BPM · pop       ? — The Trip — Truncate  `3KXpreN6Ur8Zg9iLx7RGdV`
-  144.0 BPM · pop  173473 — Femme Fatale — Dax J  `7wpixkoYBCLX7Q1rIzqLIi`
-  145.0 BPM · pop  135839 — I Saw The World Melt — Randomer  `0GV5aOtmFsFvWmXBnHY6KA`

## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop is retired forever, so choose as if the lane had no history at all.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 157 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. **Pool ids only.** No track currently in the lane is legal — a refresh changes every track, and anything you drop is retired forever.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.
6a. **Popularity is a quality signal, and he asked for it explicitly.** `pop` is Deezer's rank (0-1,000,000 streams-weighted, roughly comparable across tracks). Inside a tempo window, the most listened track that still fits the lane is usually the one worth his ears: sorted descending, aim for the top half of the window and never fill a slot from the bottom quartile. `?` means unscored — treat it as unproven, not as bad. A held track with plays always outranks a popular stranger.

## What he actually played (most recent first — this is the evidence)

**Read the position, not just the play.** He runs a set from the top, so positions 0-1 are heard by default and a play there is routine, not preference. A play past the halfway point, or a repeat anywhere, is the real signal. A tail track with no plays says nothing about taste — he simply did not get that far.

- 2026-11-10T08:51 — **Hacker** — Anthony Rother  
- 2026-11-10T08:46 — **Drops of You** — Alarico  
- 2026-11-10T08:13 — **Detrone - Minimum Syndicate Remix** — 909 Resistance, Minimum Syndicate  
- 2026-11-10T08:02 — **Esc - Prins Thomas Diskomiks** — Lauer, Prins Thomas  [Sun #6] — deep play, strong signal
- 2026-11-09T22:01 — **Disco Light** — ['Anthony Rother']  
- 2026-11-09T21:20 — **No Yellow Lines** — Mount Sims  [Broken #3]
- 2026-11-09T21:06 — **Tonite - Remaster** — M.A.N.D.Y.  
- 2026-11-09T20:59 — **Esc - Prins Thomas Diskomiks** — Lauer, Prins Thomas  [Sun #6] — deep play, strong signal
- 2026-11-09T17:29 — **Disco Light** — ['Anthony Rother']  
- 2026-11-09T17:16 — **No Yellow Lines** — Mount Sims  [Broken #3]
- 2026-11-09T17:13 — **State Of Grace - Silicon Scally Rework** — ['Swayzak', 'Silicon Scally']  
- 2026-11-09T14:46 — **Back Home** — Anthony Rother  [Broken #8] — deep play, strong signal
- 2026-11-09T14:32 — **Both Of Us Knowing** — Nyra  
- 2026-11-09T14:28 — **Back** — James Shinra  [Broken #11] — deep play, strong signal

## Tracks he rejected (never design near these)

- U Gotta Believe — ['CINTHIE'] (any lane): U Gotta Believe (removed by Soheil)
- Das Ende — ['Lauer', 'Fabrizio Mammarella', 'Black Spuma'] (any lane): Das Ende (removed by Soheil)
- A Fine Line — ['Loidis'] (any lane): Loidis — A Fine Line (removed by Soheil, 2026-11-02)
- Towlift — ['Loidis'] (any lane): Loidis — Towlift (removed by Soheil, 2026-11-02)
- Loss Day — ['Khotin', 'Area 3'] (any lane): Area 3, Khotin — Loss Day (removed by Soheil, 2026-11-02)
- Just Us — ['CINTHIE'] (any lane): CINTHIE — Just Us (strip-club vocal, Soheil 2026-11-02)
- Good 4 U — ['Luuk Van Dijk', 'Kolter'] (any lane): Luuk Van Dijk, Kolter — Good 4 U (strip-clubby, Soheil 2026-11-02)

## Artists in his recent rotation

- ['Miss Kittin', 'The Hacker'] (12 plays)
- ['Anthony Rother'] (11 plays)
- ['Nico Morano', 'Mewhy'] (10 plays)
- RÜFÜS DU SOL (9 plays)
- Anthony Rother (8 plays)
- ['Marsh', 'Volen Sentir'] (7 plays)
- ['Dopplereffekt'] (6 plays)
- ['Cignol'] (6 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| 126.0 | 42262 | IntrospectionDecimator | ['Client_03'] | `73dvJeU6RwHP4ECdj903Zm` |
| 126.0 | 37476 | Kaledra | ['Maurizio', 'Ansome', 'Hadone'] | `0bhkoSG87IhXbiPt4hmaUl` |
| 126.0 | 25671 | Acid Jacker (Truncate Remix) | ['Truncate', 'Lauren Flax', 'Jason Burns'] | `44Kxq3DYnmLI98FT0Zt5jg` |
| 126.0 | ? | Luna Saturni | ['Dexorcist'] | `2PgTDNSdYlDTBjXvV52FLc` |
| 126.0 | ? | Epitaphs - Ansome Remix | ['Ayarcana', 'Ansome'] | `29TYfrydOD8KC2REnVcqcP` |
| 127.0 | 82655 | Hostage | ['Mark Broom', 'James Ruskin'] | `0rDhelUsBb84LNyfbxZe5r` |
| 127.0 | 55908 | Circus Bells - Hardfloor Remix | ['Robert Armani', 'Hardfloor'] | `6EAdF5BBxOe7xGKD7ZEiGv` |
| 127.0 | 22195 | Salvo | ['Mark Broom'] | `3RrZtTq4oaUeJQeGLa1q3E` |
| 127.0 | ? | 1000 Dreams | ['Miss Kittin', 'The Hacker'] | `1VNIzINc1CYjB6y6tI774j` |
| 127.0 | ? | On My Elbows - Hardfloor Remix - Mixed | ['David Duriez', 'Hardfloor'] | `3HLmg967yTYpdXmE4fFIk3` |
| 127.1 | 198882 | Commander | ['Ez Maestro', 'Dolly Ditebogo', 'REAL K MFANAKOTA', 'DIL Brill', 'Ayeeh Beats Babethe', '2Break4', 'Percy 5'] | `6PETjry7SA70CzGLjy9ePR` |
| 127.9 | 26905 | Voice - Avision Remix | ['Mark Broom', 'Avision'] | `6wQkeRfvVUKpE9ZqoGor4D` |
| 128.0 | 145572 | What You Do with What You Have | ['Blawan'] | `58NyJ6JJqJDi6BiACABuq9` |
| 128.0 | 143008 | Break 97 | ['Mark Broom'] | `3gzYxnZQFztDqLW9WIv0oE` |
| 128.0 | 139317 | Trancescript | ['Hardfloor'] | `40MMVb0AoqqmrCYeF8Ku98` |
| 128.0 | 123136 | Unleaded 98 | ['Mikron', 'Jensen Interceptor'] | `6wZN2v80jyhx8KNIh1iITa` |
| 128.0 | 107914 | The Way | ['Mark Broom'] | `4ti0zCGJ9n3iDlFGi9SlA7` |
| 128.0 | 102675 | Juanita - Mark Broom Remix | ['Moon Boots', 'Mark Broom'] | `1TqUTZdzXK1t38EGrSmveL` |
| 128.0 | 86475 | Tin | ['Ansome'] | `32uupWMt6AvQyoVxYBSotj` |
| 128.0 | 72944 | Lover's Crime - The Hacker Remix | ['Years Of Denial', 'The Hacker'] | `5DsrE8bJhyk5Gxo4q0ZKW1` |
| 128.0 | 64666 | Modify - Dustin Zahn Remix | ['Truncate', 'Dustin Zahn'] | `5l9e3rLMeuPSL65Hpu4cXo` |
| 128.0 | 37381 | Nostalgia System Cache Dump | ['Client_03'] | `0yploXpGrjABP1my5oyV8O` |
| 128.0 | 25880 | Mercury | ['Dexorcist'] | `1F1h2OrlERzr1XuXsBsUhf` |
| 128.0 | 21361 | Love and Hurt - Gary Beck Remix | ['Ben Sims'] | `5krIgyvyhqNTQdzRZOB6cC` |
| 128.0 | 2939 | Proteus | ['Silicon Scally'] | `17R5gnmuGGgSaUVGaOdVPC` |
| 128.0 | ? | Penny & Pound - Original Mix | ['Ansome'] | `5CBhw3JjAUhW0hXm2T0YbX` |
| 129.0 | 101817 | Vented | ['Blawan'] | `3b3m879PG1gDVNLTRqtQoE` |
| 129.0 | 7615 | Lean Before The Interview - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `6K3qKJ9CVMcbUsVtpHk1mV` |
| 129.0 | ? | Mans Head - Original Mix | ['Ansome'] | `25Vrtz68whap6U3muxEcMt` |
| 129.5 | ? | Slammin' - Bassic Instinct EP Version | ['Bass Junkies'] | `2PZoBipuQNcrZEoUh949Su` |
| 129.7 | 85117 | Lifestyle Guru | ['Helena Hauff'] | `0Pg20CY3JHf6d79sd625CY` |
| 129.9 | 25274 | Beyond Celestial Limits | ['Umwelt'] | `08gTdspL31q1fRmWZPQCYj` |
| 130.0 | 119014 | Retrovision | ['Miss Kittin', 'The Hacker'] | `1nVNSiJr0C51hoDv25L7bY` |
| 130.0 | 106522 | I'm Ready - Marco Faraone Remix | ['Josh Wink', 'Marco Faraone', 'Size 9'] | `5aRpYZGewvRV53hT0ZrlL6` |
| 130.0 | 97591 | Wave 2 | ['Truncate'] | `2q6yWie0aS550ss9C1eO5N` |
| 130.0 | 94418 | Colourful Language | ['Radioactive Man'] | `3gh8xQh0cQjzNtpqbg5FRO` |
| 130.0 | 78750 | Red Light District | ['Anthony Rother'] | `6r9w4SQ3FpsYlUsUZi2ouM` |
| 130.0 | 75663 | Bass Wonderland | ['Bass Junkies'] | `1NQDKgYZrhRAAT4mpoV1eG` |
| 130.0 | 61763 | Bassline | ['Truncate'] | `3Yh5YiGdop0jMdzuuLngtP` |
| 130.0 | 53913 | Talking To You (Marc Romboy & André Winter Remix) | ['Josh Wink', 'Marc Romboy', 'André Winter'] | `0WAjrqMeLz454UkhCdU4lM` |
| 130.0 | 32001 | Asbestos In Obsterics | ['Hardfloor'] | `4q0SxJzsGIidOp7YcMqD3a` |
| 130.0 | 31789 | Runner | ['Jensen Interceptor', 'Assembler Code'] | `0kIk64JIblLWwNpxl6ozbN` |
| 130.0 | 26759 | Random Pain | ['Jensen Interceptor', 'Assembler Code'] | `5DleOS6sc6C4xVUphyihK1` |
| 130.0 | 26102 | Bonnet Bee | ['Radioactive Man'] | `4K35OiEUn2Izw31qoyv7y8` |
| 130.0 | 22446 | Receptors | ['Silicon Scally'] | `1nk7wSRin4sUa2JCdYeVKa` |
| 130.0 | 21460 | Otherside | ['Assembler Code', 'Jensen Interceptor'] | `6fnrZPSJdI8fULqAcuJazs` |
| 130.0 | 18836 | Sonic Portal - Dexorcist Remix | ['Radioactive Man', 'The Dexorcist'] | `1Xz9c57i5GtIzsdovuJW4e` |
| 130.0 | 10270 | Inhibitor | ['Silicon Scally'] | `2bRrS14BvmAjjM0vpx1cEJ` |
| 130.0 | 9601 | Addict | ['Radioactive Man'] | `7EXvLXBRxHl3yBCr83zoGf` |
| 130.0 | 6970 | Amino | ['Silicon Scally'] | `488REhL9WYpb3iq3AXTcoQ` |
| 130.0 | 2842 | Funk Spitter | ['Assembler Code', 'Jensen Interceptor'] | `0XKCsKLJ7UJKsVIMrefKAG` |
| 130.0 | ? | Peeling Oranges With Your Face - Ansome Remix | ['Myler', 'Ansome'] | `4W53nLWLaNQhazmRVhjnyw` |
| 130.0 | ? | Shadow Entity | ['Umwelt'] | `2Bhg7EZ34HrgjG09dHXRuU` |
| 130.1 | 110498 | The Smell Of Suds And Steel | ['Helena Hauff'] | `0wZ7yAcRnaY9Lz0YJiSizK` |
| 130.6 | 54597 | King (Gary Beck Remix) - Mixed | ['Mark Broom', 'Gary Beck'] | `6R0u71Rb3RIvNVeBr0RCb9` |
| 130.6 | ? | Who Is It What Is It | ['Bass Junkie'] | `520Qon587cWTg1uHHNnFM3` |
| 130.9 | 87552 | Traces - Oxia Remix | ['The Hacker', 'Mount Sims'] | `6gTYVyxZqpIQzUA2s8jMYb` |
| 131.0 | 25165 | Machines on a Mission | ['Hardfloor'] | `597cd215BKSjg1rlErugk9` |
| 131.0 | 521 | Machines on a Mission - Kalcagni Remix | ['Hardfloor', 'Kalcagni'] | `6NJ0A8MJtygpkdp1PDeU3a` |
| 132.0 | 71090 | Higher State Of Consciousness - M-High Edit, Mixed | ['Josh Wink', 'M-High'] | `3bWNqrXuwtXfMV1Kb8qT5B` |
| 132.0 | 70907 | Level Up | ['Truncate'] | `3fXrZf2kxLUquggOfpIxwy` |
| 132.0 | 64300 | X.SPE.8086 - Truncate Remix | ['Submerge', 'Hiroko Yamamura', 'Truncate'] | `5RxkLMJJu6BH3SQAO50NlN` |
| 132.0 | 53336 | 2231 - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `0hQPWrVJtDI7tvP7ZCU3M6` |
| 132.0 | 16267 | Reverberate Opinion | ['Hardfloor'] | `6Y6JSUleoxQpDjy0DTYvKQ` |
| 132.0 | 1995 | Wired | ['Ben Sims'] | `78lYjyv0D3ZxoCdlUCsIV7` |
| 132.0 | 292 | HRL6 | ['Assembler Code', 'Jensen Interceptor'] | `0mx2qvc5G3AuPfukBCp6YQ` |
| 133.0 | 114536 | Lost in the Silverbox | ['Hardfloor'] | `5VBeV2QWi3zsr7t5nRvNWQ` |
| 133.0 | 40028 | The Life We Choose - ERP Remix | ['Hardfloor', 'E.R.P.'] | `2k4fOumATRlXTfnSi8O2UF` |
| 133.0 | 26339 | Acid Od | ['Ben Sims'] | `1KzzlhrJs6HBN6yl7a7zRe` |
| 133.0 | ? | Ruff in tha Ghetto | ['The Dexorcist'] | `6ngx8xrBjBwThkl860vyYp` |
| 133.4 | 128460 | Dollar Bill Y'all - Vocal mix | ['Ben Sims'] | `6wGsPNAntEpvvbNXOXQxA3` |
| 133.4 | 91189 | Dancin' | ['Ben Sims'] | `0GpK2iBCnMF0becFrvgjop` |
| 134.0 | 62023 | Butch | ['Ansome', 'Ossian'] | `7B1rmiHXJpTvVMlYWY0yir` |
| 134.0 | 33076 | Untitled 1 - Original Mix | ['Ansome', 'Scalameriya'] | `0qb6XLsXFrWdRh7cJ5rd5u` |
| 134.0 | 26196 | Wavefile_Dayjob | ['Client_03'] | `0gmR9uKfKvpYwEJErCs3gU` |
| 134.0 | 25703 | Untitled 2 - Original Mix | ['Ansome', 'Scalameriya'] | `40AmiakPcL6p4DMVlp1dUG` |
| 134.0 | 11840 | Clickjacking - Vox Edit | ['Silicon Scally', 'Sync 24'] | `2tDlLmAadEtCcMEqNhGl0y` |
| 134.9 | 112586 | Maximal Liberation Exercise | ['Client_03'] | `5biKpxRVQDKnEVabRMfXIN` |
| 134.9 | 50965 | Days of Dissent | ['Umwelt'] | `1emrbX7VzHRaboMeQ1INyw` |
| 134.9 | 18882 | Accelerating Universe | ['Umwelt'] | `5krHe68HZyjPfMFD4GLfgT` |
| 135.0 | 31875 | This Life - Original Mix | ['Sync 24'] | `0gpsp7PWYe2bdR3mkv9WHw` |
| 135.0 | 31689 | Requiem Orbital | ['Umwelt', 'Minimum Syndicat'] | `6tamXpltlhJRMfyI4sQwFD` |
| 135.0 | 21312 | Under The Counter | ['Radioactive Man'] | `3n1T4o9YybYzGw06iGceKG` |
| 135.0 | 20906 | Creatura | ['Helena Hauff', 'The Exaltics'] | `1H1SlXdlBLb47jyATJw2yo` |
| 135.0 | ? | Carnival Part 1 - Shlomi Aber Remix | ['Ben Sims', 'Shlomi Aber'] | `3KN6VfWoVUyBP9lYDaTCyV` |
| 135.0 | ? | Hypoalgesia | ['DJ Stingray 313'] | `0wl66vlFhLMB7SeKkoCz0g` |
| 136.0 | 98450 | Simulant | ['Assembler Code'] | `1DGJVIfaCJYiWNi8eOdPDR` |
| 136.0 | 64819 | Unity | ['Ben Sims'] | `5TclE5ZVt4Awf4oH6w88Cy` |
| 136.0 | 9049 | Mod Jack | ['Truncate'] | `4tV6bhe5Za4hQYmSQFxWru` |
| 136.0 | 7306 | Default Mode Network | ['Client_03'] | `074QcaL1dOTcTWBUjybynd` |
| 136.0 | ? | Elevator Going Down | ['The Dexorcist'] | `7ERXAUXDWWraEGAEZskCa3` |
| 136.0 | ? | Not Human - Client_03 Remix | ['Client_03', 'CYRK'] | `1BXjDljc0orjQtbfMU3a28` |
| 136.2 | ? | Electrobotic | ['Bass Junkie'] | `7bJDU50fxFZU6gyPsk9QZE` |
| 137.0 | 25189 | Brighter Days - Dexorcist Remix | ['False Persona', 'Dexorcist'] | `5R5vpEtga5dfWeQaerwmVA` |
| 137.0 | 22352 | Mr Kinney | ['DeFeKT', 'Jensen Interceptor'] | `321kCjhtI2r4gzGodTCBJ0` |
| 137.0 | 16048 | Bodega (Blenk Remix) | ['Truncate', 'Blenk'] | `7lg7soqTmctbA6gMftpvpD` |
| 137.6 | 48394 | Trespasser | ['Radioactive Man'] | `1iTzckA5goBvgfPXIoIjxP` |
| 138.0 | 67652 | Neuromancer | ['Assembler Code', 'Jensen Interceptor'] | `1sY6G7vvQeJZ5GEc1TsN6T` |
| 138.0 | 59961 | User 7 - Drumcell Remix | ['Truncate', 'Drumcell'] | `2hiTIxWk8KvPdAx7R8Z5Bc` |
| 138.0 | 41393 | Devotion - Truncate Remix | ['Planetary Assault Systems', 'Truncate'] | `76LwFrhVO1Se6W5Ex7M1WH` |
| 138.0 | 37109 | Synthetic Nightfall | ['Umwelt'] | `3xvgznhutNDIoZGg8h8OJl` |
| 138.0 | 30280 | Knucklehead - Original Mix | ['Ansome'] | `1unn141x8Sjzn466OGuZsK` |
| 138.0 | 21100 | The Formula - Assembler Code Remix | ['Hedchef', 'Assembler Code'] | `7DClNa6AY5GZioxZJ7W0hE` |
| 138.0 | 18250 | Hardgroove 4 Life - Ben Sims Remix | ['Mark Broom', 'Ben Sims'] | `7yG12cjtKxBOczgmwhnjFo` |
| 138.0 | 10048 | Rage Signal | ['Dexorcist'] | `4DAvYwLZtip2RW54eBmYnj` |
| 138.0 | 10036 | Echoes Of A Broken Future | ['Umwelt'] | `0t95UfnwWVuQ1WBvgQqJ5j` |
| 138.0 | 9332 | Matter of Time | ['DJ Hyperactive', 'Truncate'] | `5GGrZZCV9K7HCNgZlz5s2g` |
| 138.0 | ? | From the Future - Dexorcist Remix | ['Robodroid', 'Dexorcist'] | `3yKAffyBHr4EHYmS7akYKh` |
| 139.0 | ? | Breezeblock - Perc Edit | ['Randomer', 'Perc'] | `53NHrJ0mS0gxSIIJEIJF4G` |
| 139.7 | 64695 | Tricky Traxx | ['Umwelt'] | `1Ul5tjUFE0gPOVbZuKgsgg` |
| 139.8 | 26930 | The Hellgramite Method | ['Umwelt', 'Nite Fleit'] | `6T4lVEiHrcqASYXOg0nPrN` |
| 139.8 | ? | Cobotic Manipulators | ['Dexorcist'] | `5Zz8AG1DPCLsuBuzczdvlG` |
| 139.9 | 47959 | Dead Eyes Society | ['Umwelt'] | `3RSEk8vMSQK73oKbak3f2c` |
| 139.9 | 21089 | NRG LVLS | ['Assembler Code', 'Jensen Interceptor'] | `5jlufHkY4ik6pSRizBV7BE` |
| 140.0 | 68478 | Yew Got 2 B Yew | ['Radioactive Man'] | `44UwJOz8Ls8tw4bEF0V1dA` |
| 140.0 | 54159 | Decommission Me | ['James Shinra', 'Client_03'] | `6Q0yIk2L4Tnl40Lawqq1iE` |
| 140.0 | 49767 | 1nce Again | ['Client_03'] | `3vdfXbnOa3rhDd0Quq4p4y` |
| 140.0 | 31211 | Nazareth - Original Mix | ['Ansome'] | `6m9lptc0oZlEnxwSXvUbQS` |
| 140.0 | 30933 | TranSonicDelta_A5 | ['Client_03'] | `7meJ8QcZsFz2ZndIg3g8ap` |
| 140.0 | 16037 | Other Room - Original Mix | ['Jensen Interceptor'] | `2JelFbaKaM1UZmwaTwaZPd` |
| 140.0 | 7924 | Universal Function | ['DJ Hyperactive', 'Truncate'] | `0BeKYK6tCydo8mZ6TF5I2Z` |
| 140.0 | 865 | General Data Standard | ['Sync 24', 'Privacy'] | `0720bxZxj5x9JJkNh5BTKh` |
| 140.0 | ? | Cryptic | ['DJ Stingray 313'] | `3ivYsyzVjfR9llXYa5tUkC` |
| 140.5 | 77698 | Punks In The Gym | ['Helena Hauff'] | `6seF7cRDDnT6ydagjNHLWe` |
| 140.6 | ? | A New Order of Intelligence | ['Bass Junkie'] | `03SNVuxrzSksyOn8E1N7aT` |
| 141.0 | 114142 | HYB1 | ['Mark Broom'] | `62KDEo3wpkHOOIZ4wEUgO0` |
| 141.0 | 49369 | Ain't No Thang | ['Mark Broom'] | `4ZBC0P4zD3lmgIA90K3QMM` |
| 141.0 | 47785 | Real Bad - Original Mix | ['Mark Broom'] | `6WJqnBFSMczfNfcAmNGGNC` |
| 141.0 | 42369 | Funky Sounds | ['Mark Broom'] | `1m6fADx3gdzxJuZFFTtSA8` |
| 141.0 | 21163 | Do It Right | ['Mark Broom', 'GRÜV'] | `4kMnKSpDe63DLnQJxwsFAo` |
| 141.0 | ? | Flooring - Randomer Edit | ['Randomer', 'Perc'] | `0pm2rvMnUmUIvmyHNcrOti` |
| 142.0 | 40981 | Forgotten | ['Truncate'] | `1JelrBBKUZ5f7qyPIxU4jK` |
| 142.0 | 33219 | The Wise Djs | ['Truncate', 'PUSHMANN'] | `0gmI9RN7j2D6ptRUu86VCm` |
| 142.0 | 30212 | Futuros | ['The Exaltics', 'Helena Hauff'] | `3UFnBcMSsdnyDFr1xpXnQq` |
| 142.0 | 25381 | The Train | ['Dax J'] | `5YyfPXDDJio3StyokIq5A8` |
| 142.0 | 21414 | Sentinel | ['Dax J'] | `2EPP9eY9Dbfi1st5IZWAfn` |
| 142.0 | 18165 | MSSVX909 - Original Mix | ['Truncate'] | `18SEEzxD2JLDk8LVdNGPHY` |
| 142.0 | ? | The Stalker | ['Controlled Weirdness vs Dexorcist'] | `3oLh52ZerOlct7iNyEisCr` |
| 143.0 | 72926 | Turnin' Headz | ['Jensen Interceptor', 'Assembler Code'] | `4FzsAdKZqahkDNr7we1THY` |
| 143.0 | 27063 | Laser Dome - Dexorcist Remix | ['Local Group', 'Dexorcist'] | `4C2DoyECtHUNVNPqr53rh8` |
| 143.3 | 91032 | Celestial Dub | ['Dax J'] | `7fAHNgW5xSu6NTcZ2CZDfG` |
| 144.0 | 88779 | Passing Clouds | ['Dax J'] | `1CzGMHN3IMg1kZlZwsTFWK` |
| 144.0 | 37554 | Not a Test | ['Assembler Code', 'Jensen Interceptor'] | `6PIwEzqOGnkGsDziZvG8H8` |
| 144.0 | 26153 | Star Chart | ['DJ Stingray 313'] | `4YFokeZ7tpxzRYDL1uHFz0` |
| 145.0 | 72466 | Ride - Dagga Remix | ['Jensen Interceptor', 'DJ Fuckoff', 'Dagga'] | `5j1qRAU07KQGhuy8EhOqvR` |
| 145.0 | 72466 | Ride - Dagga Remix | ['Jensen Interceptor', 'DJ Fuckoff', 'Dagga'] | `56ZEhTHvD8nGBZkvukGXTW` |
| 145.0 | 64469 | Reshape the Future | ['Dax J'] | `4UN1LpIxsCLcfPmOwWmPan` |
| 145.0 | 31235 | You Got Me - Dj Love Mix | ['Mark Broom', 'DJ Love'] | `6wVyGo69Rb5lERWwxS7ncU` |
| 145.0 | 30640 | The Repo Man | ['Jensen Interceptor', 'Assembler Code'] | `7n4ptHyTR7SSGBmiii5mJG` |
| 145.0 | 26825 | Outer Trace | ['Assembler Code'] | `5aa9HwsSp2nqXX0jnJK38I` |
| 145.0 | 9023 | The Final Wavescape | ['Dax J'] | `5Xbgm5C7322aDgaosLgiW3` |
| 145.0 | ? | Get Right | ['Assembler Code'] | `0P7uwVCRXKFp7fUIY3aqTE` |
| 145.0 | ? | The Monsters | ['DJ Controlled Weirdness', 'The Dexorcist'] | `7EKqmAPgp58uoIr2P5iGo6` |
| 145.0 | ? | Weeop - DJ Stingray 313 Remix | ['DJ Stingray 313', 'Nation'] | `2ijL3jSvYdOUsUuiEJhULb` |
| 145.2 | ? | Snapshot '99 - ANNĒ Remix V2 | ['ANNĒ', 'Ben Sims'] | `3cjN6dpAMSPa4otMeIUqH5` |
| 146.0 | ? | Like It - Randomer Remix | ['Randomer', 'Purient'] | `18JusSAKIhWOuUiJNRxmqg` |
| 147.0 | ? | Solitude | ['DJ Stingray 313'] | `0sKetSntl46Sb4SlZrJ7iv` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/forge-20261110.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```