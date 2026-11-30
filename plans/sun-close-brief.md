# Design brief — Sun

Lane file: `plans/sun2-close-20261103.json`
Playlist id: `67XUka6BK834WAu2LwWxMM`
Target length: **3 tracks**
Working BPM window: 124.0–130.0

## What this lane is
cosmic indie-disco. **Situational lane** — rooftop mornings and the back end of a long night, not weekday listening. Low play counts are the occasion, not a verdict: never retire or redesign this lane because it looks quiet in the log.

## What is in it right now (with measured tempo)
-  110.0 — Red Venus - Reverso 68 Remix — Reverso 68, Gigi Masin, Tempelhof & Gigi Masin, Tempelhof  `2bnmZbitKm2k03jaJowQPD`
-  112.0 — Space Patrol - Oceanvs Orientalis Remix — Ichisan, Oceanvs Orientalis  `2GwlhKZJnapEyw8nb4q6Bn`
-  113.0 — Aerobica — Roe Deers  `1wdqzVUNwslEZt36OzI4Bd`
-  115.0 — Dévoué — Moscoman  `2WnhFqLF4xDG0f2Axejaet`
-  117.1 — Across the Universe - Mixed — Biesmans, Shubostar  `5fWR4R1V6U3N9TBSP7scis`
-  119.0 — Modem Love — Autarkic  `7krHoLqdS0j7mpCZvLjVC7`
-  121.0 — Dog Is Calling You — Moderna, Theus Mago  `4GG9PKbEDWdxfUWcrGNAi8`
-  122.0 — Relax Shiva - Extended — Red Axes  `0SXF8cUAN2BAoy8Xrf0I9A`
-  123.0 — Bring My Beat Back - Zombies in Miami Remix — Secret Echoes, Zombies In Miami  `5ZldX9PXlXGb8A5uGIFSpX`
-  125.0 — 12 Tsuki — Bawrut  `3RJRG34MYmh028ba4zUf7g`
-  126.0 — City Living — Pacific Coliseum, Teen Daze, Ruf Dug  `2DREL16YC2daipUCkfQy3s`
-  127.0 — Science of Ghosts — Khidja  `333kgAXg5N78pL8pHnhLm7`
-  128.0 — Remember The Days — Zombies In Miami  `44hPNNRc4TtDkGBYxlfEVU`

## Your block
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 35 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
1a. **Read the current lane before you write.** Any current track he has played, praised or kept through several rebuilds outranks an unserved unknown for the same slot: it is the only evidence you have that this lane works on him. Holding a track that fits is better than inventing a stranger, and dropping one retires it permanently. Say in `rationale` which held tracks you kept and why.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.
6a. **Popularity is a quality signal, and he asked for it explicitly.** `pop` is Deezer's rank (0-1,000,000 streams-weighted, roughly comparable across tracks). Inside a tempo window, the most listened track that still fits the lane is usually the one worth his ears: sorted descending, aim for the top half of the window and never fill a slot from the bottom quartile. `?` means unscored — treat it as unproven, not as bad. A held track with plays always outranks a popular stranger.

## What he actually played (most recent first — this is the evidence)

