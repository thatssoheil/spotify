# Design brief — Forge

Lane file: `plans/forge-body1-20261103.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **3 tracks**
Working BPM window: 129.0–136.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (with measured tempo)

## Your block
Whole-lane design.

### Joining the neighbours
- The previous block ends at **129.0 BPM**. Your first track must be within 2.5 of it.
- The next block starts at **137.0 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 66 candidates. Headroom needed: 2.5x the slots.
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
| 129.0 | Mans Head - Original Mix | ['Ansome'] | `25Vrtz68whap6U3muxEcMt` |
| 129.0 | Vented | ['Blawan'] | `3b3m879PG1gDVNLTRqtQoE` |
| 129.5 | Slammin' - Bassic Instinct EP Version | ['Bass Junkies'] | `2PZoBipuQNcrZEoUh949Su` |
| 129.7 | Lifestyle Guru | ['Helena Hauff'] | `0Pg20CY3JHf6d79sd625CY` |
| 129.9 | Beyond Celestial Limits | ['Umwelt'] | `08gTdspL31q1fRmWZPQCYj` |
| 129.9 | Stock Exchange | ['Miss Kittin', 'The Hacker'] | `66dTaa2NpjgS2Sm5w39ZbV` |
| 130.0 | 993 | ['Blawan'] | `4yDFhjGlhRcS5Ay8mBYuk5` |
| 130.0 | Addict | ['Radioactive Man'] | `7EXvLXBRxHl3yBCr83zoGf` |
| 130.0 | Amino | ['Silicon Scally'] | `488REhL9WYpb3iq3AXTcoQ` |
| 130.0 | Asbestos In Obsterics | ['Hardfloor'] | `4q0SxJzsGIidOp7YcMqD3a` |
| 130.0 | Bass Wonderland | ['Bass Junkies'] | `1NQDKgYZrhRAAT4mpoV1eG` |
| 130.0 | Bonnet Bee | ['Radioactive Man'] | `4K35OiEUn2Izw31qoyv7y8` |
| 130.0 | Colourful Language | ['Radioactive Man'] | `3gh8xQh0cQjzNtpqbg5FRO` |
| 130.0 | Darkstar - The Hacker Remix | ['Morphology', 'The Hacker'] | `4Ov3X6U4cG7mLR4KaIE2xR` |
| 130.0 | Funk Spitter | ['Assembler Code', 'Jensen Interceptor'] | `0XKCsKLJ7UJKsVIMrefKAG` |
| 130.0 | Inhibitor | ['Silicon Scally'] | `2bRrS14BvmAjjM0vpx1cEJ` |
| 130.0 | Otherside | ['Assembler Code', 'Jensen Interceptor'] | `6fnrZPSJdI8fULqAcuJazs` |
| 130.0 | Peeling Oranges With Your Face - Ansome Remix | ['Myler', 'Ansome'] | `4W53nLWLaNQhazmRVhjnyw` |
| 130.0 | Receptors | ['Silicon Scally'] | `1nk7wSRin4sUa2JCdYeVKa` |
| 130.0 | Red Light District | ['Anthony Rother'] | `6r9w4SQ3FpsYlUsUZi2ouM` |
| 130.0 | Retrovision | ['Miss Kittin', 'The Hacker'] | `1nVNSiJr0C51hoDv25L7bY` |
| 130.0 | Runner | ['Jensen Interceptor', 'Assembler Code'] | `0kIk64JIblLWwNpxl6ozbN` |
| 130.0 | Shadow Entity | ['Umwelt'] | `2Bhg7EZ34HrgjG09dHXRuU` |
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
| 136.0 | Elevator Going Down | ['The Dexorcist'] | `7ERXAUXDWWraEGAEZskCa3` |
| 136.0 | Speedball | ['Dax J'] | `7j6Luic6Dj7jjjlErUe4PY` |

## Output contract
Write this JSON to `plans/forge-body1-20261103.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```