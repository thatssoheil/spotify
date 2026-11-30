# Design brief — Forge

Lane file: `plans/forge-open-20261103.json`
Playlist id: `6IaBYtQyAkVh5VAsiyx6A9`
Target length: **3 tracks**
Working BPM window: 126.0–131.0

## What this lane is
training lane. 126-148 BPM, pulse findable in ten seconds, every track swells and releases. Rhythm-forward and bass-forward, no diva toplines, no hookless dub, no long ambient intros. Ramp 126-134 for warm-up, hold 132-142 for work, close 142-148. Full spec: skill references/lane-forge.md

## What is in it right now (with measured tempo)

## Your block
This is **the open** — the bottom of the range, the first thing he hears. It has to establish the lane in ten seconds and still be worth hearing on the tenth listen.

## Quality floor — read this before you pick
- The pool below holds 60 candidates. Headroom needed: 2.5x the slots.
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
| 126.0 | Epitaphs - Ansome Remix | ['Ayarcana', 'Ansome'] | `29TYfrydOD8KC2REnVcqcP` |
| 126.0 | I Feel For You - Star B Remix | ['Bob Sinclar', 'Riva Starr', 'Mark Broom', 'Star B'] | `3IeCTI1sPQKF0fXUzMFGmH` |
| 126.0 | IntrospectionDecimator | ['Client_03'] | `73dvJeU6RwHP4ECdj903Zm` |
| 126.0 | Kaledra | ['Maurizio', 'Ansome', 'Hadone'] | `0bhkoSG87IhXbiPt4hmaUl` |
| 126.0 | Luna Saturni | ['Dexorcist'] | `2PgTDNSdYlDTBjXvV52FLc` |
| 126.0 | Voice Modulation - Anthony Rother Remix | ['Aux 88', 'Anthony Rother'] | `5Jd2hlvxIL1G1HX8MPBdrl` |
| 126.8 | Leather Forever | ['Miss Kittin', 'The Hacker'] | `4OI5s4goBTLbEdTO5ELQe7` |
| 126.8 | Multiplying My Absurdities | ['Helena Hauff'] | `0smWCCXSYAs8E5Y2Yg7mda` |
| 127.0 | 1000 Dreams | ['Miss Kittin', 'The Hacker'] | `1VNIzINc1CYjB6y6tI774j` |
| 127.0 | Circus Bells - Hardfloor Remix | ['Robert Armani', 'Hardfloor'] | `6EAdF5BBxOe7xGKD7ZEiGv` |
| 127.0 | On My Elbows - Hardfloor Remix - Mixed | ['David Duriez', 'Hardfloor'] | `3HLmg967yTYpdXmE4fFIk3` |
| 127.0 | Salvo | ['Mark Broom'] | `3RrZtTq4oaUeJQeGLa1q3E` |
| 127.9 | State Of Grace - Silicon Scally Rework | ['Swayzak', 'Silicon Scally'] | `5KoutNJZAGGihrevphv86g` |
| 127.9 | Voice - Avision Remix | ['Mark Broom', 'Avision'] | `6wQkeRfvVUKpE9ZqoGor4D` |
| 128.0 | Break 97 | ['Mark Broom'] | `3gzYxnZQFztDqLW9WIv0oE` |
| 128.0 | Careless | ['Blawan'] | `0n6WH06dJa8wOFGfYPTDJH` |
| 128.0 | Juanita - Mark Broom Remix | ['Moon Boots', 'Mark Broom'] | `1TqUTZdzXK1t38EGrSmveL` |
| 128.0 | Love and Hurt - Gary Beck Remix | ['Ben Sims'] | `5krIgyvyhqNTQdzRZOB6cC` |
| 128.0 | Lover's Crime - The Hacker Remix | ['Years Of Denial', 'The Hacker'] | `5DsrE8bJhyk5Gxo4q0ZKW1` |
| 128.0 | Mercury | ['Dexorcist'] | `1F1h2OrlERzr1XuXsBsUhf` |
| 128.0 | Modify - Dustin Zahn Remix | ['Truncate', 'Dustin Zahn'] | `5l9e3rLMeuPSL65Hpu4cXo` |
| 128.0 | Nostalgia System Cache Dump | ['Client_03'] | `0yploXpGrjABP1my5oyV8O` |
| 128.0 | Penny & Pound - Original Mix | ['Ansome'] | `5CBhw3JjAUhW0hXm2T0YbX` |
| 128.0 | Proteus | ['Silicon Scally'] | `17R5gnmuGGgSaUVGaOdVPC` |
| 128.0 | Spur | ['Helena Hauff'] | `4v2EuZGI2keGtmUoOBucwk` |
| 128.0 | The Way | ['Mark Broom'] | `4ti0zCGJ9n3iDlFGi9SlA7` |
| 128.0 | Tin | ['Ansome'] | `32uupWMt6AvQyoVxYBSotj` |
| 128.0 | Trancescript | ['Hardfloor'] | `40MMVb0AoqqmrCYeF8Ku98` |
| 128.0 | What You Do with What You Have | ['Blawan'] | `58NyJ6JJqJDi6BiACABuq9` |
| 128.0 | Z Beats - Mix 1 | ['Mark Broom'] | `5xcGst0U6cW84kaJc6Tsrg` |
| 129.0 | Destroy Him My Robots | ['Anthony Rother'] | `0sI829c7BjI69iQI4EjR0l` |
| 129.0 | Lean Before The Interview - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `6K3qKJ9CVMcbUsVtpHk1mV` |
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

## Output contract
Write this JSON to `plans/forge-open-20261103.json` and print nothing else:
```json
{
  "lane": "Forge",
  "playlist_id": "6IaBYtQyAkVh5VAsiyx6A9",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```