# Design brief — Room

Lane file: `/home/thatssoheil/.hermes/spotify/plans/room-20261110.json`
Playlist id: `3lKNH019IV4mxpUsoGCEGP`
Target length: **10 tracks**
Working BPM window: 128.0–142.0

## What this lane is
dark, spacious techno. First played 2026-11-02, six tracks deep before he moved on — the genre holds, the length does not. Situational: late-night, not weekday.

## What is in it right now (measured tempo, reach)
-  128.0 BPM · pop  143977 — Leather — Shifted  `6M39CVFHj8FTyMfaXrZIWn`
-  130.0 BPM · pop  227722 — Vaporware 07 — Donato Dozzy  `6iVmp7k60sV02mUtHyBbjw`
-  131.0 BPM · pop  187159 — Confused — DVS1  `7v29WSP0MpsgbGt8b8OTok`
-  132.0 BPM · pop  220024 — Rüyam — Vril, Verraco  `3UM5TsxmNFzL7hSjzwxnlp`
-  133.4 BPM · pop  134613 — X-Tracks — Sterac  `5Ss1ronzPN7FIcjsathvs3`
-  135.0 BPM · pop  253914 — Steady Pace — VTSS, Boys Noize  `42Nbp4cNwh3VbncOXjnEkM`
-  136.0 BPM · pop  126542 — Raptor — Rene Wise  `4tSLamDuHB9Smaape5vn3M`
-  138.0 BPM · pop  163157 — Sermon of the Light Tides — Planetary Assault Systems  `3YPZHSb9Q648r7a4OUBBD4`
-  139.7 BPM · pop  146479 — La Real — Surgeon, Anthony Child  `4TqyZdFw9tttiL514wmdIF`
-  140.0 BPM · pop  147179 — Good Winds — efdemin  `3gqnX4s1UGC61rcQiVfgbt`

## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop is retired forever, so choose as if the lane had no history at all.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 182 candidates. Headroom needed: 2.5x the slots.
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
| 128.0 | 114309 | Crystal Cell Energy | ['Vril'] | `7KZL77yZSzXhqUxKMa7Bz8` |
| 128.0 | 64647 | Lyra I | ['Claudio PRC', 'Luigi Tozzi'] | `75cZGYa1JcFoyV8nVTTHsR` |
| 128.0 | 41471 | The Secret Life Of Machines - Original Mix | ['Sterac', 'Steve Rachmad'] | `6LVQgGUSqBa5wtf0NwoWzu` |
| 128.0 | 33317 | 258B | ['Voices from The Lake'] | `0ntCqt8LWKXnuy9V1N1a9x` |
| 128.0 | 25266 | Terminal | ['Peter Van Hoesen'] | `3dT0rf4yGLt9hp3fIP8pFJ` |
| 128.0 | 16793 | Eternal Blue - Wata Igarashi Crossing Remix | ['Aurora Halal', 'Wata Igarashi'] | `1jkZQzrniLyiBbO8wvEjCA` |
| 128.0 | 10338 | Take the Key | ['Developer'] | `4uSPHxJcTQ672zBsBZvHrM` |
| 128.0 | ? | 24 Karat - Original | ['Pablo Bolivar', 'Vril'] | `1IjwfQFjVI0qIEKEkBoIRu` |
| 128.8 | 108399 | Destination Reached | ['Sterac Electronics'] | `0CovWXzseVK3TySeShPAS0` |
| 129.0 | 128754 | The Tenant | ['Marcel Dettmann', 'Ben Klock'] | `3fNvHHFKHCD8v6Ms777JIF` |
| 129.0 | 128339 | Alpha | ['Etapp Kyle'] | `5JAXtc4pxdVWNEC9P7nSDw` |
| 129.0 | 101923 | Bell Blocker | ['Planetary Assault Systems'] | `0hkUKCWTVxyCaFKKgpJlIg` |
| 129.0 | 101817 | Vented | ['Blawan'] | `3b3m879PG1gDVNLTRqtQoE` |
| 129.0 | 84964 | Zeitspielraum | ['Answer Code Request'] | `4Rv3HxnIN3EjXMzLpFYr3r` |
| 129.0 | 59431 | Natives | ['Developer'] | `4yPVcaT8Abd8tcprP6pHZn` |
| 129.0 | 38043 | Christ Figures | ['Sigha'] | `6IrAj56eGVXlzzmEFKJmH5` |
| 129.0 | 13186 | Feelit | ['Functionist'] | `6NIqs8jqZbS03apG1bhcP3` |
| 129.0 | 8915 | Ath | ['Amotik'] | `7aBRlVVeG0iOaul8tNUQp1` |
| 130.0 | 266808 | Make You Scream | ['VTSS'] | `0EeMLsi9eUQokrejzb7WTH` |
| 130.0 | 149967 | Chapter 69 | ['Shifted'] | `70ulyQNtHbhWKSlqkyU7jl` |
| 130.0 | 144162 | Fading Shadows | ['Answer Code Request'] | `50r49UidENUN3NYaGBnvJ9` |
| 130.0 | 135458 | Calm Down | ['Answer Code Request'] | `6SLmXcSlZeQyNhFhVagomK` |
| 130.0 | 114998 | Ab Intus | ['Answer Code Request'] | `51jQxUMcl2PTxTNqwo4XnX` |
| 130.0 | 113965 | Flare | ['Sigha'] | `4xZFqGk7XqpeGGhRRglLhZ` |
| 130.0 | 109844 | Pronom | ['Wata Igarashi', 'Voiski', 'WAV'] | `3l7cKbfYaQlj9CR5JPJ6ld` |
| 130.0 | 107157 | Lost Moments - Len Faki Hardspace Mix | ['Developer', 'Len Faki'] | `3v7z82QTt024HL1tcIztVp` |
| 130.0 | 98532 | Solah - Edit Select Remix | ['Amotik', 'Edit Select'] | `22rdkYLTF8QHNsIznbO58v` |
| 130.0 | 75664 | Drifting Over | ['Shifted'] | `0s5h7kjtXB3NfD7QBmhU6M` |
| 130.0 | 73273 | Moving Towards the Exits | ['Shifted'] | `5YVDEaaj67ahk82Cq1Zv4k` |
| 130.0 | 69930 | LoveX | ['Dasha Rush'] | `3WQ5QvKkKMhAX5gHoLzIl3` |
| 130.0 | 67724 | Atlatl | ['Luigi Tozzi'] | `0wOfQSU5lY4B4hy8vvB7U2` |
| 130.0 | 57192 | Abandoned Beauties and Beasts | ['Dasha Rush'] | `02xnNOCEYkISGpk9QSENEU` |
| 130.0 | 56635 | The Call | ['Marcel Dettmann', 'Norman Nodge'] | `6j9cYzBKAUEYNzP3AnhJV9` |
| 130.0 | 54392 | Resurface | ['Shifted'] | `0PqiJcvPiGOPuoIxPIcmO3` |
| 130.0 | 53053 | Electric | ['DVS1'] | `3pGVUxEMd499IevQvhJBiu` |
| 130.0 | 47639 | In Pure Form 07 | ['Developer'] | `5CdM92zgXow0YpqsVhgcuJ` |
| 130.0 | 43543 | Be Here Now | ['efdemin'] | `7jVwGuEE2pHwzqtIrdsYv0` |
| 130.0 | 39241 | Magnet | ['Marcel Dettmann'] | `6OGWtyYvaS1oxrfG1Up42L` |
| 130.0 | 32765 | Page 1 | ['James Ruskin', 'DVS1'] | `3zB7bVfgTyjrBnNZmf23ae` |
| 130.0 | 32765 | Page 1 | ['James Ruskin', 'DVS1'] | `4mwbuW659PR4YIaXcDgzH0` |
| 130.0 | 26438 | Coax | ['Shifted'] | `5Vvvby5U0ErRPRXreG3brz` |
| 130.0 | 25881 | Subjects from the Past | ['Peter Van Hoesen'] | `299RgL3yBV2YEN9z54Ux0Q` |
| 130.0 | 21285 | Akut - Orignal Mix | ['Jonas Kopp'] | `6ggzhcb1fSmlnZt7KnaeAD` |
| 130.0 | 20996 | Leaning | ['Peter Van Hoesen'] | `3ODwU8Z9OdvDDSZGUEjb3v` |
| 130.0 | 20837 | Wakayama | ['efdemin'] | `1s71DPpuDDfyZ143M3T3of` |
| 130.0 | 15905 | Oker Cosby - Original Mix | ['Peter Van Hoesen'] | `2kzxAKdORnBjhpAZSPJT1e` |
| 130.0 | 5427 | Head Hunt | ['Luigi Tozzi'] | `3vhaC0SHrbSS1CKpVDyQlk` |
| 130.0 | 3094 | Throbbing | ['Jonas Kopp'] | `3Wu9rwSxRKglLKaFIdeDla` |
| 130.0 | 2480 | Lexis | ['Shifted'] | `4vqDu56mxeAQTxiSn3EKSN` |
| 130.0 | ? | Menta - Peter Van Hoesen Remix | ['Donato Dozzy', "Cio D'Or", 'Peter Van Hoesen'] | `6ExHcsOS6y79MnXNY5Ob9G` |
| 130.2 | 201418 | Can't Get Used To Those (Kosi Edit) | Ohara - mixed | ['Dimlite', 'efdemin', 'DJ Koze'] | `68trepkl4QvAJQdmT2BkH3` |
| 130.9 | 82031 | Keep On Running | ['Sterac Electronics'] | `2FNoljjRgHYoFnab8BwUjU` |
| 130.9 | 70871 | The Return | ['Planetary Assault Systems'] | `1YkDvuaQByhD5Hl9K1Cr9F` |
| 130.9 | 46847 | Mysterium - Original Mix | ['Sterac', 'Steve Rachmad'] | `6vQEHreXgiPLps2FGwDnwN` |
| 130.9 | 18125 | White Dwarf | ['Shifted Phases'] | `67MWip1WSYVlOytg6nDf2x` |
| 130.9 | 18125 | White Dwarf | ['Shifted Phases'] | `7iiKrifMQTZTZE0wqUxyfp` |
| 131.0 | 117876 | True lies - Original | ['Setaoc Mass'] | `2WobLGO7SSVTNGK5ZHX6ru` |
| 131.0 | 21553 | 3.CO.LAB 009 C | ['Staffan Linzatti', 'Jonas Kopp'] | `2lmyo800DXrJes9QnfSvyH` |
| 131.9 | 17902 | Transpose | ['Sterac'] | `465P3RcXBPsLkfIDa5a8zk` |
| 132.0 | 87756 | False Statement | ['Oscar Mulero'] | `7izjMPFySQDc04m1bqhsJl` |
| 132.0 | 78477 | Black Swan | ['Dasha Rush'] | `2sfqPe4FTSdpHGtSLbVFxl` |
| 132.0 | 43712 | Booster | ['Planetary Assault Systems'] | `40SL4hgqStIE8bRPdomDGu` |
| 132.0 | 29013 | Terminus - Jonas Kopp Torture Mix | ['Andre Kronert', 'Jonas Kopp'] | `5D6BHM3I9b6coEYYOF1Ygq` |
| 132.0 | 22814 | Gelbspötter - Etapp Kyle Remix | ['Dominik Eulberg', 'Etapp Kyle'] | `1Obm1m1k9XNnPVQWmt9SM5` |
| 132.0 | 22397 | Akzent (.VRIL Remix) | ['Vril', 'Philipp Stoffel'] | `0dAjMv4NbFqxgi6Jd47Yt2` |
| 132.0 | 10526 | Always Falling, Never Declining | ['Setaoc Mass'] | `20GqHw2GJ7GmPyxyyMrlC4` |
| 132.9 | 60437 | Pacifica | ['Sterac'] | `5nINri5AenR6Q7ljBJYfgL` |
| 133.0 | 111230 | Pace Yourself | ['Karenn'] | `7B4zuMvLWegTWKWcmVmWa0` |
| 133.0 | 90991 | Vortex | ['MATRiXXMAN', 'Setaoc Mass'] | `2kWVdU692BetWjQ3LQ73TX` |
| 133.0 | 89745 | Fall | ['Surgeon'] | `18zdYwIuae8vrj1PBS0pIO` |
| 133.0 | 80109 | Rek | ['Karenn'] | `6vGmHSFz3nZZ9S31xlYU5N` |
| 133.0 | 76228 | Lower Wacker Drive | ['DVS1'] | `4AQeI6W7OPfa869PrdQgRP` |
| 133.0 | 75937 | Granite Skin | ['Rene Wise'] | `1uSjAaNsdv9qiqBJIsqFJ5` |
| 133.0 | 49646 | Lemon Dribble | ['Karenn'] | `6jFVCNIdplfdUTcx3Otjpo` |
| 133.0 | 37855 | Kanga | ['Rene Wise'] | `5gAaePONj43kDTfO14ZYTy` |
| 133.0 | 32151 | Vor Morgen - Extended Mix | ['DVS1'] | `4JTmHcdt0kOAsKCYs098Kz` |
| 133.0 | 31299 | Reckoning | ['MATRiXXMAN', 'Setaoc Mass'] | `3laKqvnQ4cbnvnfj4zfXoS` |
| 133.0 | 25029 | Anjos | ['Rene Wise', 'Ignez'] | `2Uh94OGKZk6RhvMXw8SWcb` |
| 133.0 | 21248 | Chapter for the Agnostic | ['Peter Van Hoesen'] | `2FPDwon1rBVQkI7oKLRG4o` |
| 133.0 | 18549 | Setalis | ['Amotik'] | `0tNFNzmy5m3kOP3wfZ8ukQ` |
| 133.0 | ? | Sound Pressure, Pt. 3 - DJ Mix | ['Surgeon', 'James Ruskin'] | `5YC7TrfXU9a48ogdACAvGZ` |
| 133.8 | 35602 | Lonely Journey Of The Comet Bopp | ['Shifted Phases'] | `6RgS313mFtSK2Vk09Pde6s` |
| 133.8 | 35602 | Lonely Journey Of The Comet Bopp | ['Shifted Phases'] | `4DM5gh49mnv3rF1YJQhIWr` |
| 133.9 | 91782 | Teknitron | ['Sterac'] | `6X3eVujQDlDfyyg6nNrJxD` |
| 134.0 | 179745 | The Clock - Surgeon Remix | ['Thom Yorke', 'Surgeon'] | `5w24rUIHal7dDjgbgTEX7a` |
| 134.0 | 129826 | Solah | ['Amotik'] | `0wk0n9lSQ7RtNbOeUUxo0W` |
| 134.0 | 120051 | On Request | ['Karenn'] | `4BBJIOZIz1F7mehcQgNJ8e` |
| 134.0 | 105799 | Barah | ['Amotik'] | `56Oyajufk49phvZHXne2pH` |
| 134.0 | 103922 | Deep Under | ['Rene Wise'] | `0yI5YgKcF2mXo3NRlXS660` |
| 134.0 | 86907 | Dry Beetle | ['Rene Wise'] | `0iBrisrLfgv2rzu2KwqHMg` |
| 134.0 | 74771 | Acid Curve | ['Dasha Rush'] | `5wNZEyx9Xbo3whoj0nXAwO` |
| 134.0 | 71382 | Source | ['Etapp Kyle'] | `6muJ3spWARO5QboiwRDBmd` |
| 134.0 | 54957 | Tetalis - Ellen Allien Remix | ['Amotik', 'Ellen Allien'] | `0k7d0CdDmlP18SsmsoBKqS` |
| 134.0 | 52377 | Jungle House | ['Rene Wise'] | `4qD7ZhVFpBDCG1BsMKdq8m` |
| 134.0 | 43752 | Returning to the Purity of Current | ['Surgeon'] | `68rD3W0GlqsVBlN492uyCs` |
| 134.0 | 31590 | Baya | ['Amotik'] | `6CxzvmAqGHpOs2Wv7yjB42` |
| 134.0 | 26743 | Rule By Law | ['Surgeon', 'Regis', 'British Murder Boys'] | `2maWgpMUoqvUcFGPeS0jhf` |
| 134.0 | 25662 | Claro magnetismo | ['Oscar Mulero'] | `3Sb0QXUSU8UoMAxXGpJAli` |
| 134.0 | 16858 | Infinite Warp - Original | ['Dasha Rush'] | `6ISceEFgKNNZG31kbqLJXh` |
| 134.0 | 459 | LIM 3I - Original | ['Jonas Kopp'] | `3twyqTVvxy5QazseIRaKEB` |
| 134.0 | ? | Experience - Surgeon Remix | ['DJ Shuffelmaster', 'Surgeon'] | `0mchito0BRyrdni8X3g9Li` |
| 134.1 | 92307 | Astro | ['Donato Dozzy'] | `7v6SbnPu9gtYnwlh8REtPH` |
| 134.8 | 177725 | To Dream | ['Inland Sky'] | `67Elh9xanvL1eE0AwE2oTO` |
| 135.0 | 157317 | PASSERI - Floor Mix | ['JakoJako', 'Rødhåd'] | `71OUxUXaySfJVXY4MWDoiK` |
| 135.0 | 156005 | Magneze - 2014 Remaster | ['Surgeon'] | `1UND649eyBUmUnsyRpIdlM` |
| 135.0 | 110689 | Break Away | ['DVS1'] | `1zGGH6DQDHxQzN2ZOzuC1h` |
| 135.0 | 95475 | Aachen | ['efdemin'] | `4kYApkGqODw6lskvJLp3ra` |
| 135.0 | 92180 | Trim the Facts | ['Peter Van Hoesen'] | `79qFs3DVZl27HHPAcKDvwJ` |
| 135.0 | 87354 | Ryoma - Lò Song | ['Donato Dozzy'] | `5iN2812IEaJjw87nkpgoo7` |
| 135.0 | 68028 | Lakota Fox | ['Rene Wise'] | `5GdECl4nqWAmlboWr02XK8` |
| 135.0 | 62741 | Falling | ['DVS1'] | `2Jx2mOTgG0rMwHz8iH6LoY` |
| 135.0 | 62475 | Arrival (No Break) | ['DVS1'] | `2JcSRXKfQ4HkSpMrIHeRrn` |
| 135.0 | 62475 | Arrival - No Break | ['DVS1'] | `3oeGWbHXG6ktY2EB0WMUqg` |
| 135.0 | 51885 | Sonic Synergy | ['Oscar Mulero'] | `6eH9THqxr5yGxAAdzXOJbm` |
| 135.0 | 32046 | Purity Death Spiral | ['Peter Van Hoesen'] | `1YDDH8ecUvxugwmIFZyhMS` |
| 135.0 | 30014 | Vertical Vertigo | ['Peter Van Hoesen'] | `39fb4rO0WrdP9hTnkpOgzj` |
| 135.0 | 28079 | Devotion | ['Planetary Assault Systems'] | `2CJGnoLoUtnNAW1WmSpbwc` |
| 135.0 | 26717 | You Spoil Everything | ['Stanislav Tolkachev'] | `1oJWtVz2Y2LajViW3stj56` |
| 135.0 | 26208 | The Fridge 5 | ['Stanislav Tolkachev'] | `45cODG6Uk1ZkCR1GMcqK7x` |
| 135.0 | 26035 | Suddenly I Realised | ['Stanislav Tolkachev'] | `6ALqHMAetJqBJt62lSEGO2` |
| 135.0 | 25862 | Two Treats Right Now | ['Stanislav Tolkachev'] | `6dC0ctcZOOfglPOfzKz1lS` |
| 135.0 | 21002 | Up the Steel Stairway | ['Stanislav Tolkachev'] | `4ogtHMq287F5lkbdaCJd7G` |
| 135.0 | 11710 | Ball Of Fire | ['Stanislav Tolkachev'] | `6mfBDYCb5aQsNQNXcOmR57` |
| 135.0 | 3857 | Imposter | ['Peter Van Hoesen'] | `6ik6imc7fv6aNkzlUARxPH` |
| 135.0 | 1796 | Brownian Motion - Justyn Nell Remix | ['Surgeon', 'Justyn Nell'] | `0Xplcw6wNzPJFizmdM3i5D` |
| 135.1 | 143914 | Running | ['DVS1'] | `11LPEAMF3f6tqSga1QYHCr` |
| 136.0 | 148445 | Between the Stars | ['Oscar Mulero', 'Isabel Soto'] | `3MSaRoybIkhQsFfH3M5S3c` |
| 136.0 | 116707 | Chauhattar | ['Amotik', 'Tina Ramamurthy'] | `2aaqeCgAlRn1Tv0DaThRuY` |
| 136.0 | 100717 | Unity Grain | ['efdemin'] | `4OWEiDtdfYXUhwpW6raHN0` |
| 136.0 | 19534 | Raw 21 | ['Dasha Rush'] | `3GSiehZPdXmrAiS642o2ur` |
| 137.0 | 114003 | Bahatar | ['Amotik'] | `7FUuFWT3RrzgRTni30NBmS` |
| 137.0 | 38467 | CV. Is Dead... | ['Oscar Mulero'] | `7oZIrdamjTrJWu8ZBz5xcC` |
| 137.0 | 31541 | 91/61/91 | ['Oscar Mulero'] | `5h4LexNdYihvxEUfOBCkky` |
| 137.0 | 24997 | Syntanoma | ['Tensal'] | `3UUiBWKaD37PjNLBE90S8f` |
| 137.0 | 22224 | CO.LAB 003B.wav - Original | ['Jonas Kopp'] | `6JrqfokXxQoBvOoqbHba4M` |
| 137.0 | 15743 | Eyes Wide Shut | ['Setaoc Mass'] | `5GMvv9zmMoGAyHko6aq9gi` |
| 137.0 | 2766 | Asteroidal dust | ['Oscar Mulero'] | `1uE2pekm6NZLTbDzBrGBQS` |
| 137.0 | ? | Ultimately - Amotik Remix | ['Coby Sey', 'Fadi Mohem', 'Ben Klock', 'Amotik'] | `65h8n4Rwxlt2x9WdFLnbs3` |
| 137.0 | ? | Wide Range | ['Answer Code Request', 'Amotik'] | `3rBZNc7X9DqNG3JApxvtJ5` |
| 137.0 | ? | AT7 | ['Amorphic', 'Tensal'] | `6IWUqNJ1Shd204OE133bGR` |
| 137.1 | 9172 | Solar Wind | ['Shifted Phases'] | `6fgOFppcpVwu4673h4OlFu` |
| 138.0 | 118160 | KOBOLD | ['Len Faki'] | `68zgXgST1ZbM0LEAIZU1R5` |
| 138.0 | 111261 | Drift | ['efdemin'] | `6B1zxkvK9aOhfWkUBQ4OMg` |
| 138.0 | 110677 | Over You | ['Temudo'] | `6NJUQepfj2PPxQRl0Ouws4` |
| 138.0 | 89272 | MAUVIER 02 [250331.1] | ['Rødhåd', 'Polygonia'] | `3o8gpPustzuobclIQLGHkR` |
| 138.0 | 73315 | The Ecosystem Track | ['Temudo'] | `3ekpBSbTvOkmdDMgcz0rTJ` |
| 138.0 | 70260 | Meteora | ['Temudo'] | `0b961EKe4lThZphgtocnHv` |
| 138.0 | 41393 | Devotion - Truncate Remix | ['Planetary Assault Systems', 'Truncate'] | `76LwFrhVO1Se6W5Ex7M1WH` |
| 138.0 | 21345 | Father Loves Us | ['Surgeon', 'Regis', 'British Murder Boys'] | `266RD4lx2vgAIsBo4sUbLx` |
| 138.0 | 18133 | Droid - Mixed | ['DVS1'] | `5JVoockRSBuyeLp6Q81V3Z` |
| 138.0 | 15577 | CO.LAB 010 C - Original | ['Jonas Kopp'] | `3Ljo2WKTAzdHGub38sdw8h` |
| 138.0 | 9298 | Dawn - Sterac Remix | ['Ignez', 'Sterac'] | `0udyYfS0Z2Iwntjow2lVfu` |
| 138.2 | 15365 | Flux | ['Shifted Phases'] | `53GqdxgsDzyajIFRFYILEF` |
| 138.5 | 3086 | Dance Of The Celestial Druids | ['Shifted Phases'] | `5SWgKbxEKX8qgsNcINni1I` |
| 138.5 | 1998 | Hop On - FJAAK Remix | ['Sterac', 'FJAAK'] | `45dcmslOgVVJtmWxSeWPQJ` |
| 139.0 | 138021 | Hypno Trance 0 | ['Donato Dozzy'] | `2Z1Z3eyNAs4tDwUzyCUsfr` |
| 139.0 | 63688 | Beton Brut | ['Planetary Assault Systems'] | `4UmKJG7jbfJHuuLUOY0dG8` |
| 139.0 | 59101 | Ha Jam | ['Planetary Assault Systems'] | `5ANaCqoIl0gQyphoYTaQAj` |
| 139.0 | 48262 | Shapeless | ['Temudo'] | `0nxBWib6a4qbUSOL7rvH5f` |
| 139.0 | 15889 | LIM 3T - Original | ['Jonas Kopp'] | `0HVZikbTjllb4N57zOoxAg` |
| 139.0 | 5467 | Tihatar | ['Amotik'] | `1OODt4Yd34aj46ed9AIFkh` |
| 139.8 | 54356 | New Energy | ['Sterac'] | `1Wniml0HBUWgyO6Lrn1i4B` |
| 140.0 | 135894 | Crush the Mushrooms | ['Karenn'] | `4MyfCSvggKffu9jZUpDHfD` |
| 140.0 | 120523 | Vrthng | ['Temudo'] | `0j9ShzloVv8f6Ekf7ZyKs3` |
| 140.0 | 107713 | The body - Original Mix | ['Oscar Mulero'] | `56GOT8cTW0fU3HlpnnHTBk` |
| 140.0 | 90282 | When I Grow Up | ['Temudo'] | `6cX76O2w5Tw9iwBy9EMUOj` |
| 140.0 | 90095 | The Sweat And The Salt | ['Oscar Mulero'] | `0aabGeYEVfNx51qPRRyWV3` |
| 140.0 | 73865 | Peel Me Easy | ['Karenn'] | `67uQVrUdP72E3AGRD7AI6m` |
| 140.0 | 68441 | Sexuality (My Reality) - Hardspace Mix | ['Len Faki', 'Hardspace'] | `3ZDjDtDQ9suiYQ6VAWqmow` |
| 140.0 | 51580 | The Tunnel Dreams | ['Wata Igarashi'] | `7foFfAglB30APDdgVy4ePC` |
| 140.0 | 41313 | Hop On | ['Sterac'] | `21LnflAfMbZQDJDKzqJdJm` |
| 140.0 | 30253 | Coin Flippers | ['Sterac'] | `1UjCgpGXYdmyBlsJRY2jkH` |
| 140.0 | ? | Yes, Today | ['Stanislav Tolkachev'] | `4Y4uQhgKPYrrrlhw20J9jx` |
| 141.0 | 103057 | Lynx | ['Planetary Assault Systems'] | `0kwS7e4ozqPhbhj5iZlCU2` |
| 141.0 | 82854 | Silent Tension | ['Setaoc Mass'] | `4wwVJHUJZ7pt2eth4vAZzf` |
| 141.0 | 82854 | Silent Tension | ['Setaoc Mass'] | `2oFwdFUpu8UF6OWjXzYasN` |
| 141.0 | 66963 | Never Mind | ['Setaoc Mass', 'Vault Records'] | `7CwLAD3y5zws3Gh2539L7i` |
| 141.0 | 33415 | Diversion | ['Setaoc Mass'] | `69sefX182J1a3DtaPiBnPd` |
| 141.0 | 31147 | Requiem - Etapp Kyle Remix | ['David Castellani', 'Etapp Kyle'] | `17WtNzKqni8aMdjDTWYNoM` |
| 141.7 | 69591 | Unseen | ['Etapp Kyle'] | `08PlkU9PBdjNREzA72U03J` |
| 142.0 | 112377 | Seeing Clear | ['Setaoc Mass'] | `3LlP50kHymifyzp6g9ZMG0` |
| 142.0 | 97460 | The Eyes Don't Lie | ['Setaoc Mass'] | `45nS6iWP4wKHluwqwsTaGW` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/room-20261110.json` and print nothing else:
```json
{
  "lane": "Room",
  "playlist_id": "3lKNH019IV4mxpUsoGCEGP",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```