- 2026-11-04T08:34 — **Sinkhole** — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  [Broken]
- 2026-11-04T08:05 — **Aerobica** — Roe Deers  [Sun]
- 2026-11-04T07:40 — **Space Patrol - Oceanvs Orientalis Remix** — Ichisan, Oceanvs Orientalis  [Sun]
- 2026-11-04T07:34 — **Red Venus - Reverso 68 Remix** — Reverso 68, Gigi Masin, Tempelhof & Gigi Masin, Tempelhof  [Sun]
- 2026-11-03T20:04 — **Good Winds** — efdemin  
- 2026-11-03T19:17 — **Pronto Arpeggio - KiNK Remix** — Bawrut, Kink  [Deep]
- 2026-11-03T19:12 — **All That Remains** — Harrison BDP  [Deep]
- 2026-11-03T19:03 — **It Was What It Was** — Yotam Avni  [Deep]
- 2026-11-03T18:57 — **Au Revoir Paris - Instrumental** — Rodriguez Jr., Liset Alea, RJLA  [Deep]
- 2026-11-03T18:49 — **Get Back To You Soon** — D. Tiffany  [Haze]
- 2026-11-03T18:44 — **In Trance** — Palmbomen II  [Haze]
- 2026-11-03T18:41 — **Sexy Boy - Vegyn Version** — Vegyn, Air  [Haze]
- 2026-11-03T18:17 — **Lost In London** — The Shoes, Petite Noir  [Haze]
- 2026-11-03T18:14 — **Pure Tibet** — Palmbomen II  [Haze]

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
- Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann (4 plays)
- ['Jeigo'] (3 plays)
- ['CINTHIE'] (3 plays)
- Yotam Avni (3 plays)
- Rodriguez Jr., Liset Alea, RJLA (3 plays)
- Radioactive Man (3 plays)
- ['efdemin'] (2 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| 124.0 | 516737 | Johnny and Mary | ['Todd Terje', 'Bryan Ferry'] | `4DpDrLYI6CQIYw1VFeBR4o` |
| 124.0 | 257777 | Johnny & Mary - 2023 Edit | ['Bryan Ferry', 'Todd Terje'] | `0o6imkDx9MRKa9SYYJpGjC` |
| 124.0 | 213501 | What Do We Care | ['Moscoman', 'Tom Sanders'] | `5XjZcIjZxEt5Utc1vzTHUd` |
| 124.0 | 88057 | X-Control | ['Theus Mago'] | `4xp6EQh0YmkzWJjEyAKyJj` |
| 124.0 | 49776 | Everything (feat. Play Paul) | ['Captain Mustache', 'Play Paul'] | `5jBfdDdLz4ph9kKi40QUql` |
| 124.0 | 37217 | Les Mystères de Lorient - Khidja Remix | ['Il Est Vilaine', 'Narumi Herisson', 'Khidja'] | `4kl5TXNWZWDDPadD6k9Kum` |
| 124.0 | 23136 | Manctalo Banger | ['Ruf Dug'] | `3Jaiq7Eu5qwmZierwoECYW` |
| 124.0 | 22086 | Wake Me - Bawrut Remix | ['Adam Ten', 'Bawrut'] | `58R1XQRTU1DlBdcsuAdkvx` |
| 124.9 | 75571 | Make This Right - Radio Edit | ['Ruf Dug', 'Lovescene'] | `0ZhLu81Q05NbCHwsLRlW2N` |
| 125.0 | 103832 | Problem - Red Axes Remix | ['Simple Symmetry', 'Red Axes'] | `1MNd0iWkcrjhkgqJpRTblY` |
| 125.0 | 95016 | The Contrarians | ['Autarkic', 'Funderground', 'Ivan Smagghe'] | `5DU2rGNneasZLGwlfFaceD` |
| 125.0 | 75571 | Make This Right | ['Ruf Dug', 'Lovescene'] | `7Gd7izhCAftfnHJiR9ygAr` |
| 125.0 | 65521 | Giro D'Italia - Johannes Albert Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7AGW2xJRpMKrQJ1t4ikzwx` |
| 125.0 | 56881 | Ultra Neon | ['Captain Mustache'] | `5uHLOcrCP83SaWZIBNp9vX` |
| 125.0 | 41040 | Antidoto | ['Theus Mago', 'Curses'] | `5gQ8mQyclVuGl9K0vWB4gT` |
| 125.0 | 38217 | What Is Dance | ['Bawrut'] | `75hXHlMd4DrSS3XL3eS3dY` |
| 125.0 | 26345 | Giro D'Italia - Johannes Albert Extended Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7ed3BF50RHqXDCEGGbNdyx` |
| 125.0 | 21931 | Harmona | ['Ichisan'] | `1fR2QuPavOn29svpF9tvTf` |
| 125.0 | 15566 | Make This Right (Dub) | ['Ruf Dug', 'Lovescene'] | `0aQeovE8Qn10BrLnZiiIDq` |
| 125.0 | 15278 | Onertolati | ['Brioski'] | `2NCt5YWC0GaA8amBN2bhRo` |
| 125.0 | 4041 | Simon - Bawrut Remix | ['Mishell', 'Bawrut'] | `5XlFHdMxeGEzODSfSHhqzv` |
| 125.0 | ? | Alive - Seth Troxler Remix | ['Figi', 'San Proper', 'DROMéDA', 'Seth Troxler'] | `4bfonmRKyDI3gY7A5us1jG` |
| 125.0 | ? | Master of Disguise - Prins Thomas Megamix of Rodion's Megatron Mix | ['Jarle Bråthen', 'Hard Ton', 'Rodion', 'Prins Thomas'] | `2N9lbn1XQKeoydnoGnbEf9` |
| 126.0 | 213945 | Don't Stop The Dance - Todd Terje Remix | ['Bryan Ferry', 'Todd Terje'] | `1nzFHScRP5kTZNI2dboy7a` |
| 126.0 | 31911 | Skettino | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella'] | `6pBQDTr19lqV8khGVAhlW8` |
| 126.0 | 28582 | Biscotti | ['Bawrut'] | `3MDkTioCBBmLXjQsbATP5x` |
| 127.0 | 144853 | Catgroove | ['San Proper'] | `4xE6dqHhUa4FyvVQR8AqnZ` |
| 127.0 | 116045 | The Rhythm - Factory Setup Remix | ['Zombies In Miami', 'Factory Setup'] | `28zWIbb5K2HIVApd4QfLG9` |
| 127.0 | 99507 | Housekeys | ['San Proper'] | `4u2wa1bifKBWYr2lT9k3FK` |
| 127.0 | 21754 | Science of Ghosts | ['Khidja'] | `6tQA6pV6wLAMON0eiTNw4F` |
| 127.0 | 17985 | Mirror Hall (This Relief) | ['Borusiade'] | `3qvfAWqLSP6eZabSgzFptn` |
| 128.0 | 179514 | GPI (Gracias Por Invitar) | ['Zombies In Miami'] | `6uk7Wve5KXzU5LQ7eA6buv` |
| 128.0 | 94639 | Give Me Love | ['Zombies In Miami'] | `5t7vCW9Z2YeWRcXNvQxWtH` |
| 128.0 | 18489 | 60 Hz - Niles Remix | ['Frute', 'Niles', 'Ichisan'] | `4diJ9Qwn4Pt2NWwfa7wn4a` |
| 129.0 | ? | Caught - Autarkic Remix | ['David Lerner', 'Autarkic'] | `2MguMDkJFDwvR2gj8fqywk` |

## Output contract
Write this JSON to `plans/sun2-close-20261103.json` and print nothing else:
```json
{
  "lane": "Sun",
  "playlist_id": "67XUka6BK834WAu2LwWxMM",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```