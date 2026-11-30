# Design brief — Haze

Lane file: `plans/haze2-close-20261103.json`
Playlist id: `5Da14GhMSe8MEtyzEUM9ul`
Target length: **3 tracks**
Working BPM window: 126.0–132.0

## What this lane is
woozy, vocal-fragment electronica that leans melodic: a voice or a clear hook over the fog. Hookless dub loses him (Loidis x2, Khotin). It is the one lane he finishes at full length. His liked canon points at Ross from Friends / DJ Seinfeld / Bicep / Maribou State rather than crate-digging obscurity — reach beats rarity here.

## What is in it right now (with measured tempo)
-  108.0 — Pure Tibet — Palmbomen II  `4fjIgwChGPXIm6UasXTa1X`
-  110.0 — Lost In London — The Shoes, Petite Noir  `40v6yqYFGdN2BWveonhtQz`
-  112.1 — Sexy Boy - Vegyn Version — Vegyn, Air  `4LtgB8Rg2PJXqNuRs97rXl`
-  113.0 — In Trance — Palmbomen II  `45BbvAVQz4ArP31cEvRmsP`
-  115.5 — Get Back To You Soon — D. Tiffany  `27tjcZ22rdeqmrYwets9vU`
-  116.5 — Hubble — Actress, London Contemporary Orchestra  `0SxrRiPi9jqOhISdjBelfU`
-  119.0 — Bit — Galcher Lustwerk  `6iXbXmRXqnmpn63mbgj1Sv`
-  121.0 — Warming Up — Galcher Lustwerk  `7mkGyBb7Bhftg5St3Aka5K`
-  123.5 — Hold Me - T4T Embrace Mix — Eris Drew  `1igRDinuruKXDDLHFqOYvL`
-  125.0 — I'm Trying — Octo Octa  `28vQdg4AnfUMNsPZDbM1at`
-  126.0 — Chapel — Jeigo  `6iiLojUOziVrZfWHkTbiOa`
-  128.0 — String Game — Aleksandir, Leyla  `0J5Ug7LvA0yjInnuDaeAjN`
-  129.0 — Pearl Leaf — Jeigo  `7tHr0ZuignrPodrXZWhcJc`

## Your block
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 20 candidates. Headroom needed: 2.5x the slots.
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
| 126.0 | 100990 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.0 | 89765 | tracing Rays [reality glo] | ['Brainwaltzera'] | `2ZnWEF2N3vs2DvS4WWBoPp` |
| 126.0 | 36362 | Running Around | ['Regularfantasy'] | `37NR490MYqduiih6alFoKH` |
| 126.0 | 36362 | Running Around - Priori's Definitely Canadian House Remix | ['Regularfantasy', 'Priori'] | `4V0EafCX8ThmYaofW4xqIt` |
| 126.8 | 87357 | Sensation | ['Eris Drew'] | `4yWpMkKq16ao134qQyS9vZ` |
| 127.0 | 167306 | Soared Straight Through Me | ['Tom VR'] | `5Yu7iUl3wd9o97Oy0URzBM` |
| 127.0 | 115815 | Partner | ['Tom VR'] | `0YTVPd935MMiSNCl4IRxiE` |
| 127.0 | 106141 | Quivering In Time | ['Eris Drew'] | `6cJbr1zfRJnx7XsUsbm8rP` |
| 128.0 | 180527 | Find Your Way Home | ['Octo Octa'] | `1yYoSZ9e1zE2zZlYEytggU` |
| 128.0 | 167306 | Soared Straight Through Me - Kareem Ali Remix | ['Tom VR', 'Kareem Ali'] | `7hucczVis3iImrpDlHN7RA` |
| 128.0 | 121106 | Yellow Acid - Octa & Eris 303 Mix | ['Alchemical Sisters', 'Eris Drew', 'Octa Octa'] | `5Lqj3LxjWoW4ROc6opdx60` |
| 128.0 | 75448 | Achemore | ['Tom VR'] | `6dhFvo0iiiNyeytlQREG1a` |
| 128.0 | 32285 | NEW SKIN CARE | ['Ragz Originale', 'BenjiFlow', 'Oscar #Worldpeace', 'MINIKINGZ'] | `676GIHITnsNXp1ovH5mplK` |
| 130.0 | 164439 | Acheless VIP | ['Tom VR'] | `4OBoyI5LTVQET7d1UtPwc8` |
| 130.0 | 73280 | Acheless - Edit | ['Tom VR'] | `4nuQLBo09rdWqp4CwjmXax` |
| 130.0 | 67765 | It's You - Octo Octa's Slammin' With U Mix | ['DJ Q', 'Octo Octa'] | `2Mlf1gdiJ38roAsvkPbGiW` |
| 130.0 | 53516 | So Sweet | ['Regularfantasy'] | `3dkMxL3dAmDWz29kIozfUF` |
| 130.0 | 22426 | Life in Plastic | ['Regularfantasy', 'Dj Chrysalis'] | `1NcTr05ynQ6ys51CY5kvYw` |
| 130.0 | 22017 | Local Newspaper - Eris Drew Remix | ['Dusky', 'Eris Drew'] | `6NpPr9WnmOkEgfq0tDMVgy` |
| 132.0 | 101207 | NOCTURNE | ['Aleksandir'] | `6SV5iCSsY40LF0X5gWdvYH` |

## Output contract
Write this JSON to `plans/haze2-close-20261103.json` and print nothing else:
```json
{
  "lane": "Haze",
  "playlist_id": "5Da14GhMSe8MEtyzEUM9ul",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```