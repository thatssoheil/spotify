# Design brief — Broken

Lane file: `/home/thatssoheil/.hermes/spotify/plans/broken-20261129.json`
Playlist id: `0YdYdYdm6bUtWOIRhplWZu`
Target length: **10 tracks**
Working BPM window: 121.1–143.0

**DISCOVERY MODE (Soheil, 2026-11-23: 'don't put hard limits on the discovery journey').** The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and still ships the plan. What still rejects a plan is what makes a mix invalid rather than unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column as a compass, not a law.** Records marked `·new` are outside the lane's hand-kept artist list — that is the discovery surface, judge them on the record itself.

## What this lane is
 Band floor corrected 2026-11-21 to 126: the referee now checks band MEMBERSHIP, and the live set he approved opens on the At Les Hypnotica remix at 126.0 BPM - Detroit electro canon genuinely reaches down to 126-127, so the old 128 floor described an aspiration the lane's own accepted records contradicted.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 124.07 |  247397 | 0.36 | 0.16 | 6m05 | Foil — Autechre  `7uXRhVsCHwKVV8gYeA5CXS`
| 124.75 |       ? | 0.70 | 0.40 | 6m43 | Ocean To Ocean - Instrumental — Model 500  `6O0gkgGJUsT5uX4w8agNOO`
| 125.02 |  151791 | 0.53 | 0.27 | 6m55 | Uranium — Radioactive Man  `0tB3mGQGEbxIFU61m141id`
| 128.02 |  106263 | 0.61 | 0.12 | 3m47 | Light the Last Flare — Two Lone Swordsmen  `7q1h3Tbzvl9rAQmpG0HZRA`
| 131.02 |  274628 | 0.56 | 0.20 | 6m10 | Acid Train — Anetha  `779wXJe2DeJioiMouHl2rI`
| 132.96 |   36658 | 0.61 | 0.35 | 6m12 | Cavernous Bones — Plant43  `45W194l5TYyersZ0VGJney`
| 134.04 |   33507 | 0.36 | 0.35 | 7m56 | Amethyst — Kenny Larkin  `2K5FrgpQyJFvamY3GwiyUS`
| 135.17 |   57929 | 0.64 | 0.30 | 5m09 | Drexcyen R.E.S.T. Principle — Drexciya  `1dSgzCVfBieddmwBN8PIml`
| 139.05 |  177803 | 0.68 | 0.46 | 7m40 | Occam — Monolake  `01uhNrw9VBZMbAiolACMwA`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop rests rather than dies: it may return in a later version, but never in the next one. Choose as if the lane had no history - the pool is every record this lane has never held.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 40,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 745 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 4 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 132, 136, 140, 142. **Honest maximum for this lane at the window rule: ~12 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 124-125 | 10 |
| 126-127 | 5 |
| 128-129 | 8 |
| 130-131 | 4 |
| 132-133 | 2 ⛔ |
| 134-135 | 5 |
| 136-137 | 2 ⛔ |
| 138-139 | 4 |
| 140-141 | 1 ⛔ |
| 142-143 | 1 ⛔ |


5. **Register — the shape of the set, not just its steps.** **at least 8 of 10 records must sit in 0.35–0.68 energy** — this lane lives in the middle of the range, not at the top; the **median energy may not exceed 0.58**; at most **0 record(s) at 0.75+ energy**; a step may drop at most **0.15** energy (a sawtooth is not an arc). A plan that misses any of these is rejected outright, so check your set against them before you write the file.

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

- 2026-11-29T02:34 — **Nostalgic Bitch** — Oscar and the Wolf  
- 2026-11-29T02:30 — **OVERWHELMING FEAR** — Sofia and the Antoinettes  
- 2026-11-29T02:26 — **Take Me There** — DA TI  
- 2026-11-29T02:22 — **Take Me There** — DA TI  
- 2026-11-28T18:00 — **Trade Winds, White Heat** — Tim Hecker  
- 2026-11-28T17:56 — **I'm Transmitting Tonight** — Tim Hecker  
- 2026-11-28T17:51 — **An Arc Of Doves - Remastered 2004** — ['Harold Budd', 'Brian Eno']  
- 2026-11-28T17:44 — **Time Away** — Andy Stott  
- 2026-11-28T17:22 — **The Day You Got Older and Stronger** — Cornucopia  
- 2026-11-28T16:47 — **Woman To Woman** — Moomin  [Haze #2]
- 2026-11-28T16:36 — **Angle of List** — Loscil  [Drift #2]
- 2026-11-28T16:29 — **Youth** — Baril  [Deep #4]
- 2026-11-28T16:26 — **Stevie** — Sébastien Léger  [Deep #3]
- 2026-11-28T16:19 — **Euneirophrenia** — Retza, YokoO  [Deep #2]

## Tracks he rejected (never design near these)

- U Gotta Believe — ['CINTHIE'] (any lane): U Gotta Believe (removed by Soheil)
- Das Ende — ['Lauer', 'Fabrizio Mammarella', 'Black Spuma'] (any lane): Das Ende (removed by Soheil)
- A Fine Line — ['Loidis'] (any lane): Loidis — A Fine Line (removed by Soheil, 2026-11-02)
- Towlift — ['Loidis'] (any lane): Loidis — Towlift (removed by Soheil, 2026-11-02)
- Loss Day — ['Khotin', 'Area 3'] (any lane): Area 3, Khotin — Loss Day (removed by Soheil, 2026-11-02)
- Just Us — ['CINTHIE'] (any lane): CINTHIE — Just Us (strip-club vocal, Soheil 2026-11-02)
- Good 4 U — ['Luuk Van Dijk', 'Kolter'] (any lane): Luuk Van Dijk, Kolter — Good 4 U (strip-clubby, Soheil 2026-11-02)
- Installation — ['Pangaea'] (Broken): Pangaea - Installation (mid-set +0.41 energy cliff to 0.94, only major-key record in the lane; rejected by Soheil 2026-11-14)
- Session 1 — ['Juan Atkins'] (Broken): Juan Atkins - Session 1 (0.58 valence, brightest record in a <=0.50 lane, 11.7 min; rejected by Soheil 2026-11-14)

## Artists in his recent rotation

- ['Drexciya'] (20 plays)
- ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] (17 plays)
- ['Nico Morano', 'Mewhy'] (17 plays)
- ['Anthony Rother'] (17 plays)
- Baril (16 plays)
- ['YokoO', 'Retza'] (13 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- Erik Satie, Philippe Entremont (11 plays)

## The candidate pool (never served, measured tempo)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 117.10 | ? | 0.78 | 0.22 | 5m24 | Subterráneo | ['Quantic'] ·new | `08hETmtlFOjB0cs5lA0EOF` |
| 117.21 | 149776 | 0.04 | 0.10 | 3m28 | Conversation 9 Part II | ['Ryuichi Sakamoto', 'alva noto'] ·new | `2wUNlEQ7TZiDL0gRJmva3w` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0IqkWXCRcAAyZm0GsijtEA` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0nIbSZ4o2L2gtwWtKwmnZP` |
| 117.40 | 72416 | 0.87 | 0.97 | 3m38 | Cashmere Carey | ['Rats On Rafts', 'Palmbomen'] ·new | `4mNxUFmxaviNRRZUmdflmn` |
| 117.39 | 16160 | 0.36 | 0.88 | 4m34 | Love Letter | ['Black Thought'] ·new | `2qqsWxv1jxmmZxcSwi3LqD` |
| 117.97 | 513087 | 0.69 | 0.77 | 2m06 | LOCA LOCA | ['RUSSI', 'Palm Monkey'] ·new | `40BiHLp1GLzVwa48xbGQn3` |
| 118.00 | 392339 | 0.91 | 0.04 | 9m56 | High Seas | ['Sainte Vie'] ·new | `3vIN77NsPlbqUOYC0DZBvo` |
| 118.00 | 355997 | 0.26 | 0.05 | 3m02 | The Big Ship - 2004 Remaster | ['Brian Eno'] ·new | `2d9KBVxb6bUfVCjjv1JAVe` |
| 118.01 | 349415 | 0.90 | 0.45 | 4m53 | Naboo - Dorothys Fortress Remix | ['Hot Since 82', 'Miss Kittin', 'Dorothys Fortress'] ·new | `3bmWxCjl9dTRLyW9mRwLvB` |
| 118.00 | 306667 | 0.56 | 0.53 | 7m41 | Love Rehab | ['Chaim', 'Meital De Razon'] ·new | `0QqexX8RENBLirZ8W1qMvY` |
| 118.04 | 178405 | 0.86 | 0.92 | 3m56 | 19 | ['Miss Kittin', 'The Hacker'] | `1beFywxZ5IzsLNngcguMqc` |
| 118.04 | 178405 | 0.86 | 0.92 | 3m56 | 19 | ['Miss Kittin', 'The Hacker'] | `3OMtFItpmbW4H8muL3Da0F` |
| 117.98 | 149176 | 0.64 | 0.14 | 2m24 | Return to Return | ['Plaid'] | `1ZsmUsUMs3TXzQuGOuqYXj` |
| 118.00 | 132413 | 0.72 | 0.04 | 6m20 | Corduroy | ['James Holden'] | `28eIcD0WE0Vzk4ut3XOT2j` |
| 117.97 | 85875 | 0.55 | 0.57 | 5m24 | Saint - Heinrich Mueller Z Version | ['Bochum Welt', 'Dopplereffekt'] | `1VoQcUPfeN5C1EGqK2K6xr` |
| 118.03 | 57215 | 0.85 | 0.52 | 5m50 | Vamparch | ['Legowelt'] | `41sGvFiKdfnNcXMNvulUjr` |
| 117.97 | ? | 0.65 | 0.71 | 3m07 | Candy Ball (粵) | ['As One'] | `4KJQv2xgU0UN95kuI479b3` |
| 118.05 | 416677 | 0.33 | 0.24 | 3m40 | Growing Pains | ['Kyndal Inskeep'] ·new | `4huSqh7wFcvybv8vRWmfMf` |
| 118.13 | 41446 | 0.42 | 0.07 | 3m28 | Hello | ['Kenny Larkin'] | `5rfntdmoy6FUgUYeu0AVYx` |
| 118.22 | 24837 | 0.46 | 0.32 | 7m46 | Astronomical Guidepost | ['Drexciya'] | `2GsthXi2JEtGrV9BtQutwX` |
| 118.57 | 239568 | 0.36 | 0.41 | 1m26 | Nolove - Mixed | ['Etapp Kyle'] ·new | `6665u8w18S6NUzSMq635Sw` |
| 118.60 | 8885 | 0.20 | 0.18 | 5m15 | Placid Shimmers (Beatless) | ['Jeigo'] | `6o3PjmwwQ4RqalPEWPVfiW` |
| 118.77 | ? | 0.94 | 0.72 | 6m51 | Sound Of Stereo | ['Model 500'] | `2fiful22McKsVmRBOI1ABA` |
| 118.94 | 206933 | 0.48 | 0.04 | 12m15 | Starlight - Deepchord Mix | ['Model 500'] | `6DibpXSjbTwBYNY0i7oG1h` |
| 119.03 | 435494 | 0.69 | 0.80 | 3m53 | All This Love | ['Bibio', 'Alan Braxe', 'Braxe + Falcon', 'DJ Falcon'] ·new | `6Pq4GUlLHeEvtxDE7QJLPE` |
| 119.00 | 332136 | 0.69 | 0.94 | 3m07 | My City's On Fire | ['Jimi Jules'] ·new | `4naKJYQsRnQcBvYcgAGivQ` |
| 119.01 | 303437 | 0.52 | 0.84 | 6m19 | Der Tanz Der Gluehwuermchen | ['Dominik Eulberg'] ·new | `4bHF9OLrhq26zhCjQfQkqG` |
| 119.01 | 226619 | 0.61 | 0.56 | 6m00 | Claire | ['Guy Gerber', 'Clarian', 'Guy Gerber', 'Clarian'] ·new | `3TMk1r1E9iz60vvsRXtNU2` |
| 118.97 | 226297 | 0.26 | 0.03 | 6m29 | Motoc | ['Loscil'] ·new | `7j4cdrK7lj8V9jRa9fc41w` |
| 118.98 | ? | 0.80 | 0.37 | 6m03 | 24 - Gesloten Cirkel remix | ['Gesloten Cirkel', 'Conforce'] | `1FtrcRM1d1jPBQ90CnNIvY` |
| 119.26 | 47033 | 0.50 | 0.77 | 3m14 | Algorithm | ['Elecktroids'] | `4D1BWghoVcSd7XiCQwGYqE` |
| 119.30 | ? | 0.81 | 0.07 | 5m31 | Kraft - El Prevost Remix | ['Scanone', 'El Prevost'] | `25XdrC38EN8EWcz9pte858` |
| 119.49 | 129960 | 0.65 | 0.94 | 3m57 | Infophysix | ['Dopplereffekt'] | `1UeAwbA1qkCnl6MUFquh9H` |
| 119.79 | 117502 | 0.88 | 0.70 | 5m04 | Big Fun - Magic Juan Remix | ['Inner City', 'Juan Atkins'] | `7lncM5eggAyUVs3LtA3L01` |
| 119.82 | 23430 | 0.81 | 0.17 | 1m24 | Entangled Photons | ['Arpanet'] | `2nRLz246TdfcJUnUTarrXV` |
| 119.82 | ? | 0.55 | 0.18 | 82m15 | AE_LIVE_DUBLIN_150718 | ['Autechre'] | `3Kzx6rCQK9FQbtXaQKuzY1` |
| 119.94 | 147137 | 0.60 | 0.38 | 4m11 | K3 Diligence | ['Squarepusher'] | `38vzzzD3lbYBq7BPn7m5xX` |
| 120.00 | 754233 | 0.72 | 0.57 | 3m02 | Say What | ['Adam Port', 'Keinemusik', '&ME', 'Rampa', 'chuala'] ·new | `2GwsSbo6IbNDVvcm9rtmal` |
| 119.98 | 662036 | 0.13 | 0.07 | 2m38 | Kids | ['Kyle Dixon & Michael Stein'] ·new | `68gzf3AleOyt4NlKwpV0MY` |
| 119.97 | 626795 | 0.77 | 0.63 | 2m36 | Numb | ['Marshmello', 'Khalid'] ·new | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.02 | 623218 | 0.56 | 0.36 | 4m49 | Spanish Guitar | ['Toni Braxton'] ·new | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.02 | 588112 | 0.73 | 0.22 | 4m11 | Crazy For It | ['Adam Port', 'Keinemusik', '&ME', 'Rampa', 'Boys Noize', 'Vinson'] ·new | `0nZUQdt97RJ429I0FuAO2r` |
| 120.03 | 547884 | 0.85 | 0.38 | 3m16 | Wherever You Are | ['Nitefreak', 'Vidojean X Oliver Loenn'] ·new | `4FspiRiJy5dtV2jaqsBMS5` |
| 120.02 | 319281 | 0.93 | 0.64 | 7m16 | Montreal | ['Autechre'] | `0Og7Doec2OJfj6B4YHHReJ` |
| 120.00 | 269439 | 0.74 | 0.16 | 5m57 | Renata | ['James Holden'] | `64pv3TZTO8Xhi55lVwmvr6` |
| 120.00 | 213758 | 0.92 | 0.56 | 7m29 | Butterflies | ['Leon Vynehall'] | `5vWy90WX1eyfFUxnKcKSY9` |
| 120.02 | 158277 | 0.70 | 0.40 | 6m58 | Restless | ['Mount Sims'] | `5mK1MjJEPsEXZA80eLT5Zp` |
| 120.00 | 140600 | 0.91 | 0.39 | 6m06 | Keys Of Life - The Hacker Remix | ['Klaus Nomi', 'The Hacker'] | `2i1kVh7GW4VTwIjHhj1YnM` |
| 120.00 | 121109 | 0.42 | 0.54 | 5m36 | Convergence | ['Carl Finlow'] | `7KH5htx0WuHNYWAqFUU6I1` |
| 119.98 | 118777 | 0.87 | 0.96 | 3m39 | Good Service | ['Mount Sims'] | `4WxUkWNynBJgko4xTtuojL` |
| 120.03 | 117973 | 0.64 | 0.23 | 5m41 | Bloom | ['Donato Dozzy', 'Batu'] | `5Sd1XAJWCSF4YiSFmKWMRg` |
| 120.00 | 116775 | 0.91 | 0.57 | 7m01 | Time | ['Leon Vynehall'] | `0mjNlS3A4gU5kUB6BdG11B` |
| 119.97 | 92211 | 0.77 | 0.15 | 3m25 | Station | ['Model 500'] | `6mctOhe6wX8INHBf9fztRG` |
| 120.01 | 90142 | 0.78 | 0.16 | 6m16 | It's Getting Late | ['Claro Intelecto'] | `3OGyxu8E2gAsIgePNJTlCL` |
| 120.02 | 62932 | 0.41 | 0.69 | 5m13 | Dett | ['Plaid'] | `0vhNt1G39sJg2KjBwtdGnf` |
| 119.99 | 50359 | 0.53 | 0.44 | 5m50 | The Martian Chronicles | ['Scape One', 'Tau Sagittarii'] | `5UzeKAVkW0NwbAnEOVxCHt` |
| 119.96 | 37442 | 0.58 | 0.85 | 7m20 | Keep Me In My Plane; Hunt You Down - Dj Koze Hudson River Dub | ['WhoMadeWho', 'Claro Intelecto'] | `2fz6IvZFthjSM8UHngUF3Y` |
| 119.99 | 25194 | 0.56 | 0.07 | 5m52 | Passagen - Convextion Remix | ["Achterbahn D'Amour", 'Convextion'] | `2pqBJIHTSCWLtmz8ufLrZz` |
| 120.00 | 22176 | 0.69 | 0.58 | 5m28 | Drinking Paint | ['Datassette'] | `4RDMkobgqYqCXAMNyyC005` |
| 119.98 | 8848 | 0.35 | 0.46 | 7m10 | Pace | ['Silicon Scally'] | `3arDuOo7jrG0r4vz301TV8` |
| 119.98 | 6903 | 0.56 | 0.32 | 8m25 | What do you do? | ['Scape One', 'Kurt Baggaley'] | `4UZjOGeamOh36toBYmqofK` |
| 120.00 | 3074 | 0.78 | 0.75 | 5m55 | Track 4 | ['Morphology'] | `02VEJyVYGjeAt2EaBdODjR` |
| 120.00 | 2007 | 0.70 | 0.40 | 5m22 | Homage | ['Silicon Scally'] | `4qZAytbKW7YstTapL3qFo5` |
| 119.98 | 2002 | 0.54 | 0.26 | 4m56 | Empty Subways | ['Silicon Scally'] | `1a5wVlC9Sq9D4U6zY1zcJm` |
| 119.98 | ? | 0.49 | 0.34 | 4m33 | Kraft - Original Mix | ['Scanone'] | `1g4BsTnVrZvkoJinXMXmei` |
| 120.01 | ? | 0.95 | 0.25 | 5m54 | Vertabre - Sync 24 Remix | ['Scanone', 'Sync 24'] | `3uA7PbdxyfNQ4r67tZrSaq` |
| 120.02 | ? | 0.64 | 0.67 | 4m08 | Sakura - Carl Finlow Remix | ['Carl Finlow', 'Scratch Massive', 'Maud Geffray'] | `17NBnOGp62IA459ryUM7z2` |
| 119.99 | ? | 0.44 | 0.15 | 59m04 | AE_LIVE_NIJMEGEN_221116 | ['Autechre'] | `6636JBET6njm6wgwyhIiw1` |
| 119.98 | ? | 0.42 | 0.14 | 66m36 | AE_LIVE_ZAGREB_061116 | ['Autechre'] | `0SmpvLWzUCcG8msXpqefY1` |
| 120.01 | ? | 0.41 | 0.14 | 64m47 | AE_LIVE_TALLINN_131116 | ['Autechre'] | `01USmaPD0wQuVrBp8oiiBw` |
| 120.02 | ? | 0.41 | 0.15 | 62m21 | AE_LIVE_HELSINKI_141116 | ['Autechre'] | `1oasxY438rExBPDcAt0cf3` |
| 120.00 | ? | 0.97 | 0.92 | 5m13 | Last Transport (To Alpha Centauri) | ['Model 500'] | `4IK73I14lkvg8peuORRghf` |
| 120.00 | ? | 0.65 | 0.23 | 6m25 | Speechless - Gesaffelstein Remix | ['Carl Craig', 'Agoria', 'Gesaffelstein', 'La Scalars'] | `2IrdRIvE3y6wWkx4pP0orb` |
| 119.99 | ? | 0.53 | 0.16 | 7m04 | Subtraction | ['Conforce'] | `7CzLIhJojy1dj1HxraldFz` |
| 120.08 | 69665 | 0.67 | 0.68 | 4m48 | Contact | ['Claro Intelecto'] | `2Ok85i4vJ8pDmyoK503TJy` |
| 120.14 | ? | 0.79 | 0.08 | 4m33 | System Voice - Original Mix | ['Privacy', 'System Voice'] | `4gbfdcHQmCtFx3Zuj0cZl1` |
| 120.31 | 107977 | 0.76 | 0.69 | 2m34 | Pornoviewer | ['Dopplereffekt'] | `3MbKzsChMQ4xT9UMqGqyFx` |
| 120.57 | 33076 | 0.33 | 0.16 | 1m36 | Intro (The Unknown Aquazone) | ['Drexciya'] | `1zJaycFMYWZWn6NgjclP7I` |
| 120.67 | 70320 | 0.51 | 0.03 | 4m02 | P2101V | ['Arpanet'] | `0zU1KBsGZKLsfjNtKKCf6P` |
| 121.04 | 429389 | 0.75 | 0.38 | 4m50 | Safe | ['Monkey Safari'] ·new | `4PKp0KbO2W70oAXc43O3RG` |
| 121.00 | 373450 | 0.74 | 0.30 | 3m48 | Hide U | ['Marten Lou', 'Kosheen', 'Isidoros'] ·new | `4V5CI7i0zZJxXUgwzfjuDI` |
| 121.01 | 349415 | 0.95 | 0.92 | 5m13 | Naboo | ['Hot Since 82', 'Miss Kittin'] ·new | `4USLGNbRll2M1H9WFuNF6M` |
| 121.00 | 291673 | 0.90 | 0.40 | 9m19 | Son of Sun | ['Sébastien Léger'] ·new | `5PCboIae5YKw20tANozE2f` |
| 120.98 | 242272 | 0.30 | 0.17 | 11m23 | Blue Ba-Ya | ['Jon Hassell'] ·new | `5dStEB8lv0IYravjnzfMWS` |
| 121.01 | 230631 | 0.29 | 0.18 | 5m54 | Buteo | ['Recondite'] ·new | `2j9LkYpcExkrmmfHKzVOGy` |
| 121.00 | 831 | 0.58 | 0.30 | 5m11 | Tellarium Snow | ['Plant43'] | `3NGi9pVm2tbgvmSoHJGqc6` |
| 121.05 | 21281 | 0.53 | 0.29 | 5m06 | Lines - The Hacker Remix | ['Black Light Smoke', 'The Hacker'] | `5qURuAxdbuxPRZhF5jw6Gh` |
| 121.50 | 91339 | 0.65 | 0.21 | 3m58 | Griddle Me That - Aubergine | ['Datassette'] | `440UTJNHX5KPd50axm05EX` |
| 121.56 | 52355 | 0.81 | 0.40 | 4m18 | Unknown Journey VII | ['Drexciya'] | `4K1ws716I10MEseMPX1uAl` |
| 121.62 | 34655 | 0.40 | 0.26 | 5m29 | Bang-Bang | ['Drexciya'] | `7887Ib2JqOToK0H7Vbj9U7` |
| 121.84 | 21769 | 0.68 | 0.56 | 1m36 | Griddle Me This - Sausage | ['Datassette'] | `63XX4Z7AcSVY0uNn9NQMv2` |
| 121.93 | 65315 | 0.70 | 0.27 | 5m57 | Cry | ['Sansibar'] | `04iYSuWc6cTHdyMGuHj0eh` |
| 121.98 | 478587 | 0.65 | 0.05 | 5m37 | Surrender (feat. Curtis Harding) | ['RÜFÜS DU SOL', 'Curtis Harding'] ·new | `1qX3kSjUNJkUlVSPDXGGP1` |
| 122.00 | 419724 | 0.83 | 0.04 | 4m37 | Disappear Again | ['Jan Blomqvist', 'Beobê'] ·new | `4oPSYpWsIeoE63CCIC9Jul` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] ·new | `4YlPfwx8aqehj7eSAhtS23` |
| 122.02 | 283230 | 0.67 | 0.46 | 4m27 | Our Broken Mind Embassy | ['Jan Blomqvist'] ·new | `6Oj89UHfmYp9yR4t0t1q8F` |
| 122.01 | 83666 | 0.89 | 0.10 | 6m43 | Ghost Node | ['Mikron'] | `4BLJRlMD5Ra7HQJ4fHjs6c` |
| 121.97 | 50067 | 0.72 | 0.70 | 3m56 | Creep (Maetrik Fusion Edit) - Mixed | ['Zeta reticula', 'Freaks', 'Maetrik'] | `6wDxxC8A0HU6k9m7qbjnkd` |
| 122.00 | 41461 | 0.67 | 0.17 | 5m01 | Frenzy | ['Anatolian Weapons'] | `4HkJz9MHPYBh2GRX8skAfG` |
| 122.02 | 1254 | 0.94 | 0.75 | 5m48 | U Can Tell | ['Privacy'] | `6iReg2dvLk28SWnH0dax6D` |
| 122.00 | ? | 0.72 | 0.25 | 6m42 | Wing Systems | ['Jeigo'] | `3zFYl1LtnRN7OUorbSWXTB` |
| 122.01 | ? | 0.74 | 0.36 | 7m48 | History Is Not Shrinking - Reverse Commuter's Lesson In Lies Mix | ['Made From Shadows', 'Mount Sims', 'Linda Lamb', 'Reverse Commuter'] | `1nRZ4BPvCD2DUxFjrhiNQ9` |
| 122.01 | ? | 0.76 | 0.24 | 8m16 | Sunken Paths | ['Mikron'] | `2abOeL3dR8CatvJHXXC3QG` |
| 122.09 | 821012 | 0.95 | 0.58 | 4m40 | Born in the U.S.A. | ['Bruce Springsteen'] ·new | `0dOg1ySSI7NkpAe89Zo0b9` |
| 122.33 | 87566 | 0.54 | 0.96 | 6m57 | Surface Terrestrial Colonization | ['Drexciya', 'Drexciya'] | `47byplAURcQZ3zdyvNUJAQ` |
| 122.25 | ? | 0.95 | 0.25 | 4m51 | Testing 1-2 | ['Model 500'] | `3oaCv7QL8PYBWF6LBcEEu3` |
| 122.39 | 68008 | 0.80 | 0.64 | 3m34 | Living On the Edge | ['Drexciya'] | `6mJhVsBysvARb46HZanr2w` |
| 122.46 | 349684 | 1.00 | 0.36 | 3m54 | Panophobia | ['The Agonist'] ·new | `15Z6TZ31FX5jiPimWX5LtC` |
| 122.56 | 143425 | 0.58 | 0.16 | 4m00 | Song of the Green Whale | ['Drexciya'] | `3WRniJSuxmXDboLzRjfxa7` |
| 122.62 | 126488 | 0.69 | 0.63 | 3m51 | Virtual Origami | ['Japanese Telecom'] | `4m1AkuqvH4mIs9jfvtGisH` |
| 122.99 | 537007 | 0.38 | 0.30 | 5m41 | Hypnotized | ['Oliver Koletzki', 'Fran'] ·new | `0V2GX0aukyZMt6nSMxfOJk` |
| 123.03 | 521836 | 0.81 | 0.73 | 3m58 | Trippy Yeah | ['Black Coffee', 'Jimi Jules'] ·new | `1CM0kiqrtCSHClFjTccTOb` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] ·new | `5BfmbGA0K89froxm1kNBF1` |
| 122.97 | 467735 | 0.73 | 0.73 | 3m52 | High | ['Sir Sly'] ·new | `17aDyX39gb1iV1ZWvD1ffE` |
| 123.00 | 206943 | 0.49 | 0.17 | 6m50 | The Melody | ['Carl Craig'] | `6myqY05kuMAR5KE8oH54hx` |
| 123.00 | 163473 | 0.48 | 0.47 | 3m29 | The Melody - Versus Edit Version | ['Carl Craig', 'Francesco Tristano', 'Les Siècles', 'François-Xavier Roth'] | `02SB9k6u4il86z4kDRV2UC` |
| 123.01 | 153541 | 0.80 | 0.60 | 7m20 | Theme from Q | ['Objekt'] | `7Bzyr2VDVOAIU4o0KpSWnp` |
| 123.00 | 141128 | 0.46 | 0.31 | 5m13 | Starlight - Soultek Mix | ['Model 500'] | `2i27Tzl2psCgQmkX7A7NYv` |
| 122.99 | 33146 | 0.95 | 0.46 | 4m16 | Cloud Monolith - Mixed | ['Plant43'] | `5wjmxTiQtt0hC59FPQSKGT` |
| 123.03 | 15950 | 0.57 | 0.27 | 2m52 | stay with me | ['Stasis'] | `6XevRcMkZaVlkPrKnbV9FF` |
| 123.00 | ? | 0.75 | 0.61 | 6m23 | An Ode to Midnight | ['Jeigo'] | `0aphLiTn4qhPVbDIq5fvuJ` |
| 122.97 | ? | 0.54 | 0.58 | 2m36 | Transcontinental - Mixed | ['James Shinra'] | `4AERYQYAMem3fSu9xy90U9` |
| 123.01 | ? | 0.81 | 0.14 | 10m12 | Swell | Repeat - Kenny Larkin Remix | ['Kenny Larkin', 'youANDme'] | `2qSqfnoZfGDmynf3pIAIBu` |
| 123.06 | 705544 | 0.79 | 0.57 | 4m18 | Love Song | ['Sara Bareilles'] ·new | `4E6cwWJWZw2zWf7VFbH7wf` |
| 123.14 | 401105 | 0.12 | 0.04 | 4m54 | Space 2 | ['Nala Sinephro'] ·new | `3I6J7zLXCGDwqm0PaNKqWI` |
| 123.06 | 68583 | 0.84 | 0.03 | 5m43 | Sampling Winter | ['Legowelt'] | `14h0pd6Qyg56s7uO0mN60l` |
| 123.36 | 163737 | 0.65 | 0.04 | 3m58 | Mirror's Edge | ['Leon Vynehall', 'POiSON ANNA'] | `456tPmLLrNb6ZRTeyS2h80` |
| 123.35 | 123146 | 0.35 | 0.21 | 2m03 | K8 Park | ['Squarepusher'] | `4Ub9GTE9yvFD4EwdqZhR1b` |
| 123.51 | 82835 | 0.56 | 0.63 | 4m21 | Oxyplasmic Gyration Beam | ['Drexciya'] | `2pxLgD26zwodF8BCkn1Zbi` |
| 123.73 | 11369 | 0.99 | 0.86 | 2m30 | Unknown Journey II | ['Drexciya'] | `3XR8M0I7Wrk67qeXx8e1Tm` |
| 123.78 | 102872 | 0.78 | 0.08 | 2m11 | Maroon | ['Underground Resistance'] | `3nKfgswis0PWcBaWZLc3df` |
| 123.94 | 111305 | 0.91 | 0.61 | 3m24 | Jazzy Fluids | ['Drexciya'] | `1ayett5U9KC2gOv26A0B4z` |
| 124.00 | 569093 | 0.90 | 0.62 | 3m02 | Lose My Mind | ['Jamie Jones', 'Constance Power'] ·new | `5cJZzpcqdwkUvD2f88wcgS` |
| 123.98 | 508159 | 0.91 | 0.12 | 5m00 | The Coup | ['MEUTE', 'Henrik Schwarz'] ·new | `7mY1LR71yeCJWYcNGT5xMF` |
| 123.96 | 496447 | 0.71 | 0.51 | 3m49 | Both Of Us - Edit | ['Jayda G'] ·new | `75rGONmoi48LLYBFaGiYsv` |
| 124.01 | 469956 | 0.82 | 0.73 | 3m47 | Don't Waste My Time | ['Âme', 'Jens Kuross', 'Trikk'] ·new | `2fczhPC8VXDGpDJDzesG3e` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] ·new | `0XBjuhpiYKYObByQrud95Z` |
| 124.03 | 438118 | 0.53 | 0.11 | 3m37 | More | ['Jan Blomqvist', 'Elena Pitoulis'] ·new | `7CuXB3Dr61IvDFEWfqG3sE` |
| 124.00 | 197059 | 0.56 | 0.48 | 5m17 | Ostbahnhof | ['Miss Kittin', 'The Hacker'] | `7G5SrWpCAD3CFaNGKpmbTd` |
| 124.01 | 178431 | 0.96 | 0.43 | 3m21 | We Come Alive | ['The Hacker', 'Rein'] | `5Ok0C2OzSIotip86OkxLIz` |
| 124.00 | 93559 | 0.87 | 0.65 | 6m37 | We Come Alive - Instrumental | ['The Hacker', 'Rein'] | `1YhOFGgQdDGFYyzHlsydPm` |
| 124.01 | 81500 | 0.83 | 0.43 | 5m12 | Androgenous | ['Kenny Larkin'] | `60cAn5puZpX0W5DS0POfPF` |
| 123.99 | 37537 | 0.85 | 0.04 | 5m39 | Above | ['Claro Intelecto'] | `40dFQFUkYLi9oIyGm0sbej` |
| 124.00 | 34037 | 0.74 | 0.60 | 5m59 | Scintillation | ['Silicon Scally'] | `2nqLZqghOCRhzlTNz8OVvi` |
| 123.96 | 26775 | 0.48 | 0.20 | 6m45 | Prípyat' | ['Boris Divider'] | `3Q3BiXkIO8qrf9mKwc3mTN` |
| 124.00 | 18268 | 0.70 | 0.20 | 5m43 | Primary Functions | ['Boris Divider'] | `1l1u16WJsSNKiMHO2lHUNt` |
| 124.00 | 6943 | 0.50 | 0.45 | 6m22 | Thermal Image | ['Silicon Scally'] | `3CMyRe57wnFRJKOYTPUbPL` |
| 124.01 | ? | 0.48 | 0.16 | 5m48 | Fault Line - Plaid Remix | ['Chris Liebing', 'Ralf Hildenbeutel', 'Miles Cooper Seaton', 'Plaid'] | `4FGO1qsLMZ22X31CGmitlr` |
| 124.00 | ? | 0.94 | 0.68 | 6m21 | History Is Not Shrinking - Tyler Pope Remix | ['Made From Shadows', 'Mount Sims', 'Linda Lamb', 'Tyler Pope'] | `7eRgMl48zFxEqptMyMimlg` |
| 124.00 | ? | 0.83 | 0.67 | 14m40 | No Ufo's - Luciano Remix | ['Luciano', 'Model 500'] | `1FRgdoFm7iP3mcEhkhJqTy` |
| 124.01 | ? | 0.71 | 0.38 | 8m46 | Future - Kenny Larkin Tension Mix | ['Inner City', 'Kenny Larkin', 'Kevin Saunderson'] | `34rTpffllgZFnu6d2LjJnt` |
| 124.00 | ? | 0.53 | 0.47 | 10m30 | Bus Ted - Kenny Larkin Long Neve Remix - Mixed – April 2026 | ['Kenny Larkin', 'M.A.N.D.Y.', 'Get Physical Radio', 'Adultnapper'] | `5eJ5yl2oMJHVfQytHAut6F` |
| 124.03 | ? | 0.31 | 0.09 | 6m21 | Vacuum | ['Conforce'] | `6LVQ5L5kO8hJI6hVzK8xZN` |
| 124.31 | 76449 | 0.98 | 0.46 | 3m07 | The Countdown Has Begun | ['Drexciya'] | `3yDRmusu4Br0zzfdSzEGeH` |
| 124.29 | 59149 | 0.90 | 0.96 | 2m07 | Sighting in the Abyss | ['Drexciya'] | `6onTu7GF3SssaAbRAnIP4L` |
| 124.25 | 21742 | 0.74 | 0.33 | 6m23 | Rubick's Cube | ['Drexciya'] | `03Kc3pxYmYCu93RYnaVYdF` |
| 124.40 | ? | 0.88 | 0.60 | 8m17 | No Ufo's - D-Mix | ['Model 500'] | `3Yz7FdVZE1HA6G9L7vke5w` |
| 124.48 | 158952 | 0.74 | 0.09 | 6m28 | In The End You'll Know | ['James Holden'] | `1Y0wluqS2FjZ2FJwfSTDEi` |
| 124.51 | ? | 0.81 | 0.93 | 4m19 | No Ufo's - Vocal | ['Model 500'] | `1Ro7L7RPp5P8heOfW4EQKA` |
| 124.68 | 310560 | 0.75 | 0.64 | 5m19 | LFO | ['LFO'] | `0x8qbJThHO3JL7KZwEy8dI` |
| 124.66 | 251910 | 0.87 | 0.59 | 5m19 | LFO - Leeds Warehouse Mix | ['LFO'] | `5AMGYRhiqZoCYkJEK3yqgi` |
| 124.71 | ? | 0.28 | 0.19 | 5m51 | Inspiration - Interpreted by Convextion | ['Delano Smith', 'Convextion'] | `48jETVbYvr7PMw7iGyFDp6` |
| 124.83 | ? | 0.92 | 0.76 | 7m00 | No Ufo's - Remix | ['Model 500'] | `2HuJOBhLO7nm4DMqdjtqir` |
| 124.81 | ? | 0.77 | 0.91 | 7m11 | No Ufo's - Instrumental | ['Model 500'] | `0eNV9AFGtp5Wn8i6RPuaoD` |
| 124.88 | 63188 | 0.79 | 0.78 | 3m31 | Japanese Animation | ['Japanese Telecom'] | `495xaJRHkkOgSEE2x9dceS` |
| 124.92 | 4084 | 0.81 | 0.08 | 5m49 | Revelations | ['Silicon Scally'] | `5lKwlp7JHMdzPSwndpSxey` |
| 124.92 | ? | 0.90 | 0.12 | 3m41 | Computer Controlled | ['Umwelt'] | `0LDy2MnhRnMY6W0WHJovjc` |
| 124.95 | ? | 0.57 | 0.31 | 4m08 | IÄTI | ['Mono Junk'] | `6yDTLmWUMOebazO2yqS0P7` |
| 125.00 | 904635 | 0.74 | 0.13 | 4m07 | I Really Want to Stay at Your House | ['Rosa Walton', 'Hallie Coggins'] ·new | `7mykoq6R3BArsSpNDjFQTm` |
| 124.99 | 881873 | 0.40 | 0.94 | 2m00 | LUNCH | ['Billie Eilish'] ·new | `629DixmZGHc7ILtEntuiWE` |
| 125.02 | 737772 | 0.25 | 0.15 | 4m58 | BITTERSUITE | ['Billie Eilish'] ·new | `7DpUoxGSdlDHfqCYj0otzU` |
| 125.02 | 515750 | 0.61 | 0.07 | 3m36 | Gravity (feat. Laura Korinth) - Edit | ['Boris Brejcha', 'Laura Korinth'] ·new | `30WnQsvwFeYEd9k08vV7Dl` |
| 125.01 | 470654 | 0.93 | 0.27 | 3m47 | Whisper To Me | ['Jimi Jules', 'Modern Tales'] ·new | `4fJj5d2sms5UUsFyvrNjwr` |
| 125.00 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] ·new | `4bJ7hDIjOucR0hGDEaVBOr` |
| 125.02 | 180597 | 0.58 | 0.62 | 7m10 | Starlight - Echospace Unreleased Mix | ['Model 500'] | `0EgviF3SRYuARt8IwCMWMo` |
| 124.97 | 176564 | 0.56 | 0.56 | 5m06 | Simon From Sydney | ['LFO'] | `5ctYI6kAG0ohwOor8sFSg5` |
| 124.98 | 157179 | 0.81 | 0.19 | 3m17 | Wasp | ['James Shinra'] | `450eA8D4XevUYPa67q4JKI` |
| 125.00 | 110553 | 0.56 | 0.65 | 4m37 | Rosalie - Mixed | ['Green Velvet', 'Carl Craig'] | `731iIEkq7AD8s1uv9xZyqj` |
| 125.00 | 63919 | 0.77 | 0.20 | 4m27 | Idea.2 - Yushh Remix | ['James K', 'Yushh'] | `4fSffd1VdULPTM1Hm9N6AD` |
| 125.01 | 38959 | 0.44 | 0.34 | 5m31 | Cracks In The Glass | ['Captain Mustache', 'Dynarec'] | `0l2Dut5l1Xuwn1lzoQ7A4c` |
| 125.02 | 38678 | 0.63 | 0.04 | 7m06 | Patience | ['Claro Intelecto'] | `7qBU5zaWd2RvWeuWA0EJGb` |
| 125.01 | 32256 | 0.58 | 0.40 | 6m13 | Eternal Return | ['Reedale Rise'] | `2ItRKMRxPKUPYIBUqz6JSO` |
| 124.99 | 31877 | 0.83 | 0.68 | 6m16 | A Glimpse From Inside The Vortex | ['Reptant'] | `34XGWtPwuX8tC8Fz0FFoCi` |
| 124.99 | 27094 | 0.68 | 0.53 | 4m23 | Hypnotik Psykotik | ['Reptant'] | `2R04I44NuO0XoksXa2whFR` |
| 125.00 | 26864 | 0.89 | 0.12 | 5m41 | Motif | ['Pugilist'] | `3Fr5z3G9EgtmmEvQ6Fh2pR` |
| 125.02 | 25006 | 0.77 | 0.10 | 7m43 | Mountains II | ['Anatolian Weapons'] | `76kpiAHes3ZwBMFW1AySHh` |
| 124.98 | 24384 | 0.53 | 0.41 | 6m47 | Lorelei | ['Reedale Rise'] | `6LWRVadHDjH95oyd42jtbw` |
| 125.00 | 18655 | 0.72 | 0.47 | 7m44 | Protectors Of The Moss | ['Reptant'] | `4TdKNiaTl6KlWI0zbnkG7q` |
| 124.98 | 18558 | 0.79 | 0.37 | 6m41 | NCSC | ['Privacy'] | `0Gspf2q1qJfF1t5yiiVxGJ` |
| 125.02 | 11749 | 0.61 | 0.40 | 6m31 | Motor City Madness (Underground Resistance Remix) | ['Waajeed', 'Underground Resistance'] | `4ckT9ZQszVQdUhEbsdjPuK` |
| 125.05 | 2004 | 0.65 | 0.54 | 2m54 | Motor City Madness (Underground Resistance Remix) (Edit) | ['Waajeed', 'Underground Resistance'] | `6RSQKH9GYxZv8JcuDtnGCA` |
| 125.01 | ? | 0.87 | 0.46 | 7m34 | Lime Hawk | ['Jeigo'] | `59EW32tNgRF5WCFiKQdQPK` |
| 124.96 | ? | 0.84 | 0.42 | 5m19 | Morph Ball | ['Mat Carter', 'Radioactive Man', 'Keith Tenniswood'] | `6ddGtVwKfTkMjz5qG3G8Et` |
| 125.02 | ? | 0.86 | 0.57 | 6m43 | Milky Way | ['Model 500'] | `1YBmPo2tNkfOa9Su2EU0L5` |
| 124.99 | ? | 0.64 | 0.65 | 12m25 | Neptune | ['Model 500'] | `4qyZ0VviMIPR73ZbsByNEb` |
| 124.98 | ? | 0.65 | 0.37 | 5m39 | Do It All Night (C2 Edit) - Mixed | ['Carl Craig', 'DJ Minx'] | `2FZ2tYMA7fyh8yeRigzU5s` |
| 124.97 | ? | 0.80 | 0.17 | 6m48 | I Am Yours (You're Mine) | ['Mono Junk'] | `5KyiAGp8BqbBvU5GmVZCrK` |
| 125.12 | 122940 | 0.64 | 0.25 | 2m34 | Sterilization | ['Dopplereffekt'] | `1ifBDL5qPKUxpDEx0z2w35` |
| 125.09 | 97245 | 0.44 | 0.77 | 5m14 | 700 Million Light Years from Earth | ['Drexciya'] | `2puFk0s4cvgjtApDXgF6pg` |
| 125.24 | 264593 | 0.61 | 0.04 | 8m00 | Bike | ['Autechre'] | `3Om7xxNAn64xJOuU9WVKtp` |
| 125.30 | 214252 | 0.45 | 0.20 | 6m19 | From The Sea/It Looms (Chapters I & II) | ['Leon Vynehall'] | `0lDKZO6dS927plsK7SGmh4` |
| 125.34 | ? | 0.19 | 0.04 | 12m17 | Spangle - Autechre Remix | ['Autechre', 'Seefeel'] | `0BuArFcrzfYe3TnKcpYsoD` |
| 125.46 | 15843 | 0.94 | 0.25 | 4m01 | Hi-Tide | ['Drexciya'] | `50x40qWvHlzwK5u5tEm1Ah` |
| 125.72 | 85315 | 0.74 | 0.57 | 4m41 | Cellular Phone | ['Dopplereffekt'] | `1IJxQBIv6UlgVVrBOm7NnY` |
| 125.95 | 39022 | 0.63 | 0.62 | 4m46 | Unknown Journey I | ['Drexciya'] | `7ib1AuW6jBVHkaNHu7z1PT` |
| 126.00 | 600991 | 0.90 | 0.59 | 4m06 | Verano En NY | ['Toman'] ·new | `7DxrTNmUprBMQ0RV45xreb` |
| 126.02 | 530486 | 0.77 | 0.48 | 4m20 | Believe in yourself | ['CHRIS STASSY'] ·new | `4tRCKUkdpbcTvnFW57CX9C` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time - feat. Jules Buckley | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `4d2Gndzn9dnmUC8jIzI9d4` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time (feat. Jules Buckley) | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `0f69kmykZGERLzywXJQ983` |
| 126.05 | 423585 | 0.87 | 0.84 | 3m11 | Verano Azul | ['Juan Magán'] ·new | `5kFCvx7eXC6zNaJXQm3fM9` |
| 126.00 | 402154 | 0.41 | 0.12 | 7m18 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] ·new | `3YxirtiBfwkRpdkqlEosoL` |
| 125.99 | 241635 | 0.65 | 0.28 | 6m10 | Lump | ['James Holden'] | `1lphmqrrNqhZtIxhG0EwVi` |
| 125.99 | 218152 | 0.56 | 0.68 | 7m55 | Cirque de Soul | ['Kenny Larkin'] | `0Hriy0p7SQCgnzjDFoWkxB` |
| 126.03 | 123330 | 0.47 | 0.94 | 8m16 | Sunrays | ['The Other People Place'] | `3UHIcs2ZYz8BRAHwZbQS5b` |
| 125.97 | 99152 | 0.67 | 0.26 | 6m49 | Dark Arches | ['Jeigo'] | `0OQJPt6A1C4O9dfwG7pAl6` |
| 126.01 | 64891 | 0.33 | 0.85 | 6m41 | Anomaly | ['Carl Finlow'] | `7lhdZXFmREzhh1s78XEQ74` |
| 126.02 | 53561 | 0.83 | 0.24 | 4m06 | Institute of The Overmind - Photonz Remix | ['Legowelt', 'Photonz'] | `001BhZ1srI6lKs8SxI255R` |
| 126.04 | 42262 | 0.59 | 0.06 | 4m44 | IntrospectionDecimator | ['Client_03'] | `73dvJeU6RwHP4ECdj903Zm` |
| 126.00 | 39564 | 0.72 | 0.05 | 5m51 | Wildfire | ['Placid Angles', 'John Beltran', 'Yushh'] | `6nuMagDC2BNpAWzUg1GYOY` |
| 126.01 | 26399 | 0.94 | 0.03 | 5m47 | Lunik | ['Univac'] | `2MftV9RtfDEOBMu2lPygIR` |
| 125.98 | 25295 | 0.74 | 0.22 | 5m46 | RBMK | ['Boris Divider'] | `6Ffu0G4UJF3GyvW7ARS6Ef` |
| 125.99 | 25294 | 0.84 | 0.43 | 4m15 | Reflector | ['James Shinra'] | `5dq773AdpjSk8ifdPkjh9w` |
| 125.99 | 11433 | 0.55 | 0.69 | 6m25 | Toneworks | ['Silicon Scally'] | `26U0vlhDFCaMH77bMAK394` |
| 126.00 | 10590 | 0.84 | 0.84 | 4m38 | No Way Back | ['Privacy'] | `3bI2DKFTv8WN67yh5wvA2y` |
| 125.99 | ? | 0.87 | 0.70 | 6m49 | Do You Want To Take Me Home - Steffi x Virginia Remix | ['Steffi', 'Virginia', 'Josh Caffe'] | `2SFM2kSZ6RVAHg2tbJ2oMh` |
| 125.98 | ? | 0.91 | 0.13 | 6m16 | El Solitario - Carl Craig Remix | ['Carl Craig', 'Guti'] | `5ZM0OBddoxMHljbRjWNmgO` |
| 126.01 | ? | 0.74 | 0.22 | 8m27 | Alice Matter | ['Obergman'] | `6PdrgQTQBMuFkjYqBF3xWh` |
| 126.11 | 92096 | 0.71 | 0.83 | 3m40 | Virtual Origami 2 | ['Japanese Telecom'] | `6yV0vYyUalTABjGIcBWRHH` |
| 126.33 | 118292 | 0.25 | 0.62 | 5m30 | Eye Contact | ['The Other People Place'] | `1OiCLJifj1jPLj5tH6tAYG` |
| 126.29 | 55811 | 0.92 | 0.15 | 5m53 | Aquarazorda | ['Drexciya'] | `6NCxXrSTFtupZRDuA5JeYw` |
| 126.38 | 198850 | 0.26 | 0.85 | 7m31 | It's Your Love | ['The Other People Place'] | `4ZWb7UnCECZQnjsVnuoo8X` |
| 126.46 | ? | 0.96 | 0.62 | 6m16 | Bang The Beat - Vocal | ['Model 500'] | `7K6WzDY9JbSbwLQgKhumc8` |
| 126.69 | 32197 | 0.85 | 0.35 | 4m29 | Negative Flash | ['Transllusion'] | `5mMv7uoBn2u2z1c7DOEPsl` |
| 126.69 | ? | 0.70 | 0.18 | 6m07 | Off To Battle - Remix | ['Model 500'] | `5lv8FjabZC7IgQs243xY8z` |
| 126.80 | 122533 | 0.42 | 0.70 | 6m05 | 10101 | ['James Holden'] | `44xKWbVTwelhifKeKJJba9` |
| 126.81 | 101474 | 0.65 | 0.75 | 5m01 | The Mutant Gillmen | ['Drexciya'] | `7v58yrpm67wmkG5akp0xRX` |
| 126.76 | 26680 | 0.63 | 0.55 | 3m49 | Variables | ['Arpanet'] | `3d65bAUXXr7mtSWO5unuaD` |
| 126.91 | 169822 | 0.65 | 0.68 | 6m10 | Time Space Transmat | ['Model 500'] | `3onh3iToSiCX0OxVkzrgII` |
| 126.92 | ? | 0.97 | 0.44 | 6m17 | Bang The Beat - Instrumental | ['Model 500'] | `5HxjgK6uucceOzSVI1IkRR` |
| 127.00 | 794754 | 0.89 | 0.89 | 3m47 | Houdini | ['Eminem'] ·new | `2HYFX63wP3otVIvopRS99Z` |
| 127.01 | 471592 | 0.89 | 0.86 | 4m48 | Music is Life | ['Folamour'] ·new | `4blPk8aWh2odUS0ENW2gfr` |
| 126.98 | 469056 | 0.62 | 0.34 | 3m27 | Half On a Sack | ['Three 6 Mafia'] ·new | `0KXO9R8yUd1BJjkEWXtor4` |
| 127.00 | 233058 | 0.82 | 0.28 | 11m43 | Horse On Wheels | ['Loidis'] ·new | `7ATehGiiSP8314JNGuTo2m` |
| 127.01 | 226026 | 0.46 | 0.67 | 8m46 | Copy Plot | ['Loidis'] ·new | `3NYHTeUCOOEZferFbCjDzQ` |
| 127.01 | 196372 | 0.15 | 0.57 | 6m19 | Starlight - Original Mix | ['Model 500'] | `7pwA0lkUxRVUmwp8BzZsAZ` |
| 126.97 | 181230 | 0.33 | 0.51 | 10m31 | Zeolites | ['Juan Atkins', 'Moritz Von Oswald', 'Borderland'] | `4ZRp27MqMiwUaDxVByZeNC` |
| 126.98 | 113880 | 0.80 | 0.81 | 3m26 | Portal 4b | ['James Shinra'] | `7ENx91uCQOseSN60nOCFu4` |
| 127.00 | 93883 | 0.84 | 0.69 | 8m08 | Experiential Awakening | ['Legowelt'] | `0B89DCPbdzW16sHKrPP5x5` |
| 127.00 | 64952 | 0.87 | 0.40 | 4m34 | Fundamental Superstition | ['Legowelt'] | `6O0nWhkuhOtFgFIiPN0YFE` |
| 127.03 | 41297 | 0.85 | 0.59 | 5m23 | BBT | ['Anthony Naples'] | `6nL8HrnFY23c0iEPyx6WnC` |
| 127.00 | 30014 | 0.99 | 0.10 | 3m46 | EPR Effect | ['Arpanet'] | `7fdbQg6XpbZdfxE1tJuWLz` |
| 127.00 | 17910 | 0.84 | 0.62 | 6m21 | Renewed | ['Carl Finlow'] | `5enCsdYPxxQ3cGLNPTsiK0` |
| 126.96 | 9485 | 0.98 | 0.56 | 5m09 | Liquid Acrobatics | ['Reptant'] | `2HrEXKUSICBr1Iha05Qd54` |
| 127.00 | 555 | 0.63 | 0.52 | 6m47 | History Is Not Shrinking | ['Made From Shadows', 'Mount Sims', 'Linda Lamb'] | `6I19B8F4JKjHf4CbbBOjGu` |
| 126.99 | ? | 0.67 | 0.51 | 7m25 | Abscence of Matter - Hardfloor Remix | ['Morphology'] | `7Bsr9qeX4fsVkfDTr6iMah` |
| 126.98 | ? | 0.95 | 0.46 | 1m00 | Tool 3 - Mix Cut | ['Zeta Reticula'] | `1ZJxephbHtizIFXbKKQb2o` |
| 126.97 | ? | 0.69 | 0.45 | 5m28 | 1000 Dreams | ['Miss Kittin', 'The Hacker'] | `1VNIzINc1CYjB6y6tI774j` |
| 127.01 | ? | 0.70 | 0.67 | 4m45 | History Is Not Shrinking - Radio Version | ['Made From Shadows', 'Mount Sims', 'Linda Lamb'] | `0UaodxfH7Q2jhXTz0LHbKh` |
| 127.00 | ? | 0.75 | 0.69 | 5m01 | Diskmind - Scape One's Quantum Mechanics | ['Scape One', 'pdqb'] | `7zQ17lwADC1sTYtheXGIhu` |
| 127.03 | ? | 0.71 | 0.90 | 4m35 | Disco GBG | ['Luke Eargoggle', 'Liston'] | `4rMcAhlbsgeRIHE111L6cS` |
| 127.00 | ? | 0.72 | 0.63 | 6m09 | Night Drive (Thru-Babylon) | ['Model 500'] | `4sO0gwczRjDDyXEU8iSuFh` |
| 127.02 | ? | 0.82 | 0.18 | 9m48 | Midnight Hours - Reconstructed by Carl Craig | ['Carl Craig', 'Delano Smith'] | `2DFrMqGuNU3FhOCcsmywiX` |
| 127.11 | 71684 | 0.32 | 0.29 | 4m17 | Scientist | ['Dopplereffekt'] | `6u7uzFcfZXL9AeV7KWorJ9` |
| 127.12 | 18650 | 0.94 | 0.62 | 5m44 | Do You Want to Get Down | ['Transllusion'] | `4Q8RtihNUwiHDEZFtRP8vv` |
| 127.07 | ? | 0.95 | 0.52 | 1m19 | Tool 1 - Mix Cut | ['Zeta Reticula'] | `1iaLD61QBVvPiuYAS5fWzp` |
| 127.25 | 239001 | 0.58 | 0.55 | 1m29 | p4m . | ['cero', 'tadeoexq'] ·new | `3SrxijjgRdPVuawgwriQYx` |
| 127.26 | 32414 | 0.93 | 0.61 | 5m46 | Do You Want to Get Down - Vocal De Void | ['Transllusion'] | `1XJIJ8pJH2bzgGUkeevB3m` |
| 127.32 | 31464 | 0.71 | 0.81 | 5m35 | Stun Gun | ['Elecktroids'] | `2MPrRabLrdksanPVlIGNbl` |
| 127.40 | 38831 | 0.78 | 0.56 | 3m56 | Mounting Yoko | ['Japanese Telecom'] | `0Z4WEMlNlCtiD5tj1SrPMV` |
| 127.42 | 27834 | 0.58 | 0.42 | 5m53 | Future Tone | ['Elecktroids'] | `14sOR4Mwaze4NaQ8EJqkQr` |
| 127.50 | 72620 | 0.90 | 0.14 | 6m40 | Wavejumper | ['Drexciya'] | `3zDSNlxD62sMA7ymMy5SPM` |
| 127.60 | 96484 | 0.91 | 0.25 | 3m10 | Polymono Plexusgel | ['Drexciya'] | `0oIv4XQplNr7fqVfkMwWhP` |
| 127.60 | ? | 0.80 | 0.88 | 5m03 | Future - Vocal | ['Model 500'] | `2goNJ3LOJ5XjLF41HIWDy7` |
| 127.72 | 49946 | 0.59 | 0.51 | 4m24 | Die Radiometre | ['Dopplereffekt'] | `3vwMCcNAiWyF2z4lmPx0yj` |
| 127.75 | 33003 | 0.42 | 0.56 | 4m52 | Probability Densities | ['Arpanet'] | `0Er93bGpoB9qUnekLmQSy7` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] ·new | `7EdPWyTm6EtO5httz2Dcoa` |
| 127.94 | ? | 0.26 | 0.10 | 2m36 | Odyssey | ['Jossy Mitsu'] | `28KIBEcvct9uCQ2gm5SEWw` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee', 'Sybil'] ·new | `39hHUnYBmyMwprzRaPODCX` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee'] ·new | `6TWbY1dq8eYtFiMiGdBlOa` |
| 128.00 | 813793 | 0.78 | 0.70 | 3m01 | Good Girl | ['Cloonee', 'Prospa', 'Tristan Henry'] ·new | `263Ecah3YA4hVZHxR2Ex9p` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] ·new | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.00 | 96755 | 0.88 | 0.27 | 4m49 | Hot Bot | ['Nite Fleit'] | `1R10YWIc3qGjBNlsqAYo5k` |
| 127.98 | 85310 | 0.69 | 0.80 | 5m19 | Chilla | ['Plaid', 'John Tejada'] | `53Q0yqA1n5fTJwmn4X5q25` |
| 128.00 | 81098 | 0.82 | 0.55 | 5m32 | Start Motion | ['Plaid', 'John Tejada'] | `3l99AbdxMtx473XMqFFisS` |
| 128.00 | 72944 | 0.89 | 0.38 | 5m53 | Lover's Crime - The Hacker Remix | ['Years Of Denial', 'The Hacker'] | `5DsrE8bJhyk5Gxo4q0ZKW1` |
| 128.01 | 70359 | 0.65 | 0.57 | 8m37 | Glide by Shooting | ['Two Lone Swordsmen'] | `2ZPJy28aoHKqgPu30Z2KSb` |
| 128.00 | 41813 | 0.98 | 0.79 | 6m20 | On My Mind | ['Maruwa'] | `2wvQSPZqzAmhE62zT4JTFD` |
| 128.01 | 39079 | 0.88 | 0.63 | 4m54 | SPF 50 | ['Jeigo'] | `219B1e0rWNl7ClLN5jL0c9` |
| 128.01 | 37381 | 0.81 | 0.07 | 3m56 | Nostalgia System Cache Dump | ['Client_03'] | `0yploXpGrjABP1my5oyV8O` |
| 127.99 | 20984 | 0.75 | 0.20 | 5m58 | Water Margin | ['Reedale Rise'] | `5sFGw5RFZshnmpC1tpSSK6` |
| 128.01 | 9589 | 0.83 | 0.87 | 5m19 | Buffer Overrun | ['Carl Finlow'] | `00DH3Ac48608sx9AcHFKJl` |
| 128.03 | 2939 | 0.72 | 0.25 | 7m05 | Proteus | ['Silicon Scally'] | `17R5gnmuGGgSaUVGaOdVPC` |
| 128.00 | 2470 | 0.83 | 0.71 | 5m38 | Polar - John Tejada Remix | ['Univac', 'John Tejada'] | `3HE6wE5yCOCU9qcYiNYbSY` |
| 128.02 | 1186 | 0.56 | 0.21 | 5m33 | Breathe - Jossy Mitsu Remix | ['Elkka', 'Jossy Mitsu'] | `2ktdCpbHImOgw7dE4TD0QW` |
| 128.01 | ? | 0.97 | 0.63 | 6m25 | diras - Maruwa Remix | ['not even noticed', 'Maruwa'] | `0f5D08tOsbJ2s0NbLziuFN` |
| 128.10 | 482831 | 0.99 | 0.61 | 2m46 | 17 | ['Miss Monique', 'Henri Bergmann', 'Mario Eighta'] ·new | `1H3ognNITW8bmuYl2BEdf1` |
| 128.12 | 91540 | 0.83 | 0.61 | 2m19 | Plastiphillia 2 | ['Dopplereffekt'] | `1XcqcFqbGS27KDskh8UJ1T` |
| 128.21 | 155646 | 0.73 | 0.64 | 1m07 | Plastiphilia | ['Dopplereffekt'] | `7HQLRpNZysthBYJLX58h3z` |
| 128.29 | 80933 | 0.49 | 0.78 | 5m36 | Dirty Love | ['Legowelt'] | `7lfukchZHGcPDhAW6F8u3D` |
| 128.43 | 112155 | 0.51 | 0.66 | 7m07 | Moonlight Rendezvous | ['The Other People Place', 'The Other People Place'] | `6BIizzpjM2zQp0zWmiCDj6` |
| 128.48 | 103795 | 0.76 | 0.96 | 2m29 | Pornoactress | ['Dopplereffekt'] | `3w4GMecB6E8NXkzBfpDuiP` |
| 128.46 | 81215 | 0.81 | 0.96 | 2m23 | Pornoactress | ['Dopplereffekt'] | `1KXnOsm027P5sIFFNIHwg0` |
| 128.47 | ? | 0.58 | 0.96 | 5m44 | The Chase - Smooth Mix | ['Model 500'] | `20in5yzly6u3AxrIWUOFiA` |
| 128.57 | 139353 | 0.64 | 0.17 | 5m54 | Bubble Metropolis | ['Drexciya'] | `1fdDasmoFSBRdsuCLL3ger` |
| 128.63 | 40669 | 0.33 | 0.20 | 5m42 | Powers of the Deep | ['Drexciya'] | `1qlUkYNrsRjabmUnTRAE0n` |
| 128.87 | 889811 | 0.92 | 0.93 | 5m06 | Easy Lover | ['Philip Bailey', 'Phil Collins'] ·new | `5LYJ631w9ps5h9tdvac7yP` |
| 128.87 | ? | 0.87 | 0.48 | 5m55 | Resonant Light | ['Reedale Rise'] | `6K5eGdrTXazR2e98hDkcw0` |
| 128.88 | ? | 0.64 | 0.73 | 6m11 | Heavenly - Juan Atkins Mix | ['Juan Atkins', 'Kevin Saunderson', 'e-Dancer'] | `09Jva44uXidxYR2ZwvIWnM` |
| 128.87 | ? | 0.78 | 0.51 | 6m06 | Night Drive (Time, Space, Transmat) | ['Model 500', 'Model 500'] | `0kgi0LHNr1duthaCXaC6bl` |
| 129.00 | 295638 | 0.92 | 0.57 | 4m02 | I'm Free Now | ['Kolter', 'Sidney Charles'] ·new | `4Dv8gl2CeH8jpOdR33VfCF` |
| 129.00 | 291744 | 0.75 | 0.63 | 4m07 | High On Me - Extended Mix | ['Jazzy', 'Rossi.'] ·new | `70NY9swhx4q4ItqngxGVUX` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] ·new | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.98 | 226035 | 0.93 | 0.96 | 3m25 | Can't Get Enough! - Prunk Remix | ['Soulsearcher', 'Prunk'] ·new | `2UZqXgfXXB6IwYcpd7U31W` |
| 128.99 | 78204 | 0.85 | 0.08 | 4m52 | Elastic | ['Sansibar'] | `1g44A83UZPDzuiqvds59j6` |
| 128.95 | 45499 | 0.98 | 0.48 | 2m54 | Darthouven Fish Men | ['Drexciya'] | `43pfwZjgh4ehc12kwgu3Yd` |
| 129.04 | 32869 | 0.88 | 0.89 | 4m33 | Sea Quake | ['Drexciya'] | `2s56WnV9HXs4Dy57HeQn0A` |
| 129.00 | 8241 | 0.69 | 0.38 | 7m09 | Glancing at the Switch | ['Scape One', 'Kurt Baggaley'] | `48JpDY6SuAPgl3St1xtubD` |
| 129.00 | 7615 | 0.94 | 0.26 | 2m44 | Lean Before The Interview - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `6K3qKJ9CVMcbUsVtpHk1mV` |
| 129.00 | ? | 0.73 | 0.28 | 6m58 | Lucid Flow | ['Reedale Rise'] | `0tzdKYHh6uVbFNMJhQIgUh` |
| 129.20 | 256880 | 0.84 | 0.65 | 4m12 | Palo Alto | ['SND'] ·new | `3dSy86Uo9j3ohCVCRoH9CJ` |
| 129.23 | 95294 | 0.83 | 0.60 | 3m31 | Andreaen Sand Dunes - Mixed | ['Drexciya'] | `62djY7ExTqSLDO7yC2jb5v` |
| 129.29 | 120156 | 0.50 | 0.46 | 4m24 | You Said You Want Me | ['The Other People Place'] | `3dnjIYD92Mu1xLE0QYCzxq` |
| 129.36 | 27024 | 0.72 | 0.24 | 4m31 | Look Within | ['Transllusion'] | `50PEMu59qndogCugIZVIik` |
| 129.47 | 674910 | 0.93 | 0.33 | 4m00 | No Love | ['Eminem', 'Lil Wayne'] ·new | `7bHT9osSq1rwT2yaImzqCi` |
| 129.52 | 129752 | 0.77 | 0.23 | 6m13 | Dr. Blowfins' Black Storm Stabilizing Spheres | ['Drexciya', 'Drexciya'] | `2RgZyBsD8UKBfywWFJ0Mtt` |
| 129.45 | 72420 | 0.54 | 0.88 | 6m12 | Japanese Elecktronics | ['Elecktroids'] | `466X6yEtgETBnSc6a5xQ6f` |
| 129.53 | 15989 | 0.86 | 0.89 | 5m58 | Disrupted Neural Gateway | ['Transllusion'] | `6Gr6VNtyiJbp31WTKRa7PY` |
| 129.63 | 103356 | 0.51 | 0.65 | 2m02 | Mechanical Advantage | ['Datassette'] | `6zTO0Y58ZBd1ZMjH0EIX1X` |
| 129.73 | 54992 | 0.79 | 0.80 | 5m05 | Eigenface (Facial Asymetry) | ['Der Zyklus'] | `2ja1dpmc3D2dhdyXw4uYR3` |
| 129.67 | ? | 0.95 | 0.80 | 5m37 | Techno Music - M500 Version | ['Model 500'] | `7IR4owtYSsJeMlJa7nzVHY` |
| 129.84 | 56184 | 0.76 | 0.35 | 2m21 | Bubble Chamber | ['Drexciya'] | `4kdqFeIUFfieNIjnsuExS5` |
| 129.80 | 40357 | 0.79 | 0.25 | 2m43 | Elecktroids Bonus Circuit | ['Elecktroids'] | `0Lu3aE79Tb0zIVMe6oKOYo` |
| 129.93 | 90343 | 0.81 | 0.11 | 2m02 | The Last Transmission | ['Drexciya'] | `7DvibYkjEw9EYyMFW4b4Yw` |
| 129.88 | 60280 | 0.57 | 0.76 | 7m16 | Rico's Helly | ['Two Lone Swordsmen'] | `5K79UpfeovvkEN5QEk55tw` |
| 129.92 | 41370 | 0.88 | 0.36 | 3m56 | Lardossen Funk | ['Drexciya'] | `09a0g18Z1CTgr8HdcJ4W8W` |
| 129.93 | 25274 | 0.94 | 0.19 | 5m59 | Beyond Celestial Limits | ['Umwelt'] | `08gTdspL31q1fRmWZPQCYj` |
| 129.99 | 756996 | 0.79 | 0.95 | 2m13 | Party Funk | ['Young Madz'] ·new | `2WOC880HHZcDB2YRgiPRuX` |
| 129.97 | 624881 | 0.73 | 0.97 | 3m00 | Bailando por Ahi | ['Juan Magán'] ·new | `0VamAmertqIxKM5axPSkCy` |
| 129.97 | 593669 | 0.63 | 0.96 | 2m51 | Ayer La Vi (BPA26) | ['Juan Magán', 'Omar Montes'] ·new | `50SSJV9VPpvO7bZwK5ZjRa` |
| 130.02 | 570318 | 0.53 | 0.74 | 3m09 | Stephanie | ['Young M.A', 'Cloonee', 'InntRaw'] ·new | `3sh2q76qsc7yLkQNmHKfQf` |
| 129.99 | 430717 | 0.43 | 0.29 | 3m30 | Familiar | ['Nils Frahm'] ·new | `5Yy0R2CLFPXfrBPLnsI1zN` |
| 130.01 | 210270 | 0.76 | 0.41 | 6m10 | IN AIR | ['Binary Digit'] | `35GVPGcBR7pcBXOHpQz4Wh` |
| 130.02 | 183800 | 0.69 | 0.58 | 6m18 | Undo (Your Body) | ['Leon Vynehall'] | `75hIYCHHwBSkO3rU03zEqt` |
| 129.99 | 170538 | 0.84 | 0.75 | 5m28 | Comete | ['Fasme'] | `0Ob7gyNQqi6as4dtXYlMfI` |
| 130.00 | 114374 | 0.96 | 0.47 | 5m56 | 1997 | ['Jossy Mitsu'] | `2f0lRSu8jgmghBGJHw60fO` |
| 130.01 | 78750 | 0.87 | 0.27 | 6m54 | Red Light District | ['Anthony Rother'] | `6r9w4SQ3FpsYlUsUZi2ouM` |
| 130.00 | 73021 | 0.25 | 0.38 | 5m44 | Reprise | ['Carl Finlow'] | `3bTVsFl49czonx8Gb6alyT` |
| 129.99 | 66217 | 0.79 | 0.16 | 3m42 | Double Drop Nightmare - Live At Dekmantel 2026 | ['The Black Dog'] | `26rhEXorKwM1jH9GEbZpFw` |
| 130.00 | 54150 | 0.75 | 0.23 | 6m34 | Reticulum | ['Zeta reticula'] | `1BFGIaYghEYMioJy9Uva0g` |
| 130.01 | 51679 | 0.82 | 0.05 | 6m57 | Ectoplastic | ['Reptant'] | `4iBFh0tqdp8E1nW8nm1nwc` |
| 130.03 | 36187 | 0.80 | 0.04 | 4m22 | Prism | ['Fasme'] | `1jEZgf3kKjpeDepBEGSTS8` |
| 129.99 | 33166 | 0.86 | 0.93 | 5m58 | Swerve - Original | ['Anthony Naples'] | `0pHHkGebNzudbTDi8iNn1N` |
| 129.99 | 31789 | 0.95 | 0.04 | 5m18 | Runner | ['Jensen Interceptor', 'Assembler Code'] | `0kIk64JIblLWwNpxl6ozbN` |
| 130.00 | 31341 | 0.93 | 0.04 | 5m23 | Ceilometer | ['Plant43'] | `57zfFaJ138U8Y4YSxfVl3R` |
| 129.97 | 30860 | 0.76 | 0.10 | 4m54 | Stereo Hemisphere | ['Sansibar'] | `21p0s087ZsnNbdqeeC1kRL` |
| 130.02 | 26875 | 0.72 | 0.60 | 5m19 | Light Through a Birds Wing | ['Reedale Rise'] | `2r8Ggoa4lafQxHbPjo2AbC` |
| 130.00 | 26759 | 0.61 | 0.15 | 5m47 | Random Pain | ['Jensen Interceptor', 'Assembler Code'] | `5DleOS6sc6C4xVUphyihK1` |
| 130.01 | 26102 | 0.56 | 0.20 | 6m09 | Bonnet Bee | ['Radioactive Man'] | `4K35OiEUn2Izw31qoyv7y8` |
| 130.00 | 25887 | 0.77 | 0.42 | 5m18 | OL Face You Got | ['Metrist'] | `0Ihe5LTFzSzBm1rwD4TGjG` |
| 130.01 | 22446 | 0.62 | 0.92 | 5m01 | Receptors | ['Silicon Scally'] | `1nk7wSRin4sUa2JCdYeVKa` |
| 130.01 | 21460 | 0.72 | 0.17 | 4m57 | Otherside | ['Assembler Code', 'Jensen Interceptor'] | `6fnrZPSJdI8fULqAcuJazs` |
| 130.00 | 21136 | 0.90 | 0.53 | 5m47 | Binary Star | ['Morphology'] | `3s1wgSgvqgl3Cwt4sZ7BJ8` |
| 129.96 | 18914 | 0.85 | 0.38 | 5m58 | Break The Chain | ['Vertical67'] | `7AKasNKBUKxNgstSkXwgK1` |
| 130.04 | 18836 | 0.86 | 0.26 | 5m59 | Sonic Portal - Dexorcist Remix | ['Radioactive Man', 'The Dexorcist'] | `1Xz9c57i5GtIzsdovuJW4e` |
| 130.00 | 17830 | 0.60 | 0.16 | 5m45 | Dark Dub (Scanone Vip) | ['Scanone'] | `2O14onb1HOBuF0OEqjOo9N` |
| 130.02 | 17543 | 0.91 | 0.04 | 6m12 | Lumnisferatu | ['Zeta Reticula', 'Helga Neuer'] | `3BaMyHpR3DJNj116GaZXaa` |
| 130.03 | 11461 | 0.76 | 0.77 | 5m05 | Crossing Of The Sun-Ra Nebula | ['Shifted Phases'] | `0hgfM7l3gcPQ5vdlOc4ekk` |
| 130.00 | 10270 | 0.56 | 0.51 | 4m43 | Inhibitor | ['Silicon Scally'] | `2bRrS14BvmAjjM0vpx1cEJ` |
| 130.01 | 9601 | 0.68 | 0.13 | 6m28 | Addict | ['Radioactive Man'] | `7EXvLXBRxHl3yBCr83zoGf` |
| 129.99 | 6970 | 0.72 | 0.51 | 6m20 | Amino | ['Silicon Scally'] | `488REhL9WYpb3iq3AXTcoQ` |
| 130.04 | 4290 | 0.65 | 0.81 | 6m02 | The Early Hours | ['Vertical67'] | `1xQqigoQNWJOE1BmmvbgTx` |
| 130.01 | 2842 | 0.94 | 0.05 | 5m46 | Funk Spitter | ['Assembler Code', 'Jensen Interceptor'] | `0XKCsKLJ7UJKsVIMrefKAG` |
| 130.00 | 2473 | 0.63 | 0.76 | 4m54 | Littoral Zone | ['Reedale Rise'] | `7eJYCftql1UWNhRNqrLIQX` |
| 130.00 | 1333 | 0.66 | 0.57 | 5m11 | Affinity | ['Carl Finlow'] | `0TlRzBXwQUY6xROU33DWc2` |
| 130.00 | 1070 | 0.67 | 0.03 | 5m01 | Null | ['Univac'] | `6xPdlLGANiLo5Z137CydAK` |
| 129.96 | ? | 0.95 | 0.66 | 0m58 | PFX Tokyo - Mix Cut | ['Scape One'] | `4yUf08lhyEG66SDDLSN6Z2` |
| 129.97 | ? | 0.97 | 0.14 | 5m36 | Shadow Entity | ['Umwelt'] | `2Bhg7EZ34HrgjG09dHXRuU` |
| 130.01 | ? | 0.80 | 0.31 | 7m51 | Transport - Carl Craig Remix - DJ Deep & Roman Poncet Rework | ['Carl Craig', 'Juan Atkins', 'Moritz Von Oswald'] | `3Y3wN1aaMm3MXaBjpbRdBu` |
| 129.98 | ? | 0.88 | 0.88 | 4m21 | Где Ты (feat. D.I.P. Project) | ['Infiniti', 'D.I.P. Project'] | `6FZXmupayokM0MzS3oNfRx` |
| 130.00 | ? | 0.89 | 0.68 | 6m45 | I Wanna Be There - Edit | ['Model 500'] | `3MVAY1R1IWkzZzj5570vfU` |
| 129.99 | ? | 0.67 | 0.38 | 18m53 | I Wanna Be There | ['Model 500'] | `2BvyBkG1b9vmTLV72Zl3wu` |
| 129.99 | ? | 0.85 | 0.28 | 6m02 | Helvetica Calcium | ['Datassette'] | `3CSn2AqNs0SvOFUdNtaAcA` |
| 130.03 | ? | 0.96 | 0.10 | 5m21 | Love Divine | ['Mono Junk'] | `3v2fQJtTID8T7CJRvpSEFv` |
| 130.01 | ? | 0.98 | 0.17 | 1m36 | magic rock "Moola" | ['cygnus'] | `0ENib3JOcg36ENjx01Jswp` |
| 130.41 | 176535 | 0.59 | 0.06 | 4m39 | Cruel Love | ['Leon Vynehall', 'Beau Nox'] | `10NDK7nxUJzG4Csso2zxJM` |
| 130.43 | 68281 | 0.52 | 0.92 | 3m10 | The Making of Ultraman | ['Japanese Telecom'] | `25aszKqvqhf3IgdZl9i7Sh` |
| 130.50 | 52634 | 0.82 | 0.54 | 6m41 | Thermo Science | ['Elecktroids'] | `6og13hrWHRnfHts4w8g753` |
| 130.61 | 37251 | 0.82 | 0.38 | 1m37 | Absence Of Being - DJ Mix | ['Sansibar'] | `7mODzaynOzh6TltnAMpNSa` |
| 130.58 | 33298 | 0.99 | 0.47 | 2m22 | Unknown Journey IX | ['Drexciya'] | `0dCr81Sdt7dfWVK3LT7Vbx` |
| 130.58 | 22694 | 0.76 | 0.04 | 2m57 | Freq Accident - Mixed | ['Reptant'] | `7jnpD5B3b3tRUw0qlOTbK0` |
| 130.72 | 94907 | 0.85 | 0.66 | 3m39 | Water Walker | ['Drexciya'] | `4DGEKJlGKqGTP2njETIOtA` |
| 130.88 | 18125 | 0.43 | 0.37 | 3m48 | White Dwarf | ['Shifted Phases'] | `67MWip1WSYVlOytg6nDf2x` |
| 130.88 | 18125 | 0.43 | 0.37 | 3m48 | White Dwarf | ['Shifted Phases'] | `7iiKrifMQTZTZE0wqUxyfp` |
| 131.00 | 543465 | 0.89 | 0.96 | 3m57 | Find The Way | ['Peggy Gou'] ·new | `0f7ROOquhmSpNgbBeWh0hn` |
| 130.99 | 463729 | 0.95 | 0.91 | 2m17 | Liquor Store (feat. Nate Dogg) | ['Nate Dogg', 'Kolter'] ·new | `1Ofr85G2VL1z2Ge4g0R6CT` |
| 131.01 | 422409 | 0.99 | 0.81 | 3m29 | Connected By Light | ['Luuk Van Dijk', 'Sam Alfred', 'Storm Mollison'] ·new | `1HBJvNFEPWy8puFVlud8GU` |
| 131.01 | 247911 | 0.69 | 0.04 | 8m56 | Raging Earth | ['Paula Temple'] ·new | `1HtxzquFkwKr64tOmArANs` |
| 131.00 | 150775 | 0.95 | 0.97 | 2m46 | On A Roll | ['Ferra Black', 'Landis LaPace'] ·new | `2C3zS7DHsAwhQkvNPIkpLI` |
| 130.98 | 33386 | 0.54 | 0.07 | 4m39 | North Face Warriors | ['The Black Dog'] | `4jaBvwpo3AMzQObAVlZ6Al` |
| 131.01 | 22074 | 0.82 | 0.74 | 6m14 | Track 2 | ['Morphology'] | `26tsj0R9Ki4ZnnVZTkD1PE` |
| 131.00 | ? | 0.86 | 0.15 | 7m36 | Aegis | ['Versalife'] | `0YX34LfBKvdDHSwvKg5jyW` |
| 131.07 | 199158 | 0.81 | 0.57 | 5m02 | The One | ['Ross from Friends'] ·new | `1HEAdiEtqfNwRiWLBflKgn` |
| 131.24 | 73616 | 0.69 | 0.58 | 4m46 | Sea Snake | ['Drexciya'] | `5LGbUZo4ImrU5ecxCJBnf3` |
| 131.16 | 69226 | 0.75 | 0.88 | 4m12 | Voice Activated | ['Dopplereffekt'] | `2IEdYpmo03Fn52lyd4fjSs` |
| 131.44 | 13139 | 0.59 | 0.43 | 3m39 | Microwave Photon | ['Heinrich Mueller', 'The Exaltics'] | `2Sv9T375D6IzJ1ymGHAZjx` |
| 131.53 | 63270 | 0.87 | 0.74 | 1m40 | Unknown Journey X | ['Drexciya'] | `66JfCKNdHcuH0SekHH0l1i` |
| 131.50 | 29834 | 0.72 | 0.95 | 2m09 | Aquabahn | ['Drexciya'] | `3yKEovm7qIZbVmu6JdkAuT` |
| 131.46 | ? | 0.95 | 0.03 | 6m04 | Computronium | ['Dopplereffekt'] | `67Y637t7ss6VuuEVEAFs37` |
| 131.55 | 491413 | 0.12 | 0.05 | 2m41 | The Revenant Main Theme | ['Ryuichi Sakamoto'] ·new | `4QrLwgJt0OGkUFBbQKk0fL` |
| 131.75 | 146935 | 0.79 | 0.90 | 1m58 | Universal Element | ['Drexciya'] | `06ovNH1jizQir8RhlTZEYP` |
| 131.74 | 90863 | 0.91 | 0.94 | 5m53 | Lost Vessel | ['Drexciya'] | `4ZBVKpUyNmEzJZMSGWCu6C` |
| 131.86 | 70637 | 0.57 | 0.64 | 5m19 | Aquatic Cataclysm | ['Drexciya'] | `7cjwp1kToRye3ZX5ZiwYh5` |
| 131.97 | 538449 | 0.95 | 0.46 | 3m05 | Hyper Rave | ['Sidney Charles'] ·new | `4oAZsDVgeunfAxyTR782a4` |
| 132.03 | 476337 | 0.92 | 0.06 | 2m49 | Oh Baby | ['Mathame'] ·new | `0MGcrlSuv59dCJsRr3VexL` |
| 132.00 | 459897 | 0.58 | 0.14 | 3m57 | ID700 | ['Bonobo'] ·new | `3SyiwKSFhhIAz1Bb89ihdF` |
| 132.02 | 189665 | 0.59 | 0.62 | 6m56 | A Wonderful Life - Version | ['Carl Craig', 'Carl Craig'] | `65POCexjbdPA7mbSKxL0vd` |
| 131.99 | 83729 | 0.97 | 0.32 | 5m00 | Lab 8 | ['Cignol'] | `6pV7JO7Fx7dF1M826nVu7l` |
| 131.99 | 68738 | 0.92 | 0.49 | 6m36 | Formation Of Life | ['Zeta Reticula'] | `0zLmmSHWRQOZ8TVFPeoCHF` |
| 132.00 | 64622 | 0.84 | 0.43 | 7m57 | Telescope Array | ['Dopplereffekt', 'K-1'] | `79GwxbEyNYTEzlsXQZv5WR` |
| 132.00 | 55778 | 0.68 | 0.73 | 5m13 | Ocean Of Space | ['Cignol'] | `51ziLl8MqtXp0Pqh5zkhSt` |
| 132.03 | 53336 | 0.95 | 0.31 | 2m39 | 2231 - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `0hQPWrVJtDI7tvP7ZCU3M6` |
| 132.01 | 37670 | 0.97 | 0.77 | 6m34 | Sample This | ['Univac'] | `4RlhNdWUYmoe2PGdZHFzhl` |
| 131.98 | 33183 | 0.95 | 0.99 | 4m26 | Star Gazing | ['Dopplereffekt', 'K-1'] | `41ZFof4uws2Et13cERyupg` |
| 131.98 | 31991 | 0.97 | 0.34 | 5m36 | Lektro City | ['Univac'] | `1eRLJrFULJt7eoJCjm1KZE` |
| 132.02 | 25798 | 0.96 | 0.35 | 6m23 | Molecular Hydrogen | ['Morphology'] | `7jymQiABdVyX4GDAFA6OjO` |
| 131.99 | 21975 | 0.70 | 0.56 | 5m25 | Crying Robot | ['Fasme'] | `45Kw6dSqK113389qXaxY9y` |
| 131.96 | 20867 | 0.75 | 0.84 | 5m05 | Head In The Clouds | ['Vertical67'] | `15VPizHNJtZlHxEX9nRDme` |
| 131.99 | 13146 | 0.83 | 0.60 | 7m03 | GJ 1214B | ['Plant43'] | `05xUyK76yHvgNhqzajp5Ck` |
| 132.00 | 574 | 0.82 | 0.11 | 6m41 | Flickering Neon | ['Plant43'] | `3ikMDllLbnYs6koDICrMgy` |
| 132.00 | 292 | 0.95 | 0.13 | 6m50 | HRL6 | ['Assembler Code', 'Jensen Interceptor'] | `0mx2qvc5G3AuPfukBCp6YQ` |
| 132.03 | ? | 0.78 | 0.33 | 5m42 | Plankton | ['Morphology'] | `3bw9Epk1Dw4J4DOvQXWLgW` |
| 132.01 | ? | 0.92 | 0.67 | 4m55 | Overdoze In Ibiza | ['Binary Digit'] | `5kd9iR1nuT4zE4pOYI0ofo` |
| 132.01 | ? | 0.99 | 0.93 | 8m29 | LOOP (LFO VS. F.U.S.E.) (FUSE MIX) | ['LFO', 'Richie Hawtin', 'F.U.S.E.'] | `4UuRMtLFrn5CSMxayUk8R2` |
| 132.08 | 444499 | 0.75 | 0.60 | 2m56 | AMERICAN GIRL | ['Tiffany Day'] ·new | `4mJtdc1xi7VN8Tn7c2aKvI` |
| 132.15 | 33410 | 0.61 | 0.65 | 5m31 | Power of the 3rd Brain | ['Transllusion'] | `7wKkpZHQQPdkb5vKw8J3WD` |
| 132.21 | 1625 | 0.73 | 0.22 | 4m30 | Waveform Cascades | ['Shifted Phases'] | `3PjRV95sT0mJueW41N8Atx` |
| 132.34 | 51781 | 0.85 | 0.77 | 3m33 | Beta Capsule | ['Japanese Telecom'] | `5WJxBc4PQ7IJGBk0aqy2mf` |
| 132.41 | 683517 | 0.58 | 0.65 | 2m55 | Somebody to Love | ['Jefferson Airplane'] ·new | `4uGIJG1jYFonGc4LGp5uQL` |
| 132.52 | 18683 | 0.38 | 0.37 | 4m41 | The Freak Show | ['Shifted Phases'] | `6FrGg4IjM7bWCL2BVMRp0q` |
| 132.70 | 386207 | 0.86 | 0.71 | 3m53 | Won't Stop (Don't) | ['Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy'] ·new | `76qc2QeLJuhVPsLCOKe57q` |
| 132.79 | 26548 | 0.85 | 0.61 | 6m33 | Point Of No Return | ['Stasis'] | `2IuBvJxLFru4vCiWJcxsRn` |
| 132.94 | 449690 | 0.97 | 0.89 | 3m23 | PEOPLE IN THE PLACE | ['Silva Bumpa', 'Rossi.', 'A.B.C.'] ·new | `3Mep8LVvhULlNgkn6oTLNu` |
| 132.90 | 124607 | 0.73 | 0.65 | 6m00 | Dimensional Glide | ['Transllusion'] | `2xfza75K6oBXTpKSVFHUi0` |
| 132.94 | 22119 | 0.94 | 0.31 | 3m56 | Activate | ['Jeigo'] | `5jNQyqs71kU0lIdDEjJMVp` |
| 133.01 | 456539 | 0.70 | 0.79 | 3m55 | All Night Long | ['CHRIS STASSY'] ·new | `7b4twDZXjQf8gyQGSvySZd` |
| 132.99 | 356697 | 0.87 | 0.80 | 3m11 | Be Your Baby - Radio-Edit | ['Kolter', 'Sidney Charles'] ·new | `1tqdqkE1s7JMHOPuc02UmO` |
| 132.99 | 106019 | 0.99 | 0.30 | 5m37 | Wireframe Images | ['Arpanet'] | `46G2fCUlbr31DbzhhXehrR` |
| 133.01 | 40028 | 0.83 | 0.61 | 8m10 | The Life We Choose - ERP Remix | ['Hardfloor', 'E.R.P.'] | `2k4fOumATRlXTfnSi8O2UF` |
| 132.97 | 32811 | 0.72 | 0.84 | 5m49 | Hearts Beat In Silence | ['Plant43'] | `0sFNNBPCElTLZhqtUQwdOG` |
| 133.04 | 31005 | 0.79 | 0.50 | 3m16 | Aquatic Bata Particles | ['Drexciya'] | `3v7Kd2QFu1dPboRb8BGYeO` |
| 133.01 | 27260 | 0.85 | 0.17 | 6m09 | The Vineyard - Convextion Remix | ['Florence', 'Convextion'] | `06lUNKFTFL1pU63KrZEiKU` |
| 133.01 | 25317 | 0.83 | 0.35 | 6m45 | Apex Predator | ['Privacy'] | `38igN6VW7c9pEvmYeX9usD` |
| 133.00 | 20933 | 0.71 | 0.04 | 10m01 | Irreversible Cessation - Convextion Remix | ['Steffi', 'Convextion'] | `1WPyRc0lMENo48tWe7qpke` |
| 133.00 | 20933 | 0.71 | 0.04 | 10m01 | Irreversible Cessation - Convextion Remix | ['Steffi', 'Convextion'] | `6luuUlSnW2q9iyAGABD1Dt` |
| 132.99 | 964 | 0.67 | 0.33 | 6m07 | Blind Submission | ['Animistic Beliefs'] | `1M1B39uXtePV8rB47HW6qB` |
| 132.97 | ? | 0.87 | 0.91 | 5m07 | Ale By The Sea | ['Binary Digit'] | `1jnlgozxNpzXDB5o6ixFsQ` |
| 133.18 | 435890 | 0.06 | 0.09 | 2m46 | Because This Must Be | ['Nils Frahm'] ·new | `4CJUL27qGiX5MfHFcFpr38` |
| 133.30 | 523820 | 0.88 | 0.65 | 3m57 | Stay Fly | ['Three 6 Mafia'] ·new | `5MYFw4T2gy52pOGBN4EYHS` |
| 133.34 | 107375 | 0.67 | 0.66 | 3m58 | Expo 2000 - Underground Resistance Mix | ['Kraftwerk', 'Underground Resistance'] | `0HRax6xOscMuKiP4QFBLGS` |
| 133.31 | 30185 | 0.89 | 0.64 | 4m48 | Crossing into the Mental Astroplane | ['Transllusion'] | `0ca5zBdQxQVLVnPRArtP66` |
| 133.29 | ? | 0.70 | 0.85 | 4m12 | Take a Walk - Dima neo-romatic Remix | ['Bolz Bolz', 'Dima'] | `3Icq9hsrNFhA8M0EX9WSEz` |
| 133.43 | ? | 0.91 | 0.31 | 6m31 | Every 7th Bullet (Ardisson Vip) | ['Scanone'] | `4ZeHfbdVPTdU481pefkbTd` |
| 133.64 | 91381 | 0.95 | 0.55 | 6m26 | Perpetual Motion | ['Elecktroids'] | `7b47cDsIfOd98rfPYxAMVP` |
| 133.55 | ? | 0.74 | 0.82 | 6m48 | Electric Entourage | ['Model 500'] | `0UxINZ9R6LuUsU9o016EW3` |
| 133.80 | 52314 | 0.91 | 0.30 | 5m04 | Depressurization | ['Drexciya'] | `7cYSQ4M48bgy8xWKkK8Yu8` |
| 133.79 | 35602 | 0.47 | 0.50 | 4m38 | Lonely Journey Of The Comet Bopp | ['Shifted Phases'] | `6RgS313mFtSK2Vk09Pde6s` |
| 133.79 | 35602 | 0.47 | 0.50 | 4m38 | Lonely Journey Of The Comet Bopp | ['Shifted Phases'] | `4DM5gh49mnv3rF1YJQhIWr` |
| 133.92 | 6908 | 0.78 | 0.50 | 6m01 | Main Sequence Star | ['Arpanet'] | `0DkueWHrQVz4oD3OWQo934` |
| 133.97 | 587015 | 0.79 | 0.68 | 2m52 | Desire | ['CHRIS STASSY'] ·new | `3uahZPFLqwDp0Jje5K60q4` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `3flWoQdYrWyqUsHbURIJby` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `4Ko4SzgkfEOw2aestyWDVn` |
| 133.97 | 526443 | 0.54 | 0.49 | 4m11 | Ride | ['COMA', 'Moscoman'] ·new | `3r2hLjNyBFME6AAaoNMunE` |
| 133.99 | 353046 | 0.94 | 0.04 | 3m23 | Obsidian | ['Kevin de Vries', 'Juan Elvadin'] ·new | `7s87x3nioZJO4Yt1YIxqhQ` |
| 133.98 | 309080 | 0.20 | 0.04 | 1m13 | Peace of Mind - Intro | ['Max Specter'] ·new | `1kZlnfAL6IFrgIf6Oqd87v` |
| 134.00 | 63306 | 0.93 | 0.42 | 3m42 | Overflowering | ['upsammy'] | `75VpZsDKLdytihwwreAZUm` |
| 134.04 | 27161 | 0.53 | 0.89 | 5m23 | Groove | ['Kenny Larkin'] | `2fMD6jUAa6yiEHrFONs9B8` |
| 134.02 | 26196 | 0.92 | 0.07 | 4m18 | Wavefile_Dayjob | ['Client_03'] | `0gmR9uKfKvpYwEJErCs3gU` |
| 133.99 | 26170 | 0.93 | 0.03 | 4m43 | The Crash | ['The Exaltics'] | `7EBN9Y0YidxcuRMznlHb3z` |
| 134.01 | 22457 | 0.93 | 0.28 | 4m15 | Basemodul A | ['Univac'] | `0kt4gOQahZxBAJnPbjLbc5` |
| 134.00 | 22419 | 0.72 | 0.66 | 5m24 | Documented Contact | ['Zeta reticula'] | `6M8E9KiuH0KLhRFMwlWmaV` |
| 134.00 | 22038 | 0.67 | 0.21 | 5m51 | Cirriform Surface | ['Plant43'] | `5tDhgsIJX2LZNoEXdcuymr` |
| 134.00 | 15386 | 0.84 | 0.45 | 5m00 | Organizm Mechanizm | ['Reptant'] | `0C4xXnehUDeuOHsQUf7r9X` |
| 134.00 | 11840 | 0.74 | 0.52 | 5m38 | Clickjacking - Vox Edit | ['Silicon Scally', 'Sync 24'] | `2tDlLmAadEtCcMEqNhGl0y` |
| 134.04 | ? | 0.95 | 0.97 | 7m15 | Movie Stills | ['Vertical67'] | `6XIVuHkvIzGnZWoeJ67OQN` |
| 134.05 | 61718 | 0.97 | 0.90 | 5m07 | Cluben in Guyana | ['Transllusion'] | `2P3rIk81osbXA9DmoTitqs` |
| 134.16 | 58509 | 0.95 | 0.37 | 4m31 | Transmission of Life | ['Transllusion'] | `0VxEto6wImGHsovJJsbPTb` |
| 134.52 | 65514 | 0.51 | 0.46 | 5m08 | Ociya Syndor | ['Drexciya'] | `1dCr21NK23sbqsPl16GiZ6` |
| 134.50 | 34727 | 0.70 | 0.65 | 2m26 | Flying Fish | ['Drexciya'] | `28nwinMYKqgReQywFElhPJ` |
| 134.55 | 31988 | 0.82 | 0.68 | 6m57 | Alien Vessel Distress Call | ['Shifted Phases'] | `3kJx2tvJfeZ6ZP8ZOjjEIK` |
| 134.60 | 452549 | 0.60 | 0.51 | 5m06 | Creep On Me (feat. French Montana & DJ Snake) | ['GASHI', 'French Montana', 'DJ Snake'] ·new | `4s1HdR4GZb9OQtfTq1avcq` |
| 134.58 | 61581 | 1.00 | 0.84 | 2m51 | Devil Ray Cove | ['Drexciya'] | `3vBmEG8NZkjne0lSwI5eUg` |
| 134.55 | 21443 | 0.99 | 0.39 | 3m42 | 10 0seco ndstil lmidn ight - DJ Mix | ['The Exaltics', 'Paris The Black Fu'] | `39cRhzSFK8sqvHaEcK12Oq` |
| 134.80 | 403237 | 0.00 | 0.04 | 6m43 | Crawling Ashore | ['Kali Malone'] ·new | `2ZoS4bCNhoFKWDaVk5Y5vC` |
| 134.94 | 67681 | 0.57 | 0.38 | 4m52 | Unordinary Realities | ['Transllusion'] | `3NITGXvCFGjl064NCz7SDZ` |
| 134.86 | 50965 | 0.93 | 0.37 | 5m59 | Days of Dissent | ['Umwelt'] | `1emrbX7VzHRaboMeQ1INyw` |
| 134.89 | 18882 | 0.95 | 0.68 | 5m20 | Accelerating Universe | ['Umwelt'] | `5krHe68HZyjPfMFD4GLfgT` |
| 134.96 | 514191 | 0.94 | 0.61 | 2m56 | Tomala | ['Coyote 63', 'Kreizy k'] ·new | `5xxvO8ypXHjjBh16U3GRpN` |
| 135.01 | 247210 | 0.10 | 0.03 | 4m08 | By This River | ['Alva Noto', 'Ryuichi Sakamoto'] ·new | `4KQzj3oExtGXncGQXVPk3P` |
| 134.99 | 227186 | 0.96 | 0.78 | 5m04 | Freak | ['LFO'] | `3v77leN3q7n1SzGBuSsjOr` |
| 135.01 | 98987 | 0.90 | 0.20 | 5m56 | XTX3 | ['Aloka'] | `1RsmUVfFi8PGR8OzC048pz` |
| 135.02 | 71786 | 0.87 | 0.37 | 4m29 | Loop 2 | ['Kenny Larkin'] | `6PxZki5DK3aUXObAvw8Csh` |
| 134.99 | 55369 | 0.96 | 0.55 | 5m33 | Wiggler - Eris Drew Remix | ['Hodge', 'Eris Drew'] | `3gMPHzLlWaVfbgop9TypAF` |
| 135.00 | 32616 | 0.45 | 0.53 | 4m12 | Echoes | ['Jeigo'] | `76VzTfTQJ8TY7zMnkcObFf` |
| 135.01 | 32093 | 0.97 | 0.95 | 5m11 | Woozy | ['Vertical67'] | `5JxSCGJnezYwG1vq1kz5DU` |
| 134.97 | 31875 | 0.75 | 0.23 | 5m19 | This Life - Original Mix | ['Sync 24'] | `0gpsp7PWYe2bdR3mkv9WHw` |
| 134.99 | 31689 | 0.89 | 0.30 | 4m49 | Requiem Orbital | ['Umwelt', 'Minimum Syndicat'] | `6tamXpltlhJRMfyI4sQwFD` |
| 135.00 | 26227 | 0.99 | 0.66 | 6m56 | Quidra | ['Morphology'] | `6vTlQyz9QXKR7KImATVOrS` |
| 135.00 | 26196 | 0.33 | 0.96 | 3m25 | Mystery Speaker | ['Blackploid'] | `5YkPRI3jGe6MVI8Y2ZyihR` |
| 135.01 | 25310 | 0.58 | 0.68 | 6m47 | Anomaly 3 | ['Carl Finlow'] | `0PX7e7jdFiWk2XaHO7K91P` |
| 134.97 | 21806 | 0.50 | 0.22 | 3m00 | Distant Signal | ['Morphology'] | `6KKPbGWsziQI0VWguAymEN` |
| 135.00 | 21312 | 0.73 | 0.57 | 6m08 | Under The Counter | ['Radioactive Man'] | `3n1T4o9YybYzGw06iGceKG` |
| 135.03 | 21056 | 0.82 | 0.36 | 6m52 | Reticulate - Original Mix | ['UMEK', 'Zeta Reticula'] | `0qXdfatxUjbo1BsgPnoDqt` |
| 135.01 | 20906 | 0.83 | 0.29 | 4m48 | Creatura | ['Helena Hauff', 'The Exaltics'] | `1H1SlXdlBLb47jyATJw2yo` |
| 134.97 | 18677 | 0.77 | 0.03 | 6m35 | Robot Skin | ['Boris Divider'] | `6JTGUbwGRhzGezRLgA0aOY` |
| 135.00 | 8927 | 0.98 | 0.67 | 5m58 | Dark Mind - Boris Divider Remix | ['Exzakt', 'Boris Divider'] | `3rLTuRX8gnRH32J0oudRda` |
| 135.00 | 5681 | 0.90 | 0.74 | 7m33 | Remote Operator | ['Boris Divider'] | `7qGk3THFSexL5AMGTUinRE` |
| 135.00 | 4814 | 0.95 | 0.50 | 6m17 | Rift Valley | ['Morphology'] | `5OJKQ0XxzySUWxI0cHykP9` |
| 134.99 | 2505 | 0.91 | 0.59 | 5m26 | Icefields | ['Morphology'] | `5G9mhTsjL6klYlxTfDTEzi` |
| 135.00 | 963 | 0.92 | 0.70 | 6m47 | Teogre | ['Morphology'] | `0HYmZacsr21DEuJsjrAFhZ` |
| 135.03 | ? | 0.72 | 0.48 | 1m56 | NEVER 9TO5 | ['PRIVACY'] | `5I1fkuEKIzsJI4hv9gh92Y` |
| 135.00 | ? | 0.68 | 0.33 | 4m00 | Cracks In The Glass - PRZ Remix | ['PRZ', 'Captain Mustache', 'Dynarec'] | `7beoRG4NavkhAbOEXtqwpK` |
| 135.06 | 339036 | 0.39 | 0.33 | 4m11 | Rompecabezas | ['Aterciopelados'] ·new | `2Y2wnL1E0La36Rr2A0IF1g` |
| 135.05 | 54481 | 0.80 | 0.57 | 6m18 | Sticky | ['Two Lone Swordsmen'] | `0ng27JNxuLnpPZ3GeGFY9l` |
| 135.15 | 31063 | 0.49 | 0.33 | 4m35 | Twin Paradox | ['Arpanet'] | `3HFRKpX0j21tDY97ZMLnQs` |
| 135.17 | 3433 | 0.79 | 0.56 | 4m58 | Implosive Regions | ['Shifted Phases'] | `2NLRdSwQu7Gee5HTcnuXWd` |
| 135.34 | 24048 | 0.64 | 0.23 | 3m32 | Walking with Clouds | ['Transllusion'] | `2oGYxgu2ztDaf64of4edww` |
| 135.38 | 243962 | 0.57 | 0.54 | 7m38 | And Then We Planned Our Escape | ['Robert Hood'] ·new | `73F9EWwe4EpwJ6rkx4X8NR` |
| 135.71 | 96225 | 0.86 | 0.56 | 6m44 | Metaphor | ['Kenny Larkin'] | `291tUSfuUJVndm9A7IYo8B` |
| 135.80 | 73801 | 0.70 | 0.46 | 3m58 | Triangular Hydrogen Strain | ['Drexciya'] | `10HBrYFMGLZtS26YR8ERjl` |
| 135.77 | 32067 | 0.97 | 0.31 | 5m49 | Floatation | ['Elecktroids'] | `692idgjq1NnU7mrB51GEFP` |
| 135.93 | 288350 | 0.68 | 0.21 | 4m07 | It's Over | ['Jesse McCartney'] ·new | `6KLAVFlcTrUt9IteOXzsT8` |
| 135.87 | 173310 | 0.93 | 0.42 | 6m38 | Hall Of Mirrors | ['B12'] | `5MpfKZh2pjNkCkaDlvPWAv` |
| 136.00 | 613172 | 0.04 | 0.04 | 3m40 | Eulogy | ['Kyle Dixon & Michael Stein'] ·new | `5SjLRpgI7LWFzy9ggSqlkO` |
| 136.01 | 210592 | 0.63 | 0.74 | 4m38 | I'm Just Being Honest | ['Kaitlyn Aurelia Smith'] ·new | `60wudjBSiqpEPETbo3kFcv` |
| 136.01 | 98450 | 0.88 | 0.15 | 5m33 | Simulant | ['Assembler Code'] | `1DGJVIfaCJYiWNi8eOdPDR` |
| 136.01 | 53540 | 0.91 | 0.04 | 5m27 | Convex | ['Aloka'] | `3K6ms1vFgFiT8jJiRxNoB7` |
| 136.00 | 25587 | 0.95 | 0.78 | 5m54 | Phosphorescence | ['Versalife'] | `0vpQ8F9qF9gUQGMKy8RtIm` |
| 135.99 | 23931 | 0.82 | 0.15 | 5m47 | Day 1 | ['Jensen Interceptor', 'Assembler Code'] | `7HdNIMT96j8p5vAM8wA1NL` |
| 135.98 | 18796 | 0.77 | 0.04 | 6m04 | Extincion Humana - Larry McCormick Remix | ['Boris Divider'] | `105oUt7CKsq7mPR9rvsmJb` |
| 135.99 | 18707 | 0.88 | 0.29 | 4m58 | Zero Sum | ['Nite Fleit'] | `4jfomGp5fjammnSymVhttF` |
| 136.01 | 7306 | 0.89 | 0.13 | 4m35 | Default Mode Network | ['Client_03'] | `074QcaL1dOTcTWBUjybynd` |
| 136.01 | 425 | 0.88 | 0.51 | 6m57 | On The Verge | ['Dez Williams'] | `7jK3R3DF85fzKn1q4F26nS` |
| 135.98 | ? | 0.79 | 0.32 | 5m14 | Easy - Der Zyklus - Quantum Matrix | ['Der Zyklus', 'Tiga'] | `7KJWb7cCVfchW4zRjvjgpJ` |
| 136.01 | ? | 0.76 | 0.59 | 6m47 | Lightspeed | ['Model 500'] | `20dc9i7EcxQikJPfXYUjWg` |
| 136.00 | ? | 0.85 | 0.06 | 5m57 | Real Pimp | ['Illektrolab'] | `1358TlzG0KrzARmA2LUYxg` |
| 136.01 | ? | 0.90 | 0.06 | 5m31 | Overdrive | ['Illektrolab'] | `7fr2HovJJNoKghyCyqHEFt` |
| 136.13 | 292262 | 0.25 | 0.28 | 7m02 | Continuum 2 | ['Nala Sinephro'] ·new | `66O3YWGFyDk1UWhi8BTGMF` |
| 136.06 | 237544 | 0.77 | 0.14 | 3m20 | Of Joy | ['DJ Seinfeld', 'ARY'] ·new | `3mcbuLRA6q4MO3KJZiARXQ` |
| 136.34 | 62259 | 0.85 | 0.48 | 4m32 | Speak & Spell | ['Dopplereffekt'] | `3UMEJQTuNYYHQqct7FuoMA` |
| 136.37 | 754429 | 0.44 | 0.34 | 4m49 | One More Night - 2016 Remaster | ['Phil Collins', 'Phil Collins'] ·new | `6fkvIT9KFKxO8poBeKfaEf` |
| 136.62 | 54627 | 0.70 | 0.34 | 7m11 | Hydro Cubes | ['Drexciya'] | `1HTKQGlzVB7XfyVoT80spT` |
| 136.73 | 9220 | 0.80 | 0.88 | 5m30 | Cerebral Cortex Malfunction | ['Transllusion'] | `4b0UkiJhYMJFao7I0kFcqi` |
| 136.65 | ? | 0.99 | 0.57 | 5m43 | Game One - Remastered | ['Juan Atkins', 'Infiniti'] | `0LecTRxjZUS5ceCToOtyyY` |
| 136.77 | ? | 0.82 | 0.69 | 7m06 | Take a Walk - Original Mix | ['Bolz Bolz'] | `7eqKiSrz5DBSklHxm5nlAK` |
| 136.85 | 222562 | 0.15 | 0.03 | 3m20 | Passing the Cup of Sorrows 1.6 | ['William Basinski'] ·new | `4Oz9xYb1Vbq588ulcBnDGd` |
| 137.01 | 301295 | 0.89 | 0.56 | 5m24 | DIGILOAN | ['Binary Digit'] | `4GTvZzgcjMrMdJj3UwX4Q4` |
| 137.00 | 240612 | 0.70 | 0.29 | 3m52 | Get In Girls | ['Vitesse X', 'Pearly Drops'] ·new | `1wh9cQMI6S3aDvExGltgWA` |
| 136.99 | 129785 | 0.89 | 0.04 | 5m56 | Gateway | ['Fadi Mohem', 'Ben Klock'] ·new | `20RazSJuq9MS6XF5Ng2MQ2` |
| 136.96 | 124645 | 0.57 | 0.79 | 2m23 | SONG 1 | ['Ragz Originale', 'BenjiFlow', 'Oscar #Worldpeace', 'MINIKINGZ'] ·new | `3wlNFYWFTH7Xr6fDEDaBQJ` |
| 137.00 | 114003 | 0.48 | 0.67 | 6m12 | Bahatar | ['Amotik'] ·new | `7FUuFWT3RrzgRTni30NBmS` |
| 136.99 | 107513 | 0.91 | 0.78 | 6m38 | Black Sea - Aqualung Version | ['Drexciya'] | `27UlLec5UnXI6GPo73kLrM` |
| 136.98 | 70791 | 0.94 | 0.23 | 4m20 | Skyway Chase | ['The Exaltics'] | `0DfZuMDWCiDufGCyO83vcG` |
| 136.96 | 68081 | 0.84 | 0.55 | 3m45 | Propaganda DNA - The Alternate Universe Mix | ['The Exaltics', 'Paris The Black Fu'] | `12GatvPiorJFRxqwyr5NBM` |
| 137.01 | 66066 | 0.89 | 0.49 | 6m42 | Spirit | ['Vertical67'] | `0admeoEN6WeEuIfQtwWf9u` |
| 136.99 | 42259 | 0.95 | 0.10 | 6m11 | Binary Pair - Original Mix | ['UMEK', 'Zeta Reticula'] | `3ZfDn0vR0R83XIXsGN5Tkj` |
| 136.99 | 21961 | 0.86 | 0.05 | 2m58 | 1310Clap | ['James Shinra'] | `0TFrtmuoWyGdqP6c5pL6Bg` |
| 137.13 | 51994 | 0.93 | 0.40 | 2m49 | Nautilus 12 | ['Drexciya'] | `6lxkSyeW0uTFTrIx4CkmrJ` |
| 137.06 | 9172 | 0.58 | 0.90 | 6m23 | Solar Wind | ['Shifted Phases'] | `6fgOFppcpVwu4673h4OlFu` |
| 137.20 | 451910 | 0.53 | 0.38 | 2m17 | Genie in a Bottle | ['Kendall'] ·new | `3phyTiPDSC3YiMvHFrsT77` |
| 137.32 | 315 | 0.36 | 0.07 | 5m20 | This Will Never Happen Again | ['Datassette'] | `60FgKgNRTLDwFPRrL7A42L` |
| 137.56 | 48394 | 0.74 | 0.19 | 6m06 | Trespasser | ['Radioactive Man'] | `1iTzckA5goBvgfPXIoIjxP` |
| 137.89 | 37085 | 0.91 | 0.73 | 3m30 | Anti Vapour Waves | ['Drexciya'] | `0tpcmNOxt6CrsC1dTvbTyY` |
| 137.98 | 545460 | 0.66 | 0.12 | 3m34 | Fuel | ['Eminem'] ·new | `5In8B6Om5OKrhwBMB4tXSi` |
| 138.00 | 262566 | 0.94 | 0.15 | 2m45 | Feelin' | ['Anfisa Letyago'] ·new | `4mm3PG3fwbfLpmdVUmjM3T` |
| 138.00 | 259199 | 0.94 | 0.35 | 6m37 | Exomoon | ['Yan Cook'] ·new | `575ANwxC6YXaeG5zy28LxR` |
| 137.98 | 258104 | 0.88 | 0.67 | 5m08 | Beneath the Surface | ['Lewis Fautzi'] ·new | `0wgoz076MvD5VQhpuIcvVm` |
| 138.04 | 208600 | 0.94 | 0.17 | 6m24 | Q | ['Kenny Larkin'] | `2ClYwWJs6wnCRH9qAnCsWW` |
| 137.99 | 107513 | 0.86 | 0.74 | 6m22 | Black Sea | ['Drexciya'] | `0GQJuLehat8Hm5CUTnlfQp` |
| 137.99 | 72532 | 0.67 | 0.18 | 4m54 | Steal & Deal | ['Nite Fleit'] | `0QeQS6CZt5fk9I8F6UpJLg` |
| 138.00 | 67652 | 0.91 | 0.60 | 4m30 | Neuromancer | ['Assembler Code', 'Jensen Interceptor'] | `1sY6G7vvQeJZ5GEc1TsN6T` |
| 138.00 | 61898 | 0.71 | 0.09 | 3m50 | Strange Forms | ['Aloka'] | `09hMhn3g1zJd8LBxcmjQp5` |
| 138.00 | 37109 | 0.90 | 0.47 | 6m24 | Synthetic Nightfall | ['Umwelt'] | `3xvgznhutNDIoZGg8h8OJl` |
| 137.99 | 31618 | 0.95 | 0.47 | 5m36 | Turismo | ['Jossy Mitsu'] | `3xPHWOCgbWLF9eXUcwVu1w` |
| 137.96 | 25974 | 0.86 | 0.31 | 4m41 | Ryley | ['Jossy Mitsu'] | `1EmIQ5vvhrOzvIubrjiMbv` |
| 138.00 | 21100 | 0.88 | 0.68 | 4m24 | The Formula - Assembler Code Remix | ['Hedchef', 'Assembler Code'] | `7DClNa6AY5GZioxZJ7W0hE` |
| 138.00 | 18522 | 0.65 | 0.58 | 4m46 | Signal | ['Pugilist'] | `3NsudQ4QTUClqt9W7kgI4d` |
| 138.00 | 18109 | 0.71 | 0.19 | 5m44 | World's End | ['Jossy Mitsu'] | `77lQGzU90LoGROufn1K2UN` |
| 138.00 | 18109 | 0.71 | 0.19 | 5m44 | World's End | ['Jossy Mitsu'] | `6UPdoH94Gy5pL8c1m22sYc` |
| 138.01 | 15466 | 0.76 | 0.65 | 4m59 | Mandelbrot Set - Extrawelt Remix | ['Univac', 'Extrawelt'] | `6hfaI36JeYCnzUadBqUbrr` |
| 137.99 | 10036 | 0.94 | 0.04 | 5m41 | Echoes Of A Broken Future | ['Umwelt'] | `0t95UfnwWVuQ1WBvgQqJ5j` |
| 137.99 | 1530 | 0.94 | 0.04 | 3m52 | Tunnel Chase | ['The Exaltics'] | `1FH9P0p3crNYiav02r6ubL` |
| 137.96 | ? | 0.84 | 0.23 | 4m42 | Atom | ['Bluetoof', 'Jossy Mitsu', 'BLUMITSU'] | `4IFeorc3giRvV4J5HrvCGQ` |
| 138.13 | 349682 | 0.15 | 0.04 | 5m04 | Headache | ['Grouper'] ·new | `4EDj8GXOlI45vG4SOfswK3` |
| 138.06 | 251126 | 0.92 | 0.40 | 2m19 | FREAK (Hardstyle) | ['Fyex', 'acronym.', 'riques'] ·new | `5mQirTIGgEw4mCpHSDWBl0` |
| 138.10 | 67520 | 0.96 | 0.42 | 5m51 | Déjà Vu | ['Pugilist'] | `6aV7zhWqZKrbLNDIxbih51` |
| 138.22 | 50296 | 1.00 | 0.73 | 5m09 | Software Version | ['Arpanet'] | `2MiDCUb28xadGcqkepgOpZ` |
| 138.22 | 15365 | 0.73 | 0.48 | 7m57 | Flux | ['Shifted Phases'] | `53GqdxgsDzyajIFRFYILEF` |
| 138.22 | 15365 | 0.73 | 0.48 | 7m57 | Flux | ['Shifted Phases'] | `5bZEaEdPY3j4jgnNMb3Zo2` |
| 138.31 | 16634 | 0.82 | 0.72 | 3m20 | Intensified Magnetron | ['Drexciya'] | `2Npr59pcjmeJ1rrE49vjgE` |
| 138.53 | 3086 | 0.14 | 0.44 | 4m40 | Dance Of The Celestial Druids | ['Shifted Phases'] | `5SWgKbxEKX8qgsNcINni1I` |
| 138.69 | 161434 | 0.84 | 0.57 | 4m52 | Scanline | ['FJAAK'] ·new | `02EbDzufBOHaP26WFfx8B4` |
| 138.66 | 150693 | 0.01 | 0.03 | 6m15 | door to the cosmos | ['Chihei Hatakeyama'] ·new | `6sJlchLIX2krydtTBxsXUU` |
| 138.69 | 104743 | 0.84 | 0.95 | 6m09 | The Plankton Organization | ['Drexciya'] | `6wFDkgVs9EKVgXrVOje1rV` |
| 138.98 | 420119 | 0.91 | 0.04 | 5m28 | Threshold | ['FJAAK'] ·new | `0uswdcxt2jVM5DGHDhcvtO` |
| 138.99 | 112016 | 0.85 | 0.71 | 7m14 | Sissi | ['Sansibar'] | `7zd6i9I6mSlrE3EcOZMaQw` |
| 139.01 | 60809 | 0.53 | 0.88 | 4m52 | What Now? | ['Sansibar'] | `3PMEmnyXP0hsUkDteuKp5j` |
| 139.02 | 59157 | 0.91 | 0.62 | 4m40 | Dis turb ance int he tim eline | ['The Exaltics', 'Paris The Black Fu'] | `4SbwFTiP7AX43bfWxx83Fq` |
| 139.09 | 164547 | 0.57 | 0.34 | 3m12 | Anasickmodular | ['Floating Points'] ·new | `78Ct2qlEtSMw3CG6zWwAyz` |
| 139.19 | 254874 | 0.09 | 0.04 | 9m05 | Vapor Trails | ['Grouper'] ·new | `47JKSnbM992KC8rZ2wph0e` |
| 139.16 | 213100 | 0.03 | 0.05 | 8m01 | Anti-stress For Babies And Families | ['Suso Saiz'] ·new | `32rMyTynTFAn3YRp1I1C0w` |
| 139.43 | 57490 | 0.84 | 0.21 | 5m17 | Red Hills of Lardossa | ['Drexciya'] | `5vh0YQHjuYwAjPuzvgAYFC` |
| 139.52 | 112945 | 0.32 | 0.18 | 1m02 | Intro: Temple of Dos De Agua | ['Drexciya'] | `7cC0oVzz5158mPfTlZBVDo` |
| 139.72 | 64695 | 0.93 | 0.33 | 4m42 | Tricky Traxx | ['Umwelt'] | `1Ul5tjUFE0gPOVbZuKgsgg` |
| 139.80 | 74512 | 0.93 | 0.72 | 4m45 | Future Retro | ['Pugilist'] | `7hsFrLDrqGy6S00RFK1tnJ` |
| 139.83 | 67711 | 0.96 | 0.32 | 6m40 | Collapse of Simultaneity | ['Dopplereffekt'] | `1BZu2lxjwVKS4usBtIaJIn` |
| 139.82 | 26930 | 0.97 | 0.33 | 4m59 | The Hellgramite Method | ['Umwelt', 'Nite Fleit'] | `6T4lVEiHrcqASYXOg0nPrN` |
| 139.94 | 418569 | 0.96 | 0.89 | 3m17 | You Are In My System - Faster Horses Sport Mix | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari', 'Faster Horses'] ·new | `4cxpgHXbVh4sGwb1C7TAG2` |
| 139.91 | 47959 | 0.99 | 0.40 | 6m46 | Dead Eyes Society | ['Umwelt'] | `3RSEk8vMSQK73oKbak3f2c` |
| 139.94 | 21089 | 0.87 | 0.28 | 5m27 | NRG LVLS | ['Assembler Code', 'Jensen Interceptor'] | `5jlufHkY4ik6pSRizBV7BE` |
| 140.03 | 703801 | 0.72 | 0.66 | 2m21 | welcome and goodbye | ['Dream, Ivory'] ·new | `00RLNHc2jkEjUoCUlFgPVT` |
| 140.04 | 569834 | 0.72 | 0.79 | 3m40 | Algo Que Se Quede | ['Grupo Niche'] ·new | `1JXcB149QtbcIpDUA6YZOB` |
| 140.03 | 426648 | 0.62 | 0.23 | 4m25 | The Beginning of the End | ['Headache'] ·new | `1MPtLlyuB1X78TeammWxy9` |
| 140.00 | 423450 | 0.84 | 0.32 | 3m02 | IN THIS DARKNESS | ['Ecchi.mp4'] ·new | `21pN6f1lJT7Hwc8zDllsUR` |
| 139.96 | 394346 | 0.51 | 0.41 | 3m26 | Coffin Dodger | ['Adult DVD'] ·new | `4gQeE9Q2CNVM5GYWMUDmGY` |
| 139.98 | 143459 | 0.95 | 0.08 | 4m38 | Maybe Trigger Acid | ['Binary Digit'] | `65UtOogCq1xANLheeo208U` |
| 140.00 | 122711 | 0.63 | 0.52 | 5m39 | I.D.L.E. | ['Model 500'] | `72dfMlAj8fxhpubNXjVMyv` |
| 140.00 | 102878 | 0.94 | 0.55 | 5m32 | Plannt | ['James Shinra'] | `5Usr4FRN5flPkgoEb0yoMJ` |
| 140.01 | 65185 | 0.80 | 0.18 | 5m09 | The Pine Bluff Variant | ['Nite Fleit'] | `52MtEXiPQYAWwFFJuK4Ydi` |
| 140.00 | 62281 | 0.79 | 0.74 | 4m51 | Black Sunglasses | ['Mount Sims'] | `50i9vPCkHgEEfNuMsj01ji` |
| 140.00 | 54591 | 0.76 | 0.04 | 4m14 | Echo State | ['Aloka'] | `2OXhSDdsshj59qzUCUSo9t` |
| 139.97 | 54159 | 0.88 | 0.15 | 4m28 | Decommission Me | ['James Shinra', 'Client_03'] | `6Q0yIk2L4Tnl40Lawqq1iE` |
| 140.01 | 49767 | 0.96 | 0.39 | 3m54 | 1nce Again | ['Client_03'] | `3vdfXbnOa3rhDd0Quq4p4y` |
| 139.98 | 38150 | 0.82 | 0.32 | 2m55 | Blip | ['James Shinra'] | `07skNZ5IjAu15dLHYSSeuc` |
| 140.02 | 37295 | 0.80 | 0.83 | 5m16 | Window | ['James Shinra'] | `3xlzjYiqJV2SxgDpTrTzLg` |
| 140.02 | 33965 | 0.87 | 0.39 | 3m24 | Unknown Journey IV | ['Drexciya'] | `6kqa34UdMHBvR2VOBLSxE0` |
| 140.00 | 31924 | 0.89 | 0.65 | 5m07 | My Boom - Reptant's Lizard Tech | ['Sansibar', 'Reptant'] | `5H3k8Re3h9xqiI8prX737K` |
| 139.99 | 30933 | 0.84 | 0.30 | 4m19 | TranSonicDelta_A5 | ['Client_03'] | `7meJ8QcZsFz2ZndIg3g8ap` |
| 140.00 | 28248 | 0.96 | 0.40 | 6m56 | Skatter Tek | ['Reptant'] | `6vThtIilRWGUJosLDHX7hO` |
| 139.99 | 26702 | 0.70 | 0.69 | 4m36 | My Boom | ['Sansibar'] | `6i9yAzzNBd7CY6A7hzHPLB` |
| 140.01 | 26113 | 0.57 | 0.42 | 6m49 | Fluid Dynamics | ['Morphology'] | `0q5g7KzohvEevlT9IEHBDR` |
| 140.02 | 21377 | 0.71 | 0.57 | 4m02 | Acka | ['Metrist'] | `3ry8o4KQrq9fuI1hGxBMK2` |
| 140.00 | 12400 | 0.78 | 0.35 | 4m55 | Fuzbidun | ['Syz', 'Yushh'] | `4hm9lNOG1bYLmWs3Bosow6` |
| 140.00 | 9012 | 0.70 | 0.34 | 4m22 | Algorithm Anxiety | ['Nite Fleit', 'Unklevon'] | `6RgREJANWTC4pJBLhdeTSD` |
| 139.98 | 6903 | 0.79 | 0.56 | 5m36 | Brootle - Simulant Remix | ['Two Lone Swordsmen', 'Simulant'] | `6CX5LVdOBZQrxn8y9Pdwli` |
| 140.00 | 865 | 0.74 | 0.87 | 5m09 | General Data Standard | ['Sync 24', 'Privacy'] | `0720bxZxj5x9JJkNh5BTKh` |
| 140.00 | 244 | 0.84 | 0.04 | 4m11 | Bputch | ['Metrist'] | `0sJOKfENvWDSLrgOj19Uxw` |
| 139.97 | ? | 0.87 | 0.24 | 3m44 | Standard | ['Jossy Mitsu'] | `7tEvC7X9FSUbkUmJaAANzP` |
| 140.01 | ? | 0.85 | 0.08 | 5m58 | Vivre - Original Mix | ['Scanone'] | `4nV33v6QAUUtFX3kXQAAie` |
| 140.01 | ? | 0.91 | 0.26 | 4m51 | Lbw Punk (Original Mix) | ['Scanone'] | `0BafCWKOVsG8qBisugCK82` |
| 139.97 | ? | 0.87 | 0.36 | 5m33 | Kik It (Original Mix) | ['Scanone'] | `517pUobOwR2qPgUgk0ZbUM` |
| 140.01 | ? | 0.95 | 0.05 | 7m20 | Skip 1 (Original Mix) | ['Scanone'] | `0JZPCAusTESfsGT9oKbr2t` |
| 140.00 | ? | 0.94 | 0.61 | 5m21 | Desilusion In Palma | ['Binary Digit'] | `4a4GhHDbF6hppJuCkzalKt` |
| 140.01 | ? | 0.99 | 0.50 | 1m51 | sodium ethyl xanthate | ['cygnus'] | `4c4kZiWGn7Q2DjIxKa3TtZ` |
| 139.99 | ? | 1.00 | 0.04 | 2m12 | Graduation from The World | ['cygnus'] | `2w0CN9tYmgbYabLYMeUMUA` |
| 140.06 | 129788 | 0.41 | 0.58 | 3m03 | B2 (SUMMER T4PE 21) | ['Binary Digit'] | `5LCYu9FeUhDR09E1aoT3Sx` |
| 140.10 | 65842 | 0.24 | 0.06 | 3m38 | After8 | ['Pugilist'] | `3UKxhBKhjnLriNJsnVbRY4` |
| 140.10 | 37502 | 0.64 | 0.50 | 4m00 | Laco - Metrist Reworm | ['96 Back', 'Metrist'] | `3FedW5O5WVSBFEnYc82K8z` |
| 140.06 | 786 | 0.94 | 0.82 | 6m24 | Radiant Distortion | ['Plant43'] | `0O3BzeuqQ3St1RgnOR8Prn` |
| 140.20 | ? | 0.59 | 0.63 | 5m23 | Skip (Cursor Miner Remix) | ['Scanone'] | `6EXga1rOGutyfj5W1odoSX` |
| 140.29 | 192376 | 0.79 | 0.75 | 4m03 | Something Happened on Dollis Hill | ['Underground Resistance'] | `4RdwZ2gVNhF7R57BAXxi8k` |
| 140.61 | 297668 | 0.09 | 0.03 | 5m24 | Articulate Silences, Pt. 1 | ['Stars Of The Lid'] ·new | `2Uy2p6tkVLj6vaVznKpNCs` |
| 141.03 | 471463 | 0.70 | 0.57 | 3m57 | Sweet Tooth | ['Gus Dapperton', 'Ledbyher'] ·new | `5qOFirGHlFXnfLc7r6pCSV` |
| 141.04 | 306125 | 0.62 | 0.17 | 3m28 | Ray Of Solar - Anfisa Letyago Remix | ['Swedish House Mafia', 'Anfisa Letyago'] ·new | `72Y9Cqx3RnFFXtHUqD65WR` |
| 140.98 | 266961 | 0.73 | 0.47 | 2m16 | Authentic | ['36'] ·new | `6JtlG1mdN66g0JstoiR8qP` |
| 141.04 | 48807 | 0.99 | 0.29 | 10m54 | Granada - Convextion Remix | ['Stojche', 'Convextion'] | `5dgerugXxQVbgL6MimnLZk` |
| 140.99 | 33325 | 0.79 | 0.04 | 4m20 | Borderline | ['Nite Fleit'] | `0Q6sQi09tdlI036kmbC0FL` |
| 140.99 | 21315 | 0.74 | 0.40 | 5m15 | South Facing Brightness - JakoJako Remix | ['Steffi', 'JakoJako'] | `6o9QEH3TZBb1POBPF3NUco` |
| 140.99 | ? | 0.98 | 0.67 | 4m58 | Entity from Tetraspace | ['Dopplereffekt'] | `3xhmeyFiElmRJfRQYhn8ri` |
| 141.16 | 344157 | 0.92 | 0.41 | 7m36 | SOLE: FLOATING POINTS VERSION | ['Turnstile', 'Floating Points'] ·new | `0uiH6W4NYKHCSNuyfWsIG3` |
| 141.39 | 644224 | 0.43 | 0.18 | 3m48 | Blue Notes | ['Meek Mill'] ·new | `7Gs3otHnZDq514kFHf0nx7` |
| 141.84 | 54344 | 0.92 | 0.36 | 7m51 | Refractions In The Plastic Pulse [Feebate Mix] - Autechre Remix | ['Stereolab', 'Autechre'] | `0P6Q4maWS41Q9aw1H5p3EE` |
| 141.91 | 226672 | 0.74 | 0.41 | 2m51 | Grateful | ['Black Thought', 'El Michels Affair'] ·new | `7yIJDjFzFv3LQJUbamKWcv` |
| 141.97 | 785894 | 0.76 | 0.29 | 3m01 | Silence | ['Marshmello', 'Khalid'] ·new | `7vGuf3Y35N4wmASOKLUVVU` |
| 142.02 | 350480 | 0.04 | 0.06 | 4m52 | F Major | ['Hania Rani'] ·new | `768QnTZVvJ4DUDeouU98fk` |
| 142.00 | 100679 | 0.64 | 0.04 | 7m19 | B4-XL | ['Aloka'] | `3fTRGq6rxBwidgtZnzpu6K` |
| 142.00 | 63998 | 0.81 | 0.38 | 8m55 | Transcendents from the Outer Sphere | ['Reptant'] | `5gEEWc3VWt4PoNhj0tE8Ek` |
| 142.00 | 30212 | 0.79 | 0.44 | 4m09 | Futuros | ['The Exaltics', 'Helena Hauff'] | `3UFnBcMSsdnyDFr1xpXnQq` |
| 141.97 | 20929 | 0.70 | 0.30 | 4m47 | Sycophantic Romantic | ['Nite Fleit'] | `5SknLPSOaepdHK4hUbiL43` |
| 142.00 | 3245 | 0.92 | 0.53 | 4m52 | The Clique's Clack | ['Reptant'] | `0bq8TM89hP08L6s0OIQDPo` |
| 142.11 | 597965 | 0.82 | 0.39 | 3m12 | Legends | ['Juice WRLD'] ·new | `6BjtaWm1T4kDWAqHrf8vEi` |
| 142.13 | 299467 | 0.11 | 0.21 | 2m34 | Morning | ['Hania Rani'] ·new | `0K1j8UZQoEdjPhPmhACzHJ` |
| 142.47 | 226160 | 0.12 | 0.33 | 6m40 | Over The Clover | ['Hiroshi Yoshimura'] ·new | `4tP53g7MPdZzSmN2Xl4I4M` |
| 142.94 | 295255 | 0.40 | 0.04 | 3m54 | Falaise | ['Floating Points'] ·new | `3rkJH9BaiCWpRY718WTkBP` |
| 143.03 | 223714 | 0.67 | 0.88 | 4m44 | Nite Life | ['ADULT.'] | `6LpPbz69jGWKOfN0vHECtW` |
| 142.98 | 167082 | 0.53 | 0.43 | 6m09 | A Friend Of A Friend | ['Ben Klock', 'Etapp Kyle'] ·new | `673SofWYu17pDQJBAII6ak` |
| 143.00 | 141340 | 1.00 | 0.28 | 6m07 | Second Nature | ['JakoJako', 'Ferdinger'] ·new | `6DukBR8dYMqalMrL3zVgRy` |
| 142.98 | 72926 | 0.92 | 0.45 | 5m27 | Turnin' Headz | ['Jensen Interceptor', 'Assembler Code'] | `4FzsAdKZqahkDNr7we1THY` |
| 143.03 | 21285 | 0.89 | 0.04 | 5m29 | Individuals From All Walks - Rosati Remix | ['Steffi', 'Rosati'] | `4RUw8TZV6auyV9V9Re5m7S` |
| 143.05 | 352608 | 0.58 | 0.77 | 2m53 | BESOS (with Kidd Keo & Neelo) | ['Kidd Keo', 'Neelo', 'SwaggGlock'] ·new | `3b6waQzXeYty0R6EDAv0po` |
| 143.06 | 99708 | 0.99 | 0.04 | 6m27 | Frostbitten Mantra | ['Ebony Pendant'] ·new | `1kG8ZsVRCIVHY2gPR6aYNq` |
| 143.09 | 21386 | 0.98 | 0.22 | 4m06 | Positron Island - Extended Album Version | ['Drexciya'] | `54HDb6rcMFnEEy1d1t7GVe` |
| 143.28 | 91032 | 0.99 | 0.58 | 5m27 | Celestial Dub | ['Dax J'] ·new | `7fAHNgW5xSu6NTcZ2CZDfG` |
| 143.36 | 77005 | 0.55 | 0.76 | 2m54 | Satellites | ['Dopplereffekt'] | `6UUefOLs6X9fyT3BS7Fc4s` |
| 143.35 | 39645 | 0.71 | 0.70 | 3m11 | Mantaray | ['Drexciya'] | `0Yniil1A2xCMvI0zUtMmWm` |
| 143.49 | 77394 | 0.61 | 0.56 | 2m18 | Beyond the Abyss | ['Drexciya'] | `0EEEZg4iec2SEY2IYzDI5n` |
| 143.56 | 196962 | 0.45 | 0.11 | 3m55 | Programming | ['D.I.E.'] ·new | `5oisJqdx3cXLCd9H5Xdvzc` |
| 143.76 | 390492 | 0.14 | 0.19 | 4m21 | Esja | ['Hania Rani'] ·new | `0qLJdyq6rqXQmdlzjtcCs1` |
| 143.91 | 186836 | 1.00 | 0.47 | 9m58 | Phylyps Trak | ['Basic Channel'] ·new | `3Rw0KHJTkrlQWp98AG5Wv1` |
| 143.99 | 348882 | 0.37 | 0.48 | 4m10 | B4 (Summer Tape III) | ['Binary Digit'] | `2qV0JHP7EuZy4LKtML3nf8` |
| 144.03 | 231741 | 0.76 | 0.22 | 5m25 | No Pasaràn | ['Anetha', 'Lacchesi'] ·new | `5MD5lQ4hVrjbIUFmtnxHiu` |
| 144.03 | 225183 | 0.68 | 0.86 | 3m53 | Fun | ['Sir Sly'] ·new | `7plcUmQeFLphpul81MjBxk` |
| 143.98 | 93011 | 0.96 | 0.54 | 5m52 | Surface Tension | ['Yan Cook'] ·new | `5FpZsxJOFRebIaxqadCYLM` |
| 143.98 | 87745 | 0.94 | 0.78 | 7m17 | Ultra Violent Light | ['Reptant'] | `27Sj0jyslBO0PlxV9suwCj` |
| 144.00 | 43573 | 0.94 | 0.54 | 8m22 | We Rise | ['Sansibar'] | `4283lKA0GlKqgWzeKiF2WU` |
| 144.01 | 37554 | 0.99 | 0.53 | 5m15 | Not a Test | ['Assembler Code', 'Jensen Interceptor'] | `6PIwEzqOGnkGsDziZvG8H8` |
| 144.00 | 26153 | 0.56 | 0.67 | 4m58 | Star Chart | ['DJ Stingray 313'] | `4YFokeZ7tpxzRYDL1uHFz0` |
| 144.74 | 112790 | 0.81 | 0.72 | 6m49 | Hydro Theory | ['Drexciya'] | `2SS7ok6zUz7t5ZCwtET4tX` |
| 144.82 | ? | 0.53 | 0.50 | 7m10 | Orbit | ['Model 500'] | `1UYKFzU2psS3J0jvGKmh2u` |
| 145.01 | 474807 | 0.67 | 0.72 | 4m08 | Vale | ['Maribou State'] ·new | `58FsmlVRQxpjFmXF8vSKMT` |
| 144.99 | 313474 | 0.83 | 0.69 | 6m02 | Kisloty People | ['Schacke'] ·new | `6dbiFP254cPhRywsYW9xlQ` |
| 145.01 | 216803 | 0.84 | 0.26 | 5m37 | Reminder - Answer Code Request [Bonus Track] | ['Moderat', 'Answer Code Request'] ·new | `46qjd4dKYlLQyQ50kJ6Frk` |
| 145.00 | 194910 | 0.95 | 0.07 | 5m48 | Danza | ['Anfisa Letyago'] ·new | `3no0PA8ugEmUA5ysy2RwkF` |
| 144.99 | 183306 | 0.94 | 0.40 | 6m04 | Flicker | ['Donato Dozzy', 'Batu'] | `4OlmBjwcjlj5swE6Q1RIEQ` |
| 145.00 | 118673 | 0.85 | 0.14 | 5m54 | View Source | ['Aloka'] | `3Mf0NRfSjCz05vnjo3v2wW` |
| 144.97 | 67852 | 0.96 | 0.65 | 4m30 | Lotus 48 | ['Fasme', 'Maelstrom'] | `3Pp7xpdzB3bRytmLH5v6qp` |
| 145.01 | 64801 | 0.83 | 0.04 | 4m58 | Chroma | ['Aloka'] | `5iSV2l8TyDFdzm897BkswJ` |
| 145.02 | 41359 | 0.80 | 0.62 | 5m34 | Lizard Of Oz - Sansibar Shapeshift | ['Reptant', 'Sansibar'] | `0KPPeqyuDF5tAUKTWlFGza` |
| 144.98 | 41359 | 0.93 | 0.51 | 4m25 | Lizard of Oz | ['Reptant'] | `7JZRSjfBKBVFImhEe2M0Rb` |
| 144.99 | 30640 | 0.85 | 0.20 | 6m02 | The Repo Man | ['Jensen Interceptor', 'Assembler Code'] | `7n4ptHyTR7SSGBmiii5mJG` |
| 144.99 | 26825 | 0.97 | 0.09 | 5m43 | Outer Trace | ['Assembler Code'] | `5aa9HwsSp2nqXX0jnJK38I` |
| 145.00 | 21276 | 0.93 | 0.07 | 6m41 | Toque Mortal | ['Animistic Beliefs'] | `7MMVSFwy7u4JubGAeW75x8` |
| 145.01 | 9327 | 0.59 | 0.76 | 3m38 | Stadens Labyrint (Dataintrång & Luke Eargoggle Rework) | ['Luke Eargoggle', 'Dataintrång', 'Jocke', 'Elliot'] | `3mKkC8SmfVwsMMjIatH5ev` |
| 145.01 | 635 | 0.86 | 0.20 | 3m48 | Thatbues | ['Metrist'] | `6XpSHVgr7nb0viBlOqysyq` |
| 145.01 | ? | 0.97 | 0.35 | 4m31 | Get Right | ['Assembler Code'] | `0P7uwVCRXKFp7fUIY3aqTE` |
| 145.01 | ? | 0.85 | 0.21 | 4m16 | Weeop - DJ Stingray 313 Remix | ['DJ Stingray 313', 'Nation'] | `2ijL3jSvYdOUsUuiEJhULb` |
| 145.04 | ? | 0.59 | 0.52 | 7m19 | Sonic Sunset - Third Wave Mix | ['Model 500'] | `09sGogOhZDIt1gDjAB28vV` |
| 145.08 | 203968 | 0.90 | 0.57 | 2m06 | Can't Catch Me | ['VTSS'] ·new | `3Qd3EeuoHj4LXzCkff7DFT` |
| 145.27 | 412591 | 0.60 | 0.32 | 5m05 | Sweet Forever | ['Mondo Cozmo'] ·new | `1Ae6BJioGEfjHZGF2Hars5` |
| 145.50 | 114086 | 0.06 | 0.04 | 7m19 | Orta | ['Loscil'] ·new | `3NMeBOpT1KZ2hhnQlOyMGW` |
| 145.57 | 354442 | 0.91 | 0.95 | 4m15 | Untitled 38490 | ['Binary Digit'] | `67afUY0XrnTCIbTdoYxSdF` |
| 145.83 | 517578 | 0.05 | 0.34 | 3m47 | Ambre | ['Nils Frahm'] ·new | `25zykbJGBYXYjnq5VyhO3N` |
| 145.90 | 300779 | 0.73 | 0.63 | 2m56 | Out on the Floor | ['Dobie Gray'] ·new | `0x6LEavPKZAwHiC5pQ3oqq` |
| 146.00 | 271862 | 0.48 | 0.19 | 5m08 | Bias | ['Floating Points'] ·new | `75QdM3nsnAluOD19G1J4il` |
| 146.04 | 207461 | 0.82 | 0.47 | 3m24 | Mein Herz | ['Ellen Allien'] ·new | `71w6hm2v7SHtmeks41gRzH` |
| 146.00 | 47861 | 0.94 | 0.23 | 5m02 | Haze - David Löhlein Remix | ['Anfisa Letyago', 'David Löhlein'] ·new | `0V4rAiBx2u4539lEqRCEBQ` |
| 146.01 | 30714 | 0.88 | 0.03 | 7m50 | Cloud Monolith | ['Plant43'] | `1FqpWvcB1OI0Bu9EKfqFvU` |
| 145.99 | ? | 0.89 | 0.78 | 3m58 | Another World Underneath - Animistic Beliefs Remix | ['Animistic Beliefs', 'The Exaltics'] | `6iVSaqH5atcjdQIpe1rAyC` |
| 147.00 | 377459 | 0.97 | 0.91 | 5m44 | PLAIN VISITOR | ['Binary Digit'] | `4YBWzevmWjVsOp4zGsLljC` |
| 146.98 | 233757 | 0.82 | 0.77 | 5m01 | Sneaking Out Of The Club | ['Binary Digit'] | `6pEx6Jjl2IhrrrF5epib6l` |
| 146.98 | 204358 | 0.88 | 0.36 | 3m01 | DANCE | ['Antigone'] ·new | `2vHe8CbgXwqIyqRYNtWhT9` |
| 147.00 | 115038 | 0.91 | 0.43 | 5m56 | Ganzfeld | ['Objekt'] | `15wvJ5d8C7t5Px0rqewXCF` |
| 146.98 | 77908 | 0.94 | 0.26 | 3m49 | Codex (2025 Rework) | ['James Shinra'] | `62uWMlrfMumtmwHoqd5ksH` |
| 146.99 | ? | 0.95 | 0.48 | 4m42 | Solitude | ['DJ Stingray 313'] | `0sKetSntl46Sb4SlZrJ7iv` |
| 146.99 | ? | 0.80 | 0.42 | 3m52 | 消えない | ['可憐なアイボリー'] ·new | `7oUf5lmvt6oMBXukvreH0l` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/broken-20261129.json` and print nothing else:
```json
{
  "lane": "Broken",
  "playlist_id": "0YdYdYdm6bUtWOIRhplWZu",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```