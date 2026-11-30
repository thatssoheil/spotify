# Design brief — Gilt

Lane file: `/home/thatssoheil/.hermes/spotify/plans/gilt-20261123.json`
Playlist id: `338FfSywmKSb1FBov53ali`
Target length: **10 tracks**
Working BPM window: 118.0–132.0

**DISCOVERY MODE (Soheil, 2026-11-23: 'don't put hard limits on the discovery journey').** The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and still ships the plan. What still rejects a plan is what makes a mix invalid rather than unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column as a compass, not a law.** Records marked `·new` are outside the lane's hand-kept artist list — that is the discovery surface, judge them on the record itself.

## What this lane is
high-confidence tech house and melodic techno that smells like money, 122-134. Peggy Gou (Italo-tinged tech funk) and Adriatique (Zurich melodic weight: Home, Horizon, Vera, Accordia) are the poles; the body is the Afterlife / Diynamic / Innervisions orbit that Deep deliberately excludes - ARTBAT, Innellea, Colyn, Fideles, Agents Of Time, Undercatt, Marino Canal, Mind Against, Tale Of Us, Konstantin Sibold, Kevin de Vries, Mathame, Trikk, Ame, Dixon, DJ Tennis, Mano Le Tough, Marc Romboy, Stephan Bodzin. Glossy and expensively produced: a motif, a bassline or a voice treated as an instrument, not a drop. Hard negatives: radio edits and 3-minute single versions, festival EDM drops, toy/plink melody, compilation-advert vocal toplines, wedding-EDM chord stacks, Anyma/Monolink/CamelPhat/Meduza. Peggy Gou's euphoric peaks (Find The Way 0.96, Han Jan 0.92 valence) fail the 0.72 ceiling on purpose - her daytime tech-funk side is the play. Confidence is the register, not brightness: pick by what the record IS (motif, bassline, arrangement), never by tempo arithmetic, and a record justified only by fitting the step is an elimination pick - leave it out. Measured setup: 120-131 material is played 12:00-22:00 with peaks at 14-15h and 20h - afternoon into evening, never a 02:00 club and never a whisper-quiet headphone set.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 121.02 |  254463 | 0.56 | 0.20 | 4m00 | Colossal — Mind Against, Sideral  `3so70hAlmiYsFhAcbLjIfc`
| 122.01 |  415674 | 0.66 | 0.04 | 4m14 | The Space In Between - Ben Böhmer Remix — Jan Blomqvist, Ben Böhmer  `6QcU4iwfLjjsrW7zsqyc1D`
| 123.01 |  228154 | 0.62 | 0.12 | 6m34 | Futura — Undercatt  `7qIKh1DjIxP5WLFAFIqqyj`
| 124.01 |  225727 | 0.47 | 0.16 | 6m15 | Vera — Adriatique, Undercatt  `4XAvYkbflV8cmZdqynMM60`
| 124.02 |  395950 | 0.71 | 0.12 | 3m59 | What Else Is There? - DJ Tennis Remix — Röyksopp, Fever Ray, DJ Tennis  `1t8Mp9MJiqZNnFuOncaVCM`
| 124.06 |  229984 | 0.67 | 0.59 | 7m28 | Where We At - Version 1 — Henrik Schwarz, Dixon, Âme, Derrick Carter  `15KUg83wL4TzfJUl75O4YI`
| 125.98 |  595321 | 0.83 | 0.76 | 5m16 | Where Do We Go - Peggy Gou Remix — Ayra Starr, Peggy Gou  `7icTQjIbMxfkOU71InqarB`
| 126.99 |  336936 | 0.53 | 0.60 | 7m47 | Prospect - feat. ÄTNA - Carl Craig Late Island Mix — Solomun, Inéz, ÄTNA, Carl Craig  `6qqXoXGuO9TYvLUkNyC4yw`
| 127.01 |  221928 | 0.85 | 0.39 | 4m04 | Deeper For You — Agents Of Time  `36i2NckUKCHdpJzrvgukx6`
| 128.00 |  338889 | 0.74 | 0.18 | 5m34 | In Your Arms — ARTBAT, Another Life, CAY (DE)  `7lLuAZCes4jKORs3ak8xZP`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop rests rather than dies: it may return in a later version, but never in the next one. Choose as if the lane had no history - the pool is every record this lane has never held.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 277 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 3 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 130. **Honest maximum for this lane at the window rule: ~12 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 118-119 | 3 |
| 120-121 | 14 |
| 122-123 | 30 |
| 124-125 | 30 |
| 126-127 | 9 |
| 128-129 | 4 |
| 130-131 | 2 ⛔ |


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

- 2026-11-23T09:12 — **Kika Uma Vez** — ['Amor Satyr']  
- 2026-11-23T08:54 — **Hold Me Close - Extended** — ['Elif (TR)', 'Fur Coat']  
- 2026-11-23T08:49 — **The Worry - Henrik Schwarz Remix** — Seekae, Henrik Schwarz  [Deep #0] — top of set, routine
- 2026-11-23T08:40 — **I Feel Love - Monkey Safari Remix** — ['DJ Pierre', 'Monkey Safari', 'Chic Loren']  
- 2026-11-23T08:31 — **Summerspark** — ['Because of Art', 'Dosem']  
- 2026-11-23T08:28 — **Epika** — ['Guy Mantzur', 'Roy Rosenfeld']  
- 2026-11-23T08:21 — **Confused** — Monkey Safari, Super Flu  [Deep #4]
- 2026-11-23T08:07 — **My Only Crime - Radio Edit** — Bedouin, Nandu, Ali Love, Karl Williams  [Deep #7] — deep play, strong signal
- 2026-11-23T07:57 — **Where Do We Go - Peggy Gou Remix** — Ayra Starr, Peggy Gou  [Gilt #6] — deep play, strong signal
- 2026-11-23T07:33 — **What Else Is There? - DJ Tennis Remix** — Röyksopp, Fever Ray, DJ Tennis  [Gilt #4]
- 2026-11-23T07:29 — **Futura** — Undercatt  [Gilt #2]
- 2026-11-23T07:23 — **The Space In Between - Ben Böhmer Remix** — Jan Blomqvist, Ben Böhmer  [Gilt #1] — top of set, routine
- 2026-11-23T07:20 — **Colossal** — Mind Against, Sideral  [Gilt #0] — top of set, routine
- 2026-11-23T07:16 — **Hold Me Close - Extended** — ['Elif (TR)', 'Fur Coat']  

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

- ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] (17 plays)
- ['Anthony Rother'] (17 plays)
- ['Nico Morano', 'Mewhy'] (16 plays)
- ['Drexciya'] (14 plays)
- ['YokoO', 'Retza'] (13 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- Erik Satie, Philippe Entremont (11 plays)
- ['Hraach'] (10 plays)

## The candidate pool (never served, measured tempo)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 114.01 | 397202 | 0.44 | 0.68 | 6m28 | Can't Get You Out Of My Head | ['Desire', 'Guy Gerber'] ·new | `0M6U4A9fKr3uBecUnY4bsY` |
| 114.04 | 328696 | 0.64 | 0.37 | 2m36 | bianca | ['Gaston', 'the wine is ok'] ·new | `6220GDztdVktDOvs48Rw0d` |
| 114.03 | 279644 | 0.03 | 0.05 | 7m36 | The Ghost Has No Home | ['Cocteau Twins', 'Harold Budd'] ·new | `0rtfF7pfVYD5nvBQ1mPRsD` |
| 114.00 | 259070 | 0.62 | 0.20 | 6m13 | Lullaby | ['Hraach', 'Armen Miran', 'DJ Markarian'] ·new | `1yh2q73zvTT1MofeKUik4K` |
| 114.44 | 322725 | 0.07 | 0.04 | 4m08 | Space 1 | ['Nala Sinephro'] ·new | `5xYR2G6YOEzX2X9asFUrOE` |
| 114.53 | 374848 | 0.11 | 0.09 | 4m59 | Into The West | ['Jamie Duffy', 'Patrick Dexter'] ·new | `2CLl554LL7Sy7foC7kJIfw` |
| 114.64 | 863428 | 0.95 | 0.67 | 4m08 | Not Afraid | ['Eminem'] ·new | `7Ie9W94M7OjPoZVV216Xus` |
| 114.64 | 309073 | 0.91 | 0.93 | 4m39 | Obsessed | ['Kaitlyn Aurelia Smith'] ·new | `36OVXxK2GrImDb4Q88hEun` |
| 114.97 | 452239 | 0.47 | 0.04 | 3m37 | Burn | ['Juice WRLD'] ·new | `1X8E4vVoOM3BpSQlEDSjjM` |
| 115.01 | 223963 | 0.48 | 0.16 | 6m29 | Sireli | ['Viken Arman'] ·new | `3zB7v4Ym9QT6QkionWF1L2` |
| 115.13 | 839096 | 0.41 | 0.33 | 4m07 | Fire On Fire | ['Sam Smith'] ·new | `7t3Xdbufg7q2onVsR8RBdY` |
| 115.36 | 193538 | 0.15 | 0.17 | 7m32 | Distance | ['nthng'] ·new | `4ToxifdaXTKVEimXSWBIsk` |
| 115.86 | 380088 | 0.72 | 0.38 | 2m39 | Fascination | ['Gaston'] ·new | `47WewSqip6G4BSSi8V8O8N` |
| 116.00 | 497650 | 0.68 | 0.63 | 3m40 | LETAL | ['Peso Pluma', 'Junior H', 'Gael Valenzuela'] ·new | `4TPmu6ABGoRkb0UIwc177k` |
| 116.01 | 331494 | 0.63 | 0.23 | 6m56 | Aldebaran - Original | ['Hraach', 'Armen Miran'] ·new | `6T6prTkN0PgnGPdW7lZ7Jv` |
| 115.97 | 315073 | 0.74 | 0.57 | 2m37 | There Is No Time | ['Gaston'] ·new | `6XqCoKJDqJjlVuThWcnVYx` |
| 116.02 | 63814 | 0.61 | 0.09 | 5m55 | Dreaming Youth | ['Mano Le Tough'] | `4ZDCwk2dZbmanrnASU5RFZ` |
| 116.05 | 280307 | 0.05 | 0.20 | 1m56 | have you ever loved somebody so much | ['acronym.', 'golden dust'] ·new | `64clR8xPCIOCWTHBYqfLL6` |
| 116.26 | 827186 | 0.50 | 0.11 | 3m26 | Against All Odds (Take a Look at Me Now) - 2016 Remaster | ['Phil Collins'] ·new | `63CHa6rmamv9OsehkRD8oz` |
| 116.99 | 311741 | 0.71 | 0.81 | 2m21 | Холодный подонок | ['NEEL'] ·new | `675g8OrT6xpBv2Bl64c054` |
| 117.01 | 267709 | 0.49 | 0.58 | 7m11 | Can't Stop | ['Eagles & Butterflies', 'Coloray'] ·new | `3M9rcIxTMj35qPyqtNeLe5` |
| 117.00 | 206489 | 0.59 | 0.49 | 7m14 | Agatha - Original | ['DAVID AUGUST', 'DAVID AUGUST'] | `22QqdID63vXQ8rqT4TKwSy` |
| 116.98 | 164187 | 0.76 | 0.26 | 9m54 | Enough to Believe - Eagles & Butterflies Remix | ['Bob Moses', 'Eagles & Butterflies'] ·new | `5EU8zef0iJH3xc39SbynXc` |
| 116.99 | 159531 | 0.84 | 0.35 | 3m05 | Trap [Feat. Lil Baby] | ['Lil Baby', 'SAINt JHN'] ·new | `46KjZQkVOB5rvzSCGKJrIO` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0IqkWXCRcAAyZm0GsijtEA` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0nIbSZ4o2L2gtwWtKwmnZP` |
| 117.97 | 513087 | 0.69 | 0.77 | 2m06 | LOCA LOCA | ['RUSSI', 'Palm Monkey'] ·new | `40BiHLp1GLzVwa48xbGQn3` |
| 118.04 | 485937 | 0.59 | 0.06 | 4m38 | Rose Rouge | ['Jorja Smith', 'Joy Orbison'] ·new | `6XM6FI6rPJBnhoF6heNHeN` |
| 118.00 | 392339 | 0.91 | 0.04 | 9m56 | High Seas | ['Sainte Vie'] ·new | `3vIN77NsPlbqUOYC0DZBvo` |
| 118.00 | 355997 | 0.26 | 0.05 | 3m02 | The Big Ship - 2004 Remaster | ['Brian Eno'] ·new | `2d9KBVxb6bUfVCjjv1JAVe` |
| 118.01 | 349415 | 0.90 | 0.45 | 4m53 | Naboo - Dorothys Fortress Remix | ['Hot Since 82', 'Miss Kittin', 'Dorothys Fortress'] ·new | `3bmWxCjl9dTRLyW9mRwLvB` |
| 118.00 | 285650 | 0.59 | 0.82 | 6m41 | Love's Got Me High - Marc Romboy's Systematic Soul Mix | ['Terrence Parker', 'Marc Romboy'] | `6khiPXapuKJt8npyZXhL0Q` |
| 118.01 | 106177 | 0.35 | 0.46 | 5m38 | Lost In Fades | ['Innellea', 'Ameli (DE)'] | `6RhLucuBZEv4IuBvkpLdAM` |
| 117.99 | ? | 0.66 | 0.65 | 7m21 | Drop Me a Line - Mano Le Tough Remix | ['Mano Le Tough', 'Midnight Magic'] | `1v1fNoS1h5KGwOopD03JbG` |
| 118.05 | 416677 | 0.33 | 0.24 | 3m40 | Growing Pains | ['Kyndal Inskeep'] ·new | `4huSqh7wFcvybv8vRWmfMf` |
| 118.57 | 239568 | 0.36 | 0.41 | 1m26 | Nolove - Mixed | ['Etapp Kyle'] ·new | `6665u8w18S6NUzSMq635Sw` |
| 119.03 | 435494 | 0.69 | 0.80 | 3m53 | All This Love | ['Bibio', 'Alan Braxe', 'Braxe + Falcon', 'DJ Falcon'] ·new | `6Pq4GUlLHeEvtxDE7QJLPE` |
| 119.00 | 332136 | 0.69 | 0.94 | 3m07 | My City's On Fire | ['Jimi Jules'] ·new | `4naKJYQsRnQcBvYcgAGivQ` |
| 119.01 | 303437 | 0.52 | 0.84 | 6m19 | Der Tanz Der Gluehwuermchen | ['Dominik Eulberg'] ·new | `4bHF9OLrhq26zhCjQfQkqG` |
| 119.01 | 226619 | 0.61 | 0.56 | 6m00 | Claire | ['Guy Gerber', 'Clarian', 'Guy Gerber', 'Clarian'] ·new | `3TMk1r1E9iz60vvsRXtNU2` |
| 118.97 | 226297 | 0.26 | 0.03 | 6m29 | Motoc | ['Loscil'] ·new | `7j4cdrK7lj8V9jRa9fc41w` |
| 119.00 | ? | 0.41 | 0.16 | 4m25 | Light On | ['RY X', 'Howling', 'Frank Wiedemann'] | `1irNKe0QDjrAx3ous0sl5Y` |
| 119.57 | 238697 | 0.14 | 0.49 | 3m11 | HYMN IV | ['DAVID AUGUST'] | `3Af4YIMW3rqGvrAiKlAOcs` |
| 119.98 | 662036 | 0.13 | 0.07 | 2m38 | Kids | ['Kyle Dixon & Michael Stein'] ·new | `68gzf3AleOyt4NlKwpV0MY` |
| 119.97 | 626795 | 0.77 | 0.63 | 2m36 | Numb | ['Marshmello', 'Khalid'] ·new | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.02 | 623218 | 0.56 | 0.36 | 4m49 | Spanish Guitar | ['Toni Braxton'] ·new | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.03 | 547884 | 0.85 | 0.38 | 3m16 | Wherever You Are | ['Nitefreak', 'Vidojean X Oliver Loenn'] ·new | `4FspiRiJy5dtV2jaqsBMS5` |
| 120.00 | 440777 | 0.83 | 0.58 | 4m28 | Out of Touch - Avangart Tabldot Remix | ['Daryl Hall & John Oates', 'Avangart Tabldot'] ·new | `7kLcweCtDiEDN52QEEAmrw` |
| 120.02 | 433238 | 0.89 | 0.23 | 3m50 | Believe | ['Super Flu'] ·new | `5JIC3AqDuyFtva4oExpNcx` |
| 120.03 | 425191 | 0.77 | 0.51 | 3m33 | Back To Life | ['Adriatique', 'Jaimes', 'Samm (BE)'] | `1FA0Adwe8FnRNpja1KYyT5` |
| 119.98 | 291690 | 0.45 | 0.31 | 6m50 | No One Gets Left Behind - Konstantin Sibold Remix | ['DJ Yellow', 'Konstantin Sibold', 'Flowers and Sea Creatures'] | `4XyU0ejVdU766tdJ0EnIiP` |
| 120.01 | 275637 | 0.62 | 0.46 | 6m08 | All In A Dream - Extended Mix | ['LP Giobbi', 'DJ Tennis', 'Joseph Ashworth'] | `1IkPg6cCScDHqSbbq61IXA` |
| 120.00 | 256287 | 0.81 | 0.51 | 7m07 | Primative People - Tale Of Us Remix | ['Mano Le Tough', 'Tale Of Us'] | `447hIum9e6lQ5tLfa35a4y` |
| 119.99 | 218848 | 0.82 | 0.43 | 3m19 | Desire | ['Adriatique', 'Marino Canal'] | `4RK3K3tMjzyLbszKzqyAsi` |
| 120.00 | 89825 | 0.66 | 0.46 | 6m40 | Ricordi - Rødhåd Remix | ['Tale Of Us', 'Rødhåd'] | `2OmFoGiKQhaDddkxIyb4LI` |
| 120.00 | 89212 | 0.61 | 0.03 | 6m22 | Reach | ['Marino Canal', "David O'Dowda"] | `2jcUY91lEoh1eYA2jDGJw4` |
| 120.00 | 81618 | 0.83 | 0.66 | 3m46 | So | ['Mano Le Tough'] | `14nUTHoq6kIzWaoKuhPQG9` |
| 120.02 | ? | 0.77 | 0.05 | 5m30 | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| 120.01 | ? | 0.82 | 0.11 | 6m30 | Moth To A Flame (feat. The Weeknd) - Adriatique Remix | ['The Weeknd', 'Swedish House Mafia', 'Adriatique'] | `1G3kwVs3JHqN5UPiFXcAID` |
| 120.00 | ? | 0.47 | 0.46 | 7m54 | 6 Degrees - Tale Of Us Remix | ['Fiora', 'Tale Of Us', 'Audiofly', 'Fiora', 'Tale Of Us', 'Audiofly'] | `3iEEFmpTWM5iX7IPYQpcp7` |
| 121.04 | 429389 | 0.75 | 0.38 | 4m50 | Safe | ['Monkey Safari'] ·new | `4PKp0KbO2W70oAXc43O3RG` |
| 121.00 | 373450 | 0.74 | 0.30 | 3m48 | Hide U | ['Marten Lou', 'Kosheen', 'Isidoros'] ·new | `4V5CI7i0zZJxXUgwzfjuDI` |
| 121.01 | 349415 | 0.95 | 0.92 | 5m13 | Naboo | ['Hot Since 82', 'Miss Kittin'] ·new | `4USLGNbRll2M1H9WFuNF6M` |
| 121.00 | 291673 | 0.90 | 0.40 | 9m19 | Son of Sun | ['Sébastien Léger'] ·new | `5PCboIae5YKw20tANozE2f` |
| 120.98 | 242272 | 0.30 | 0.17 | 11m23 | Blue Ba-Ya | ['Jon Hassell'] ·new | `5dStEB8lv0IYravjnzfMWS` |
| 121.00 | 241891 | 0.60 | 0.22 | 9m01 | Madeleine | ['Konstantin Sibold'] | `53ibRjjP5fWlD4yPp1OmKm` |
| 121.01 | 230631 | 0.29 | 0.18 | 5m54 | Buteo | ['Recondite'] | `2j9LkYpcExkrmmfHKzVOGy` |
| 121.03 | 201199 | 0.76 | 0.48 | 4m09 | Never Alone (ft. Dix_On The Phone) | ['Jimi Jules', 'Dixon'] | `3nvbuSK7WPDwpyXNAv5sYO` |
| 121.00 | 115045 | 0.55 | 0.41 | 9m04 | Kerberos - Original Mix | ['Stephan Bodzin', 'Marc Romboy'] | `5dxVa2HfMjJ6UNCPsXJOdD` |
| 121.00 | 81372 | 0.65 | 0.06 | 4m11 | Madeleine - Radio Edit | ['Konstantin Sibold'] | `1neODv80ik9Z8ou6eq2SKj` |
| 121.00 | ? | 0.60 | 0.22 | 9m01 | Madeleine - Original Mix | ['Konstantin Sibold'] | `2u6eyFBB90k5zKIL3zNGHF` |
| 121.00 | ? | 0.48 | 0.47 | 6m17 | Come Easy (feat. Sarah Palin) - DAVID AUGUST Remix | ['DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker', 'DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker'] | `01EV7u4I8mUIs6p3GqnVwt` |
| 121.10 | 212051 | 0.04 | 0.06 | 2m36 | The way her hair falls | ['Grouper'] ·new | `0uwDgbSX1wIBVMSv4yHUKN` |
| 121.30 | 136381 | 0.40 | 0.38 | 6m00 | Oblivion | ['Mano Le Tough', 'WhoMadeWho'] | `2hM018N10PBVAfWKOnKY6K` |
| 121.66 | 281706 | 0.65 | 0.76 | 3m54 | Glorious Game | ['KIRBY', 'Black Thought', 'El Michels Affair'] ·new | `1EbvT0QXJmpAFCv8uoR8qT` |
| 121.98 | 478587 | 0.65 | 0.05 | 5m37 | Surrender (feat. Curtis Harding) | ['RÜFÜS DU SOL', 'Curtis Harding'] ·new | `1qX3kSjUNJkUlVSPDXGGP1` |
| 122.00 | 419724 | 0.83 | 0.04 | 4m37 | Disappear Again | ['Jan Blomqvist', 'Beobê'] | `4oPSYpWsIeoE63CCIC9Jul` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] | `4YlPfwx8aqehj7eSAhtS23` |
| 122.02 | 283230 | 0.67 | 0.46 | 4m27 | Our Broken Mind Embassy | ['Jan Blomqvist'] | `6Oj89UHfmYp9yR4t0t1q8F` |
| 121.99 | 281254 | 0.70 | 0.44 | 9m28 | Lanarka | ['Sébastien Léger'] ·new | `3CoXzpJExs6A23Y9r8WM4c` |
| 122.00 | 188238 | 0.78 | 0.20 | 4m44 | Freedom | ['Mind Against', 'Dyzen'] | `5BbnrO364L4mMCp5zSbTKc` |
| 122.00 | 143093 | 0.50 | 0.07 | 6m13 | Vanishing | ['Tale Of Us', 'Fideles'] | `0ycTj4BB8FFmFL6tWw7m6N` |
| 122.00 | 136176 | 0.86 | 0.51 | 3m19 | WORKOUT I | ['DAVID AUGUST'] | `5xDG76yP96AWoBMaX9Hfbs` |
| 122.00 | 112404 | 0.77 | 0.16 | 5m46 | Every Day | ['Marc Romboy', 'Bodai'] | `2pwlVdMGPKB23qWzjX63mq` |
| 122.00 | 104186 | 0.62 | 0.12 | 6m24 | I See Myself in You | ['Mano Le Tough'] | `1JASHNmZJE33YmshRRV5eI` |
| 122.00 | 74157 | 0.45 | 0.18 | 6m08 | Uvanet | ['Chris Avantgarde', 'Recondite'] | `6VgC7VWTfOJauZRjkwA6ZU` |
| 122.00 | ? | 0.97 | 0.19 | 3m13 | 10 Breaths - Francis Mercier Remix | ['Francis Mercier', 'Fideles', '88Birds'] | `5JxaVkaCKwXuQFnSgJdU6C` |
| 122.00 | ? | 0.61 | 0.42 | 6m29 | Lover - Jimi Jules Electro Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `229h5RHIeGz83Wq3TtC2dw` |
| 122.04 | ? | 0.47 | 0.74 | 4m12 | Lover - Jimi Jules Lo-Fi Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `5sbfNjEMrc7yzgKQUhDAgO` |
| 122.09 | 821012 | 0.95 | 0.58 | 4m40 | Born in the U.S.A. | ['Bruce Springsteen'] ·new | `0dOg1ySSI7NkpAe89Zo0b9` |
| 122.06 | 367217 | 0.57 | 0.69 | 7m01 | I Feel Space | ['Lindstrøm'] ·new | `2XwqNJ0IynowN5SEk3A6wP` |
| 122.46 | 349684 | 1.00 | 0.36 | 3m54 | Panophobia | ['The Agonist'] ·new | `15Z6TZ31FX5jiPimWX5LtC` |
| 122.99 | 537007 | 0.38 | 0.30 | 5m41 | Hypnotized | ['Oliver Koletzki', 'Fran'] ·new | `0V2GX0aukyZMt6nSMxfOJk` |
| 123.03 | 521836 | 0.81 | 0.73 | 3m58 | Trippy Yeah | ['Black Coffee', 'Jimi Jules'] ·new | `1CM0kiqrtCSHClFjTccTOb` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] | `5BfmbGA0K89froxm1kNBF1` |
| 122.97 | 467735 | 0.73 | 0.73 | 3m52 | High | ['Sir Sly'] ·new | `17aDyX39gb1iV1ZWvD1ffE` |
| 122.99 | 357926 | 0.79 | 0.22 | 3m26 | Late at Night | ['Mind Against', 'Anakim', 'HUMAN404'] | `0I5kavrL6aUxqMVYdtrReQ` |
| 123.01 | 335040 | 0.55 | 0.13 | 5m06 | Pieces | ['RY X', 'Howling', 'Frank Wiedemann'] | `5FqkzIYfV8lCZzO61wou0D` |
| 123.01 | 307893 | 0.67 | 0.68 | 8m27 | Dream Machine | ['Dominik Eulberg', 'Essáy'] ·new | `5ekNKqNTF8reaoGIzT2J5j` |
| 123.01 | 268349 | 0.79 | 0.07 | 4m46 | Last Night - Fideles Remix | ['Rivo', 'Fideles'] | `3hLynaOFj7Pj8rYUj5ujpP` |
| 123.00 | 243929 | 0.80 | 0.06 | 3m56 | Real, You Know?! | ['DJ Koze', 'Mano Le Tough'] | `5sjsIBzfE5cfRj8XBkk5B8` |
| 123.01 | 230026 | 0.55 | 0.10 | 4m32 | See You In Dreams | ['Fideles', 'Be No Rain'] | `3Qpu1wWIAot60NJc2gbUUW` |
| 123.00 | 226152 | 0.78 | 0.92 | 4m03 | Han Jan - Edit | ['Peggy Gou'] | `0R7KkoK3CRaKwb9gYeH1st` |
| 122.99 | 216451 | 0.73 | 0.63 | 5m45 | Bridges In The Sky (feat. Maurits Colijn) | ['Colyn', 'Maurits Colijn'] | `2r9YISB3SpXkEsNF1iceu6` |
| 123.01 | 179134 | 0.57 | 0.51 | 9m47 | Counting Comets (Ruede Hagelstein Remix) | ['Marc Romboy'] | `5jwwn7vbq0RHF6IBOuPqC7` |
| 123.02 | 175278 | 0.63 | 0.36 | 6m32 | All I Ever Wanted | ['Adriatique', 'Marino Canal'] | `73RyhUtQnXgHB0Ko51EniR` |
| 122.99 | 154952 | 0.51 | 0.16 | 6m21 | River - Adriatique Remix | ['Stephan Bodzin', 'Adriatique'] | `215z00CrTsmjBop1O4kbWz` |
| 123.00 | 151205 | 0.77 | 0.06 | 6m54 | All The Little Things - Undercatt Remix | ['Giorgia Angiuli', 'Undercatt'] | `6pxGh4VRJmkswOKKpmepbs` |
| 123.03 | 148926 | 0.74 | 0.10 | 4m16 | Martian | ['Colyn'] | `1RGeDvetEUCGQBlGsBQHdq` |
| 122.98 | 112678 | 0.47 | 0.78 | 5m00 | Boreal | ['Shall Ocin'] | `2jhNFsCzqbgxFzg2ogvjFk` |
| 123.00 | 106430 | 0.23 | 0.15 | 7m41 | Unfold | ['Marino Canal'] | `2ceAES8GVnawE9qylOXKsT` |
| 123.02 | ? | 0.39 | 0.24 | 4m10 | Oblivion - Mixed | ['Mano Le Tough', 'WhoMadeWho'] | `0DNSRgikyprnWT9nRLhuU1` |
| 123.01 | ? | 0.60 | 0.42 | 6m21 | Need You Now - Adriatique Remix | ['RY X', 'Adriatique', 'Howling', 'Frank Wiedemann'] | `0bU7RBZ1tkm8XXZzDrdsMC` |
| 123.01 | ? | 0.60 | 0.24 | 5m00 | Around - Dixon Re-structure | ['Nandu', 'Ida Corr', 'Dixon'] | `3R0PBZGBL7YSTgmSYG1anY` |
| 123.06 | 705544 | 0.79 | 0.57 | 4m18 | Love Song | ['Sara Bareilles'] ·new | `4E6cwWJWZw2zWf7VFbH7wf` |
| 123.14 | 401105 | 0.12 | 0.04 | 4m54 | Space 2 | ['Nala Sinephro'] ·new | `3I6J7zLXCGDwqm0PaNKqWI` |
| 123.94 | 394712 | 0.90 | 0.57 | 2m58 | MEANT TO BE | ['glaive', 'Tiffany Day'] ·new | `7zJxlGeNQU0ABxIifFTStj` |
| 124.00 | 569093 | 0.90 | 0.62 | 3m02 | Lose My Mind | ['Jamie Jones', 'Constance Power'] ·new | `5cJZzpcqdwkUvD2f88wcgS` |
| 123.98 | 508159 | 0.91 | 0.12 | 5m00 | The Coup | ['MEUTE', 'Henrik Schwarz'] ·new | `7mY1LR71yeCJWYcNGT5xMF` |
| 123.96 | 496447 | 0.71 | 0.51 | 3m49 | Both Of Us - Edit | ['Jayda G'] ·new | `75rGONmoi48LLYBFaGiYsv` |
| 124.01 | 469956 | 0.82 | 0.73 | 3m47 | Don't Waste My Time | ['Âme', 'Jens Kuross', 'Trikk'] | `2fczhPC8VXDGpDJDzesG3e` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| 124.03 | 438118 | 0.53 | 0.11 | 3m37 | More | ['Jan Blomqvist', 'Elena Pitoulis'] | `7CuXB3Dr61IvDFEWfqG3sE` |
| 124.00 | 429389 | 0.72 | 0.60 | 8m22 | Safe | ['Monkey Safari'] ·new | `7v2iUsHqHR1VNLODNUkTOz` |
| 124.01 | 372157 | 0.61 | 0.08 | 7m45 | Zulu | ['Stephan Bodzin'] | `3MDEbfPekrI2EzxFTUzu5m` |
| 124.00 | 342469 | 0.96 | 0.05 | 5m06 | Along Came Polly (Konstantin Sibold, ZAC, CARMEE Remix) | ['Konstantin Sibold', 'Rebūke', 'ZAC', 'CARMEE'] | `5EkSIWWEX7zkFTtSO28vT7` |
| 123.98 | 333423 | 0.91 | 0.04 | 3m24 | Midnight Sun | ['Jan Blomqvist', 'Natascha Polké'] | `5H5wa2EQJyOkR0ghHZDcNI` |
| 124.00 | 319284 | 0.58 | 0.14 | 5m02 | better | ['Joy Orbison', 'Léa Sen'] ·new | `7oNOKWpTqTnTJeyLwkwWqN` |
| 124.01 | 305049 | 0.94 | 0.28 | 3m47 | Overture | ['Mind Against', 'Jos & Eli'] | `49T4tjyFAyzi1CxRNeja89` |
| 123.97 | 251549 | 0.74 | 0.06 | 4m04 | Away With Me - Fideles Remix | ['Ross Quinn', 'Fideles'] | `2i2jrx6EIQCSQx1SquJ2l0` |
| 123.99 | 240969 | 0.85 | 0.47 | 4m05 | Talking | ['Massano'] | `53pGJNOTQbGhDSgETn8h1K` |
| 124.01 | 236684 | 0.72 | 0.22 | 7m45 | North Star | ['Tale Of Us'] | `7HTTX1bAueqIsakTgH5len` |
| 123.98 | 222758 | 0.80 | 0.08 | 4m59 | Reflected Wisdom - Five Phases Project - 4 / 5 | ['Innellea'] | `7yU6xmRV36pHpsGTO9QMli` |
| 123.99 | 217517 | 0.94 | 0.04 | 8m20 | Trigger Your Sense - Undercatt Remix | ['Glowal', 'Undercatt'] | `0TWFRTwUl84ZRGvZOlcpYW` |
| 123.98 | 201339 | 0.57 | 0.17 | 3m37 | Never (Colyn Remix) | ['Joris Voorn', 'Colyn'] | `2LAgN5956cEbkUARGV4xaE` |
| 123.97 | 175426 | 0.79 | 0.47 | 4m57 | We Could Be Love - Fideles Remix | ['Hayden James', 'AR/CO', 'Fideles'] | `6u4O8qYi83mw1ECH8UkDjD` |
| 123.99 | 150386 | 0.89 | 0.42 | 6m55 | Obris | ['Shall Ocin'] | `4sMZRdsxNpAN5zmUOmYFXd` |
| 124.03 | 148827 | 0.46 | 0.36 | 7m19 | As If To Say | ['Mano Le Tough'] | `5RFkE7ft6raJIzIhJCZ6yx` |
| 124.04 | 146435 | 0.45 | 0.04 | 4m43 | Gordon - Atmo Version | ['DJ Tennis'] | `3iC3Ih4Z4zok0iak2IxYZQ` |
| 124.01 | 111448 | 0.65 | 0.46 | 6m34 | Icon - Shall Ocin Remix | ['Betical', 'Shall Ocin'] | `0vT7fkRnp7y7qiEmYHVKUz` |
| 124.00 | 105542 | 0.75 | 0.57 | 5m17 | Split | ['Undercatt'] | `6DToNuNUNCnksssin8KomZ` |
| 124.00 | 102418 | 0.72 | 0.21 | 3m48 | Respect Me | ['Lazarusman', '8Kays'] | `4LmH6inyhNTxrEJvRxvXw8` |
| 124.01 | 92538 | 0.63 | 0.25 | 6m20 | Solaris - Undercatt Remix | ['Moonwalk', 'Undercatt'] | `64R5nizEfE6iDvt6lQj27v` |
| 124.01 | 82736 | 0.95 | 0.06 | 3m52 | Vortex - Edit | ['Undercatt'] | `4fzLlGTbWilFNHLwniPzCx` |
| 123.97 | 68966 | 0.81 | 0.41 | 7m03 | I Am a Dancer - Skatman Remix | ['Marc Romboy', 'Skatman', 'C.A.R.'] | `2Yf9B8lnLfZ4cLMuae38CG` |
| 124.00 | 22975 | 0.88 | 0.09 | 5m11 | Unite (feat. Sandhaus) | ['SANDHAUS', 'Undercatt'] | `56sgFLEpybDF9AbXujAqse` |
| 124.00 | ? | 0.83 | 0.04 | 5m51 | Cafe Del Mar (VONYC Sessions 862) - Tale Of Us Remix | ['Tale Of Us', 'Paul van Dyk'] | `3HlgzwEeXWfryuhuB5k6Ok` |
| 123.99 | ? | 0.67 | 0.13 | 3m56 | Inside - Jerome Isma-Ae Remix | ['Jerome Isma-Ae', '8Kays', 'Diana Miro'] | `5kua8KlgGDC38pnLB5GYZ1` |
| 123.99 | ? | 0.82 | 0.11 | 5m08 | Respect Me - Rodriguez Jr. Remix | ['Rodriguez Jr.', 'Lazarusman', '8Kays'] | `3idzZymcIlk0Icn8zeq5pX` |
| 125.00 | 904635 | 0.74 | 0.13 | 4m07 | I Really Want to Stay at Your House | ['Rosa Walton', 'Hallie Coggins'] ·new | `7mykoq6R3BArsSpNDjFQTm` |
| 124.99 | 881873 | 0.40 | 0.94 | 2m00 | LUNCH | ['Billie Eilish'] ·new | `629DixmZGHc7ILtEntuiWE` |
| 125.02 | 737772 | 0.25 | 0.15 | 4m58 | BITTERSUITE | ['Billie Eilish'] ·new | `7DpUoxGSdlDHfqCYj0otzU` |
| 125.02 | 515750 | 0.61 | 0.07 | 3m36 | Gravity (feat. Laura Korinth) - Edit | ['Boris Brejcha', 'Laura Korinth'] ·new | `30WnQsvwFeYEd9k08vV7Dl` |
| 125.01 | 470654 | 0.93 | 0.27 | 3m47 | Whisper To Me | ['Jimi Jules', 'Modern Tales'] ·new | `4fJj5d2sms5UUsFyvrNjwr` |
| 125.00 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] | `4bJ7hDIjOucR0hGDEaVBOr` |
| 125.00 | 414616 | 0.63 | 0.40 | 7m35 | Ginger | ['Boris Brejcha'] ·new | `16lQpZjF3WfsPOo7tJJ8rF` |
| 125.00 | 347316 | 0.65 | 0.63 | 6m43 | Britannia | ['Undercatt'] | `74Yrlq2CTZMeOD9mi6HPQN` |
| 124.97 | 280913 | 0.95 | 0.04 | 4m42 | Perception | ['Chris Avantgarde'] | `1ekuYNPiJXmXqb92TORiPX` |
| 124.99 | 224293 | 0.48 | 0.10 | 8m18 | Nothing Like You | ['Stephan Bodzin', 'Luna Semara'] | `7ujvbItuOqPEA659UYI6xh` |
| 124.99 | 202453 | 0.79 | 0.06 | 7m43 | It's All Over | ['Colyn'] | `72TEUKkFT1sBWGG4jw5QTD` |
| 125.01 | 166928 | 0.74 | 0.45 | 7m42 | Exhilaration - Shall Ocin Remix | ['Solee', 'Shall Ocin'] | `2Hslrcg7tm6YRP4f7ohSHG` |
| 124.99 | 153126 | 0.56 | 0.41 | 6m55 | Freakin' - Original | ['Marc Romboy', 'Blake Baxter'] | `3iyYkvYTaPTCK4NEKZxcci` |
| 125.00 | 143155 | 0.64 | 0.08 | 5m02 | Part Of Me | ['Kevin de Vries', 'Y do I'] | `1RU86zP9rjDtmrOZ2DSJ8H` |
| 125.02 | 142915 | 0.46 | 0.09 | 6m35 | Forgiveness - Innellea's CP Needs More Interfering Noise Remix | ['Max von Sternberg', 'Innellea'] | `5FvDi7pnXcsTGxyzIEcpl1` |
| 125.00 | 83177 | 0.70 | 0.18 | 6m11 | Roccodrillo - Shall Ocin remix | ['Fiberroot', 'Shall Ocin'] | `1D6F7vYMlHW3Zm7c8RVsq1` |
| 124.98 | 77020 | 0.58 | 0.04 | 3m43 | Big Trip Believing | ['Mano Le Tough', 'Matador'] | `3xe8P71ZbZ7fc6UQbb8lfh` |
| 125.00 | ? | 0.84 | 0.07 | 8m50 | All That Matters - ARTBAT Remix | ['ARTBAT', 'Kölsch', 'Troels Abrahamsen'] | `6MUrwiKZCEc80rbKU7cvbd` |
| 125.01 | ? | 0.72 | 0.07 | 7m16 | Callisto - Ben Böhmer Remix | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `325VVodN2bVcByGxLyybTK` |
| 124.96 | ? | 0.97 | 0.32 | 3m58 | We Are The People - ARTBAT Remix | ['ARTBAT', 'Empire of the Sun'] | `7p7gqBkkvDFIepji8U0Lgh` |
| 124.98 | ? | 0.55 | 0.12 | 8m05 | Howling - Âme Remix | ['RY X', 'Âme', 'Howling', 'Frank Wiedemann', 'Frank Wiedemann', 'Ry'] | `78jIj6Ph2364zg1ZVIvbIN` |
| 125.50 | 112745 | 0.87 | 0.03 | 6m05 | Tide | ['Recondite'] | `7oDiMDVGDBPc05gOxMUn1D` |
| 126.00 | 600991 | 0.90 | 0.59 | 4m06 | Verano En NY | ['Toman'] ·new | `7DxrTNmUprBMQ0RV45xreb` |
| 126.02 | 530486 | 0.77 | 0.48 | 4m20 | Believe in yourself | ['CHRIS STASSY'] ·new | `4tRCKUkdpbcTvnFW57CX9C` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time - feat. Jules Buckley | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `4d2Gndzn9dnmUC8jIzI9d4` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time (feat. Jules Buckley) | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `0f69kmykZGERLzywXJQ983` |
| 126.02 | 424486 | 0.64 | 0.19 | 4m54 | Safe - Joris Voorn Remix | ['Joris Voorn', 'Monkey Safari'] ·new | `2cVGCUx6xnmcdIz2Ns9OLw` |
| 126.05 | 423585 | 0.87 | 0.84 | 3m11 | Verano Azul | ['Juan Magán'] ·new | `5kFCvx7eXC6zNaJXQm3fM9` |
| 126.00 | 402154 | 0.41 | 0.12 | 7m18 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] ·new | `3YxirtiBfwkRpdkqlEosoL` |
| 126.01 | 395871 | 0.70 | 0.04 | 6m22 | Oblivion | ['Boston 168'] ·new | `0ATgXupGnDl3MYIUC8MpfS` |
| 125.99 | 314609 | 0.81 | 0.04 | 3m54 | Time (feat. Jules Buckley) - Edit | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `0fTyEzi3tnz8z6VwNs7Mpf` |
| 125.99 | 306933 | 0.91 | 0.18 | 3m33 | Friend Of Mine | ['Agents Of Time', 'Ross Quinn'] | `5Bw4Yuk88dpRkFdiVSoJ7M` |
| 126.00 | 292004 | 0.60 | 0.65 | 5m21 | Dark Song | ['Tale Of Us', 'Tale Of Us'] | `4O2xx1GL1WIhqZIwIJauPY` |
| 126.00 | 287188 | 0.86 | 0.48 | 3m20 | Do It Again - Massano Remix | ['The Chemical Brothers', 'Massano'] | `02f2n3usAnFXyRejWROsHs` |
| 125.99 | 232915 | 0.86 | 0.04 | 3m57 | Uno Y Cuatro | ['Agents Of Time'] | `1TLbo5g8bNTqKRjYjUqDSO` |
| 125.97 | 225459 | 0.88 | 0.40 | 3m26 | Only Human | ['Agents Of Time'] | `22uFagCnhvRwZ0zM1OtYbO` |
| 125.98 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & Artbat Remix | ['Marc Romboy', 'Stephan Bodzin', 'ARTBAT', 'Shall Ocin'] | `1CgZ0pKxdBB9trUYULmKSs` |
| 125.98 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & ARTBAT Remix | ['Marc Romboy', 'Stephan Bodzin', 'Shall Ocin', 'ARTBAT'] | `4YaUvrLxqKLCyLPpPbSdfs` |
| 126.00 | 189424 | 0.92 | 0.39 | 3m36 | Day 'N' Night | ['Konstantin Sibold', 'Adam Sellouk'] | `1nXJn2Sy4d1fdu1VHeJOnd` |
| 125.99 | 185855 | 0.78 | 0.21 | 5m44 | We Are Your Friends | ['Undercatt'] | `3qAElDyuiy12mNq441pRRk` |
| 126.00 | 165030 | 0.86 | 0.37 | 5m39 | KIDS - Undercatt Remix | ['Kölsch', 'Neon Capital', 'Undercatt'] | `38AQsCtT6RScepHqFA43ds` |
| 126.02 | 135915 | 0.68 | 0.04 | 6m25 | Intelligence - Toto Chiavetta Remix | ['Marc Romboy', 'Toto Chiavetta'] | `6MFewCIrcIej0wcVj7iVIH` |
| 126.00 | 116805 | 0.75 | 0.17 | 3m19 | Colapso | ['Shall Ocin'] | `7nQG8LCK4GlYL0cPUW7v6C` |
| 125.98 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `78cqRhOvekGl76Pdn7t2rq` |
| 125.98 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `6LxFU4hWDevWgpl8C70pD4` |
| 125.99 | 33192 | 0.85 | 0.03 | 6m07 | Ens Lucis | ['Recondite'] | `4sk6hDeVfL3nBLCnCyfqhm` |
| 126.01 | 22716 | 0.67 | 0.34 | 6m13 | Jackin - Shall Ocin Remix | ['Christian Smith', 'John Selway', 'Shall Ocin'] | `3zIBoyqzG3S8UobIPt0wY3` |
| 126.02 | ? | 0.76 | 0.31 | 7m53 | Signs - Rødhåd Remix | ['Howling', 'RY X', 'Frank Wiedemann', 'Rødhåd'] | `74hpO9h4PYyG6KLvtWBc33` |
| 126.02 | ? | 0.89 | 0.75 | 4m56 | MZ - Mano Le Tough Remix | ['Mano Le Tough', 'Sascha Funke'] | `5SGrfIAGnRnQSkw0hjTyox` |
| 127.00 | 794754 | 0.89 | 0.89 | 3m47 | Houdini | ['Eminem'] ·new | `2HYFX63wP3otVIvopRS99Z` |
| 127.01 | 471592 | 0.89 | 0.86 | 4m48 | Music is Life | ['Folamour'] ·new | `4blPk8aWh2odUS0ENW2gfr` |
| 126.98 | 469056 | 0.62 | 0.34 | 3m27 | Half On a Sack | ['Three 6 Mafia'] ·new | `0KXO9R8yUd1BJjkEWXtor4` |
| 127.00 | 233058 | 0.82 | 0.28 | 11m43 | Horse On Wheels | ['Loidis'] ·new | `7ATehGiiSP8314JNGuTo2m` |
| 127.01 | 226026 | 0.46 | 0.67 | 8m46 | Copy Plot | ['Loidis'] ·new | `3NYHTeUCOOEZferFbCjDzQ` |
| 126.98 | 137075 | 0.60 | 0.24 | 4m17 | Hey Bro | ['Fideles'] | `3PGwNzt7sph4PFuTgMYZH2` |
| 127.02 | 95408 | 0.52 | 0.08 | 3m46 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| 126.99 | 17861 | 0.82 | 0.45 | 5m50 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| 127.25 | 239001 | 0.58 | 0.55 | 1m29 | p4m . | ['cero', 'tadeoexq'] ·new | `3SrxijjgRdPVuawgwriQYx` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] | `7EdPWyTm6EtO5httz2Dcoa` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee', 'Sybil'] ·new | `39hHUnYBmyMwprzRaPODCX` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee'] ·new | `6TWbY1dq8eYtFiMiGdBlOa` |
| 128.00 | 813793 | 0.78 | 0.70 | 3m01 | Good Girl | ['Cloonee', 'Prospa', 'Tristan Henry'] ·new | `263Ecah3YA4hVZHxR2Ex9p` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.01 | 475442 | 0.91 | 0.73 | 2m40 | Tell You | ['Prunk', 'Retrouve'] ·new | `6NNPkxt8BuE0e9RAGeVYhL` |
| 127.97 | 374791 | 0.89 | 0.93 | 3m03 | The Boys | ['Kolter', 'Thalo Santana'] ·new | `4S69XjSZVQkuY0Nkhmczbr` |
| 127.99 | 264493 | 0.98 | 0.39 | 3m33 | Lost in Space | ['Konstantin Sibold', 'KAF3R'] | `2Qn6K6ytz5O3ckq4pH6oV3` |
| 127.98 | ? | 0.79 | 0.18 | 5m04 | Dots - Losless Remix | ['Samuel Miller', '8Kays', 'Losless'] | `4o8zLuWFHCYVC2aH0CxRmj` |
| 128.10 | 482831 | 0.99 | 0.61 | 2m46 | 17 | ['Miss Monique', 'Henri Bergmann', 'Mario Eighta'] ·new | `1H3ognNITW8bmuYl2BEdf1` |
| 128.87 | 889811 | 0.92 | 0.93 | 5m06 | Easy Lover | ['Philip Bailey', 'Phil Collins'] ·new | `5LYJ631w9ps5h9tdvac7yP` |
| 129.00 | 295638 | 0.92 | 0.57 | 4m02 | I'm Free Now | ['Kolter', 'Sidney Charles'] ·new | `4Dv8gl2CeH8jpOdR33VfCF` |
| 129.00 | 291744 | 0.75 | 0.63 | 4m07 | High On Me - Extended Mix | ['Jazzy', 'Rossi.'] ·new | `70NY9swhx4q4ItqngxGVUX` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.98 | 226035 | 0.93 | 0.96 | 3m25 | Can't Get Enough! - Prunk Remix | ['Soulsearcher', 'Prunk'] ·new | `2UZqXgfXXB6IwYcpd7U31W` |
| 129.01 | 222960 | 0.95 | 0.58 | 4m43 | Get My Luv | ['Luuk Van Dijk'] ·new | `2IH0H4yalA3adrcOiniBJF` |
| 128.99 | 140701 | 0.78 | 0.04 | 10m29 | Mutter | ['Konstantin Sibold'] | `0t3J66UKbK7whjKNimDkSt` |
| 129.20 | 256880 | 0.84 | 0.65 | 4m12 | Palo Alto | ['SND'] ·new | `3dSy86Uo9j3ohCVCRoH9CJ` |
| 129.47 | 674910 | 0.93 | 0.33 | 4m00 | No Love | ['Eminem', 'Lil Wayne'] ·new | `7bHT9osSq1rwT2yaImzqCi` |
| 129.99 | 756996 | 0.79 | 0.95 | 2m13 | Party Funk | ['Young Madz'] ·new | `2WOC880HHZcDB2YRgiPRuX` |
| 129.97 | 624881 | 0.73 | 0.97 | 3m00 | Bailando por Ahi | ['Juan Magán'] ·new | `0VamAmertqIxKM5axPSkCy` |
| 129.97 | 593669 | 0.63 | 0.96 | 2m51 | Ayer La Vi (BPA26) | ['Juan Magán', 'Omar Montes'] ·new | `50SSJV9VPpvO7bZwK5ZjRa` |
| 130.02 | 570318 | 0.53 | 0.74 | 3m09 | Stephanie | ['Young M.A', 'Cloonee', 'InntRaw'] ·new | `3sh2q76qsc7yLkQNmHKfQf` |
| 129.99 | 430717 | 0.43 | 0.29 | 3m30 | Familiar | ['Nils Frahm'] ·new | `5Yy0R2CLFPXfrBPLnsI1zN` |
| 129.99 | 380112 | 0.83 | 0.42 | 4m06 | Wait So Long - Agents Of Time Remix | ['Swedish House Mafia', 'Agents Of Time'] | `5LNZWPb0G57moAnwDtXQuH` |
| 130.01 | 339200 | 0.75 | 0.46 | 3m56 | Trouble Symphony | ['DJ Tennis', 'Carlita'] | `6hu6bSo7Vsu4iv1zKvlCxJ` |
| 129.99 | 72925 | 0.72 | 0.49 | 5m31 | Vait | ['Recondite'] | `7BXWu00eXFzvz7FLw9hkxy` |
| 129.99 | 53913 | 0.85 | 0.36 | 6m39 | Talking To You (Marc Romboy & André Winter Remix) | ['Josh Wink', 'Marc Romboy', 'André Winter'] | `0WAjrqMeLz454UkhCdU4lM` |
| 130.01 | ? | 0.67 | 0.56 | 3m19 | One More (feat. Ad-Apt) - Solomun Remix | ['Solomun', 'Max Styler', 'Ad-Apt'] | `7hOwCb0vcnpNRBQUoI5smE` |
| 131.00 | 543465 | 0.89 | 0.96 | 3m57 | Find The Way | ['Peggy Gou'] | `0f7ROOquhmSpNgbBeWh0hn` |
| 130.99 | 463729 | 0.95 | 0.91 | 2m17 | Liquor Store (feat. Nate Dogg) | ['Nate Dogg', 'Kolter'] ·new | `1Ofr85G2VL1z2Ge4g0R6CT` |
| 131.01 | 422409 | 0.99 | 0.81 | 3m29 | Connected By Light | ['Luuk Van Dijk', 'Sam Alfred', 'Storm Mollison'] ·new | `1HBJvNFEPWy8puFVlud8GU` |
| 131.01 | 247911 | 0.69 | 0.04 | 8m56 | Raging Earth | ['Paula Temple'] ·new | `1HtxzquFkwKr64tOmArANs` |
| 131.00 | 150775 | 0.95 | 0.97 | 2m46 | On A Roll | ['Ferra Black', 'Landis LaPace'] ·new | `2C3zS7DHsAwhQkvNPIkpLI` |
| 131.01 | 148545 | 0.93 | 0.65 | 3m06 | Reso Riddim | ['Sidney Charles'] ·new | `3gGEy7cLjmQbJuiLP9pHz9` |
| 131.07 | 199158 | 0.81 | 0.57 | 5m02 | The One | ['Ross from Friends'] ·new | `1HEAdiEtqfNwRiWLBflKgn` |
| 131.55 | 491413 | 0.12 | 0.05 | 2m41 | The Revenant Main Theme | ['Ryuichi Sakamoto'] ·new | `4QrLwgJt0OGkUFBbQKk0fL` |
| 131.92 | 339255 | 0.65 | 0.41 | 3m31 | Love Somebody | ['Mathame'] | `66RxR6rg3OoS9eZJzlXon3` |
| 131.97 | 538449 | 0.95 | 0.46 | 3m05 | Hyper Rave | ['Sidney Charles'] ·new | `4oAZsDVgeunfAxyTR782a4` |
| 132.03 | 476337 | 0.92 | 0.06 | 2m49 | Oh Baby | ['Mathame'] | `0MGcrlSuv59dCJsRr3VexL` |
| 132.00 | 459897 | 0.58 | 0.14 | 3m57 | ID700 | ['Bonobo'] ·new | `3SyiwKSFhhIAz1Bb89ihdF` |
| 132.02 | 439357 | 0.83 | 0.33 | 3m55 | Darkness | ['CHRIS STASSY'] ·new | `10UdFs85FqXVHH3pWSuvhx` |
| 132.08 | 444499 | 0.75 | 0.60 | 2m56 | AMERICAN GIRL | ['Tiffany Day'] ·new | `4mJtdc1xi7VN8Tn7c2aKvI` |
| 132.41 | 683517 | 0.58 | 0.65 | 2m55 | Somebody to Love | ['Jefferson Airplane'] ·new | `4uGIJG1jYFonGc4LGp5uQL` |
| 132.70 | 386207 | 0.86 | 0.71 | 3m53 | Won't Stop (Don't) | ['Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy', 'Chris Stussy'] ·new | `76qc2QeLJuhVPsLCOKe57q` |
| 132.94 | 449690 | 0.97 | 0.89 | 3m23 | PEOPLE IN THE PLACE | ['Silva Bumpa', 'Rossi.', 'A.B.C.'] ·new | `3Mep8LVvhULlNgkn6oTLNu` |
| 133.01 | 456539 | 0.70 | 0.79 | 3m55 | All Night Long | ['CHRIS STASSY'] ·new | `7b4twDZXjQf8gyQGSvySZd` |
| 132.99 | 356697 | 0.87 | 0.80 | 3m11 | Be Your Baby - Radio-Edit | ['Kolter', 'Sidney Charles'] ·new | `1tqdqkE1s7JMHOPuc02UmO` |
| 133.18 | 435890 | 0.06 | 0.09 | 2m46 | Because This Must Be | ['Nils Frahm'] ·new | `4CJUL27qGiX5MfHFcFpr38` |
| 133.30 | 523820 | 0.88 | 0.65 | 3m57 | Stay Fly | ['Three 6 Mafia'] ·new | `5MYFw4T2gy52pOGBN4EYHS` |
| 133.97 | 587015 | 0.79 | 0.68 | 2m52 | Desire | ['CHRIS STASSY'] ·new | `3uahZPFLqwDp0Jje5K60q4` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `3flWoQdYrWyqUsHbURIJby` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `4Ko4SzgkfEOw2aestyWDVn` |
| 133.97 | 526443 | 0.54 | 0.49 | 4m11 | Ride | ['COMA', 'Moscoman'] ·new | `3r2hLjNyBFME6AAaoNMunE` |
| 133.99 | 353046 | 0.94 | 0.04 | 3m23 | Obsidian | ['Kevin de Vries', 'Juan Elvadin'] | `7s87x3nioZJO4Yt1YIxqhQ` |
| 133.98 | 309080 | 0.20 | 0.04 | 1m13 | Peace of Mind - Intro | ['Max Specter'] ·new | `1kZlnfAL6IFrgIf6Oqd87v` |
| 133.99 | 307619 | 0.79 | 0.53 | 5m53 | Red Alert | ['Aurora Halal'] ·new | `78ll8ok1QC3egKeaDanDyA` |
| 133.97 | 297885 | 0.95 | 0.08 | 3m49 | Obsidian (ASOT 1302) | ['Kevin de Vries', 'Juan Elvadin'] | `6R4tNwwTgAkiXM551xBx0S` |
| 134.60 | 452549 | 0.60 | 0.51 | 5m06 | Creep On Me (feat. French Montana & DJ Snake) | ['GASHI', 'French Montana', 'DJ Snake'] ·new | `4s1HdR4GZb9OQtfTq1avcq` |
| 134.80 | 403237 | 0.00 | 0.04 | 6m43 | Crawling Ashore | ['Kali Malone'] ·new | `2ZoS4bCNhoFKWDaVk5Y5vC` |
| 134.96 | 514191 | 0.94 | 0.61 | 2m56 | Tomala | ['Coyote 63', 'Kreizy k'] ·new | `5xxvO8ypXHjjBh16U3GRpN` |
| 134.96 | 468239 | 0.84 | 0.53 | 3m15 | After The Rain | ['Overmono'] ·new | `0rclr5nd7iwF4rJTYRLlJq` |
| 135.01 | 247210 | 0.10 | 0.03 | 4m08 | By This River | ['Alva Noto', 'Ryuichi Sakamoto'] ·new | `4KQzj3oExtGXncGQXVPk3P` |
| 135.06 | 339036 | 0.39 | 0.33 | 4m11 | Rompecabezas | ['Aterciopelados'] ·new | `2Y2wnL1E0La36Rr2A0IF1g` |
| 135.46 | 187625 | 0.05 | 0.04 | 4m33 | Crown | ['Loscil'] ·new | `4PuiTEAljT0jb43L7nFim8` |
| 135.93 | 288350 | 0.68 | 0.21 | 4m07 | It's Over | ['Jesse McCartney'] ·new | `6KLAVFlcTrUt9IteOXzsT8` |
| 135.87 | 173310 | 0.93 | 0.42 | 6m38 | Hall Of Mirrors | ['B12'] ·new | `5MpfKZh2pjNkCkaDlvPWAv` |
| 136.00 | 613172 | 0.04 | 0.04 | 3m40 | Eulogy | ['Kyle Dixon & Michael Stein'] ·new | `5SjLRpgI7LWFzy9ggSqlkO` |
| 135.97 | 116707 | 0.88 | 0.17 | 8m06 | Chauhattar | ['Amotik', 'Tina Ramamurthy'] ·new | `2aaqeCgAlRn1Tv0DaThRuY` |
| 136.00 | 111445 | 0.63 | 0.06 | 3m28 | Eteus - K-LONE Remix | ['not even noticed', 'K-Lone'] ·new | `6W3KgMPghnxvOk9ROfezYo` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/gilt-20261123.json` and print nothing else:
```json
{
  "lane": "Gilt",
  "playlist_id": "338FfSywmKSb1FBov53ali",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```