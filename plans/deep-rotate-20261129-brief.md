# Design brief — Deep

Lane file: `/home/thatssoheil/.hermes/spotify/plans/deep-20261129.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **10 tracks**
Working BPM window: 115.0–130.0

**DISCOVERY MODE (Soheil, 2026-11-23: 'don't put hard limits on the discovery journey').** The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and still ships the plan. What still rejects a plan is what makes a mix invalid rather than unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column as a compass, not a law.** Records marked `·new` are outside the lane's hand-kept artist list — that is the discovery surface, judge them on the record itself.

## What this lane is
 Confirmed 2026-11-21: after living with the 11-18 character cut for three days (39 Deep plays in eight days, last 07:18 this morning) he called it "really great" - the register is settled, so a future cycle must not drift back toward quiet luxury or polite progressive.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 121.00 |  241891 | 0.60 | 0.22 | 9m01 | Madeleine — Konstantin Sibold  `53ibRjjP5fWlD4yPp1OmKm`
| 118.04 |  485937 | 0.59 | 0.06 | 4m38 | Rose Rouge — Jorja Smith, Joy Orbison  `6XM6FI6rPJBnhoF6heNHeN`
| 120.00 |   52501 | 0.66 | 0.22 | 9m52 | Euneirophrenia — Retza, YokoO  `1a0rywIoG7GUBJP7agZ0vk`
| 121.01 |  197264 | 0.63 | 0.34 | 8m12 | Stevie — Sébastien Léger  `6xxBTmCSvOPHietzmr843B`
| 121.99 |   90119 | 0.62 | 0.16 | 4m39 | Youth — Baril  `7A9hbRAiHFC74aZLjZYIio`
| 125.00 |       ? | 0.69 | 0.13 | 3m47 | Took My Time — Fur Coat, ELIF  `0WbQgzTReXIT502IxQuPKJ`
| 126.01 |  395871 | 0.70 | 0.04 | 6m22 | Oblivion — Boston 168  `0ATgXupGnDl3MYIUC8MpfS`
| 124.98 |       ? | 0.55 | 0.12 | 8m05 | Howling - Âme Remix — Howling, RY X, Frank Wiedemann, Âme  `78jIj6Ph2364zg1ZVIvbIN`
| 123.01 |   74858 | 0.64 | 0.21 | 5m59 | Moment of Peace — Volen Sentir  `6uxEXsXQRihg8QhAkcnvfI`
| 125.01 |  118621 | 0.64 | 0.59 | 7m43 | Hate the Taste of Whiskey — Harrison BDP  `68FCmkauZLJPjrTU1sqkQm`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop rests rather than dies: it may return in a later version, but never in the next one. Choose as if the lane had no history - the pool is every record this lane has never held.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 80,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 518 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 4 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 126, 128. **Honest maximum for this lane at the window rule: ~10 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 116-117 | 6 |
| 118-119 | 5 |
| 120-121 | 14 |
| 122-123 | 15 |
| 124-125 | 12 |
| 126-127 | 3 ⛔ |
| 128-129 | 2 ⛔ |


5. **Register — the shape of the set, not just its steps.** **at least 8 of 10 records must sit in 0.45–0.72 energy** — this lane lives in the middle of the range, not at the top; the **median energy may not exceed 0.68**; at most **2 record(s) at 0.75+ energy**; a step may drop at most **0.15** energy (a sawtooth is not an arc); **no compilation or radio renderings** — "(Mixed)", "ABGT###" and friends are a festival edit of the record, not the record. A plan that misses any of these is rejected outright, so check your set against them before you write the file.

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
| 111.04 | 122089 | 0.09 | 0.07 | 3m10 | Cendre | ['Fennesz', 'Ryuichi Sakamoto'] ·new | `5R8sdsSEMTHnBpHHcMdBC1` |
| 111.00 | 113164 | 0.47 | 0.91 | 4m53 | Moo)n | ['Lindstrøm'] ·new | `32w4gTcNKcM5SJM3D90ckr` |
| 111.17 | 378741 | 0.69 | 0.53 | 4m58 | The Way It Is | ['Bruce Hornsby and the Range'] ·new | `6V50MyHPGhEmwYu0Wdyf0t` |
| 111.16 | 123469 | 0.04 | 0.26 | 2m14 | MUJI2020 | ['Ryuichi Sakamoto'] ·new | `6q4yJfdPmQh5OkzJHrj538` |
| 111.32 | 662717 | 0.14 | 0.21 | 3m17 | Poison Tree | ['Grouper'] ·new | `6Q5uDNuuFYa8ToL3CCoHPC` |
| 111.31 | 196476 | 0.14 | 0.06 | 1m41 | Space 7 | ['Nala Sinephro'] ·new | `0SMKIx5AuEskIFMzZgZNIV` |
| 111.98 | 672863 | 0.63 | 0.55 | 4m40 | Hot (Remix) [feat. Gunna and Travis Scott] | ['Young Thug', 'Travis Scott', 'Gunna'] ·new | `4ea9w8c4ROqiZpJVhfBA3m` |
| 112.00 | 382286 | 0.90 | 0.26 | 4m06 | Close the Cycle | ['Blawan'] ·new | `1F3GxjdKKM5aNcGO8rELlP` |
| 112.01 | 297964 | 0.59 | 0.31 | 3m44 | Astronaut | ['Sir Sly'] ·new | `3q5Zm5NnYcpXKLNmTO1tyo` |
| 112.00 | 268175 | 0.50 | 0.44 | 6m45 | Gibela | ['Jay Music', 'Nation-365', 'Kozzi', 'House Of ESAMA', 'iNdlovukazi N.a.s.s', 'MINOR & Choppa', 'LRDÈ'] ·new | `3m8fmJWhgUvGOPpRE60OS8` |
| 112.08 | 316664 | 0.66 | 0.23 | 2m56 | Wine I hate you ? - เพลงประกอบซีรีส์ "ลัลล์ไม่ชอบไวน์ Enemies With Benefits" | ['Jan Ployshompoo', 'JingJing Yu'] ·new | `0qLJyWkgLQ7CkPjhqxbqYD` |
| 112.30 | 261793 | 0.08 | 0.08 | 5m42 | Conversation 2 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `2s7hK5CjZ6mGhUn4zy9Nz2` |
| 113.00 | 370025 | 0.73 | 0.04 | 5m24 | Kin | ['Tourist'] ·new | `3RID7FNOsH3XqUcEsgpq5v` |
| 112.99 | 256460 | 0.58 | 0.52 | 5m48 | Welele | ['LeeMcKrazy', 'TxC', 'W4DE', 'Al Xapo', 'Shoday', 'Carter IV', 'Mavo', 'RALD'] ·new | `11OYE0acEZL5GVOd9xphwh` |
| 113.00 | 229622 | 0.66 | 0.23 | 6m31 | Sya'Waver (feat. Uncool MC, Mluusician, Dlala Regal & Shaun Stylist) | ['Dlala Regal', 'Scotts Maphuma', 'Shaun Stylist', 'Uncool MC', 'Mluusician'] ·new | `6LVa7gR1kgH6VaPvwwTzLz` |
| 113.00 | 206466 | 0.55 | 0.23 | 7m18 | Der Schmelz - David August Revision | ['DAVID AUGUST', 'Stimming'] ·new | `0nCsDTqpfXwWxti2uVDoK2` |
| 113.00 | 148286 | 0.79 | 0.03 | 4m42 | Curtains | ['Randomer'] ·new | `5AWudLwexcjj0zNLAiCKwW` |
| 113.10 | 156059 | 0.86 | 0.77 | 3m11 | Soundtrack to Confusion | ['Salaam Remi', 'Black Thought'] ·new | `4aLSwglKt4nE1EKmXM78J4` |
| 113.19 | 69929 | 0.93 | 0.17 | 5m56 | Seaside Special | ['Fantastic Man'] | `6vogElzloVdYidr3XodGNo` |
| 113.89 | 178860 | 0.20 | 0.27 | 2m36 | K-Cloche | ['Datassette'] ·new | `5X6ng9tpM3U2VWccbdZWld` |
| 113.85 | 118939 | 0.45 | 0.17 | 2m48 | Showgirl | ['Kendall'] ·new | `57QAX2HdZOr9FyJ1YSaP5f` |
| 114.01 | 397202 | 0.44 | 0.68 | 6m28 | Can't Get You Out Of My Head | ['Desire', 'Guy Gerber'] | `0M6U4A9fKr3uBecUnY4bsY` |
| 114.04 | 328696 | 0.64 | 0.37 | 2m36 | bianca | ['Gaston', 'the wine is ok'] ·new | `6220GDztdVktDOvs48Rw0d` |
| 114.03 | 279644 | 0.03 | 0.05 | 7m36 | The Ghost Has No Home | ['Cocteau Twins', 'Harold Budd'] ·new | `0rtfF7pfVYD5nvBQ1mPRsD` |
| 114.00 | 263728 | 0.67 | 0.24 | 3m27 | Afterglow | ['Nils Hoffmann'] | `4TIz60lWHqCYAHyYARLjTO` |
| 114.00 | 259070 | 0.62 | 0.20 | 6m13 | Lullaby | ['Hraach', 'Armen Miran', 'DJ Markarian'] | `1yh2q73zvTT1MofeKUik4K` |
| 114.44 | 322725 | 0.07 | 0.04 | 4m08 | Space 1 | ['Nala Sinephro'] ·new | `5xYR2G6YOEzX2X9asFUrOE` |
| 114.53 | 374848 | 0.11 | 0.09 | 4m59 | Into The West | ['Jamie Duffy', 'Patrick Dexter'] ·new | `2CLl554LL7Sy7foC7kJIfw` |
| 114.64 | 863428 | 0.95 | 0.67 | 4m08 | Not Afraid | ['Eminem'] ·new | `7Ie9W94M7OjPoZVV216Xus` |
| 114.64 | 309073 | 0.91 | 0.93 | 4m39 | Obsessed | ['Kaitlyn Aurelia Smith'] ·new | `36OVXxK2GrImDb4Q88hEun` |
| 114.97 | 452239 | 0.47 | 0.04 | 3m37 | Burn | ['Juice WRLD'] ·new | `1X8E4vVoOM3BpSQlEDSjjM` |
| 115.01 | 223963 | 0.48 | 0.16 | 6m29 | Sireli | ['Viken Arman'] | `3zB7v4Ym9QT6QkionWF1L2` |
| 114.97 | 149007 | 0.73 | 0.68 | 4m22 | Wondergan | ['Plaid'] ·new | `0z5sKnDYAGBm5DyZlr4wc1` |
| 115.01 | 119940 | 0.43 | 0.17 | 4m41 | Sha Matah | ['Satori'] | `0g4fvF62SnyKNsESuxDjYz` |
| 115.03 | 108248 | 0.59 | 0.35 | 2m47 | Make Love Tonight | ['Stereoclip'] | `3vDDXeAsSWOG4n4ardcpYI` |
| 115.00 | 40866 | 0.76 | 0.44 | 5m55 | Love Mythology | ['Henry Saiz'] | `6yCIPWZaRujeuQyTzAbs3I` |
| 115.00 | 37040 | 0.70 | 0.19 | 3m09 | Control - Afterhour Mix | ['Sames'] | `472HZyVf3JJIPzfImmO8If` |
| 115.00 | ? | 0.62 | 0.34 | 5m58 | Eternal Soul - Original Mix | ['Hraach'] | `4itZtZUPOT2WkXO6vpeYqD` |
| 115.13 | 839096 | 0.41 | 0.33 | 4m07 | Fire On Fire | ['Sam Smith'] ·new | `7t3Xdbufg7q2onVsR8RBdY` |
| 115.36 | 193538 | 0.15 | 0.17 | 7m32 | Distance | ['nthng'] ·new | `4ToxifdaXTKVEimXSWBIsk` |
| 115.86 | 380088 | 0.72 | 0.38 | 2m39 | Fascination | ['Gaston'] ·new | `47WewSqip6G4BSSi8V8O8N` |
| 116.00 | 497650 | 0.68 | 0.63 | 3m40 | LETAL | ['Peso Pluma', 'Junior H', 'Gael Valenzuela'] ·new | `4TPmu6ABGoRkb0UIwc177k` |
| 116.01 | 331494 | 0.63 | 0.23 | 6m56 | Aldebaran - Original | ['Hraach', 'Armen Miran'] | `6T6prTkN0PgnGPdW7lZ7Jv` |
| 115.97 | 315073 | 0.74 | 0.57 | 2m37 | There Is No Time | ['Gaston'] ·new | `6XqCoKJDqJjlVuThWcnVYx` |
| 116.01 | 252847 | 0.36 | 0.59 | 7m51 | Bad Looking Trouble (Hraach Remix) | ['Hraach', 'Satori', 'Horrevorts'] | `0Jap1Zts5JUVTMNCbBbNOQ` |
| 116.00 | 137935 | 0.83 | 0.63 | 7m48 | Volpi Polari | ['Skatebård', 'Lauer'] | `4RVhp9KUMiu9OwvHk5g3bf` |
| 116.02 | 103930 | 0.27 | 0.11 | 6m13 | Lumina | ['Loscil'] ·new | `0Jz2bcpl0lpLfASL2mrUTx` |
| 116.01 | ? | 0.69 | 0.29 | 7m14 | Silver Cord | ['Hraach'] | `0HbSrhvUNoesTOyNUdqyUN` |
| 115.99 | ? | 0.73 | 0.80 | 4m51 | Give Me Light - Marten Lou Remix | ['Marten Lou', 'Marti West'] | `48xvuZEbdClrwgvHI89fzl` |
| 116.05 | 280307 | 0.05 | 0.20 | 1m56 | have you ever loved somebody so much | ['acronym.', 'golden dust'] ·new | `64clR8xPCIOCWTHBYqfLL6` |
| 116.26 | 827186 | 0.50 | 0.11 | 3m26 | Against All Odds (Take a Look at Me Now) - 2016 Remaster | ['Phil Collins'] ·new | `63CHa6rmamv9OsehkRD8oz` |
| 116.99 | 311741 | 0.71 | 0.81 | 2m21 | Холодный подонок | ['NEEL'] ·new | `675g8OrT6xpBv2Bl64c054` |
| 117.01 | 267709 | 0.49 | 0.58 | 7m11 | Can't Stop | ['Eagles & Butterflies', 'Coloray'] | `3M9rcIxTMj35qPyqtNeLe5` |
| 117.00 | 206489 | 0.59 | 0.49 | 7m14 | Agatha - Original | ['DAVID AUGUST', 'DAVID AUGUST'] ·new | `22QqdID63vXQ8rqT4TKwSy` |
| 116.98 | 164187 | 0.76 | 0.26 | 9m54 | Enough to Believe - Eagles & Butterflies Remix | ['Bob Moses', 'Eagles & Butterflies'] | `5EU8zef0iJH3xc39SbynXc` |
| 116.99 | 159531 | 0.84 | 0.35 | 3m05 | Trap [Feat. Lil Baby] | ['Lil Baby', 'SAINt JHN'] ·new | `46KjZQkVOB5rvzSCGKJrIO` |
| 117.03 | 117112 | 0.90 | 0.47 | 6m42 | Can't Stop - Gerd Janson Trax Shop Remix | ['Eagles & Butterflies', 'Gerd Janson', 'Coloray'] | `3EfhXcO2t5tMHxxNPN64b5` |
| 117.01 | 91556 | 0.54 | 0.17 | 5m22 | Vocales | ['Baril'] | `0HEsOTp9hayqqu6gTYPuch` |
| 116.98 | ? | 0.90 | 0.04 | 6m47 | Winter Sleep - Kalipo Remix | ['Kalipo', 'Bongbeck'] | `3xRq390DqqvBWS7WLvD29U` |
| 117.21 | 149776 | 0.04 | 0.10 | 3m28 | Conversation 9 Part II | ['Ryuichi Sakamoto', 'alva noto'] ·new | `2wUNlEQ7TZiDL0gRJmva3w` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0IqkWXCRcAAyZm0GsijtEA` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0nIbSZ4o2L2gtwWtKwmnZP` |
| 117.97 | 513087 | 0.69 | 0.77 | 2m06 | LOCA LOCA | ['RUSSI', 'Palm Monkey'] ·new | `40BiHLp1GLzVwa48xbGQn3` |
| 118.00 | 392339 | 0.91 | 0.04 | 9m56 | High Seas | ['Sainte Vie'] | `3vIN77NsPlbqUOYC0DZBvo` |
| 118.00 | 355997 | 0.26 | 0.05 | 3m02 | The Big Ship - 2004 Remaster | ['Brian Eno'] ·new | `2d9KBVxb6bUfVCjjv1JAVe` |
| 118.01 | 349415 | 0.90 | 0.45 | 4m53 | Naboo - Dorothys Fortress Remix | ['Hot Since 82', 'Miss Kittin', 'Dorothys Fortress'] ·new | `3bmWxCjl9dTRLyW9mRwLvB` |
| 118.00 | 306667 | 0.56 | 0.53 | 7m41 | Love Rehab | ['Chaim', 'Meital De Razon'] | `0QqexX8RENBLirZ8W1qMvY` |
| 118.01 | 303800 | 0.63 | 0.17 | 2m32 | YOU ARE MY SUNSHINE | ['RUSSI', 'Palm Monkey'] ·new | `7BnCxiZrvSeEtO4MvmV6Fp` |
| 118.00 | 285650 | 0.59 | 0.82 | 6m41 | Love's Got Me High - Marc Romboy's Systematic Soul Mix | ['Terrence Parker', 'Marc Romboy'] ·new | `6khiPXapuKJt8npyZXhL0Q` |
| 118.00 | 275208 | 0.89 | 0.10 | 8m39 | Whale | ['Sainte Vie'] | `0uC2thGlkxN9ley6Fz0U3X` |
| 118.00 | 221277 | 0.42 | 0.24 | 6m09 | Pink & Orange Sky | ['Satori', 'Miou Amadée'] | `45ueaBF3PKVpDI4h04r4yk` |
| 118.00 | 157760 | 0.84 | 0.89 | 7m46 | Feeling You (Henrik Schwarz Remix) | ['Stevie Wonder', 'Henrik Schwarz', 'Omar'] | `6qIx6ftFMgnGeW5kyUWd33` |
| 117.99 | 93357 | 0.73 | 0.64 | 6m01 | Tiyami | ['Satori', 'Laska'] | `12tfRcDDjbZs8xrXrVpdjF` |
| 118.00 | 72867 | 0.52 | 0.40 | 6m51 | The Akashic Records | ['YokoO', 'Retza'] | `0dEltPN4zAHEKiARt0gdMC` |
| 118.00 | ? | 0.81 | 0.23 | 6m15 | Tutan Jamon - Chaim & Ozart Remix | ['Local Suicide', 'Franz Matthews', 'Chaim', 'Ozart'] | `2wXf4D7LOsvqNe66HrlqHv` |
| 117.97 | ? | 0.07 | 0.07 | 7m27 | Rabbit Hole - Beatless Intro & Stripped Out Edit | ['YokoO', 'Seabourne'] | `4zNacwPzDKNP8X8JEHYdeQ` |
| 118.05 | 416677 | 0.33 | 0.24 | 3m40 | Growing Pains | ['Kyndal Inskeep'] ·new | `4huSqh7wFcvybv8vRWmfMf` |
| 118.30 | 291470 | 0.56 | 0.79 | 5m02 | Dreamin' | ['Jimi Jules'] | `6RrixEwJ0mbEEI03y95iLu` |
| 118.57 | 239568 | 0.36 | 0.41 | 1m26 | Nolove - Mixed | ['Etapp Kyle'] ·new | `6665u8w18S6NUzSMq635Sw` |
| 118.94 | 206933 | 0.48 | 0.04 | 12m15 | Starlight - Deepchord Mix | ['Model 500'] ·new | `6DibpXSjbTwBYNY0i7oG1h` |
| 119.03 | 435494 | 0.69 | 0.80 | 3m53 | All This Love | ['Bibio', 'Alan Braxe', 'Braxe + Falcon', 'DJ Falcon'] ·new | `6Pq4GUlLHeEvtxDE7QJLPE` |
| 119.00 | 332136 | 0.69 | 0.94 | 3m07 | My City's On Fire | ['Jimi Jules'] | `4naKJYQsRnQcBvYcgAGivQ` |
| 119.01 | 303437 | 0.52 | 0.84 | 6m19 | Der Tanz Der Gluehwuermchen | ['Dominik Eulberg'] | `4bHF9OLrhq26zhCjQfQkqG` |
| 119.01 | 226619 | 0.61 | 0.56 | 6m00 | Claire | ['Guy Gerber', 'Clarian', 'Guy Gerber', 'Clarian'] | `3TMk1r1E9iz60vvsRXtNU2` |
| 118.97 | 226297 | 0.26 | 0.03 | 6m29 | Motoc | ['Loscil'] ·new | `7j4cdrK7lj8V9jRa9fc41w` |
| 119.02 | 139243 | 0.81 | 0.19 | 4m35 | Birdsong - Eagles & Butterflies Remix | ['Claptone', 'Zola Blood', 'Eagles & Butterflies'] | `1p12NpCtqLKHZYhD4iXC3E` |
| 119.19 | 93632 | 0.41 | 0.25 | 4m26 | Swnerve | ['Cid Rim', 'Petite Noir'] ·new | `5YQUg6ziiXUFstP8jjOUZz` |
| 119.26 | 47033 | 0.50 | 0.77 | 3m14 | Algorithm | ['Elecktroids'] ·new | `4D1BWghoVcSd7XiCQwGYqE` |
| 119.94 | 337092 | 0.79 | 0.50 | 4m47 | Baby Run | ['Jimi Jules'] | `44COSTXHkxPVGfeyA038Qq` |
| 119.98 | 662036 | 0.13 | 0.07 | 2m38 | Kids | ['Kyle Dixon & Michael Stein'] ·new | `68gzf3AleOyt4NlKwpV0MY` |
| 119.97 | 626795 | 0.77 | 0.63 | 2m36 | Numb | ['Marshmello', 'Khalid'] ·new | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.02 | 623218 | 0.56 | 0.36 | 4m49 | Spanish Guitar | ['Toni Braxton'] ·new | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.03 | 547884 | 0.85 | 0.38 | 3m16 | Wherever You Are | ['Nitefreak', 'Vidojean X Oliver Loenn'] ·new | `4FspiRiJy5dtV2jaqsBMS5` |
| 120.00 | 440777 | 0.83 | 0.58 | 4m28 | Out of Touch - Avangart Tabldot Remix | ['Daryl Hall & John Oates', 'Avangart Tabldot'] | `7kLcweCtDiEDN52QEEAmrw` |
| 120.02 | 433238 | 0.89 | 0.23 | 3m50 | Believe | ['Super Flu'] | `5JIC3AqDuyFtva4oExpNcx` |
| 120.03 | 425191 | 0.77 | 0.51 | 3m33 | Back To Life | ['Adriatique', 'Jaimes', 'Samm (BE)'] ·new | `1FA0Adwe8FnRNpja1KYyT5` |
| 120.00 | 379744 | 0.85 | 0.62 | 6m13 | Just | ['Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep'] ·new | `4B0WODHjg8JEi1gLCAh12E` |
| 119.98 | 307750 | 0.81 | 0.63 | 5m54 | Sometimes | ['Monkey Safari', 'DJ Island'] | `7vApqfnpLqrKeR6VISh0wH` |
| 120.00 | 292349 | 0.81 | 0.27 | 8m52 | Goldene Acht | ['Dominik Eulberg'] | `6XGGVqdwaMUL6ck7WmdOV5` |
| 119.99 | 275591 | 0.72 | 0.04 | 8m38 | Purpurreiher | ['Dominik Eulberg'] | `0aNEWht4v7T61S8uREhERE` |
| 120.00 | 247178 | 0.88 | 0.06 | 10m05 | Children With No Name | ['Khen', 'Guy Mantzur', 'kamila'] | `2F6cwbTmQpI8Vho1ZGbbCh` |
| 120.00 | 247178 | 0.88 | 0.06 | 10m05 | Children With No Name | ['Khen', 'Guy Mantzur', 'kamila'] | `3f7ca4FIjhyuZDPQQ6mLIZ` |
| 120.00 | 226113 | 0.93 | 0.12 | 8m40 | Small Alarms | ['Guy J'] | `0lV0amQfQSWnERJKhmkxIa` |
| 119.99 | 218848 | 0.82 | 0.43 | 3m19 | Desire | ['Adriatique', 'Marino Canal'] | `4RK3K3tMjzyLbszKzqyAsi` |
| 120.01 | 195521 | 0.71 | 0.76 | 6m56 | Delirio | ['Hraach'] | `7viD5dkEm7eaeGuvi4ZWBv` |
| 120.00 | 183902 | 0.82 | 0.90 | 3m12 | A Different Frame | ['Echonomist', 'Alexandros Miaris'] | `0pk4GJ9REs9fRFlUweWVgs` |
| 120.02 | 178064 | 0.56 | 0.54 | 4m22 | Walls | ['Monkey Safari'] | `1lftkpNYXFdB5R04LfXsL3` |
| 120.00 | 166204 | 0.59 | 0.84 | 7m37 | Ciquita - Ransom Note Edit | ['Bawrut'] | `1KPGvULUdEJyuVNrsm7Izg` |
| 119.97 | 148470 | 0.60 | 0.64 | 5m26 | Mein Glück | ['Kalipo'] | `4VAdq9M22v99JHIXNv8TZ6` |
| 120.00 | 145092 | 0.85 | 0.35 | 3m08 | Those Words | ['Xinobi', 'Adana Twins', 'FRISO'] | `3gviotIG0pkbYqBC7l1ZGf` |
| 119.97 | 137333 | 0.92 | 0.77 | 3m54 | My Magic Number - Lauer Remix - Edit | ['Daddy Squad', 'Lauer', 'Dita Von Teese'] | `2BRJrNoSPeKwVrrwWdxlkL` |
| 120.01 | 116139 | 0.88 | 0.52 | 3m15 | Sweat Drip | ['Avangart Tabldot'] | `7spOWFsvDJITKHB0AuCd7Z` |
| 120.00 | 114991 | 0.79 | 0.09 | 8m16 | Flores - Meera (NO) Remix | ['Emanuel Satie', 'Maga', 'meera'] | `7hJdfNjNHfzXMEmO5PIObo` |
| 120.00 | 110243 | 0.81 | 0.73 | 7m15 | More Cowbell - Jimpster Remix | ['Bawrut', 'Jimpster'] | `2j1Q2bi7C9BWkO6y3GfSFJ` |
| 120.00 | 105988 | 0.93 | 0.09 | 4m06 | Sense | ['Baril'] | `6S9fwblHAkALIrnlqOn5kh` |
| 119.99 | 104052 | 0.78 | 0.36 | 7m29 | The Trip | ['Eagles & Butterflies'] | `31zTeINz22W9ttYsWqnng1` |
| 119.99 | 89379 | 0.88 | 0.09 | 8m36 | Tremolo Man | ['Guy Mantzur'] | `5bOadGJ9qNGeeEReqtDfKH` |
| 120.00 | 89212 | 0.61 | 0.03 | 6m22 | Reach | ['Marino Canal', "David O'Dowda"] | `2jcUY91lEoh1eYA2jDGJw4` |
| 120.02 | 89125 | 0.96 | 0.68 | 3m38 | Closer To You | ['Sébastien Léger', 'Roy Rosenfeld', 'Lost Miracle'] | `3WHDzLmx5Nndrh9mHvx1gQ` |
| 119.99 | 88462 | 0.49 | 0.12 | 5m14 | My God, You Never Loved Me | ['Avangart Tabldot'] | `3KSQ7Qu7094gKAJayYciII` |
| 120.02 | 74661 | 0.42 | 0.48 | 6m48 | Love | ['Richard Judge', 'Eagles & Butterflies'] | `54gRc762s28jxDX4x0ulZA` |
| 120.01 | 73849 | 0.49 | 0.34 | 6m27 | Der Abend Birgt Keine Ruh | ['WhoMadeWho', 'Perel'] | `1l32kez2302xH4qgnpBHpQ` |
| 120.01 | 69889 | 0.81 | 0.21 | 4m04 | Is This Love | ['Roy Rosenfeld', 'Lost Miracle'] | `2LABRbNpQWBpzG9frhJEOG` |
| 120.00 | 62496 | 0.74 | 0.45 | 5m54 | Monkey Mind | ['Hraach'] | `1MxeXqqsCYq6wnWHEriBGn` |
| 120.01 | 52886 | 0.68 | 0.47 | 7m35 | Fall Away | ['Nicolas Rada', 'Armen Miran'] | `053Ewopea6DgRM2EB1PLEs` |
| 120.00 | 41320 | 0.94 | 0.49 | 6m32 | Nimbus | ['Adana Twins'] | `1clTJy6A3bjlCsdy1FxkfP` |
| 119.96 | 37442 | 0.58 | 0.85 | 7m20 | Keep Me In My Plane; Hunt You Down - Dj Koze Hudson River Dub | ['WhoMadeWho', 'Claro Intelecto'] | `2fz6IvZFthjSM8UHngUF3Y` |
| 120.01 | 33522 | 0.90 | 0.10 | 4m00 | Hello | ['Roy Rosenfeld'] | `2kvYfDwJvFbfAGJyOT1tt5` |
| 120.02 | ? | 0.77 | 0.05 | 5m30 | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| 120.00 | ? | 0.83 | 0.60 | 8m33 | Wish You Were - Guy Mantzur Remix | ['Black Coffee', 'Msaki', 'Guy Mantzur'] | `6UrmBbjUITM6pSFsKNj0f8` |
| 120.02 | ? | 0.81 | 0.06 | 3m26 | Put All Your Faith In Me - Tensnake Remix | ['Tensnake', 'Henrik Schwarz', 'Richard Judge'] | `4x0JmMnNWwdF01latFGxJe` |
| 120.00 | ? | 0.80 | 0.28 | 4m00 | Nawa - Nils Hoffmann Remix | ['Nils Hoffmann', 'Thylacine'] | `1LTXj4yruyQj9x7G2ZsJnY` |
| 120.01 | ? | 0.68 | 0.18 | 11m51 | Bad Love (Eagles & Butterflies Remix) | ['RY X', 'Eagles & Butterflies'] | `6Ags4Ckg8RmY9D8gNSMJ5o` |
| 120.53 | 110807 | 0.77 | 0.82 | 2m26 | False Consciousness - Mixed | ['Fantastic Man'] | `0T3sO67401wX8LCvykGrBk` |
| 121.04 | 429389 | 0.75 | 0.38 | 4m50 | Safe | ['Monkey Safari'] | `4PKp0KbO2W70oAXc43O3RG` |
| 121.00 | 373450 | 0.74 | 0.30 | 3m48 | Hide U | ['Marten Lou', 'Kosheen', 'Isidoros'] | `4V5CI7i0zZJxXUgwzfjuDI` |
| 121.01 | 349415 | 0.95 | 0.92 | 5m13 | Naboo | ['Hot Since 82', 'Miss Kittin'] ·new | `4USLGNbRll2M1H9WFuNF6M` |
| 121.00 | 291673 | 0.90 | 0.40 | 9m19 | Son of Sun | ['Sébastien Léger'] ·new | `5PCboIae5YKw20tANozE2f` |
| 120.98 | 242272 | 0.30 | 0.17 | 11m23 | Blue Ba-Ya | ['Jon Hassell'] ·new | `5dStEB8lv0IYravjnzfMWS` |
| 121.01 | 230631 | 0.29 | 0.18 | 5m54 | Buteo | ['Recondite'] | `2j9LkYpcExkrmmfHKzVOGy` |
| 121.03 | 201199 | 0.76 | 0.48 | 4m09 | Never Alone (ft. Dix_On The Phone) | ['Jimi Jules', 'Dixon'] | `3nvbuSK7WPDwpyXNAv5sYO` |
| 121.00 | 189220 | 0.89 | 0.11 | 5m15 | Riga | ['Super Flu', 'Marc Werner'] | `4J0gDIw2chzeWkzkOZphHX` |
| 121.00 | 159276 | 0.48 | 0.11 | 10m03 | Asayita 1 | ['Abdulla Rashim'] ·new | `0IYy3TIqrYvzjOoow5rZEV` |
| 121.02 | 157931 | 0.40 | 0.65 | 7m59 | Oneness - Live Take | ['YokoO'] | `6ytD5JCiKqs1v9dtBqmfUT` |
| 121.00 | 134112 | 0.89 | 0.39 | 9m32 | Redemtion | ['Kamilo Sanclemente', 'Giovanny Aparicio'] | `3YBIGUYAa1WlNzosBjMmp0` |
| 120.99 | 117027 | 0.94 | 0.11 | 4m31 | Nana | ['Roy Rosenfeld'] | `6mL7QPwNJg6INkpY0ksRcM` |
| 121.01 | 68128 | 0.62 | 0.40 | 7m48 | Cumulonimbus | ['Nicolas Rada'] | `5sFx6SyVsHpumNO83hqDvX` |
| 121.00 | 64671 | 0.89 | 0.49 | 9m19 | Temporary Sanity - Cornucopia Remix | ['Guy Mantzur', 'Sahar Z', 'Cornucopia'] | `4GQfFRqC61oocbjfLy84bN` |
| 121.00 | 33814 | 0.96 | 0.77 | 8m52 | 1234 | ['Bawrut'] | `6QuUJdiUXulD2Toxd9Aygk` |
| 121.01 | 31390 | 0.86 | 0.69 | 6m29 | Sweet Ease | ['Matthias Meyer', 'Budakid'] | `5y4ZwMULVqETold1f1g3sM` |
| 121.02 | 15253 | 0.80 | 0.52 | 7m33 | Condor | ['Nicolas Rada'] | `2qB80F2LIFCj7cJhV94xsY` |
| 121.00 | 2631 | 0.71 | 0.42 | 7m08 | Amethyst - Deepness Remix | ['Kamilo Sanclemente', 'Deepness'] | `7e12lmQyOvHsBlcGFYaEK6` |
| 121.00 | ? | 0.49 | 0.10 | 8m19 | Ordinary - Lake People's Circle Motive Remix | ['Kollektiv Turmstrasse'] | `5esTnUp3cLgKsU2Etci2Ao` |
| 121.10 | 212051 | 0.04 | 0.06 | 2m36 | The way her hair falls | ['Grouper'] ·new | `0uwDgbSX1wIBVMSv4yHUKN` |
| 121.33 | 168443 | 0.24 | 0.73 | 2m41 | Cubist Camouflage | ['Huerco S.'] ·new | `1f3kmsZ8nFWtAsAWsubF5c` |
| 121.30 | 136381 | 0.40 | 0.38 | 6m00 | Oblivion | ['Mano Le Tough', 'WhoMadeWho'] | `2hM018N10PBVAfWKOnKY6K` |
| 121.66 | 281706 | 0.65 | 0.76 | 3m54 | Glorious Game | ['KIRBY', 'Black Thought', 'El Michels Affair'] ·new | `1EbvT0QXJmpAFCv8uoR8qT` |
| 121.98 | 478587 | 0.65 | 0.05 | 5m37 | Surrender (feat. Curtis Harding) | ['RÜFÜS DU SOL', 'Curtis Harding'] | `1qX3kSjUNJkUlVSPDXGGP1` |
| 122.00 | 419724 | 0.83 | 0.04 | 4m37 | Disappear Again | ['Jan Blomqvist', 'Beobê'] ·new | `4oPSYpWsIeoE63CCIC9Jul` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] ·new | `4YlPfwx8aqehj7eSAhtS23` |
| 122.02 | 283230 | 0.67 | 0.46 | 4m27 | Our Broken Mind Embassy | ['Jan Blomqvist'] ·new | `6Oj89UHfmYp9yR4t0t1q8F` |
| 121.99 | 267216 | 0.78 | 0.54 | 6m38 | Leave Me | ['Guy Gerber'] | `0BuxyBvuePBGL88XiEXFX7` |
| 122.03 | 264990 | 0.62 | 0.22 | 5m09 | The Only One - Radio Edit | ['Bedouin', 'Karl Williams', 'Luch'] | `3eEdbkAYt1mYKDoHYzc4Ig` |
| 122.00 | 250223 | 0.47 | 0.71 | 8m00 | Monday | ['Fur Coat'] | `6ExtMXCUpv2xc8XyqKsbW8` |
| 122.00 | 232612 | 0.89 | 0.20 | 4m54 | Human Rights | ['Jimi Jules'] | `4VEzfo8GKXvW1f5oviqM1c` |
| 121.99 | 231492 | 0.86 | 0.71 | 3m01 | Boom | ['Baltra'] | `28OL1J1hQcsSk6vNGZGIuo` |
| 121.99 | 218351 | 0.79 | 0.31 | 3m37 | Where Are U Now | ['Super Flu'] | `2MLxSmPF5KRXpmPe1SRVoX` |
| 122.00 | 192540 | 0.96 | 0.04 | 8m32 | Worlds Apart | ['Guy J'] | `3mtiGwAl0rFEaxTuA8EEd8` |
| 122.01 | 147341 | 0.88 | 0.10 | 4m01 | Nibbana - Volen Sentir's Pink Sky Retouch | ['PROFF', 'Volen Sentir'] | `2g1kcSv6wz70zl7lhWpJzx` |
| 121.99 | 146609 | 0.88 | 0.14 | 8m07 | Heart | ['Sainte Vie'] | `29JC6lfjNNF3nZI80ooAXb` |
| 122.00 | 142158 | 0.82 | 0.62 | 7m56 | Inkel Jet 880 | ['Lauer'] | `0zEYlOFB50kDHnCBKo5Miv` |
| 122.00 | 136222 | 0.86 | 0.06 | 7m54 | Alive Again | ['Guy J'] | `2R5eXInJs150NlbnW8kEo8` |
| 122.01 | 117434 | 0.70 | 0.72 | 6m40 | Labyrinth - Club Mix | ['Tuff City Kids', 'Gerd Janson', 'Lauer', 'Annie'] | `2yAvXEwpz2p5nqk4sPla0l` |
| 122.01 | 116203 | 0.86 | 0.17 | 7m38 | Nothing Lasts | ['Guy Mantzur', 'Khen'] | `26a6ECnX9wEaLgHoUFdfWe` |
| 122.01 | 95458 | 0.63 | 0.53 | 6m36 | Tears Drop | ['Baltra'] | `7eCimJGL6bdTonzItE9xLQ` |
| 121.99 | 87347 | 0.89 | 0.17 | 6m20 | Madre Noche - Mariano Mellino Remix | ['Henry Saiz', 'Mariano Mellino'] | `5gAWrtAMj4SGiu5eLJyTLd` |
| 122.00 | 74157 | 0.45 | 0.18 | 6m08 | Uvanet | ['Chris Avantgarde', 'Recondite'] | `6VgC7VWTfOJauZRjkwA6ZU` |
| 121.99 | 73956 | 0.97 | 0.59 | 7m10 | Mantura | ['Kamilo Sanclemente', 'Juan Pablo Torrez'] | `48Rms9KgpajCJHR1ffmyxs` |
| 122.01 | 72361 | 0.63 | 0.22 | 6m00 | I'll Take That Back | ['Avangart Tabldot', 'Yet More'] | `38CcKXqgvCECLdfpbyHOHW` |
| 121.97 | 64893 | 0.65 | 0.41 | 6m06 | End Of The World | ['Jimi Jules'] | `52h4gBemygTJwwPfVcASsr` |
| 122.00 | 55144 | 0.63 | 0.36 | 8m31 | Pull | ['Nicolas Rada', 'Armen Miran'] | `57QlZU1KYXnoDNZLuvFK4e` |
| 122.02 | 50404 | 0.56 | 0.79 | 5m47 | Rebel - Club Mix | ['Eagles & Butterflies', 'Shey Baba'] | `2At9Hs0JkmKrf8ocRPAnH1` |
| 122.00 | 41855 | 0.78 | 0.63 | 7m23 | My Golden Cage - Kasper Koman 4AM remix | ['Guy Mantzur', 'Khen', 'Kasper Koman'] | `0QlJMVYmzrsmQoFckmDfjM` |
| 122.00 | 39166 | 0.87 | 0.50 | 7m38 | New Life | ['Roy Rosenfeld'] | `0Dj7vd3MoRqvWIVm0y7UG8` |
| 122.00 | 31062 | 0.71 | 0.18 | 8m10 | Honest | ['Kamilo Sanclemente'] | `3U7uR1jCwIdzDa1o4Z0oPY` |
| 122.01 | 27082 | 0.81 | 0.24 | 8m30 | Crossroads | ['Fahlberg'] | `4D1JVNCyVW6XoClwDobl50` |
| 121.99 | 26679 | 0.45 | 0.46 | 6m03 | Buried Lakes | ['Fur Coat', 'Julian Wassermann'] | `2xxgOj48O3qC4Aw8Xgr5fG` |
| 122.01 | 24974 | 0.75 | 0.77 | 7m24 | Mystica | ['Guy Mantzur', 'Tamir Regev'] | `0Xl4gBpUy55JeBpq26tnoc` |
| 121.99 | 14273 | 0.86 | 0.29 | 7m12 | You Belong To No-One - Massimiliano Pagliara Remix | ['WhoMadeWho', 'Massimiliano Pagliara'] | `6nGLyyCOCW1g8vI8r3syTq` |
| 122.00 | 8857 | 0.78 | 0.53 | 7m36 | The Choice - Bawrut Remix | ["Catz 'n Dogz", 'Bawrut'] | `7vnK1xv1hthlKm87lncZPi` |
| 121.99 | ? | 0.85 | 0.28 | 7m23 | Free You - Super Flu Remix | ["Stereo MC's", 'Super Flu', 'Moscoman', 'Kadosh (IL)'] | `0Yq1ytP1gWashCLP5bLgyH` |
| 122.00 | ? | 0.37 | 0.42 | 7m59 | Reignite the Flame | ['YokoO', 'Kate Austin'] | `2PzFQiWv8YuqX19x5y42Qa` |
| 122.00 | ? | 0.27 | 0.08 | 6m57 | Nefelibata feat. Seabourne - Original Mix | ['YokoO'] | `1XwJ8SJsPl4KNtkEOOaDg8` |
| 122.03 | ? | 0.62 | 0.79 | 7m29 | Think Twice - Henrik Schwarz Remix | ['Henrik Schwarz', 'The Detroit Experiment'] | `0wHRXXLsWPJLlJQZgv1s0W` |
| 122.01 | ? | 0.90 | 0.10 | 3m45 | Train to Toronto - Nick Warren & Nicolas Rada Remix | ['Nick Warren', 'Nicolas Rada', 'Modd'] | `7wnbkWjnVfmJe6vuDvJ1HR` |
| 121.99 | ? | 0.99 | 0.47 | 3m19 | Last Rhythm Vs. Galaxis - Nick Warren & Nicolas Rada Radio Edit | ['Last Rhythm', 'Nick Warren', 'Nicolas Rada', 'Martin Brodin'] | `4hi6JgetyXJ8HJ6DdQ2NO4` |
| 121.98 | ? | 0.88 | 0.90 | 8m06 | I Hear Voices - Lauer Remix | ['Lauer', 'Bawrut'] | `651bE4J9FKkVRW9xbhZo1c` |
| 121.99 | ? | 0.74 | 0.21 | 3m28 | Work - Super Flu Remix | ['Kevin McKay', 'Pupa Nas T', 'Denise Belfon', 'Super Flu'] | `0OHEgl26njhrxDYsy9AM4C` |
| 122.00 | ? | 0.61 | 0.42 | 6m29 | Lover - Jimi Jules Electro Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `229h5RHIeGz83Wq3TtC2dw` |
| 122.04 | ? | 0.47 | 0.74 | 4m12 | Lover - Jimi Jules Lo-Fi Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `5sbfNjEMrc7yzgKQUhDAgO` |
| 122.09 | 821012 | 0.95 | 0.58 | 4m40 | Born in the U.S.A. | ['Bruce Springsteen'] ·new | `0dOg1ySSI7NkpAe89Zo0b9` |
| 122.19 | 35454 | 0.79 | 0.10 | 3m09 | Jupiter - Kollektiv Turmstrasse Remix [Mixed] | ['Adana Twins', 'Kollektiv Turmstrasse'] | `7bHJ643aEH88ShBViy0v3e` |
| 122.46 | 349684 | 1.00 | 0.36 | 3m54 | Panophobia | ['The Agonist'] ·new | `15Z6TZ31FX5jiPimWX5LtC` |
| 122.99 | 537007 | 0.38 | 0.30 | 5m41 | Hypnotized | ['Oliver Koletzki', 'Fran'] ·new | `0V2GX0aukyZMt6nSMxfOJk` |
| 123.03 | 521836 | 0.81 | 0.73 | 3m58 | Trippy Yeah | ['Black Coffee', 'Jimi Jules'] | `1CM0kiqrtCSHClFjTccTOb` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] ·new | `5BfmbGA0K89froxm1kNBF1` |
| 122.97 | 467735 | 0.73 | 0.73 | 3m52 | High | ['Sir Sly'] ·new | `17aDyX39gb1iV1ZWvD1ffE` |
| 122.99 | 357926 | 0.79 | 0.22 | 3m26 | Late at Night | ['Mind Against', 'Anakim', 'HUMAN404'] ·new | `0I5kavrL6aUxqMVYdtrReQ` |
| 123.02 | 267204 | 0.51 | 0.31 | 9m22 | Ordinary - Live Version | ['Kollektiv Turmstrasse'] | `4f6JENKUGM3V51OUFfwe5f` |
| 123.00 | 224134 | 0.97 | 0.50 | 6m56 | Higher State Of Consciousness (Adana Twins Remix Two) | ['Josh Wink', 'Adana Twins'] | `5h1y0Ah4mwwCWTSSUbCQSP` |
| 122.98 | 220292 | 0.97 | 0.67 | 8m14 | Looking For You - Extended Mix | ['Kamilo Sanclemente', 'Mauro Aguirre'] | `1kWkQ61kJ4p7nBgiHentth` |
| 123.01 | 220128 | 0.51 | 0.49 | 8m14 | Together | ['CINTHIE'] | `7dyoyoetrANuq9z2KdknbD` |
| 123.00 | 210804 | 0.78 | 0.67 | 5m15 | Getaway - Henrik Schwarz Dub | ['Agoria', 'Henrik Schwarz'] | `1FP8vyefRRmWchnsrd9g3w` |
| 123.00 | 203666 | 0.70 | 0.44 | 7m56 | Relentless (feat. Jeppe Kjellberg) - Original Mix | ['Adana Twins', 'Jeppe Kjellberg'] | `3Hxf0dKJNKVArzOhaByqbJ` |
| 123.02 | 185433 | 0.43 | 0.60 | 7m54 | You & I (feat. Cari Golden) | ['Fur Coat', 'Cari Golden'] | `4KQuLyM6pogXMVtH1ruNUz` |
| 123.01 | 184697 | 0.75 | 0.50 | 8m52 | The Biggest Heart | ['Roy Rosenfeld'] | `2dRjN943r7OheWoXZwPprz` |
| 123.01 | 157601 | 0.79 | 0.47 | 4m17 | Relentless - Radio Edit | ['Adana Twins', 'Jeppe Kjellberg'] | `2x6LKi1fNxcccIBpJqyqx6` |
| 123.00 | 149118 | 0.90 | 0.29 | 8m12 | Cyclops - Volen Sentir & Izhevski Remix | ['Mathew Jonson', 'Quenum', 'Izhevski', 'Volen Sentir'] | `1KtsAL8BVJ29IN8CuSecxx` |
| 123.00 | 124024 | 0.93 | 0.56 | 7m03 | Trust | ['CINTHIE'] | `4I7lym13GzhKodtWXr1iNJ` |
| 123.00 | 116071 | 0.94 | 0.47 | 3m52 | U Wanna | ['Tim Engelhardt'] | `3L4hwHXh2LYb7e2xGAIs8b` |
| 123.00 | 106430 | 0.23 | 0.15 | 7m41 | Unfold | ['Marino Canal'] | `2ceAES8GVnawE9qylOXKsT` |
| 123.00 | 102128 | 0.97 | 0.51 | 7m35 | Shine Tomorrow | ['Guy Mantzur', 'Khen'] | `06HktHQN7PpGJubx1F6yKJ` |
| 122.99 | 91029 | 0.79 | 0.17 | 6m53 | The Pulse | ['Henry Saiz'] | `5CRQfrehCe9D1xmdOGWF0I` |
| 123.01 | 77583 | 0.71 | 0.61 | 6m46 | Fluminnese - Dub | ['Gorje Hewek', 'Lost Desert', 'Volen Sentir'] | `4rKjc7imRb8G7DWHuUcccH` |
| 122.99 | 73830 | 0.73 | 0.56 | 7m40 | Alone | ['Adana Twins'] | `3nZgoaaTq9Y79gsZsGoqEh` |
| 122.97 | 70495 | 0.97 | 0.65 | 7m50 | Inner Motion | ['Kamilo Sanclemente', 'Jossem'] | `3LbnsalYkpg8OcRKispLuH` |
| 123.03 | 67588 | 0.90 | 0.33 | 3m42 | Sun Will Rise - Edit | ['Marten Lou', 'Sasson (FR)'] | `0vS9fkI3eI1JYjR1JuffHE` |
| 123.00 | 62174 | 0.93 | 0.04 | 4m33 | Eternal Summer | ['Dosem'] | `7HIh7LJudJn8Jidbo7vtrW` |
| 122.99 | 55096 | 0.54 | 0.14 | 6m38 | Libra v9B | ['Baltra'] | `0KOgmHoxljZpdq9iTRXRBM` |
| 122.99 | 53702 | 0.71 | 0.51 | 3m26 | I Know | ['Adana Twins', 'Upercent'] | `75TCFoLDgCDSRRwIYaOWMd` |
| 122.99 | 50201 | 0.89 | 0.68 | 3m54 | Revenge (Saw Edit) - Reeperbahn Festival Collide | ['Dina Summer', 'Kalipo', 'Local Suicide'] | `4UbAvsLhdDLAu80Am38d68` |
| 123.01 | 39148 | 0.88 | 0.58 | 5m19 | Baby - Extended Mix | ['Baltra'] | `5ZpBbz1lZ8dYi7zO8PNsP6` |
| 123.00 | 38976 | 0.54 | 0.24 | 8m23 | Moonrise | ['Nicolas Rada'] | `2qvbCWmTZLjFrwbMxFaTR6` |
| 123.01 | 32347 | 0.81 | 0.47 | 6m48 | Do I Feel | ['Khen', 'Yotam Avni'] | `4TrJ26masmo5masTy8qWKe` |
| 123.02 | 30371 | 0.86 | 0.06 | 3m54 | DMT (Guy J Remix) - Mixed | ['Henry Saiz', 'Guy J'] | `3iIahiwxkq9zF9DuzK3U3k` |
| 123.02 | 26968 | 0.81 | 0.06 | 6m48 | Try | ['Adana Twins'] | `57A4FadRwIa41JsdGxh0w3` |
| 123.00 | 19238 | 0.86 | 0.04 | 8m59 | Daydreaming | ['Petar Dundov'] | `022KZlAkEhy7XNMWyXitAf` |
| 123.02 | 8280 | 0.68 | 0.49 | 3m37 | Too Far - Mixed | ['Jimi Jules'] | `1BEMvBP3q5zv97Mc39F6HU` |
| 122.99 | 6170 | 0.85 | 0.41 | 8m02 | Rumba | ['Bawrut'] | `4FEe7mAeqNdhAtlpZ1jo1R` |
| 123.01 | 1749 | 0.86 | 0.47 | 7m57 | Neon Orbiter | ['Petar Dundov'] | `0irmyzPikGYTDYCJcJEqri` |
| 123.00 | ? | 0.50 | 0.23 | 8m58 | Lapacha - Original Live Mix | ['Kollektiv Turmstrasse'] | `60SXh7HWwIy4ZeiQAE8tmK` |
| 123.01 | ? | 0.85 | 0.34 | 7m17 | Violet - Dot Br & Evokings Remix | ['PROFF', 'Evokings', 'Volen Sentir', 'DOT (BR)'] | `5maNR8nSHXYO39fSfyBVfU` |
| 123.02 | ? | 0.79 | 0.64 | 4m49 | Different - Album Edit | ['XIRA', 'Marsh', 'Volen Sentir'] | `6KCFEkP7dhw4xvrgXBuy3m` |
| 123.03 | ? | 0.90 | 0.07 | 4m10 | Ascension - Radio MIX | ['Marsh', 'Volen Sentir'] | `5OTWj9xWyluwTYjUe9fSZF` |
| 122.99 | ? | 0.88 | 0.45 | 4m52 | Zampha | ['Rodriguez Jr.'] | `2sSR0BsjLVhuTaxY9q56cI` |
| 122.99 | ? | 0.73 | 0.04 | 3m18 | Maelstrom (ABGT702) - Braxton Remix (Mixed) | ['Braxton', 'Dhumen'] | `2MKYsOZlfz0LcsaNWGxzSK` |
| 123.01 | ? | 0.73 | 0.19 | 8m59 | Letters (Capital) - Jeremy Olander Remix | ['Eekkoo', 'Sailor & I', 'Jeremy Olander'] | `2JZ5v61ewoKEi2csUbn9yd` |
| 123.03 | ? | 0.79 | 0.04 | 3m48 | Far Behind - Jeremy Olander Remix | ['Panama', 'Nils Hoffmann', 'Jeremy Olander'] | `59GHYFeuqYdp6KX8HAvEAi` |
| 123.02 | ? | 0.39 | 0.24 | 4m10 | Oblivion - Mixed | ['Mano Le Tough', 'WhoMadeWho'] | `0DNSRgikyprnWT9nRLhuU1` |
| 122.98 | ? | 0.53 | 0.34 | 8m39 | Not on a Map | ['Dominik Eulberg', 'Extrawelt'] | `5iRQdyNBnvPv2ypxwHyELf` |
| 123.06 | 705544 | 0.79 | 0.57 | 4m18 | Love Song | ['Sara Bareilles'] ·new | `4E6cwWJWZw2zWf7VFbH7wf` |
| 123.14 | 401105 | 0.12 | 0.04 | 4m54 | Space 2 | ['Nala Sinephro'] ·new | `3I6J7zLXCGDwqm0PaNKqWI` |
| 123.06 | 26745 | 0.37 | 0.04 | 3m43 | Hornissenjagd | ['Dominik Eulberg', 'Hannes Kretzer'] | `6UADfXAcWB0kvxATznFjlq` |
| 123.20 | ? | 0.76 | 0.06 | 3m38 | Maelstrom (ABGT701) - Braxton Remix (Mixed) | ['Braxton', 'Dhumen'] | `0nckZOvAxgG9pbAfFwXSUM` |
| 123.94 | 394712 | 0.90 | 0.57 | 2m58 | MEANT TO BE | ['glaive', 'Tiffany Day'] ·new | `7zJxlGeNQU0ABxIifFTStj` |
| 124.00 | 569093 | 0.90 | 0.62 | 3m02 | Lose My Mind | ['Jamie Jones', 'Constance Power'] ·new | `5cJZzpcqdwkUvD2f88wcgS` |
| 123.98 | 508159 | 0.91 | 0.12 | 5m00 | The Coup | ['MEUTE', 'Henrik Schwarz'] | `7mY1LR71yeCJWYcNGT5xMF` |
| 123.96 | 496447 | 0.71 | 0.51 | 3m49 | Both Of Us - Edit | ['Jayda G'] ·new | `75rGONmoi48LLYBFaGiYsv` |
| 124.01 | 469956 | 0.82 | 0.73 | 3m47 | Don't Waste My Time | ['Âme', 'Jens Kuross', 'Trikk'] | `2fczhPC8VXDGpDJDzesG3e` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| 124.03 | 438118 | 0.53 | 0.11 | 3m37 | More | ['Jan Blomqvist', 'Elena Pitoulis'] ·new | `7CuXB3Dr61IvDFEWfqG3sE` |
| 124.00 | 429389 | 0.72 | 0.60 | 8m22 | Safe | ['Monkey Safari'] | `7v2iUsHqHR1VNLODNUkTOz` |
| 124.00 | 342469 | 0.96 | 0.05 | 5m06 | Along Came Polly (Konstantin Sibold, ZAC, CARMEE Remix) | ['Konstantin Sibold', 'Rebūke', 'ZAC', 'CARMEE'] ·new | `5EkSIWWEX7zkFTtSO28vT7` |
| 123.98 | 333423 | 0.91 | 0.04 | 3m24 | Midnight Sun | ['Jan Blomqvist', 'Natascha Polké'] ·new | `5H5wa2EQJyOkR0ghHZDcNI` |
| 124.00 | 216550 | 0.92 | 0.52 | 7m37 | Hurricane | ['Sidney Charles'] | `1pY0xt2c2NCnkEYbuWQjUG` |
| 124.00 | 202927 | 0.89 | 0.91 | 3m27 | Change Is Gonna Come - Edit | ['Dennis Quin', 'Tony Sherman'] | `6lKuoSEyKaar3KsWvEalXE` |
| 124.00 | 201371 | 0.81 | 0.47 | 3m10 | Welcome To The People - Baltra Remix | ['JADED', 'Baltra'] | `3QRji4m3jZKoJHHDfYEvFf` |
| 124.02 | 190943 | 0.63 | 0.71 | 9m24 | Eye Nyam Nam 'A' Mensuro - Henrik Schwarz Blend | ['Ebo Taylor', 'Pat Thomas', 'Henrik Schwarz'] | `3mNtJ94LS5gTrclSCE9w9r` |
| 124.00 | 175635 | 0.97 | 0.38 | 3m29 | Set You Free | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie', 'Rosbeh'] | `7IPTiWKgw7SO5HWfodiCF6` |
| 123.99 | 175024 | 0.91 | 0.08 | 5m11 | Say It Right - Adana Twins Remix | ['Nelly Furtado', 'Adana Twins'] | `669L7X7c7gcJx134zqGrSE` |
| 124.00 | 156307 | 0.92 | 0.35 | 5m43 | Feeling It | ['Maga', 'Sean Doron', 'Tim Engelhardt'] | `1zz4GSOFhmxjkicfBFfsIG` |
| 123.97 | 150498 | 0.88 | 0.45 | 6m15 | Don't Mind - Extended Mix | ['Super Flu'] | `7p3pgdwvXi87U1mJKi5dF5` |
| 124.00 | 142679 | 0.94 | 0.36 | 7m45 | Hello Infinite - Kamilo Sanclemente Remix | ['Henry Saiz', 'Kamilo Sanclemente'] | `409j0jAf8cRR77PAmFS7zv` |
| 124.02 | 106822 | 0.85 | 0.04 | 7m14 | Celestial Realm | ['Lexer', 'Fur Coat'] | `4u0eIAaSdy6aiZVYwQT96m` |
| 123.99 | 104222 | 0.81 | 0.83 | 6m45 | Piano Heaven | ['CINTHIE'] | `3d9kTlmQovWE7sNxuNMxEI` |
| 124.01 | 86850 | 0.92 | 0.97 | 1m18 | Betwixt 2 | ['Kollektiv Turmstrasse'] | `7aw99EiqNsmBQzev2FJJQo` |
| 123.99 | 76189 | 0.74 | 0.07 | 6m13 | Nighthawk - Dosem Remix | ['Mat.Joe', 'Dosem'] | `5AOuy4P24oD7quMlBswsGF` |
| 124.03 | 74325 | 0.55 | 0.32 | 4m28 | Far Behind (feat. Panama) - [Mixed] | ['Nils Hoffmann', 'Panama'] | `39fzx6WsypoamyOeOr28Hr` |
| 123.98 | 65110 | 0.93 | 0.03 | 3m37 | No Tears | ['Tim Engelhardt', 'Andrea Oliva'] | `2luq1362FUJQ3oCKhmOuLR` |
| 124.00 | 55659 | 0.65 | 0.44 | 6m44 | Retro | ['Khen', 'Yotam Avni'] | `6cwFDG3zFru9eCZgqMLAx3` |
| 123.97 | 37474 | 0.95 | 0.62 | 3m30 | The Story Behind | ['Echonomist', 'OVEOUS'] | `4vGCn4GY1qhQFzREzW5mf3` |
| 124.01 | 35605 | 0.59 | 0.51 | 8m31 | One Day In May | ['Guy Gerber', 'Original'] | `4i0p472waZeUWYDlUZ2u6E` |
| 123.97 | 28736 | 0.64 | 0.21 | 4m46 | You Don't Hurt Me | ['Viken Arman'] | `5vZFFeR5TC8SNFicU0TPI8` |
| 123.98 | 27138 | 0.83 | 0.20 | 7m03 | Let's Play - Echonomist Remix | ['Argy', 'Echonomist'] | `0ZQi2tKUM38rX0JyOIHVkP` |
| 123.98 | 23479 | 0.77 | 0.11 | 4m01 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `7CiWEQNwE0h4RthPaTRgKO` |
| 123.98 | 23479 | 0.77 | 0.10 | 4m01 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `4MXqIElBvN9K6GK1GXJ7yj` |
| 124.01 | 22086 | 0.83 | 0.33 | 7m21 | Wake Me - Bawrut Remix | ['Adam Ten', 'Bawrut'] | `58R1XQRTU1DlBdcsuAdkvx` |
| 123.99 | ? | 0.92 | 0.17 | 3m42 | Hino - Andrea Oliva Remix | ['Maga', 'Emanuel Satie', 'Rosbeh', 'Andrea Oliva'] | `5ZacC5acQwi5kIDaOyh037` |
| 124.02 | ? | 0.89 | 0.33 | 7m31 | I Get Deep - Late Nite Tuff Guy Remix - Emanuel Satie Rework | ['Emanuel Satie', 'Roland Clark', 'DJ Le Roi', 'Late Nite Tuff Guy', 'Emanuel Satie', 'Roland Clark', 'DJ Le Roi', 'Late Nite Tuff Guy'] | `2KlceNytPzYWN0sjGwmi4Y` |
| 123.98 | ? | 0.90 | 0.37 | 6m29 | Tres - Fahlberg Remix | ['Fahlberg', 'Sainte Vie'] | `3bWGWA6EGpZKKfO10nTjxD` |
| 123.98 | ? | 0.79 | 0.37 | 6m53 | Loving You Like Always - Sainte Vie Remix | ['Tricky', 'NTO', 'Sainte Vie'] | `4wp5DGGbvBcalN7rq8Dn2d` |
| 124.00 | ? | 0.80 | 0.18 | 3m19 | Your Body - Tim Engelhardt Remix | ['Tim Engelhardt', 'Marten Lou'] | `7dEea1Hr6naBpyf8aE0Y6r` |
| 123.99 | ? | 0.89 | 0.34 | 3m08 | Phantasy - Edit | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie'] | `3GNe0wtYUutSqk0ZEue6l6` |
| 123.99 | ? | 0.82 | 0.11 | 5m08 | Respect Me - Rodriguez Jr. Remix | ['Rodriguez Jr.', 'Lazarusman', '8Kays'] | `3idzZymcIlk0Icn8zeq5pX` |
| 124.10 | 171919 | 0.92 | 0.86 | 3m18 | Night Wire | ['Kollektiv Turmstrasse'] | `2gbRYQwkLSu7I3lF08WoiZ` |
| 124.08 | 103637 | 0.95 | 0.93 | 5m43 | Night Wire - Extended Version | ['Kollektiv Turmstrasse'] | `73EfB5BrqsRctL4PO6uqKW` |
| 124.43 | 78193 | 0.94 | 0.33 | 2m21 | Up in Smoke - Mixed | ['Roza Terenzi'] | `1AMqNME2qf34IkwqZLifou` |
| 124.41 | ? | 0.65 | 0.31 | 5m28 | Injured Heaven - Hraach Remix - Mixed | ['Hraach', 'Doyeq'] | `5Q8vA0zrnJaShtvqdrT0CR` |
| 124.88 | ? | 0.63 | 0.55 | 8m24 | Kuar - Henrik Schwarz Remix | ['Henrik Schwarz', 'Emmanuel Jal'] | `70VmUkk5ytklDtSkSUVDxF` |
| 125.00 | 904635 | 0.74 | 0.13 | 4m07 | I Really Want to Stay at Your House | ['Rosa Walton', 'Hallie Coggins'] ·new | `7mykoq6R3BArsSpNDjFQTm` |
| 124.99 | 881873 | 0.40 | 0.94 | 2m00 | LUNCH | ['Billie Eilish'] ·new | `629DixmZGHc7ILtEntuiWE` |
| 125.02 | 737772 | 0.25 | 0.15 | 4m58 | BITTERSUITE | ['Billie Eilish'] ·new | `7DpUoxGSdlDHfqCYj0otzU` |
| 125.02 | 515750 | 0.61 | 0.07 | 3m36 | Gravity (feat. Laura Korinth) - Edit | ['Boris Brejcha', 'Laura Korinth'] ·new | `30WnQsvwFeYEd9k08vV7Dl` |
| 125.01 | 470654 | 0.93 | 0.27 | 3m47 | Whisper To Me | ['Jimi Jules', 'Modern Tales'] | `4fJj5d2sms5UUsFyvrNjwr` |
| 125.00 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] ·new | `4bJ7hDIjOucR0hGDEaVBOr` |
| 125.00 | 414616 | 0.63 | 0.40 | 7m35 | Ginger | ['Boris Brejcha'] ·new | `16lQpZjF3WfsPOo7tJJ8rF` |
| 124.98 | 349593 | 0.91 | 0.36 | 3m31 | Hotline - Edit | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie'] | `29U2ADbo8pVNOjsLw0ClDJ` |
| 124.99 | 323136 | 0.88 | 0.76 | 3m32 | Seeing & Believing | ['Chris Stussy'] | `0Ew1FsLRoWy3RX677AEYim` |
| 124.97 | 246936 | 0.81 | 0.04 | 4m11 | Lonely | ['Nils Hoffmann', 'Rae Morris'] | `1FTrDODUS6bWx3eSCWu1Ym` |
| 125.02 | 246866 | 0.83 | 0.32 | 3m36 | Jus Dance - Dennis Quin Remix | ['Mr. V', 'Dennis Quin'] | `1g6XdxKEGZZ7sqmnxWPpbu` |
| 125.00 | 205181 | 0.86 | 0.32 | 8m16 | Omen | ['Monkey Safari'] | `623tC04cAwTvmOfrrhsTO5` |
| 124.99 | 178625 | 0.79 | 0.51 | 6m02 | Everything I Say | ['CINTHIE'] | `1CfkMJc4zp8TzbcoSVKu1Z` |
| 124.99 | 160674 | 0.84 | 0.13 | 5m34 | AMA | ['Super Flu', 'Mar+Mer'] | `4aJo4L06xodly3Gam3MSoP` |
| 125.01 | 143644 | 0.78 | 0.69 | 4m49 | Amplify | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `20wRcpmj9kluNADFm7X1r7` |
| 125.01 | 139682 | 0.32 | 0.21 | 7m42 | Indigo Seat - Viken Arman Remix | ['Stavroz', 'Viken Arman'] | `0bOmdhkHHfYBiTjPaEexwR` |
| 124.97 | 102931 | 0.93 | 0.30 | 4m12 | Levitize | ['Dosem'] | `4zvvaeK1lKZ7m4iUE1E6i6` |
| 125.00 | 102017 | 0.76 | 0.58 | 7m33 | Mauro Picasso | ['Adana Twins', 'Phunkadelica'] | `6U88rsH1TuGp0ZJgV6wKFq` |
| 125.01 | 100991 | 0.73 | 0.77 | 7m42 | Through The Walls - JT Donaldson Remix | ['Prunk', 'JT Donaldson'] | `5V2PsPsLlm57WZNY9PUtCv` |
| 125.01 | 83433 | 0.97 | 0.07 | 3m39 | Tranced House | ['Dosem'] | `67pklsrPkjGQkCgcFV6gPg` |
| 124.99 | 65521 | 0.78 | 0.27 | 2m57 | Giro D'Italia - Johannes Albert Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7AGW2xJRpMKrQJ1t4ikzwx` |
| 124.99 | 53420 | 0.64 | 0.48 | 3m37 | Closer (Derrick Carter Remix) | ['Jaden Thompson', 'Derrick Carter'] | `4Y61q4pIGKqkpHgkNU5aAw` |
| 125.02 | 50765 | 0.60 | 0.04 | 7m45 | Hybrid Sounds | ['Yotam Avni', 'Tiefschwarz', 'Schwarz Avni'] | `73LEqnV0JnO1a41qxdkgn3` |
| 124.99 | 41907 | 0.82 | 0.04 | 3m39 | Morning Runner | ['Dosem'] | `3TzdAptrboz9BXmJrd1hKk` |
| 125.02 | 38401 | 0.62 | 0.18 | 6m26 | Jupiter Blues | ['Guy Gerber'] | `2UMVukG9i4xl1vwyprFF5b` |
| 124.99 | 38217 | 0.53 | 0.62 | 7m49 | What Is Dance | ['Bawrut'] | `75hXHlMd4DrSS3XL3eS3dY` |
| 125.00 | 31490 | 0.99 | 0.11 | 3m12 | Higher - Dosem Remix | ['Matt Fax', 'Dosem', 'Boxer'] | `0vNmFDDzRgH2xqs3FIo7bL` |
| 125.03 | 28750 | 0.50 | 0.24 | 6m47 | Just Another Day (feat. dOP & Greg Paulus) | ['Yotam Avni', 'dOP', 'Greg Paulus'] | `6uMHEPcwP1wKSucfD62grz` |
| 125.00 | 26345 | 0.68 | 0.30 | 5m30 | Giro D'Italia - Johannes Albert Extended Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7ed3BF50RHqXDCEGGbNdyx` |
| 125.01 | 19587 | 0.62 | 0.09 | 3m12 | Flash - Dosem Remix | ['My Friend', 'Dosem', 'Darla Jade'] | `1MVOC493IYDo0oUKelRCN2` |
| 124.95 | 16514 | 0.45 | 0.43 | 4m38 | Island Hopper (feat. Georg Levin) | ['Yotam Avni', 'Georg Levin'] | `0vBujj9O6f5ZYJbfWiqAoR` |
| 125.01 | 13749 | 0.73 | 0.23 | 7m51 | Regis is for Regisford | ['Yotam Avni'] | `71cwbIghqGfC88diqUYX0m` |
| 125.02 | 7909 | 0.44 | 0.06 | 1m57 | Schillerfalter | ['Dominik Eulberg', 'Hannes Kretzer'] | `01kwle1YKb32SsgoXZgsJ2` |
| 124.98 | 4041 | 0.79 | 0.47 | 6m46 | Simon - Bawrut Remix | ['Mishell', 'Bawrut'] | `5XlFHdMxeGEzODSfSHhqzv` |
| 125.03 | ? | 0.69 | 0.18 | 5m44 | Trains, Planes & Automobiles - Fideles Remix | ['Biesmans'] | `0wMSn5EBtXiNHrqwZtZR8c` |
| 125.00 | ? | 0.69 | 0.40 | 6m10 | Go Gangsta | ['Ale De Tuglie', 'VARX', 'DAYRO'] | `3FdqgbNEw2MUGesetge7L5` |
| 125.00 | ? | 0.64 | 0.33 | 8m59 | Bullet - Nick Warren & Nicolas Rada Remix | ['Fluke', 'Nick Warren', 'Nicolas Rada'] | `3XGUXbDGvn5c1kKngMa3nw` |
| 125.03 | ? | 0.72 | 0.12 | 3m29 | Hold Me Close | ['Elif (TR)', 'Fur Coat'] | `3VHBZMtsbyx8siEUQZjCn1` |
| 125.50 | 112745 | 0.87 | 0.03 | 6m05 | Tide | ['Recondite'] | `7oDiMDVGDBPc05gOxMUn1D` |
| 126.00 | 600991 | 0.90 | 0.59 | 4m06 | Verano En NY | ['Toman'] | `7DxrTNmUprBMQ0RV45xreb` |
| 126.02 | 530486 | 0.77 | 0.48 | 4m20 | Believe in yourself | ['CHRIS STASSY'] ·new | `4tRCKUkdpbcTvnFW57CX9C` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time - feat. Jules Buckley | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `4d2Gndzn9dnmUC8jIzI9d4` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time (feat. Jules Buckley) | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `0f69kmykZGERLzywXJQ983` |
| 126.05 | 423585 | 0.87 | 0.84 | 3m11 | Verano Azul | ['Juan Magán'] ·new | `5kFCvx7eXC6zNaJXQm3fM9` |
| 126.00 | 402154 | 0.41 | 0.12 | 7m18 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] ·new | `3YxirtiBfwkRpdkqlEosoL` |
| 125.99 | 314609 | 0.81 | 0.04 | 3m54 | Time (feat. Jules Buckley) - Edit | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `0fTyEzi3tnz8z6VwNs7Mpf` |
| 126.02 | 267216 | 0.88 | 0.64 | 3m46 | Leave Me - Darco Remix | ['Guy Gerber', 'darco'] | `4Uh2Fq0WMoHT6zoPX3vAeH` |
| 125.99 | 252023 | 0.72 | 0.56 | 3m05 | Keep It Simple | ['Prunk', 'Rona Ray'] | `5F8juskYm9VyRlQLXDaCqO` |
| 125.99 | 248408 | 0.56 | 0.81 | 6m48 | Humma Kavula | ['Harrison BDP'] | `2Bt82v1Dt14xoqz4Rt902F` |
| 126.00 | 198351 | 0.87 | 0.67 | 2m55 | A Gira (with Emanuel Satie, Maga, Sean Doron, Tim Engelhardt & Scenarios) - Remix | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie', 'Scenarios', 'unfazed'] | `77kExLr3RKN77SYcVEZZ14` |
| 126.00 | 193885 | 0.93 | 0.06 | 3m07 | Body To Body | ['Maga', 'Emanuel Satie'] | `4JS2cv7AXUUbHujLvN7YrC` |
| 126.01 | 138377 | 0.85 | 0.56 | 3m54 | Delano Nights | ['Fur Coat', 'Morab'] | `6ecjFzr7tdpwuryvAss5KO` |
| 126.00 | 117891 | 0.58 | 0.48 | 5m28 | Dauerlutscher | ['Kollektiv Turmstrasse'] | `4wB9H3ZmyGhPnLy8wJlzlv` |
| 126.01 | 114550 | 0.85 | 0.16 | 4m19 | Ornamentz (ABGT696) - Mixed | ['Dosem'] | `7EfHVbCw8z7z1xCl2VQL6V` |
| 125.99 | 103354 | 0.42 | 0.72 | 3m51 | True Romance (Maja Edit) | ['Bella Boo'] | `16a08DG2rAjlpaFoWqRPkd` |
| 126.01 | 101780 | 0.92 | 0.30 | 8m32 | Stylus | ['Jeremy Olander'] | `6hYHiXNPZBeCKL0yMB58kP` |
| 126.00 | 100990 | 0.66 | 0.35 | 3m30 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.01 | 68652 | 0.72 | 0.46 | 5m41 | Wall | ['Fur Coat', 'Olivier Giacomotto'] | `7gN41eRbzEDiPVe4JVlZXP` |
| 126.00 | 61753 | 0.75 | 0.15 | 4m08 | Show Me The Echo | ['Fur Coat', 'Olivier Giacomotto'] | `0pkJaytE8r2ocz9QNOgoc7` |
| 126.00 | 54670 | 0.89 | 0.16 | 13m09 | Stoppage Time - Reshuffle remix | ['Guy Gerber'] | `0Nzefc2pCz0OHbrCSx4ids` |
| 125.99 | 48270 | 0.90 | 0.93 | 5m57 | Diaspora | ['Fantastic Man'] | `2nWlv5eGarGPiZCoRcNJu5` |
| 126.00 | 41562 | 0.80 | 0.66 | 6m39 | Talking Walls | ['Jaden Thompson', 'Seth Troxler'] | `1Xm8QHqfVdSu609ZoYWnsm` |
| 126.00 | 34463 | 0.52 | 0.65 | 4m41 | Alex | ['Bella Boo'] | `794t8xjE1odkdLmNb42nqu` |
| 125.99 | 33192 | 0.85 | 0.03 | 6m07 | Ens Lucis | ['Recondite'] | `4sk6hDeVfL3nBLCnCyfqhm` |
| 126.00 | 33021 | 0.95 | 0.56 | 6m27 | Perception Of Groove | ['Prunk', 'Djebali'] | `08j5TwJvYrDcutTWfdK7nA` |
| 126.01 | 31911 | 0.81 | 0.78 | 5m52 | Skettino | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella'] | `6pBQDTr19lqV8khGVAhlW8` |
| 126.00 | 28582 | 0.94 | 0.54 | 6m00 | Biscotti | ['Bawrut'] | `3MDkTioCBBmLXjQsbATP5x` |
| 126.00 | 24869 | 0.49 | 0.19 | 5m07 | Time To Go | ['Bella Boo'] | `1LJP0CBP64Ve7NYun2kKNt` |
| 126.01 | 18307 | 0.80 | 0.25 | 6m10 | Acid Martin | ['Fantastic Man'] | `6zX0Ygvwt90u2mnQHvC0e6` |
| 126.00 | 18215 | 0.81 | 0.06 | 3m56 | Elyseum (FSOE873) - Weird Sounding Dude Remix | ['Kamilo Sanclemente', 'Weird Sounding Dude'] | `4YkV9k0VrBCKT5iwqnrK1m` |
| 126.01 | 10848 | 0.66 | 0.96 | 3m17 | You Like It, It's Yours - Edit | ['Harrison BDP', "O'ner"] | `7nnu8bpOSLiBumzkUUMpD7` |
| 126.00 | 10816 | 0.74 | 0.63 | 7m46 | I’m Here, Where Are You? | ['Harrison BDP'] | `69hLdzC1eKDLHibDgIeq0J` |
| 126.00 | ? | 0.63 | 0.74 | 5m55 | The Recipe - Bella Boo Remix | ['Rema', 'Aluna', 'Bella Boo'] | `5VFh9m190LTgdLIww4QRHZ` |
| 126.01 | ? | 0.72 | 0.72 | 5m57 | Liquid Bodies - Perel Remix | ['Digitalism', 'Adana Twins', 'Perel', '2FA'] | `4QDmWrLKTlFDwefEsoej7V` |
| 126.00 | ? | 0.89 | 0.13 | 7m02 | Romantic Schizophremic - Henrik Schwarz Remix | ['Henrik Schwarz', 'Das SPEZIAL'] | `6wq1rfTnR40WWwk9YmfLmN` |
| 125.99 | ? | 0.64 | 0.26 | 8m11 | Riots | ['Jeremy Olander'] | `5Q52QwSNgvfHSH8LeUMxtH` |
| 126.00 | ? | 0.76 | 0.64 | 6m38 | For Your Mind - Original Club Mix | ['Fahlberg', 'Jeremy Olander'] | `77IS7BE6mxcfg8H6Hh3QOe` |
| 127.00 | 794754 | 0.89 | 0.89 | 3m47 | Houdini | ['Eminem'] ·new | `2HYFX63wP3otVIvopRS99Z` |
| 127.01 | 471592 | 0.89 | 0.86 | 4m48 | Music is Life | ['Folamour'] ·new | `4blPk8aWh2odUS0ENW2gfr` |
| 126.98 | 469056 | 0.62 | 0.34 | 3m27 | Half On a Sack | ['Three 6 Mafia'] ·new | `0KXO9R8yUd1BJjkEWXtor4` |
| 127.00 | 233058 | 0.82 | 0.28 | 11m43 | Horse On Wheels | ['Loidis'] ·new | `7ATehGiiSP8314JNGuTo2m` |
| 127.01 | 226026 | 0.46 | 0.67 | 8m46 | Copy Plot | ['Loidis'] ·new | `3NYHTeUCOOEZferFbCjDzQ` |
| 127.01 | 184556 | 0.90 | 0.80 | 2m57 | Closer - Edit | ['Jaden Thompson'] | `6PslLP8aOsBre5vzdXKEQr` |
| 127.02 | 179864 | 0.92 | 0.57 | 3m35 | Heat - Hot Since 82 Remix | ['Prunk', 'Hot Since 82'] | `1l6yZtbSONcATuswhd2Hcq` |
| 127.00 | 136836 | 0.92 | 0.74 | 3m20 | Say It Now - Cinthie Remix | ['Shadow Child', 'CINTHIE'] | `2Mua4TZiiqzYTdFIzwfUhs` |
| 127.01 | 119958 | 0.75 | 0.52 | 5m23 | Turnover | ['Sidney Charles'] | `5l6ipCZdNaa6hXM8HgClDn` |
| 127.00 | 109484 | 0.89 | 0.91 | 2m27 | Black Roses | ['Ferra Black'] | `5Qq296T9c4i4WvHhL48GbY` |
| 126.99 | 106140 | 0.78 | 0.81 | 7m36 | Invisible in the Dark | ['Harrison BDP'] | `2ijS9kMW7nnGvtUBZz4F7V` |
| 127.01 | 91329 | 0.87 | 0.71 | 6m09 | Mushy Peas | ['Harrison BDP'] | `3He2K6ZpKlxRO4N1mcnVhd` |
| 127.01 | 82614 | 0.81 | 0.91 | 6m43 | Thirsty Eyes | ['Jaden Thompson'] | `48Vy9phxXLjdsWbTkFb6LR` |
| 127.01 | 76946 | 0.71 | 0.46 | 2m56 | Saturated Thing - Edit | ['Dennis Quin'] | `1ezMWDCHwncefDXNtGOekS` |
| 126.96 | 73464 | 0.85 | 0.10 | 4m06 | Ornamentz | ['Dosem'] | `13KHM37DXfWlEDVsaOiCQO` |
| 127.00 | 71544 | 0.58 | 0.21 | 6m50 | Übermod | ['Gregor Tresher', 'Petar Dundov'] | `5L0Zzom4fSF9vpgGXHCc8I` |
| 127.01 | 48938 | 0.56 | 0.13 | 7m20 | Rohrdommel | ['Dominik Eulberg'] | `5dp3GmE5fxaVpU1Txh7CrE` |
| 126.99 | 33133 | 0.71 | 0.14 | 3m24 | Lean Into Light - Dosem Remix | ['Qrion', 'Dosem', 'pinkpirate'] | `79kyt7H7G3J0nNCUOAI6sV` |
| 127.00 | 27023 | 0.67 | 0.68 | 6m43 | The Juice | ['Harrison BDP'] | `6B0JfuCvscj7KENDyhoKri` |
| 127.02 | 13180 | 0.57 | 0.68 | 7m34 | Shake Them | ['Hraach'] | `36RvMVghowYBonzEOcKbXA` |
| 127.02 | 6063 | 0.84 | 0.78 | 4m25 | SNNO | ['Lauer'] | `1L8KVqNPBMyTIYYlWmvFtO` |
| 126.99 | ? | 0.93 | 0.36 | 3m27 | SUPA FLY - Jaden Thompson Remix | ['Jaden Thompson', 'Elliot Schooling', 'Trainer RED', 'Matteo Celenza'] | `7HHt5IAH7bl725WpYzafRm` |
| 127.01 | ? | 0.64 | 0.41 | 8m28 | Wasting My Young Years - Henrik Schwarz Remix | ['London Grammar', 'Henrik Schwarz'] | `58JTbvsnQV9k4dPBqUwVxK` |
| 127.01 | ? | 0.66 | 0.82 | 5m51 | Outrun - Original Club Mix | ['Fahlberg', 'Jeremy Olander'] | `3d1vpryobdCibdzjCgla8V` |
| 127.25 | 239001 | 0.58 | 0.55 | 1m29 | p4m . | ['cero', 'tadeoexq'] ·new | `3SrxijjgRdPVuawgwriQYx` |
| 127.60 | 350045 | 0.65 | 0.53 | 7m30 | TT Stunt | ['Loidis'] ·new | `3ET3cgh7NYU74PoEU1RmzS` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] ·new | `7EdPWyTm6EtO5httz2Dcoa` |
| 127.90 | 334499 | 0.83 | 0.91 | 2m55 | งั้นรักละ (Don’t wanna, But I Do) - เพลงประกอบซีรีส์ "ลัลล์ไม่ชอบไวน์ Enemies With Benefits" | ['Jan Ployshompoo', 'JingJing Yu'] ·new | `4k27AhaJHEg2X7gFkPyyQv` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] ·new | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.01 | 475442 | 0.91 | 0.73 | 2m40 | Tell You | ['Prunk', 'Retrouve'] | `6NNPkxt8BuE0e9RAGeVYhL` |
| 128.01 | 325992 | 0.90 | 0.06 | 3m34 | Believe | ['CamelPhat', 'Mathame'] ·new | `7tXSceUXIkr1OvNPCQKdT5` |
| 127.98 | 291805 | 0.89 | 0.39 | 3m53 | Heat | ['Prunk'] | `1Q09LzROZCdwuPtvtKGd0f` |
| 128.00 | 245401 | 0.63 | 0.41 | 3m56 | Treat You Right | ['Dennis Quin', 'Cheshy'] | `5CbzOUi8hm8UTQoG6kYmtp` |
| 128.00 | 191903 | 0.87 | 0.54 | 3m26 | Soulseeker - Edit | ['M-High'] | `2f6THNNAOmlYnJfNtvT2qO` |
| 128.00 | 165795 | 0.99 | 0.43 | 4m01 | I Want Your Love | ['Riva Starr', 'Prunk', 'Danny Losito'] | `3maBFltdmodeTDz82ZqeLU` |
| 128.01 | 155850 | 0.83 | 0.68 | 3m19 | Vibra | ['Ferra Black'] | `2zDRd03uz04B7DQUhvWjQh` |
| 127.99 | 118973 | 0.53 | 0.80 | 4m10 | Shake Down | ['Bella Boo', 'KURT.'] | `4XN2WN6Y2MUYfBAmhIlpId` |
| 127.98 | 109658 | 0.78 | 0.57 | 4m02 | New York - Eagles & Butterflies Remix | ['RÜFÜS DU SOL', 'Eagles & Butterflies'] | `7xNVCnHJ7d4G3N9OZMw5pL` |
| 128.02 | 96607 | 0.72 | 0.96 | 3m47 | Valentino III | ['Lauer'] | `5lVbcBYfIKXY6viZzcAVS7` |
| 128.00 | 59522 | 0.70 | 0.91 | 5m25 | Sunshine Easy | ['Lauer'] | `6VbXNbFCAJYvJEOh1kBUpI` |
| 128.03 | 55539 | 0.81 | 0.28 | 4m08 | Any Compromises | ['Kalipo'] | `5nXAXgTth8LL5Qg8vwRcY6` |
| 128.01 | 50273 | 0.92 | 0.63 | 4m06 | Overgrafik | ['Dosem'] | `1XLRadLMHfEoJP7iTq0GVU` |
| 128.00 | 44990 | 0.43 | 0.75 | 3m40 | Shake Down - Regrette Rien Mix | ['Bella Boo', 'KURT.'] | `70tSdH7QeLCoiEsq4gzxAk` |
| 127.99 | 41426 | 0.77 | 0.65 | 3m39 | Closer (The Martinez Brothers & Jesse Calosso Remix) | ['Jaden Thompson', 'The Martinez Brothers', 'Jesse Calosso'] | `4hwLPsjnaqTvLAz7cEbFhA` |
| 127.98 | 26156 | 0.67 | 0.84 | 2m57 | Turks - Original Mix | ['Ferra Black'] | `5HyFPy08hKPsetJMYQ948k` |
| 128.02 | 24997 | 0.93 | 0.88 | 2m53 | Pleasure Is Close | ['Ale De Tuglie'] | `4PXbReh5Y3k1TSsJZuOugI` |
| 128.00 | 16035 | 0.92 | 0.40 | 6m16 | Box Clever - Cinthie & Meat Remix | ['Huxley', 'CINTHIE', 'Meat'] | `6RAKWfVfQ3Z8vvSPan9403` |
| 127.98 | 2806 | 0.88 | 0.76 | 3m40 | Star - Original Mix | ['Ferra Black'] | `7AMuTN6ke5btnP4HBI9K05` |
| 127.98 | ? | 0.95 | 0.68 | 3m11 | Take My Love - Prunk Remix | ['Kyle Walker', 'Prunk', "Murphy's Law (UK)"] | `6iVOj4c1eQIDv2AKBn2NdI` |
| 128.01 | ? | 0.84 | 0.75 | 6m16 | Loot - Jaden Thompson Remix | ['Jaden Thompson', 'Mafikizolo'] | `1iW1OSxuQKAdVwPe8pFyQL` |
| 128.01 | ? | 0.46 | 0.26 | 7m34 | Please - Echonomist Remix | ['Echonomist', 'Frankey & Sandrino'] | `5xlAJEpHQs4B6f5wbl9Gep` |
| 128.10 | 482831 | 0.99 | 0.61 | 2m46 | 17 | ['Miss Monique', 'Henri Bergmann', 'Mario Eighta'] ·new | `1H3ognNITW8bmuYl2BEdf1` |
| 128.49 | 31764 | 0.85 | 0.05 | 6m12 | Tannenheim - Map.ache Remix | ['Budakid', 'Map.ache'] | `3A6bkQ5uZrGPxc7Fj0eAow` |
| 128.87 | 889811 | 0.92 | 0.93 | 5m06 | Easy Lover | ['Philip Bailey', 'Phil Collins'] ·new | `5LYJ631w9ps5h9tdvac7yP` |
| 128.92 | 148878 | 0.95 | 0.14 | 3m42 | Serendipity | ['The Agonist'] ·new | `6fYEp8Tui3DqJ9IyPF8UgH` |
| 129.00 | 291744 | 0.75 | 0.63 | 4m07 | High On Me - Extended Mix | ['Jazzy', 'Rossi.'] | `70NY9swhx4q4ItqngxGVUX` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.98 | 226035 | 0.93 | 0.96 | 3m25 | Can't Get Enough! - Prunk Remix | ['Soulsearcher', 'Prunk'] | `2UZqXgfXXB6IwYcpd7U31W` |
| 129.00 | 180375 | 0.81 | 0.26 | 5m03 | Nasty 2 | ['Aurora Halal'] ·new | `3IAGAL95zApgexboGlJ3ig` |
| 129.03 | 169485 | 0.84 | 0.72 | 3m02 | Only One | ['Jaden Thompson'] | `3y8UYe62ldlvxRgAFGovZq` |
| 129.01 | 159809 | 0.62 | 0.33 | 6m43 | This One's For You | ['Harrison BDP'] | `67NYhCEWGmtRn8HDTLnIza` |
| 128.98 | 145567 | 0.93 | 0.61 | 4m00 | I'm Summer (Ross from Friends Rework) | ['Ross from Friends', 'Zorro'] ·new | `54d4qugaxmiOhMRxp1gQxn` |
| 129.01 | 105727 | 0.80 | 0.68 | 4m13 | Bésame Suave | ['Marco Tropeano', 'Ale De Tuglie'] | `0FAxdkEI5kFQGU6NCUQf09` |
| 128.99 | 51961 | 0.82 | 0.50 | 6m58 | Only One - Extended Version | ['Jaden Thompson'] | `3QxjsS5xzxcIYPLSNDCKfO` |
| 129.00 | 39054 | 0.77 | 0.72 | 3m43 | Kameleon | ['Jeremy Olander'] | `5k7eYIrnA1Ed5djaX7kSBY` |
| 129.02 | 31199 | 0.94 | 0.84 | 3m02 | Like That | ['Ale De Tuglie'] | `3bvay6z55TwpuUcfEZV5VM` |
| 129.03 | 16958 | 0.64 | 0.39 | 3m27 | About Love - Jaden Thompson Remix | ['Roy Davis Jr.', 'Jaden Thompson'] | `3qIuaXyESsZTxEd1eDebqC` |
| 129.01 | 7669 | 0.92 | 0.65 | 6m16 | Triple X | ['Ammo Avenue'] | `0F0hsNmDMJ5yJ2ROj6Zp1W` |
| 129.00 | ? | 0.91 | 0.79 | 6m15 | Beyond Control | ['Fantastic Man'] | `3lfStsT7oIPpNC0oB7hM96` |
| 128.99 | ? | 0.91 | 0.80 | 6m15 | Beyond Control | ['Fantastic Man'] | `6WhTKGrJaMbTbEtQvU5yKR` |
| 129.20 | 256880 | 0.84 | 0.65 | 4m12 | Palo Alto | ['SND'] ·new | `3dSy86Uo9j3ohCVCRoH9CJ` |
| 129.33 | 217991 | 0.56 | 0.18 | 6m48 | Deep in It - Mixed | ['St Germain'] ·new | `34NXJf8JjYP3KYZb9qzAKi` |
| 129.47 | 674910 | 0.93 | 0.33 | 4m00 | No Love | ['Eminem', 'Lil Wayne'] ·new | `7bHT9osSq1rwT2yaImzqCi` |
| 129.68 | 37154 | 0.54 | 0.18 | 8m20 | I Don't Wanna Wait | ['Fantastic Man'] | `0US55p90OYTG9LOHv5f55v` |
| 129.99 | 756996 | 0.79 | 0.95 | 2m13 | Party Funk | ['Young Madz'] ·new | `2WOC880HHZcDB2YRgiPRuX` |
| 129.97 | 624881 | 0.73 | 0.97 | 3m00 | Bailando por Ahi | ['Juan Magán'] ·new | `0VamAmertqIxKM5axPSkCy` |
| 129.97 | 593669 | 0.63 | 0.96 | 2m51 | Ayer La Vi (BPA26) | ['Juan Magán', 'Omar Montes'] ·new | `50SSJV9VPpvO7bZwK5ZjRa` |
| 129.99 | 430717 | 0.43 | 0.29 | 3m30 | Familiar | ['Nils Frahm'] ·new | `5Yy0R2CLFPXfrBPLnsI1zN` |
| 129.99 | 380112 | 0.83 | 0.42 | 4m06 | Wait So Long - Agents Of Time Remix | ['Swedish House Mafia', 'Agents Of Time'] ·new | `5LNZWPb0G57moAnwDtXQuH` |
| 130.00 | 162372 | 0.85 | 0.70 | 2m42 | Tecuila Sunset | ['Ferra Black'] | `7a4eRjcj0m0jjy3HbUvVNE` |
| 129.97 | 144882 | 0.75 | 0.84 | 3m11 | Stay | ['Prunk'] | `338TIKCI7nyNsARr0bxSVX` |
| 130.01 | 144145 | 0.41 | 0.53 | 3m30 | Retro Dance | ['Ammo Avenue'] | `5bUNDjp6keNuG1ejQLLlet` |
| 130.00 | 126900 | 0.89 | 0.66 | 5m16 | Wrought Eye | ['Roza Terenzi'] | `3ezNlxEE8sn0C3ksIrtBxV` |
| 130.01 | 114775 | 0.86 | 0.91 | 6m37 | Nothing So Blue - Fantastic Man Remix | ['Occibel', 'Fantastic Man'] | `2UnK0jxU0Ccq9OYUdciTbf` |
| 129.97 | 114270 | 0.76 | 0.66 | 5m35 | Modern Bliss | ['Roza Terenzi', 'Ivy Barkakati'] | `0bQ6rz7W6OQGFCY1UelCq7` |
| 130.04 | 110452 | 0.57 | 0.07 | 5m16 | karma - Baltra Remix | ['Gab Ferreira', 'Baltra'] | `53pyqoTGHPNRzHSxb2Pckj` |
| 129.99 | 72925 | 0.72 | 0.49 | 5m31 | Vait | ['Recondite'] | `7BXWu00eXFzvz7FLw9hkxy` |
| 130.01 | 41258 | 0.94 | 0.36 | 4m10 | Galaxy Jazz | ['Yotam Avni'] | `5INRHvvCBTtWqV6IG3h8rG` |
| 129.99 | 38639 | 0.70 | 0.27 | 5m20 | Hatsune | ['Henry Saiz'] | `5MTwsQAn9lLMEABQtDJitj` |
| 129.98 | 21818 | 0.86 | 0.14 | 8m07 | Alpha Prime | ['Petar Dundov'] | `7maSJr7slfxD7zWlUlDuuz` |
| 129.98 | 11666 | 0.95 | 0.57 | 5m01 | Transactional | ['Lauer'] | `3SKSBEr5O1OrKIdwInqMtm` |
| 129.99 | 6924 | 0.72 | 0.94 | 2m55 | No Rules | ['Ale De Tuglie'] | `61kG2EmNUjtqE9gW8rpQFz` |
| 130.02 | 6904 | 0.89 | 0.76 | 3m58 | Don't Stop | ['Ale De Tuglie'] | `17w9ts7zy6NudQhpSfVKkK` |
| 130.02 | 2481 | 0.73 | 0.68 | 3m23 | Not A Feeling | ['Ale De Tuglie'] | `2rUwfc0dnic8xYEugCx5Q6` |
| 130.00 | ? | 0.84 | 0.04 | 4m31 | Ursa Minor - Marcel Dettmann Remix | ['Marcel Dettmann', 'Gregor Tresher', 'Petar Dundov'] | `1qWAlNlm6pY8KTXaMe6Gbk` |
| 130.00 | ? | 0.83 | 0.91 | 5m36 | Shoft Alhala - Vitess Remix | ['Moayad', 'Vitess', 'Vinyl Mode'] | `43is7Z2TaXb3ZrkAC8wmNP` |
| 130.06 | 39022 | 0.13 | 0.21 | 1m55 | In Between Highs | ['Baril'] | `1cUS71c0YEdX4UKpSz7gfU` |
| 131.00 | 543465 | 0.89 | 0.96 | 3m57 | Find The Way | ['Peggy Gou'] ·new | `0f7ROOquhmSpNgbBeWh0hn` |
| 131.01 | 247911 | 0.69 | 0.04 | 8m56 | Raging Earth | ['Paula Temple'] ·new | `1HtxzquFkwKr64tOmArANs` |
| 131.00 | 150775 | 0.95 | 0.97 | 2m46 | On A Roll | ['Ferra Black', 'Landis LaPace'] | `2C3zS7DHsAwhQkvNPIkpLI` |
| 131.01 | 148545 | 0.93 | 0.65 | 3m06 | Reso Riddim | ['Sidney Charles'] | `3gGEy7cLjmQbJuiLP9pHz9` |
| 130.98 | 117876 | 0.93 | 0.35 | 6m16 | True lies - Original | ['Setaoc Mass'] ·new | `2WobLGO7SSVTNGK5ZHX6ru` |
| 131.00 | 103214 | 0.98 | 0.08 | 6m56 | Confronted | ['Aiken'] ·new | `5p869HKpZHwdEA2hlN2lXn` |
| 131.01 | 98733 | 0.68 | 0.14 | 6m30 | Sun Express - Emergency Mix | ['Fantastic Man'] | `5Is2fHETxX7APV5U8WEUgG` |
| 131.00 | 31720 | 0.82 | 0.17 | 8m26 | Solar Surfing | ['Fantastic Man'] | `4BM3KA2CB7LId0fn4LGXv9` |
| 130.99 | ? | 0.86 | 0.71 | 5m39 | Your Touch - Fantastic Man Remix | ['Fantastic Man', 'Aldonna'] | `25jTt5YjiBZ2XE7rINqOLP` |
| 131.07 | 199158 | 0.81 | 0.57 | 5m02 | The One | ['Ross from Friends'] ·new | `1HEAdiEtqfNwRiWLBflKgn` |
| 131.22 | 103974 | 0.72 | 0.92 | 2m34 | Macondo | ['Los Hispanos'] ·new | `2fJgCgQKcBfba0Ra5w0hHX` |
| 131.55 | 491413 | 0.12 | 0.05 | 2m41 | The Revenant Main Theme | ['Ryuichi Sakamoto'] ·new | `4QrLwgJt0OGkUFBbQKk0fL` |
| 131.97 | 538449 | 0.95 | 0.46 | 3m05 | Hyper Rave | ['Sidney Charles'] | `4oAZsDVgeunfAxyTR782a4` |
| 132.03 | 476337 | 0.92 | 0.06 | 2m49 | Oh Baby | ['Mathame'] ·new | `0MGcrlSuv59dCJsRr3VexL` |
| 132.00 | 459897 | 0.58 | 0.14 | 3m57 | ID700 | ['Bonobo'] ·new | `3SyiwKSFhhIAz1Bb89ihdF` |
| 132.02 | 439357 | 0.83 | 0.33 | 3m55 | Darkness | ['Chris Stussy'] | `3ERZzeq6sUaKuXy99pfPqL` |
| 132.02 | 439357 | 0.83 | 0.33 | 3m55 | Darkness | ['CHRIS STASSY'] ·new | `10UdFs85FqXVHH3pWSuvhx` |
| 131.98 | 158405 | 0.94 | 0.17 | 4m02 | Disco Goth | ['Dina Summer', 'Kalipo', 'Local Suicide'] | `04kklbEWlvU07y81GMiL2l` |
| 131.98 | 71090 | 0.97 | 0.66 | 6m25 | Higher State Of Consciousness - M-High Edit, Mixed | ['Josh Wink', 'M-High'] | `3bWNqrXuwtXfMV1Kb8qT5B` |
| 132.01 | 22814 | 0.83 | 0.09 | 6m21 | Gelbspötter - Etapp Kyle Remix | ['Dominik Eulberg', 'Etapp Kyle'] | `1Obm1m1k9XNnPVQWmt9SM5` |
| 131.98 | 20944 | 0.56 | 0.63 | 4m11 | Kirmes | ['Bawrut', 'Benjamin Fröhlich'] | `3cFr4wyFaUzja9mBsLtZk8` |
| 132.01 | ? | 0.90 | 0.55 | 3m16 | You Are In My System - Philip George Remix | ['Dennis Quin', 'Philip George', 'Kerri Chandler'] | `0hIa0aOhFV9sZhtRdNcYPo` |
| 132.08 | 444499 | 0.75 | 0.60 | 2m56 | AMERICAN GIRL | ['Tiffany Day'] ·new | `4mJtdc1xi7VN8Tn7c2aKvI` |
| 132.07 | 148042 | 0.96 | 0.82 | 3m36 | Rawline 98 | ['Sidney Charles'] | `7KQmzuHLxw8Td8qADpMaR2` |
| 132.41 | 683517 | 0.58 | 0.65 | 2m55 | Somebody to Love | ['Jefferson Airplane'] ·new | `4uGIJG1jYFonGc4LGp5uQL` |
| 132.70 | 386207 | 0.86 | 0.71 | 3m53 | Won't Stop (Don't) | ['Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy'] | `76qc2QeLJuhVPsLCOKe57q` |
| 132.94 | 449690 | 0.97 | 0.89 | 3m23 | PEOPLE IN THE PLACE | ['Silva Bumpa', 'Rossi.', 'A.B.C.'] | `3Mep8LVvhULlNgkn6oTLNu` |
| 133.01 | 456539 | 0.70 | 0.79 | 3m55 | All Night Long | ['CHRIS STASSY'] ·new | `7b4twDZXjQf8gyQGSvySZd` |
| 133.01 | 260005 | 0.77 | 0.07 | 4m35 | It's Time Again | ['FJAAK'] ·new | `6xVuJhVRO0pjfPOo34iAj0` |
| 132.96 | 259988 | 0.86 | 0.35 | 2m19 | 100 Miles (feat. Aitch) | ['Aitch', 'Pozer'] ·new | `3AdRx21O0Uw3xLnaLIbJ3f` |
| 133.00 | 204573 | 0.98 | 0.69 | 5m22 | Raise the Skies | ['Kill Shelter', 'Antipole'] ·new | `5WnKAHTuor26JXYnvjfmcP` |
| 132.98 | 187249 | 0.90 | 0.06 | 5m19 | Ignition | ['HAAi', 'Echonomist'] | `7zdkHd3pJ1Fo7N3FSiF0gN` |
| 133.01 | 69276 | 0.92 | 0.49 | 5m52 | Goodbye - Regularfantasy Remix | ['Baltra', 'Regularfantasy'] | `4zkY37P4EOElBmo7xzj1WQ` |
| 132.99 | 38639 | 0.90 | 0.44 | 3m40 | This Is The Way | ['Sidney Charles'] | `3CM7e7Hwqk3144p0jS8P9p` |
| 132.99 | 26946 | 0.60 | 0.42 | 5m06 | Numerical Deviant | ['Roza Terenzi'] | `3o1E9vO5nNNI2DeioSkjiW` |
| 133.18 | 435890 | 0.06 | 0.09 | 2m46 | Because This Must Be | ['Nils Frahm'] ·new | `4CJUL27qGiX5MfHFcFpr38` |
| 133.30 | 523820 | 0.88 | 0.65 | 3m57 | Stay Fly | ['Three 6 Mafia'] ·new | `5MYFw4T2gy52pOGBN4EYHS` |
| 133.97 | 587015 | 0.79 | 0.68 | 2m52 | Desire | ['CHRIS STASSY'] ·new | `3uahZPFLqwDp0Jje5K60q4` |
| 133.97 | 526443 | 0.54 | 0.49 | 4m11 | Ride | ['COMA', 'Moscoman'] ·new | `3r2hLjNyBFME6AAaoNMunE` |
| 133.99 | 353046 | 0.94 | 0.04 | 3m23 | Obsidian | ['Kevin de Vries', 'Juan Elvadin'] ·new | `7s87x3nioZJO4Yt1YIxqhQ` |
| 133.98 | 309080 | 0.20 | 0.04 | 1m13 | Peace of Mind - Intro | ['Max Specter'] ·new | `1kZlnfAL6IFrgIf6Oqd87v` |
| 133.99 | 307619 | 0.79 | 0.53 | 5m53 | Red Alert | ['Aurora Halal'] ·new | `78ll8ok1QC3egKeaDanDyA` |
| 133.97 | 297885 | 0.95 | 0.08 | 3m49 | Obsidian (ASOT 1302) | ['Kevin de Vries', 'Juan Elvadin'] ·new | `6R4tNwwTgAkiXM551xBx0S` |
| 133.98 | 110287 | 0.59 | 0.54 | 4m22 | Brush Strokes - Jacques Greene Remix | ['Baltra', 'Jacques Greene'] | `58vrefDNLsyxrqb88aIy82` |
| 133.99 | ? | 0.78 | 0.75 | 3m13 | Disco Volante - Dennis Quin Remix | ['Dennis Quin', 'Ida Engberg'] | `7iaZBpYWbQxDEO0lBUlunn` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/deep-20261129.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```