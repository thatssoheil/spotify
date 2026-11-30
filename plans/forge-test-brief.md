# Design brief — Forge

Lane file: `/tmp/x.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **2 tracks**
Working BPM window: 130.0–140.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (with measured tempo)

## Your block
Whole-lane design.

## Quality floor — read this before you pick
- The pool below holds 80 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.

## What he actually played (most recent first — this is the evidence)

- 2026-11-03T12:14 — **Lower Wacker Drive** — DVS1  [Room]
- 2026-11-03T07:55 — **None** — None  
- 2026-11-03T07:48 — **Sinkhole** — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  [Broken]
- 2026-11-02T20:41 — **None** — None  
- 2026-11-02T20:30 — **Dog Is Calling You** — Moderna, Theus Mago  [Sun]
- 2026-11-02T20:23 — **Sinkhole** — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  [Broken]
- 2026-11-02T20:17 — **Porcupine** — ['Objekt']  
- 2026-11-02T20:14 — **We Are Not Nothing** — ['Jeigo']  
- 2026-11-02T20:11 — **Illumination** — ['Pugilist']  
- 2026-11-02T20:07 — **I.Y.E.F.U** — ['Jeigo']  
- 2026-11-02T20:02 — **Modularity** — ['Cignol']  
- 2026-11-02T19:56 — **Future State** — ['Cignol']  
- 2026-11-02T19:30 — **Da Fonk (feat. Joni) - Cinthie Remix** — Mochakk, Joni, CINTHIE  [Deep]
- 2026-11-02T15:58 — **Crème Brûlée** — Biesmans, Mala Ika  [Deep]

## Tracks he rejected (never design near these)

- U Gotta Believe — ['CINTHIE'] (any lane): U Gotta Believe (removed by Soheil)
- Das Ende — ['Lauer', 'Fabrizio Mammarella', 'Black Spuma'] (any lane): Das Ende (removed by Soheil)
- A Fine Line — ['Loidis'] (any lane): Loidis — A Fine Line (removed by Soheil, 2026-11-02)
- Towlift — ['Loidis'] (any lane): Loidis — Towlift (removed by Soheil, 2026-11-02)
- Loss Day — ['Khotin', 'Area 3'] (any lane): Area 3, Khotin — Loss Day (removed by Soheil, 2026-11-02)
- Just Us — ['CINTHIE'] (any lane): CINTHIE — Just Us (strip-club vocal, Soheil 2026-11-02)
- Good 4 U — ['Luuk Van Dijk', 'Kolter'] (any lane): Luuk Van Dijk, Kolter — Good 4 U (strip-clubby, Soheil 2026-11-02)

## Artists in his recent rotation

- ['Cignol'] (5 plays)
- CINTHIE (3 plays)
- ['Jeigo'] (2 plays)
- Sames (2 plays)
- Rodriguez Jr. (2 plays)
- Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann (2 plays)
- Mochakk, Joni, CINTHIE (2 plays)
- DVS1 (2 plays)

## The candidate pool (never served, measured tempo)

| bpm | track | artist | id |
|---|---|---|---|
| 130.0 | Addict | ['Radioactive Man'] | `7EXvLXBRxHl3yBCr83zoGf` |
| 130.0 | Bonnet Bee | ['Radioactive Man'] | `4K35OiEUn2Izw31qoyv7y8` |
| 130.0 | Colourful Language | ['Radioactive Man'] | `3gh8xQh0cQjzNtpqbg5FRO` |
| 130.0 | Funk Spitter | ['Assembler Code', 'Jensen Interceptor'] | `0XKCsKLJ7UJKsVIMrefKAG` |
| 130.0 | Otherside | ['Assembler Code', 'Jensen Interceptor'] | `6fnrZPSJdI8fULqAcuJazs` |
| 130.0 | Receptors | ['Silicon Scally'] | `1nk7wSRin4sUa2JCdYeVKa` |
| 130.0 | Red Light District | ['Anthony Rother'] | `6r9w4SQ3FpsYlUsUZi2ouM` |
| 130.0 | Retrovision | ['Miss Kittin', 'The Hacker'] | `1nVNSiJr0C51hoDv25L7bY` |
| 130.0 | Sonic Portal - Dexorcist Remix | ['Radioactive Man', 'The Dexorcist'] | `1Xz9c57i5GtIzsdovuJW4e` |
| 130.1 | The Smell Of Suds And Steel | ['Helena Hauff'] | `0wZ7yAcRnaY9Lz0YJiSizK` |
| 130.6 | King (Gary Beck Remix) - Mixed | ['Mark Broom', 'Gary Beck'] | `6R0u71Rb3RIvNVeBr0RCb9` |
| 130.6 | Terminal 5 - Mixed | ['Truncate'] | `3lfSe6EaHoABpfHc9vHQ5Z` |
| 130.6 | Who Is It What Is It | ['Bass Junkie'] | `520Qon587cWTg1uHHNnFM3` |
| 131.0 | Disco Light | ['Anthony Rother'] | `3QQi0Gwt1va5WASkL57ZoM` |
| 131.0 | Machines on a Mission | ['Hardfloor'] | `597cd215BKSjg1rlErugk9` |
| 131.0 | Machines on a Mission - Kalcagni Remix | ['Hardfloor', 'Kalcagni'] | `6NJ0A8MJtygpkdp1PDeU3a` |
| 131.0 | The Beach - Bonus Track | ['Miss Kittin', 'The Hacker'] | `0FCUZdyI2UvVscNAnKHopR` |
| 131.9 | 1982 | ['Miss Kittin', 'The Hacker'] | `5naPQFvHKRHo2iNgUOgMX1` |
| 131.9 | Are You There - 95 Remix | ['Josh Wink'] | `7CebZwTRKLsjqvnbsIAnhE` |
| 132.0 | 2231 - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `0hQPWrVJtDI7tvP7ZCU3M6` |
| 132.0 | HRL6 | ['Assembler Code', 'Jensen Interceptor'] | `0mx2qvc5G3AuPfukBCp6YQ` |
| 132.0 | Level Up | ['Truncate'] | `3fXrZf2kxLUquggOfpIxwy` |
| 132.0 | Reverberate Opinion | ['Hardfloor'] | `6Y6JSUleoxQpDjy0DTYvKQ` |
| 132.0 | Wired | ['Ben Sims'] | `78lYjyv0D3ZxoCdlUCsIV7` |
| 132.0 | X.SPE.8086 - Truncate Remix | ['Submerge', 'Hiroko Yamamura', 'Truncate'] | `5RxkLMJJu6BH3SQAO50NlN` |
| 133.0 | Acid Od | ['Ben Sims'] | `1KzzlhrJs6HBN6yl7a7zRe` |
| 133.0 | Father | ['Anthony Rother'] | `1ETsp0TFf8fHK77ibwe1xw` |
| 133.0 | Father | ['Anthony Rother'] | `5xrWAghzKsJAHUk62sqV5j` |
| 133.0 | Lost in the Silverbox | ['Hardfloor'] | `5VBeV2QWi3zsr7t5nRvNWQ` |
| 133.0 | Protect The Prophecy | ['Dax J'] | `2s4tv8kqPdS0rgnGRQ6Gta` |
| 133.0 | Ruff in tha Ghetto | ['The Dexorcist'] | `6ngx8xrBjBwThkl860vyYp` |
| 133.4 | Dancin' | ['Ben Sims'] | `0GpK2iBCnMF0becFrvgjop` |
| 133.4 | Dollar Bill Y'all - Vocal mix | ['Ben Sims'] | `6wGsPNAntEpvvbNXOXQxA3` |
| 134.0 | Butch | ['Ansome', 'Ossian'] | `7B1rmiHXJpTvVMlYWY0yir` |
| 134.0 | Higher State of Consciousness - Dex & Jonesey's Higher Stated Mix | ['Josh Wink'] | `3pnpjbvUzX9nBXmeMVuA3e` |
| 134.0 | Untitled 1 - Original Mix | ['Ansome', 'Scalameriya'] | `0qb6XLsXFrWdRh7cJ5rd5u` |
| 134.0 | Untitled 2 - Original Mix | ['Ansome', 'Scalameriya'] | `40AmiakPcL6p4DMVlp1dUG` |
| 134.0 | Wavefile_Dayjob | ['Client_03'] | `0gmR9uKfKvpYwEJErCs3gU` |
| 134.8 | You and Us | ['Miss Kittin', 'The Hacker'] | `0b2XsgdCJ8Q4DFlz4GEOZk` |
| 134.9 | Accelerating Universe | ['Umwelt'] | `5krHe68HZyjPfMFD4GLfgT` |
| 134.9 | Days of Dissent | ['Umwelt'] | `1emrbX7VzHRaboMeQ1INyw` |
| 135.0 | Back Home | ['Anthony Rother'] | `6FOcmnl7KXS6yA2iiFs4rU` |
| 135.0 | Back Home | ['Anthony Rother'] | `7pIPQpZ3AuJhTvmy6eLQEZ` |
| 135.0 | Bad To The Bone | ['Anthony Rother'] | `7AjZMA0nF1Hd5uJmPgZlNF` |
| 135.0 | Carnival Part 1 - Shlomi Aber Remix | ['Ben Sims', 'Shlomi Aber'] | `3KN6VfWoVUyBP9lYDaTCyV` |
| 135.0 | Hypoalgesia | ['DJ Stingray 313'] | `0wl66vlFhLMB7SeKkoCz0g` |
| 135.0 | Rotorwerks | ['Assembler Code', 'Jensen Interceptor'] | `3YwICGCRLBS5tluow0RmLI` |
| 135.0 | This Life - Original Mix | ['Sync 24'] | `0gpsp7PWYe2bdR3mkv9WHw` |
| 135.0 | Under The Counter | ['Radioactive Man'] | `3n1T4o9YybYzGw06iGceKG` |
| 136.0 | Default Mode Network | ['Client_03'] | `074QcaL1dOTcTWBUjybynd` |
| 136.0 | Elevator Going Down | ['The Dexorcist'] | `7ERXAUXDWWraEGAEZskCa3` |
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
| 140.0 | General Data Standard | ['Sync 24', 'Privacy'] | `0720bxZxj5x9JJkNh5BTKh` |
| 140.0 | Gi Mi Keys Back | ['Blawan'] | `16i94QP7ZKmdtbW5tIsm28` |
| 140.0 | Nazareth - Original Mix | ['Ansome'] | `6m9lptc0oZlEnxwSXvUbQS` |
| 140.0 | Yew Got 2 B Yew | ['Radioactive Man'] | `44UwJOz8Ls8tw4bEF0V1dA` |

## Output contract
Write this JSON to `/tmp/x.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```