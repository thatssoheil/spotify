# Design brief — Gilt

Lane file: `/home/thatssoheil/Music/spotify/plans/gilt-20261209.json`
Playlist id: `338FfSywmKSb1FBov53ali`
Target length: **10 tracks**
Working BPM window: 117.0–132.0

**DISCOVERY MODE (Soheil, 2026-11-23: 'don't put hard limits on the discovery journey').** The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and still ships the plan. What still rejects a plan is what makes a mix invalid rather than unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column as a compass, not a law.** Records marked `·new` are outside the lane's hand-kept artist list — that is the discovery surface, judge them on the record itself.

## What this lane is
high-confidence tech house and melodic techno that smells like money, 122-134. Peggy Gou (Italo-tinged tech funk) and Adriatique (Zurich melodic weight: Home, Horizon, Vera, Accordia) are the poles; the body is the Afterlife / Diynamic / Innervisions orbit that Deep deliberately excludes - ARTBAT, Innellea, Colyn, Fideles, Agents Of Time, Undercatt, Marino Canal, Mind Against, Tale Of Us, Konstantin Sibold, Kevin de Vries, Mathame, Trikk, Ame, Dixon, DJ Tennis, Mano Le Tough, Marc Romboy, Stephan Bodzin. Glossy and expensively produced: a motif, a bassline or a voice treated as an instrument, not a drop. Hard negatives: radio edits and 3-minute single versions, festival EDM drops, toy/plink melody, compilation-advert vocal toplines, wedding-EDM chord stacks, Anyma/Monolink/CamelPhat/Meduza. Peggy Gou's euphoric peaks (Find The Way 0.96, Han Jan 0.92 valence) fail the 0.72 ceiling on purpose - her daytime tech-funk side is the play. Confidence is the register, not brightness: pick by what the record IS (motif, bassline, arrangement), never by tempo arithmetic, and a record justified only by fitting the step is an elimination pick - leave it out. Measured setup: 120-131 material is played 12:00-22:00 with peaks at 14-15h and 20h - afternoon into evening, never a 02:00 club and never a whisper-quiet headphone set.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 120.01 |  275637 | 0.62 | 0.46 | 6m08 | All In A Dream - Extended Mix — LP Giobbi, DJ Tennis, Joseph Ashworth  `1IkPg6cCScDHqSbbq61IXA`
| 120.04 |  365377 | 0.70 | 0.20 | 4m51 | Luxor — Marino Canal  `2GPMiGUblJN7TV9ZIkLBJN`
| 122.00 |  235782 | 0.72 | 0.13 | 7m57 | No Distance — Dixon, Guy Gerber  `7ugIm8ReiveXtrK9jpqOJ4`
| 123.03 |  148926 | 0.74 | 0.10 | 4m16 | Martian — Colyn  `1RGeDvetEUCGQBlGsBQHdq`
| 124.00 |  385938 | 0.69 | 0.04 | 6m18 | Atlas - Adriatique Remix — Marc Romboy, Stephan Bodzin, Adriatique  `1Ou1g6tCGdwp2SFnNyfZXw`
| 123.98 |  222758 | 0.80 | 0.08 | 4m59 | Reflected Wisdom - Five Phases Project - 4 / 5 — Innellea  `7yU6xmRV36pHpsGTO9QMli`
| 125.00 |  507001 | 0.89 | 0.77 | 3m56 | It Makes You Forget (Itgehane) - Edit — Peggy Gou  `1GZJu6ciZ55S8Kp1s8Z5ex`
| 125.97 |  225459 | 0.88 | 0.40 | 3m26 | Only Human — Agents Of Time  `22uFagCnhvRwZ0zM1OtYbO`
| 126.02 |  232496 | 0.77 | 0.04 | 7m41 | Origin — ARTBAT, Shall Ocin, braev  `5MmDAFQa8SP9bA5J3f5vYc`
| 127.98 |       ? | 0.79 | 0.18 | 5m04 | Dots - Losless Remix — 8Kays, Samuel Miller, Losless  `4o8zLuWFHCYVC2aH0CxRmj`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop **rests for 7 days and then returns** — the registry is a rest window, not a ban (his rule, 2026-11-30: he does not relisten to a record inside a month). It may come back in a later cycle; it may not come back in the next one, and the live set is never kept.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 325 candidates. Headroom needed: 2.5x the slots.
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
| 120-121 | 13 |
| 122-123 | 29 |
| 124-125 | 32 |
| 126-127 | 11 |
| 128-129 | 5 |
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

- 2026-12-08T21:19 — **Martian** — Colyn  [Gilt #3]
- 2026-12-08T20:58 — **Martian** — Colyn  [Gilt #3]
- 2026-12-08T20:31 — **Martian** — Colyn  [Gilt #3]
- 2026-12-08T20:27 — **Secret Encounters** — Guy Gerber  
- 2026-12-08T20:11 — **Don't Call - Guy Gerber Rework - Radio Edit** — Desire, Guy Gerber  
- 2026-12-08T20:08 — **Just Wanna** — Debba  
- 2026-12-08T18:46 — **Waste - RY X Remix** — Rhye, RY X  
- 2026-12-08T18:34 — **Human** — Sevdaliza  
- 2026-12-08T18:29 — **Just Wanna** — Debba  
- 2026-12-08T18:25 — **NOCTURNE** — Aleksandir  
- 2026-12-08T18:16 — **Default Mode Network** — Client_03  
- 2026-12-08T18:12 — **System** — False Persona  
- 2026-12-08T18:04 — **Wisdom Track** — MOY  
- 2026-12-08T17:58 — **Elastic Touch** — Aloka  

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
- My God, You Never Loved Me — Avangart Tabldot (Deep): Avangart Tabldot — My God, You Never Loved Me (removed from the lane by Soheil 2026-12-08: pos 1/10 (opener), 120.0 BPM, E=0.49 vs set 0.63, 5.2 min vs 4.15 between the rest, no plays since delivery)
- Clapa — ['Bawrut'] (Deep): Bawrut — Clapa (removed from the lane by Soheil 2026-12-08: pos 3/10 (front third), 120.0 BPM, E=0.91 vs set 0.63, 7.0 min vs 4.15 between the rest, no plays since delivery)

## Artists in his recent rotation

- ['Drexciya'] (20 plays)
- Baril (19 plays)
- ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] (17 plays)
- ['Nico Morano', 'Mewhy'] (17 plays)
- ['Anthony Rother'] (17 plays)
- DA TI (14 plays)
- ['YokoO', 'Retza'] (13 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)

## What he did to the last set (delivered 2026-12-08, scanned 2026-12-09)

**He liked these delivered records. The record worked for him; this is a taste lead, not proof that the lane's register was right.**
- Colyn — Martian

**New likes outside every set — taste leads, direction only, never lane fit:**
- Debba — Just Wanna (liked 2026-12-08)
- Desire, Guy Gerber — Don't Call - Guy Gerber Rework - Radio Edit (liked 2026-12-08)
- Guy Gerber — Secret Encounters (liked 2026-12-08)
- Shed — Menschen und Mauern (liked 2026-12-08)

## The candidate pool (not resting — nothing served in the last 7 days, measured tempo)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 113.00 | 370025 | 0.73 | 0.04 | 5m24 | Kin | ['Tourist'] ·new | `3RID7FNOsH3XqUcEsgpq5v` |
| 113.00 | 206466 | 0.55 | 0.23 | 7m18 | Der Schmelz - David August Revision | ['DAVID AUGUST', 'Stimming'] | `0nCsDTqpfXwWxti2uVDoK2` |
| 113.00 | 183203 | 0.78 | 0.31 | 6m56 | Just a Lonely Night Eating Sushis | ['Folamour'] ·new | `2caXYNcHBWqcWW7SFTqVIN` |
| 113.00 | 148286 | 0.79 | 0.03 | 4m42 | Curtains | ['Randomer'] ·new | `5AWudLwexcjj0zNLAiCKwW` |
| 113.00 | 121011 | 0.86 | 0.94 | 5m32 | Tes Yeux - Dance Edit | ['Palmbomen II'] ·new | `3yIlfvWO6AWKM7Dsf4EpKd` |
| 113.10 | 156059 | 0.86 | 0.77 | 3m11 | Soundtrack to Confusion | ['Salaam Remi', 'Black Thought'] ·new | `4aLSwglKt4nE1EKmXM78J4` |
| 113.27 | 94037 | 0.61 | 0.24 | 5m31 | Common Land - Mixed | ['James Holden'] ·new | `0sVwno0uQsilSKIh8E9M5G` |
| 114.01 | 397202 | 0.44 | 0.68 | 6m28 | Can't Get You Out Of My Head | ['Desire', 'Guy Gerber'] ·new | `0M6U4A9fKr3uBecUnY4bsY` |
| 114.01 | 374926 | 0.83 | 0.44 | 6m36 | Desperado | ['Polo & Pan', 'Red Axes', 'Sunoco'] ·new | `5QiiRVrLieGw72JbMJEY2M` |
| 114.04 | 328696 | 0.64 | 0.37 | 2m36 | bianca | ['Gaston', 'the wine is ok'] ·new | `6220GDztdVktDOvs48Rw0d` |
| 114.03 | 279644 | 0.03 | 0.05 | 7m36 | The Ghost Has No Home | ['Cocteau Twins', 'Harold Budd'] ·new | `0rtfF7pfVYD5nvBQ1mPRsD` |
| 114.44 | 322725 | 0.07 | 0.04 | 4m08 | Space 1 | ['Nala Sinephro'] ·new | `5xYR2G6YOEzX2X9asFUrOE` |
| 114.53 | 374848 | 0.11 | 0.09 | 4m59 | Into The West | ['Jamie Duffy', 'Patrick Dexter'] ·new | `2CLl554LL7Sy7foC7kJIfw` |
| 114.64 | 863428 | 0.95 | 0.67 | 4m08 | Not Afraid | ['Eminem'] ·new | `7Ie9W94M7OjPoZVV216Xus` |
| 114.64 | 309073 | 0.91 | 0.93 | 4m39 | Obsessed | ['Kaitlyn Aurelia Smith'] ·new | `36OVXxK2GrImDb4Q88hEun` |
| 115.00 | 542544 | 0.58 | 0.30 | 3m38 | Midas | ['Maribou State', 'Holly Walker'] ·new | `6VNooTY5w9A9wg1YUsEbKB` |
| 114.97 | 452239 | 0.47 | 0.04 | 3m37 | Burn | ['Juice WRLD'] ·new | `1X8E4vVoOM3BpSQlEDSjjM` |
| 115.01 | 223963 | 0.48 | 0.16 | 6m29 | Sireli | ['Viken Arman'] ·new | `3zB7v4Ym9QT6QkionWF1L2` |
| 115.13 | 839096 | 0.41 | 0.33 | 4m07 | Fire On Fire | ['Sam Smith'] ·new | `7t3Xdbufg7q2onVsR8RBdY` |
| 115.86 | 380088 | 0.72 | 0.38 | 2m39 | Fascination | ['Gaston'] ·new | `47WewSqip6G4BSSi8V8O8N` |
| 116.00 | 497650 | 0.68 | 0.63 | 3m40 | LETAL | ['Peso Pluma', 'Junior H', 'Gael Valenzuela'] ·new | `4TPmu6ABGoRkb0UIwc177k` |
| 116.01 | 331494 | 0.63 | 0.23 | 6m56 | Aldebaran - Original | ['Hraach', 'Armen Miran'] ·new | `6T6prTkN0PgnGPdW7lZ7Jv` |
| 115.97 | 315073 | 0.74 | 0.57 | 2m37 | There Is No Time | ['Gaston'] ·new | `6XqCoKJDqJjlVuThWcnVYx` |
| 116.02 | 63814 | 0.61 | 0.09 | 5m55 | Dreaming Youth | ['Mano Le Tough'] | `4ZDCwk2dZbmanrnASU5RFZ` |
| 116.05 | 280307 | 0.05 | 0.20 | 1m56 | have you ever loved somebody so much | ['acronym.', 'golden dust'] ·new | `64clR8xPCIOCWTHBYqfLL6` |
| 116.26 | 827186 | 0.50 | 0.11 | 3m26 | Against All Odds (Take a Look at Me Now) - 2016 Remaster | ['Phil Collins'] ·new | `63CHa6rmamv9OsehkRD8oz` |
| 117.03 | 470382 | 0.72 | 0.29 | 3m35 | Bunny | ['Tourist'] ·new | `6ap5AekhAt3k6e0zAknDyV` |
| 116.99 | 414025 | 0.73 | 0.82 | 7m02 | These Are Just Places To Me Now | ['Folamour'] ·new | `5kAwEqCAJ4yHdHmlAMSczs` |
| 116.99 | 311741 | 0.71 | 0.81 | 2m21 | Холодный подонок | ['NEEL'] ·new | `675g8OrT6xpBv2Bl64c054` |
| 117.01 | 267709 | 0.49 | 0.58 | 7m11 | Can't Stop | ['Eagles & Butterflies', 'Coloray'] ·new | `3M9rcIxTMj35qPyqtNeLe5` |
| 117.00 | 206489 | 0.59 | 0.49 | 7m14 | Agatha - Original | ['DAVID AUGUST', 'DAVID AUGUST'] | `22QqdID63vXQ8rqT4TKwSy` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0IqkWXCRcAAyZm0GsijtEA` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0nIbSZ4o2L2gtwWtKwmnZP` |
| 117.97 | 513087 | 0.69 | 0.77 | 2m06 | LOCA LOCA | ['RUSSI', 'Palm Monkey'] ·new | `40BiHLp1GLzVwa48xbGQn3` |
| 117.98 | 410586 | 0.42 | 0.14 | 4m32 | Forever (feat. The Hacker & Electric Youth) | ['Gesaffelstein', 'The Hacker', 'Electric Youth'] ·new | `61aw1V0KLPD4XIjqNsGqo9` |
| 118.00 | 392339 | 0.91 | 0.04 | 9m56 | High Seas | ['Sainte Vie'] ·new | `3vIN77NsPlbqUOYC0DZBvo` |
| 118.00 | 355997 | 0.26 | 0.05 | 3m02 | The Big Ship - 2004 Remaster | ['Brian Eno'] ·new | `2d9KBVxb6bUfVCjjv1JAVe` |
| 118.00 | 285650 | 0.59 | 0.82 | 6m41 | Love's Got Me High - Marc Romboy's Systematic Soul Mix | ['Terrence Parker', 'Marc Romboy'] | `6khiPXapuKJt8npyZXhL0Q` |
| 118.01 | 106177 | 0.35 | 0.46 | 5m38 | Lost In Fades | ['Innellea', 'Ameli (DE)'] | `6RhLucuBZEv4IuBvkpLdAM` |
| 117.99 | ? | 0.66 | 0.65 | 7m21 | Drop Me a Line - Mano Le Tough Remix | ['Mano Le Tough', 'Midnight Magic'] | `1v1fNoS1h5KGwOopD03JbG` |
| 118.06 | 486533 | 0.47 | 0.43 | 3m59 | lovers’ carvings | ['Bibio'] ·new | `2cRYvcyWfz7jieYIBkI7JR` |
| 118.05 | 416677 | 0.33 | 0.24 | 3m40 | Growing Pains | ['Kyndal Inskeep'] ·new | `4huSqh7wFcvybv8vRWmfMf` |
| 119.04 | 553123 | 0.84 | 0.36 | 5m52 | Cirrus | ['Bonobo'] ·new | `2lJ4d8MCT6ZlDRHKJ1br14` |
| 119.03 | 435494 | 0.69 | 0.80 | 3m53 | All This Love | ['Bibio', 'Alan Braxe', 'Braxe + Falcon', 'DJ Falcon'] ·new | `6Pq4GUlLHeEvtxDE7QJLPE` |
| 119.00 | 332136 | 0.69 | 0.94 | 3m07 | My City's On Fire | ['Jimi Jules'] ·new | `4naKJYQsRnQcBvYcgAGivQ` |
| 119.01 | 326390 | 0.82 | 0.51 | 4m36 | Dreams | ['Aleksandir'] ·new | `2odeBencPKlXKsB1z0ilZF` |
| 119.01 | 303437 | 0.52 | 0.84 | 6m19 | Der Tanz Der Gluehwuermchen | ['Dominik Eulberg'] ·new | `4bHF9OLrhq26zhCjQfQkqG` |
| 119.00 | ? | 0.41 | 0.16 | 4m25 | Light On | ['RY X', 'Howling', 'Frank Wiedemann'] | `1irNKe0QDjrAx3ous0sl5Y` |
| 119.22 | 429139 | 0.25 | 0.08 | 6m20 | Space 4 | ['Nala Sinephro'] ·new | `11lcWjr6YXEH0EOCcU7Pfp` |
| 119.57 | 238697 | 0.14 | 0.49 | 3m11 | HYMN IV | ['DAVID AUGUST'] | `3Af4YIMW3rqGvrAiKlAOcs` |
| 120.04 | 688333 | 0.57 | 0.29 | 4m21 | On My Knees | ['RÜFÜS DU SOL'] ·new | `2ouFrmMwYik8nQX2n9SeZu` |
| 119.98 | 662036 | 0.13 | 0.07 | 2m38 | Kids | ['Kyle Dixon & Michael Stein'] ·new | `68gzf3AleOyt4NlKwpV0MY` |
| 119.97 | 626795 | 0.77 | 0.63 | 2m36 | Numb | ['Marshmello', 'Khalid'] ·new | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.02 | 623218 | 0.56 | 0.36 | 4m49 | Spanish Guitar | ['Toni Braxton'] ·new | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.03 | 547884 | 0.85 | 0.38 | 3m16 | Wherever You Are | ['Nitefreak', 'Vidojean X Oliver Loenn'] ·new | `4FspiRiJy5dtV2jaqsBMS5` |
| 119.99 | 537860 | 0.76 | 0.89 | 6m59 | Inspector Norse | ['Todd Terje'] ·new | `0kAbddk6eKXc4NIpkoSW9J` |
| 120.03 | 425191 | 0.77 | 0.51 | 3m33 | Back To Life | ['Adriatique', 'Jaimes', 'Samm (BE)'] | `1FA0Adwe8FnRNpja1KYyT5` |
| 119.98 | 291690 | 0.45 | 0.31 | 6m50 | No One Gets Left Behind - Konstantin Sibold Remix | ['DJ Yellow', 'Konstantin Sibold', 'Flowers and Sea Creatures'] | `4XyU0ejVdU766tdJ0EnIiP` |
| 120.00 | 256287 | 0.81 | 0.51 | 7m07 | Primative People - Tale Of Us Remix | ['Mano Le Tough', 'Tale Of Us'] | `447hIum9e6lQ5tLfa35a4y` |
| 120.00 | 89825 | 0.66 | 0.46 | 6m40 | Ricordi - Rødhåd Remix | ['Tale Of Us', 'Rødhåd'] | `2OmFoGiKQhaDddkxIyb4LI` |
| 120.00 | 81618 | 0.83 | 0.66 | 3m46 | So | ['Mano Le Tough'] | `14nUTHoq6kIzWaoKuhPQG9` |
| 120.01 | ? | 0.82 | 0.11 | 6m30 | Moth To A Flame (feat. The Weeknd) - Adriatique Remix | ['The Weeknd', 'Swedish House Mafia', 'Adriatique'] | `1G3kwVs3JHqN5UPiFXcAID` |
| 120.00 | ? | 0.47 | 0.46 | 7m54 | 6 Degrees - Tale Of Us Remix | ['Fiora', 'Tale Of Us', 'Audiofly', 'Fiora', 'Tale Of Us', 'Audiofly'] | `3iEEFmpTWM5iX7IPYQpcp7` |
| 121.01 | 523852 | 0.83 | 0.50 | 5m03 | Another Life (Marten Lou Remix) | ['Naomi Sharon', 'Marten Lou'] ·new | `5EtqS2ue330CHHO1b9AHYS` |
| 121.04 | 429389 | 0.75 | 0.38 | 4m50 | Safe | ['Monkey Safari'] ·new | `4PKp0KbO2W70oAXc43O3RG` |
| 121.02 | 368685 | 0.50 | 0.71 | 6m28 | Yamaha | ['Aleksandir'] ·new | `11lbXJg7UJGxZrJnEMLlHL` |
| 121.01 | 349415 | 0.95 | 0.92 | 5m13 | Naboo | ['Hot Since 82', 'Miss Kittin'] ·new | `4USLGNbRll2M1H9WFuNF6M` |
| 121.00 | 304208 | 0.96 | 0.37 | 3m07 | Panko Day | ['Sébastien Léger', 'Roy Rosenfeld'] ·new | `7uTnU6npz09UgqCYA29bnK` |
| 121.00 | 291673 | 0.90 | 0.40 | 9m19 | Son of Sun | ['Sébastien Léger'] ·new | `5PCboIae5YKw20tANozE2f` |
| 121.02 | 254463 | 0.56 | 0.20 | 4m00 | Colossal | ['Mind Against', 'Sideral'] | `3so70hAlmiYsFhAcbLjIfc` |
| 121.01 | 230631 | 0.29 | 0.18 | 5m54 | Buteo | ['Recondite'] | `2j9LkYpcExkrmmfHKzVOGy` |
| 120.99 | 202922 | 0.45 | 0.11 | 5m39 | Felicity | ['Recondite'] | `18jBaFUwyhKymDDDVHX6l6` |
| 121.00 | 174104 | 0.66 | 0.33 | 6m29 | Nervous Tics - DJ Tennis Remix | ['Maribou State', 'DJ Tennis', 'Holly Walker'] | `6FEDMxhIewYQdzxFuB5640` |
| 121.00 | 115045 | 0.55 | 0.41 | 9m04 | Kerberos - Original Mix | ['Stephan Bodzin', 'Marc Romboy'] | `5dxVa2HfMjJ6UNCPsXJOdD` |
| 121.01 | 111091 | 0.57 | 0.24 | 5m09 | Kiczo | ['Recondite'] | `4Dl3Q7oz5wfIq0hdYT37LE` |
| 121.00 | 81372 | 0.65 | 0.06 | 4m11 | Madeleine - Radio Edit | ['Konstantin Sibold'] | `1neODv80ik9Z8ou6eq2SKj` |
| 121.00 | ? | 0.60 | 0.22 | 9m01 | Madeleine - Original Mix | ['Konstantin Sibold'] | `2u6eyFBB90k5zKIL3zNGHF` |
| 121.00 | ? | 0.48 | 0.47 | 6m17 | Come Easy (feat. Sarah Palin) - DAVID AUGUST Remix | ['DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker', 'DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker'] | `01EV7u4I8mUIs6p3GqnVwt` |
| 122.01 | 827777 | 0.72 | 0.04 | 9m38 | Innerbloom | ['RÜFÜS DU SOL'] ·new | `6CGMZijOAZvTXG21T8t6R0` |
| 122.04 | 599215 | 0.43 | 0.41 | 3m44 | Sorry I Am Late - Summer 2016 Version | ['Kollektiv Turmstrasse'] ·new | `4HubaPJdFWVTWzgHCeeW2f` |
| 122.00 | 595498 | 0.78 | 0.13 | 6m12 | More Love - Rampa &ME Remix | ['Moderat', 'Keinemusik', '&ME', 'Rampa'] ·new | `70ofkwt6aIb4bPQ51OQMQO` |
| 122.03 | 554493 | 0.72 | 0.90 | 5m48 | My Love for You (Yebba's Heartbreak) | ['Marten Lou'] ·new | `1Oj4UgoSBQWUPaUVakr8sc` |
| 121.98 | 478587 | 0.65 | 0.05 | 5m37 | Surrender (feat. Curtis Harding) | ['RÜFÜS DU SOL', 'Curtis Harding'] ·new | `1qX3kSjUNJkUlVSPDXGGP1` |
| 122.00 | 419724 | 0.83 | 0.04 | 4m37 | Disappear Again | ['Jan Blomqvist', 'Beobê'] | `4oPSYpWsIeoE63CCIC9Jul` |
| 122.01 | 415674 | 0.66 | 0.04 | 4m14 | The Space In Between - Ben Böhmer Remix | ['Jan Blomqvist', 'Ben Böhmer'] | `6QcU4iwfLjjsrW7zsqyc1D` |
| 121.98 | 345109 | 0.63 | 0.06 | 6m23 | I Don't Wanna Leave - Innellea Remix | ['RÜFÜS DU SOL', 'Innellea'] | `5TKl0PjZyqUFocUWR3rQ7v` |
| 122.00 | 323117 | 0.75 | 0.20 | 7m21 | Drown (Massano Remix) | ['Massano', 'Øostil', 'Juan Hansen'] | `4sm8VExBOkWbqwygAXnO4z` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] | `4YlPfwx8aqehj7eSAhtS23` |
| 122.02 | 283230 | 0.67 | 0.46 | 4m27 | Our Broken Mind Embassy | ['Jan Blomqvist'] | `6Oj89UHfmYp9yR4t0t1q8F` |
| 122.00 | 261327 | 0.80 | 0.05 | 9m17 | Venere - Fideles Remix | ['BOg', 'GHEIST', 'Fideles'] | `6Z1yGU0zcUdlq2pwMGExxc` |
| 122.00 | 188238 | 0.78 | 0.20 | 4m44 | Freedom | ['Mind Against', 'Dyzen'] | `5BbnrO364L4mMCp5zSbTKc` |
| 122.00 | 143093 | 0.50 | 0.07 | 6m13 | Vanishing | ['Tale Of Us', 'Fideles'] | `0ycTj4BB8FFmFL6tWw7m6N` |
| 122.00 | 142152 | 0.75 | 0.07 | 6m35 | Dreamt of Tomorrow | ['Marino Canal'] | `3z0t1g7utTn732hVEBgOoT` |
| 122.00 | 136176 | 0.86 | 0.51 | 3m19 | WORKOUT I | ['DAVID AUGUST'] | `5xDG76yP96AWoBMaX9Hfbs` |
| 122.00 | 112404 | 0.77 | 0.16 | 5m46 | Every Day | ['Marc Romboy', 'Bodai'] | `2pwlVdMGPKB23qWzjX63mq` |
| 122.00 | ? | 0.97 | 0.19 | 3m13 | 10 Breaths - Francis Mercier Remix | ['Francis Mercier', 'Fideles', '88Birds'] | `5JxaVkaCKwXuQFnSgJdU6C` |
| 122.00 | ? | 0.61 | 0.42 | 6m29 | Lover - Jimi Jules Electro Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `229h5RHIeGz83Wq3TtC2dw` |
| 122.04 | ? | 0.47 | 0.74 | 4m12 | Lover - Jimi Jules Lo-Fi Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `5sbfNjEMrc7yzgKQUhDAgO` |
| 122.09 | 821012 | 0.95 | 0.58 | 4m40 | Born in the U.S.A. | ['Bruce Springsteen'] ·new | `0dOg1ySSI7NkpAe89Zo0b9` |
| 123.01 | 778524 | 0.84 | 0.69 | 3m20 | Wo, man - Edit | ['Ayra Starr', 'Peggy Gou'] | `1SF8DK4wmqKcxehSfheLPS` |
| 123.04 | 722746 | 0.84 | 0.43 | 5m00 | Magic | ['XIRA', 'Innellea', 'Afnan Prince', 'Astrø'] | `3q8D7O6GOuiNMBX8SJSt8K` |
| 123.01 | 618945 | 0.82 | 0.90 | 6m39 | Starry Night | ['Peggy Gou'] | `46KG2wmw38sYm1GoRHIsOW` |
| 122.99 | 537007 | 0.38 | 0.30 | 5m41 | Hypnotized | ['Oliver Koletzki', 'Fran'] ·new | `0V2GX0aukyZMt6nSMxfOJk` |
| 123.03 | 521836 | 0.81 | 0.73 | 3m58 | Trippy Yeah | ['Black Coffee', 'Jimi Jules'] ·new | `1CM0kiqrtCSHClFjTccTOb` |
| 123.03 | 475960 | 0.45 | 0.13 | 4m12 | Airplane Lesson | ['Stereoclip'] ·new | `2SxeNZphx2bH5kju5Ntu8P` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] | `5BfmbGA0K89froxm1kNBF1` |
| 122.97 | 467735 | 0.73 | 0.73 | 3m52 | High | ['Sir Sly'] ·new | `17aDyX39gb1iV1ZWvD1ffE` |
| 123.00 | 425243 | 0.83 | 0.16 | 3m39 | Far Away Place - Rampa Remix | ['Xinobi', 'Rampa', 'Vaarwell', 'Xinobi', 'Rampa', 'Vaarwell'] ·new | `4SpESjSScmJyuMamD9MKOL` |
| 123.01 | 361939 | 0.46 | 0.04 | 6m15 | Levo - (Club Edit) | ['Recondite', 'Recondite'] | `1oRWajDDMOomxjqyCEL4u1` |
| 122.99 | 357926 | 0.79 | 0.22 | 3m26 | Late at Night | ['Mind Against', 'Anakim', 'HUMAN404'] | `0I5kavrL6aUxqMVYdtrReQ` |
| 123.00 | 277736 | 0.88 | 0.23 | 8m23 | Miracle - RÜFÜS DU SOL Remix | ['WhoMadeWho', 'RÜFÜS DU SOL', 'Adriatique'] | `2yTjbIZDwHO41HIwDNPB8K` |
| 123.01 | 268349 | 0.79 | 0.07 | 4m46 | Last Night - Fideles Remix | ['Rivo', 'Fideles'] | `3hLynaOFj7Pj8rYUj5ujpP` |
| 122.99 | 263766 | 0.73 | 0.05 | 6m18 | Heartless - Fideles Remix | ['WhoMadeWho', 'Kölsch', 'Fideles'] | `5BrwxI9AW4hnPBMshABftQ` |
| 123.00 | 243929 | 0.80 | 0.06 | 3m56 | Real, You Know?! | ['DJ Koze', 'Mano Le Tough'] | `5sjsIBzfE5cfRj8XBkk5B8` |
| 123.01 | 230026 | 0.55 | 0.10 | 4m32 | See You In Dreams | ['Fideles', 'Be No Rain'] | `3Qpu1wWIAot60NJc2gbUUW` |
| 123.01 | 228154 | 0.62 | 0.12 | 6m34 | Futura | ['Undercatt'] | `7qIKh1DjIxP5WLFAFIqqyj` |
| 123.00 | 226152 | 0.78 | 0.92 | 4m03 | Han Jan - Edit | ['Peggy Gou'] | `0R7KkoK3CRaKwb9gYeH1st` |
| 122.99 | 216451 | 0.73 | 0.63 | 5m45 | Bridges In The Sky (feat. Maurits Colijn) | ['Colyn', 'Maurits Colijn'] | `2r9YISB3SpXkEsNF1iceu6` |
| 123.01 | 179134 | 0.57 | 0.51 | 9m47 | Counting Comets (Ruede Hagelstein Remix) | ['Marc Romboy'] | `5jwwn7vbq0RHF6IBOuPqC7` |
| 122.99 | 154952 | 0.51 | 0.16 | 6m21 | River - Adriatique Remix | ['Stephan Bodzin', 'Adriatique'] | `215z00CrTsmjBop1O4kbWz` |
| 123.00 | 151205 | 0.77 | 0.06 | 6m54 | All The Little Things - Undercatt Remix | ['Giorgia Angiuli', 'Undercatt'] | `6pxGh4VRJmkswOKKpmepbs` |
| 122.98 | 112678 | 0.47 | 0.78 | 5m00 | Boreal | ['Shall Ocin'] | `2jhNFsCzqbgxFzg2ogvjFk` |
| 123.00 | 106430 | 0.23 | 0.15 | 7m41 | Unfold | ['Marino Canal'] | `2ceAES8GVnawE9qylOXKsT` |
| 123.00 | 81161 | 0.76 | 0.12 | 8m36 | Windspeak | ['Marino Canal'] | `5TzXZQrDCWsnDSfJYhqLTz` |
| 123.02 | ? | 0.39 | 0.24 | 4m10 | Oblivion - Mixed | ['Mano Le Tough', 'WhoMadeWho'] | `0DNSRgikyprnWT9nRLhuU1` |
| 123.01 | ? | 0.60 | 0.42 | 6m21 | Need You Now - Adriatique Remix | ['RY X', 'Adriatique', 'Howling', 'Frank Wiedemann'] | `0bU7RBZ1tkm8XXZzDrdsMC` |
| 123.01 | ? | 0.60 | 0.24 | 5m00 | Around - Dixon Re-structure | ['Nandu', 'Ida Corr', 'Dixon'] | `3R0PBZGBL7YSTgmSYG1anY` |
| 123.06 | 705544 | 0.79 | 0.57 | 4m18 | Love Song | ['Sara Bareilles'] ·new | `4E6cwWJWZw2zWf7VFbH7wf` |
| 124.00 | 569093 | 0.90 | 0.62 | 3m02 | Lose My Mind | ['Jamie Jones', 'Constance Power'] ·new | `5cJZzpcqdwkUvD2f88wcgS` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling (2022 Remaster) | ['Massano'] | `1unXvavR2QS22taOlliPeI` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling - 2022 Remaster | ['Massano'] | `6IPjMtSY2fR6GtW9ezdfaY` |
| 124.00 | 516737 | 0.54 | 0.26 | 6m32 | Johnny and Mary | ['Todd Terje', 'Bryan Ferry'] ·new | `4DpDrLYI6CQIYw1VFeBR4o` |
| 123.98 | 508159 | 0.91 | 0.12 | 5m00 | The Coup | ['MEUTE', 'Henrik Schwarz'] ·new | `7mY1LR71yeCJWYcNGT5xMF` |
| 123.97 | 496447 | 0.67 | 0.50 | 5m54 | Both Of Us | ['Jayda G'] ·new | `7q584VOAZLMPaIQ9pedKFl` |
| 123.96 | 496447 | 0.71 | 0.51 | 3m49 | Both Of Us - Edit | ['Jayda G'] ·new | `75rGONmoi48LLYBFaGiYsv` |
| 124.01 | 469956 | 0.82 | 0.73 | 3m47 | Don't Waste My Time | ['Âme', 'Jens Kuross', 'Trikk'] | `2fczhPC8VXDGpDJDzesG3e` |
| 123.98 | 459895 | 0.84 | 0.56 | 3m33 | Mind Off | ['WhoMadeWho', 'Carlita', 'Orsay'] ·new | `1NW7RoUrFx7H9H5k258BVM` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| 124.03 | 438118 | 0.53 | 0.11 | 3m37 | More | ['Jan Blomqvist', 'Elena Pitoulis'] | `7CuXB3Dr61IvDFEWfqG3sE` |
| 124.01 | 407769 | 0.73 | 0.58 | 4m15 | Shadows | ['Tiësto', 'Undercatt'] | `3yx9FvpJyHrHd5CwONQUIM` |
| 124.02 | 395950 | 0.71 | 0.12 | 3m59 | What Else Is There? - DJ Tennis Remix | ['Röyksopp', 'Fever Ray', 'DJ Tennis'] | `1t8Mp9MJiqZNnFuOncaVCM` |
| 124.00 | 387816 | 0.91 | 0.06 | 3m42 | Touch Me | ['Carlo Whale', 'Massano', 'TH;EN'] | `1rBhIXBniWaeGINWQORMTH` |
| 124.01 | 372157 | 0.61 | 0.08 | 7m45 | Zulu | ['Stephan Bodzin'] | `3MDEbfPekrI2EzxFTUzu5m` |
| 124.00 | 342469 | 0.96 | 0.05 | 5m06 | Along Came Polly (Konstantin Sibold, ZAC, CARMEE Remix) | ['Konstantin Sibold', 'Rebūke', 'ZAC', 'CARMEE'] | `5EkSIWWEX7zkFTtSO28vT7` |
| 123.98 | 333423 | 0.91 | 0.04 | 3m24 | Midnight Sun | ['Jan Blomqvist', 'Natascha Polké'] | `5H5wa2EQJyOkR0ghHZDcNI` |
| 123.98 | 316165 | 0.87 | 0.15 | 3m47 | Healing | ['Massano', 'Stephan Bodzin', 'Jem Cooke'] | `2VI5o8Jvk37pQ7qvJMnU5i` |
| 124.01 | 305049 | 0.94 | 0.28 | 3m47 | Overture | ['Mind Against', 'Jos & Eli'] | `49T4tjyFAyzi1CxRNeja89` |
| 124.00 | 297137 | 0.83 | 0.08 | 4m45 | Luna | ['TWO LANES', 'Recondite'] | `4LLpiFfpE2N88GXETASspt` |
| 124.00 | 266233 | 0.58 | 0.04 | 7m04 | Mystery (Tale Of Us & Mathame Remix) | ['Tale Of Us', 'Adriatique', 'Mathame'] | `5PmtkO6wsY7Xj2cMm8c9dY` |
| 123.98 | 262991 | 0.87 | 0.15 | 3m47 | Healing | ['Jem Cooke', 'Stephan Bodzin', 'Massano'] | `1tRD1LXAAy2VPKwdVoHIMI` |
| 123.99 | 260961 | 0.59 | 0.05 | 10m50 | Wir | ['Stephan Bodzin'] | `2Cx2WzE9G1JrKBv6TzEP7x` |
| 124.00 | 255627 | 0.73 | 0.12 | 6m13 | Horizon | ['Adriatique', 'Undercatt'] | `2P6RQguS7aEMz5wfJupyzQ` |
| 123.97 | 251549 | 0.74 | 0.06 | 4m04 | Away With Me - Fideles Remix | ['Ross Quinn', 'Fideles'] | `2i2jrx6EIQCSQx1SquJ2l0` |
| 123.99 | 240969 | 0.85 | 0.47 | 4m05 | Talking | ['Massano'] | `53pGJNOTQbGhDSgETn8h1K` |
| 124.01 | 236684 | 0.72 | 0.22 | 7m45 | North Star | ['Tale Of Us'] | `7HTTX1bAueqIsakTgH5len` |
| 124.01 | 225727 | 0.47 | 0.16 | 6m15 | Vera | ['Adriatique', 'Undercatt'] | `4XAvYkbflV8cmZdqynMM60` |
| 123.99 | 217517 | 0.94 | 0.04 | 8m20 | Trigger Your Sense - Undercatt Remix | ['Glowal', 'Undercatt'] | `0TWFRTwUl84ZRGvZOlcpYW` |
| 123.98 | 201339 | 0.57 | 0.17 | 3m37 | Never (Colyn Remix) | ['Joris Voorn', 'Colyn'] | `2LAgN5956cEbkUARGV4xaE` |
| 124.00 | 198581 | 0.49 | 0.42 | 7m31 | Obnoxious Desire | ['Colyn', 'Innellea'] | `5uKwUXNoWgPONkdzuNuHpN` |
| 123.97 | 175426 | 0.79 | 0.47 | 4m57 | We Could Be Love - Fideles Remix | ['Hayden James', 'AR/CO', 'Fideles'] | `6u4O8qYi83mw1ECH8UkDjD` |
| 123.99 | 150386 | 0.89 | 0.42 | 6m55 | Obris | ['Shall Ocin'] | `4sMZRdsxNpAN5zmUOmYFXd` |
| 124.03 | 148827 | 0.46 | 0.36 | 7m19 | As If To Say | ['Mano Le Tough'] | `5RFkE7ft6raJIzIhJCZ6yx` |
| 124.04 | 146435 | 0.45 | 0.04 | 4m43 | Gordon - Atmo Version | ['DJ Tennis'] | `3iC3Ih4Z4zok0iak2IxYZQ` |
| 124.00 | 136342 | 0.64 | 0.19 | 7m29 | A Fire In The Sun | ['Marino Canal'] | `5ZV9CpFAbrsCOpXXFi4GMQ` |
| 124.01 | 111448 | 0.65 | 0.46 | 6m34 | Icon - Shall Ocin Remix | ['Betical', 'Shall Ocin'] | `0vT7fkRnp7y7qiEmYHVKUz` |
| 124.00 | 105542 | 0.75 | 0.57 | 5m17 | Split | ['Undercatt'] | `6DToNuNUNCnksssin8KomZ` |
| 124.00 | 102418 | 0.72 | 0.21 | 3m48 | Respect Me | ['Lazarusman', '8Kays'] | `4LmH6inyhNTxrEJvRxvXw8` |
| 124.01 | 92538 | 0.63 | 0.25 | 6m20 | Solaris - Undercatt Remix | ['Moonwalk', 'Undercatt'] | `64R5nizEfE6iDvt6lQj27v` |
| 124.01 | 82736 | 0.95 | 0.06 | 3m52 | Vortex - Edit | ['Undercatt'] | `4fzLlGTbWilFNHLwniPzCx` |
| 123.97 | 68966 | 0.81 | 0.41 | 7m03 | I Am a Dancer - Skatman Remix | ['Marc Romboy', 'Skatman', 'C.A.R.'] | `2Yf9B8lnLfZ4cLMuae38CG` |
| 124.00 | 22975 | 0.88 | 0.09 | 5m11 | Unite (feat. Sandhaus) | ['SANDHAUS', 'Undercatt'] | `56sgFLEpybDF9AbXujAqse` |
| 124.00 | ? | 0.68 | 0.04 | 5m10 | Callisto - Ben Böhmer Remix (Live At The Roundhouse, London) | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `1LOgOYqtN79mzVCy7DADuF` |
| 124.00 | ? | 0.77 | 0.14 | 6m48 | Boavista - Innellea's Arp Attachement | ['Innellea', 'Stephan Bodzin'] | `0h467C8iLWdgfW58aj0X0o` |
| 124.00 | ? | 0.83 | 0.04 | 5m51 | Cafe Del Mar (VONYC Sessions 862) - Tale Of Us Remix | ['Tale Of Us', 'Paul van Dyk'] | `3HlgzwEeXWfryuhuB5k6Ok` |
| 123.99 | ? | 0.67 | 0.13 | 3m56 | Inside - Jerome Isma-Ae Remix | ['Jerome Isma-Ae', '8Kays', 'Diana Miro'] | `5kua8KlgGDC38pnLB5GYZ1` |
| 123.99 | ? | 0.82 | 0.11 | 5m08 | Respect Me - Rodriguez Jr. Remix | ['Rodriguez Jr.', 'Lazarusman', '8Kays'] | `3idzZymcIlk0Icn8zeq5pX` |
| 124.06 | 229984 | 0.67 | 0.59 | 7m28 | Where We At - Version 1 | ['Âme', 'Henrik Schwarz', 'Dixon', 'Derrick Carter'] | `15KUg83wL4TzfJUl75O4YI` |
| 125.00 | 904635 | 0.74 | 0.13 | 4m07 | I Really Want to Stay at Your House | ['Rosa Walton', 'Hallie Coggins'] ·new | `7mykoq6R3BArsSpNDjFQTm` |
| 124.99 | 881873 | 0.40 | 0.94 | 2m00 | LUNCH | ['Billie Eilish'] ·new | `629DixmZGHc7ILtEntuiWE` |
| 125.02 | 737772 | 0.25 | 0.15 | 4m58 | BITTERSUITE | ['Billie Eilish'] ·new | `7DpUoxGSdlDHfqCYj0otzU` |
| 125.02 | 610411 | 0.48 | 0.21 | 8m00 | Purple Noise | ['Boris Brejcha'] ·new | `6MoTeX5dtuPZ3hwaecuBkz` |
| 125.00 | 595926 | 0.60 | 0.55 | 3m04 | Dirty Beat | ['Boris Brejcha', 'MC Flipside'] ·new | `3DSY7B0roAopGKkCQGut3K` |
| 125.01 | 574125 | 0.92 | 0.93 | 7m45 | Breather | ['S.A.M.', 'Chris Stussy'] ·new | `2d5i2HUJpBVgM9aRkoQpVj` |
| 125.03 | 483824 | 0.96 | 0.04 | 3m00 | Metro | ['Kevin de Vries', 'Mau P'] | `1YWLrDcr0yl0GfeDvuGX1z` |
| 125.00 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] | `4bJ7hDIjOucR0hGDEaVBOr` |
| 125.00 | 347316 | 0.65 | 0.63 | 6m43 | Britannia | ['Undercatt'] | `74Yrlq2CTZMeOD9mi6HPQN` |
| 125.00 | 342759 | 0.83 | 0.04 | 9m08 | Diamant | ['Stephan Bodzin'] | `3RVDIfXRsuptH0nSVrsPsU` |
| 125.00 | 322124 | 0.63 | 0.34 | 7m17 | Collider | ['Stephan Bodzin'] | `6fZmkmoUDRU5rDBbvNyLna` |
| 125.01 | 314051 | 0.80 | 0.04 | 7m33 | Earth | ['Stephan Bodzin'] | `2oWH91tkAwqagb43kimlVM` |
| 124.97 | 280913 | 0.95 | 0.04 | 4m42 | Perception | ['Chris Avantgarde'] | `1ekuYNPiJXmXqb92TORiPX` |
| 125.00 | 272584 | 0.78 | 0.44 | 3m39 | Shadow Of Love | ['Âme', 'Curses'] | `5vpWgoN0ekCvFitRUw9cZO` |
| 124.99 | 224293 | 0.48 | 0.10 | 8m18 | Nothing Like You | ['Stephan Bodzin', 'Luna Semara'] | `7ujvbItuOqPEA659UYI6xh` |
| 124.99 | 202453 | 0.79 | 0.06 | 7m43 | It's All Over | ['Colyn'] | `72TEUKkFT1sBWGG4jw5QTD` |
| 125.02 | 201626 | 0.93 | 0.03 | 7m31 | Earth - Mind Against Remix | ['Stephan Bodzin', 'Mind Against'] | `1cQCfrLGc5GpBC6bNPlsUm` |
| 125.01 | 166928 | 0.74 | 0.45 | 7m42 | Exhilaration - Shall Ocin Remix | ['Solee', 'Shall Ocin'] | `2Hslrcg7tm6YRP4f7ohSHG` |
| 124.99 | 153126 | 0.56 | 0.41 | 6m55 | Freakin' - Original | ['Marc Romboy', 'Blake Baxter'] | `3iyYkvYTaPTCK4NEKZxcci` |
| 125.00 | 143155 | 0.64 | 0.08 | 5m02 | Part Of Me | ['Kevin de Vries', 'Y do I'] | `1RU86zP9rjDtmrOZ2DSJ8H` |
| 125.02 | 142915 | 0.46 | 0.09 | 6m35 | Forgiveness - Innellea's CP Needs More Interfering Noise Remix | ['Max von Sternberg', 'Innellea'] | `5FvDi7pnXcsTGxyzIEcpl1` |
| 125.00 | 142780 | 0.67 | 0.05 | 7m19 | Ataraxia | ['Stephan Bodzin'] | `6wIlFCtQHeC8UyljWYnMoI` |
| 125.02 | 138953 | 0.72 | 0.42 | 5m02 | Destination Lost - Extended Mix | ['Jan Blomqvist', 'Rodriguez Jr.'] | `0v5PIy22vY76r9qUEVCEMc` |
| 125.00 | 83177 | 0.70 | 0.18 | 6m11 | Roccodrillo - Shall Ocin remix | ['Fiberroot', 'Shall Ocin'] | `1D6F7vYMlHW3Zm7c8RVsq1` |
| 124.98 | 77020 | 0.58 | 0.04 | 3m43 | Big Trip Believing | ['Mano Le Tough', 'Matador'] | `3xe8P71ZbZ7fc6UQbb8lfh` |
| 125.00 | ? | 0.53 | 0.42 | 6m32 | Nothing Like You - Agents Of Time Remix | ['Agents Of Time', 'Stephan Bodzin', 'Luna Semara'] | `7Bp9rKKDf7Ay1LBNmEU2Bl` |
| 125.00 | ? | 0.84 | 0.07 | 8m50 | All That Matters - ARTBAT Remix | ['ARTBAT', 'Kölsch', 'Troels Abrahamsen'] | `6MUrwiKZCEc80rbKU7cvbd` |
| 125.01 | ? | 0.72 | 0.07 | 7m16 | Callisto - Ben Böhmer Remix | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `325VVodN2bVcByGxLyybTK` |
| 124.96 | ? | 0.97 | 0.32 | 3m58 | We Are The People - ARTBAT Remix | ['ARTBAT', 'Empire of the Sun'] | `7p7gqBkkvDFIepji8U0Lgh` |
| 126.00 | 769952 | 0.89 | 0.08 | 6m06 | So Good | ['Matt Sassari', 'Anfisa Letyago', 'Carl Cox', 'Jon Rundell', 'UMEK', 'Nicole Moudaber', 'Harvey McKay', 'Jim Rivers'] ·new | `38HxLnLtE8V9sYmvrSqofu` |
| 126.00 | 600991 | 0.90 | 0.59 | 4m06 | Verano En NY | ['Toman'] ·new | `7DxrTNmUprBMQ0RV45xreb` |
| 125.98 | 595321 | 0.83 | 0.76 | 5m16 | Where Do We Go - Peggy Gou Remix | ['Ayra Starr', 'Peggy Gou'] | `7icTQjIbMxfkOU71InqarB` |
| 126.03 | 548695 | 0.88 | 0.18 | 4m22 | Uncasually | ['Bonobo'] ·new | `23XvXxNvhca5O77qJoVmew` |
| 126.02 | 530486 | 0.77 | 0.48 | 4m20 | Believe in yourself | ['CHRIS STASSY'] ·new | `4tRCKUkdpbcTvnFW57CX9C` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time - feat. Jules Buckley | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `4d2Gndzn9dnmUC8jIzI9d4` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time (feat. Jules Buckley) | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `0f69kmykZGERLzywXJQ983` |
| 126.02 | 424486 | 0.64 | 0.19 | 4m54 | Safe - Joris Voorn Remix | ['Joris Voorn', 'Monkey Safari'] ·new | `2cVGCUx6xnmcdIz2Ns9OLw` |
| 126.05 | 423585 | 0.87 | 0.84 | 3m11 | Verano Azul | ['Juan Magán'] ·new | `5kFCvx7eXC6zNaJXQm3fM9` |
| 125.99 | 389937 | 0.84 | 0.18 | 5m43 | Zodiac | ['Agents Of Time'] | `1yZBuUYcA0Ug7Y7ImNdhwt` |
| 126.00 | 350954 | 0.88 | 0.32 | 3m42 | Life | ['SLVR', 'Kevin de Vries', 'Stella von Lingen'] | `1Pf8x4VO66NuliT2EFwhep` |
| 126.00 | 335298 | 0.78 | 0.04 | 3m51 | Shut Down | ['Massano'] | `523wSycZHBw4R3qjCZl9qM` |
| 126.02 | 332168 | 0.92 | 0.93 | 4m31 | Can't Get You out of My Head - Peggy Gou’s Midnight Remix | ['Kylie Minogue', 'Peggy Gou'] | `1Rnx52PUuhrLrj306hOZHb` |
| 125.99 | 314609 | 0.81 | 0.04 | 3m54 | Time (feat. Jules Buckley) - Edit | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] | `0fTyEzi3tnz8z6VwNs7Mpf` |
| 125.99 | 306933 | 0.91 | 0.18 | 3m33 | Friend Of Mine | ['Agents Of Time', 'Ross Quinn'] | `5Bw4Yuk88dpRkFdiVSoJ7M` |
| 126.00 | 292004 | 0.60 | 0.65 | 5m21 | Dark Song | ['Tale Of Us', 'Tale Of Us'] | `4O2xx1GL1WIhqZIwIJauPY` |
| 126.01 | 291254 | 0.95 | 0.08 | 3m46 | Born Like That | ['Kevin de Vries', 'Jas/t'] | `3pCnL6BOtSueW8XaF63gDN` |
| 126.00 | 287188 | 0.86 | 0.48 | 3m20 | Do It Again - Massano Remix | ['The Chemical Brothers', 'Massano'] | `02f2n3usAnFXyRejWROsHs` |
| 125.99 | 232915 | 0.86 | 0.04 | 3m57 | Uno Y Cuatro | ['Agents Of Time'] | `1TLbo5g8bNTqKRjYjUqDSO` |
| 125.98 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & Artbat Remix | ['Marc Romboy', 'Stephan Bodzin', 'ARTBAT', 'Shall Ocin'] | `1CgZ0pKxdBB9trUYULmKSs` |
| 125.98 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & ARTBAT Remix | ['Marc Romboy', 'Stephan Bodzin', 'Shall Ocin', 'ARTBAT'] | `4YaUvrLxqKLCyLPpPbSdfs` |
| 126.00 | 189424 | 0.92 | 0.39 | 3m36 | Day 'N' Night | ['Konstantin Sibold', 'Adam Sellouk'] | `1nXJn2Sy4d1fdu1VHeJOnd` |
| 125.99 | 185855 | 0.78 | 0.21 | 5m44 | We Are Your Friends | ['Undercatt'] | `3qAElDyuiy12mNq441pRRk` |
| 126.00 | 175362 | 0.56 | 0.04 | 8m16 | Cleric | ['Recondite'] | `4bGr8OqIy8bpi0Z670bH06` |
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
| 126.98 | 525339 | 0.66 | 0.38 | 4m17 | Howl | ['Elderbrook', 'Tourist'] ·new | `3360fzHkXtFCGSnTpyBMRA` |
| 127.01 | 471592 | 0.89 | 0.86 | 4m48 | Music is Life | ['Folamour'] ·new | `4blPk8aWh2odUS0ENW2gfr` |
| 126.98 | 469056 | 0.62 | 0.34 | 3m27 | Half On a Sack | ['Three 6 Mafia'] ·new | `0KXO9R8yUd1BJjkEWXtor4` |
| 126.98 | 458894 | 0.56 | 0.35 | 7m37 | Alkitran - Original Mix | ['Jonas Kopp'] ·new | `4GG1GssO3nNtSnxox9aBDw` |
| 127.01 | 361110 | 0.94 | 0.51 | 4m37 | Lifegame (Record Of The Week) [ABGT701] - Mixed | ['Dosem'] ·new | `63HUyJcLj9SCHAhHaPaYwD` |
| 126.99 | 336936 | 0.53 | 0.60 | 7m47 | Prospect (feat. ÄTNA) (Carl Craig Late Island Mix) | ['Solomun', 'Carl Craig', 'ÄTNA'] | `6qqXoXGuO9TYvLUkNyC4yw` |
| 127.01 | 221928 | 0.85 | 0.39 | 4m04 | Deeper For You | ['Agents Of Time'] | `36i2NckUKCHdpJzrvgukx6` |
| 126.98 | 137075 | 0.60 | 0.24 | 4m17 | Hey Bro | ['Fideles'] | `3PGwNzt7sph4PFuTgMYZH2` |
| 127.02 | 95408 | 0.52 | 0.08 | 3m46 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| 126.99 | 17861 | 0.82 | 0.45 | 5m50 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| 127.07 | 541934 | 0.92 | 0.04 | 3m25 | Palm Of Your Hands | ['Adriatique'] | `2tYfPquoioikwqPSIotQAf` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] | `7EdPWyTm6EtO5httz2Dcoa` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee', 'Sybil'] ·new | `39hHUnYBmyMwprzRaPODCX` |
| 127.98 | 950329 | 0.95 | 0.41 | 3m22 | Free Your Mind | ['Prospa', 'Cloonee'] ·new | `6TWbY1dq8eYtFiMiGdBlOa` |
| 128.00 | 813793 | 0.78 | 0.70 | 3m01 | Good Girl | ['Cloonee', 'Prospa', 'Tristan Henry'] ·new | `263Ecah3YA4hVZHxR2Ex9p` |
| 128.00 | 598999 | 0.85 | 0.70 | 3m06 | You Are In My System - Club Mix | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] ·new | `63IgbFgnPSWCQWzyH3ipAs` |
| 128.00 | 598999 | 0.85 | 0.70 | 3m06 | You Are In My System | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] ·new | `3mFxa40cBrV52tHF9xJ740` |
| 127.99 | 551195 | 0.60 | 0.49 | 4m07 | Apricots | ['Bicep'] ·new | `0WfOuXw05LJq4ik1lVvTzi` |
| 127.98 | 548447 | 0.87 | 0.43 | 3m07 | Closer (Adriatique x GENESI) | ['GENESI', 'Emmit Fenn', 'Adriatique'] | `2vXLAk4PXwX6MFdyaiZ3Xg` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.04 | 465490 | 0.86 | 0.38 | 3m00 | Rajada | ['Miss Monique', 'Agents Of Time'] | `2TfQdeD0hXYLV6Nco71GJm` |
| 127.99 | 389325 | 0.88 | 0.08 | 3m15 | Meet Me | ['Mathame', 'Son Of Son', 'JONOS'] | `5NIh6RvA8hOV31OnQGdk4d` |
| 128.00 | 338889 | 0.74 | 0.18 | 5m34 | In Your Arms | ['ARTBAT', 'Another Life'] | `7lLuAZCes4jKORs3ak8xZP` |
| 127.99 | 264493 | 0.98 | 0.39 | 3m33 | Lost in Space | ['Konstantin Sibold', 'KAF3R'] | `2Qn6K6ytz5O3ckq4pH6oV3` |
| 128.61 | 358656 | 0.55 | 0.26 | 2m26 | Temptations | ['Kendall'] ·new | `46tEk7diFFBCaq7aqFRd68` |
| 128.87 | 889811 | 0.92 | 0.93 | 5m06 | Easy Lover | ['Philip Bailey', 'Phil Collins'] ·new | `5LYJ631w9ps5h9tdvac7yP` |
| 129.01 | 562120 | 0.84 | 0.62 | 3m10 | High On Me | ['Jazzy', 'Rossi.'] ·new | `3Z23sDc2J9ZkmFiMStRoIp` |
| 129.00 | 388861 | 0.91 | 0.48 | 2m18 | Hot Sauce | ['Miss Monique', 'Kapuchon', 'GLZ'] ·new | `4NQfTDDQ6NshgWnGz3YZeF` |
| 128.99 | 346722 | 0.94 | 0.80 | 3m18 | All Night Long | ['Ferra Black', 'Chico Rose (NL)'] ·new | `1jT4glGFI0KxKDrxteGEo7` |
| 129.00 | 295638 | 0.92 | 0.57 | 4m02 | I'm Free Now | ['Kolter', 'Sidney Charles'] ·new | `4Dv8gl2CeH8jpOdR33VfCF` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.99 | 140701 | 0.78 | 0.04 | 10m29 | Mutter | ['Konstantin Sibold'] | `0t3J66UKbK7whjKNimDkSt` |
| 129.47 | 674910 | 0.93 | 0.33 | 4m00 | No Love | ['Eminem', 'Lil Wayne'] ·new | `7bHT9osSq1rwT2yaImzqCi` |
| 130.00 | 826454 | 0.88 | 0.96 | 6m08 | (It Goes Like) Nanana | ['Peggy Gou'] | `5Hijdt7rmbj9fUJdXEs6Nz` |
| 129.99 | 756996 | 0.79 | 0.95 | 2m13 | Party Funk | ['Young Madz'] ·new | `2WOC880HHZcDB2YRgiPRuX` |
| 129.98 | 738391 | 0.80 | 0.42 | 4m29 | Glue | ['Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep', 'Bicep'] ·new | `2aJDlirz6v2a4HREki98cP` |
| 129.97 | 624881 | 0.73 | 0.97 | 3m00 | Bailando por Ahi | ['Juan Magán'] ·new | `0VamAmertqIxKM5axPSkCy` |
| 129.97 | 593669 | 0.63 | 0.96 | 2m51 | Ayer La Vi (BPA26) | ['Juan Magán', 'Omar Montes'] ·new | `50SSJV9VPpvO7bZwK5ZjRa` |
| 130.02 | 570318 | 0.53 | 0.74 | 3m09 | Stephanie | ['Young M.A', 'Cloonee', 'InntRaw'] ·new | `3sh2q76qsc7yLkQNmHKfQf` |
| 129.99 | 380112 | 0.83 | 0.42 | 4m06 | Wait So Long - Agents Of Time Remix | ['Swedish House Mafia', 'Agents Of Time'] | `5LNZWPb0G57moAnwDtXQuH` |
| 130.01 | 339200 | 0.75 | 0.46 | 3m56 | Trouble Symphony | ['DJ Tennis', 'Carlita'] | `6hu6bSo7Vsu4iv1zKvlCxJ` |
| 129.99 | 72925 | 0.72 | 0.49 | 5m31 | Vait | ['Recondite'] | `7BXWu00eXFzvz7FLw9hkxy` |
| 129.99 | 53913 | 0.85 | 0.36 | 6m39 | Talking To You (Marc Romboy & André Winter Remix) | ['Josh Wink', 'Marc Romboy', 'André Winter'] | `0WAjrqMeLz454UkhCdU4lM` |
| 130.01 | ? | 0.67 | 0.56 | 3m19 | One More (feat. Ad-Apt) - Solomun Remix | ['Solomun', 'Max Styler', 'Ad-Apt'] | `7hOwCb0vcnpNRBQUoI5smE` |
| 131.00 | 543465 | 0.89 | 0.96 | 3m57 | Find The Way | ['Peggy Gou'] | `0f7ROOquhmSpNgbBeWh0hn` |
| 130.99 | 463729 | 0.95 | 0.91 | 2m17 | Liquor Store (feat. Nate Dogg) | ['Nate Dogg', 'Kolter'] ·new | `1Ofr85G2VL1z2Ge4g0R6CT` |
| 131.01 | 422409 | 0.99 | 0.81 | 3m29 | Connected By Light | ['Luuk Van Dijk', 'Sam Alfred', 'Storm Mollison'] ·new | `1HBJvNFEPWy8puFVlud8GU` |
| 130.99 | 399633 | 0.81 | 0.93 | 5m10 | Blue Vision | ['Vitess'] ·new | `6CuOPPm0CihFGZEGhme2y1` |
| 131.04 | 348486 | 0.79 | 0.79 | 4m41 | The Beach - Bonus Track | ['Miss Kittin', 'The Hacker'] ·new | `0FCUZdyI2UvVscNAnKHopR` |
| 131.02 | 300400 | 0.98 | 0.78 | 3m34 | Take It Back (To The Old School) | ['Sidney Charles'] ·new | `63ECwoYcmpAiY57qTZGLtO` |
| 130.98 | 287150 | 0.93 | 0.51 | 3m59 | What's Going On | ['M-High'] ·new | `6uQvNeVRlCltMrJVPRE2I4` |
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
| 133.03 | 376799 | 0.58 | 0.97 | 3m19 | Father | ['Anthony Rother'] ·new | `5xrWAghzKsJAHUk62sqV5j` |
| 133.18 | 435890 | 0.06 | 0.09 | 2m46 | Because This Must Be | ['Nils Frahm'] ·new | `4CJUL27qGiX5MfHFcFpr38` |
| 133.30 | 523820 | 0.88 | 0.65 | 3m57 | Stay Fly | ['Three 6 Mafia'] ·new | `5MYFw4T2gy52pOGBN4EYHS` |
| 133.97 | 587015 | 0.79 | 0.68 | 2m52 | Desire | ['CHRIS STASSY'] ·new | `3uahZPFLqwDp0Jje5K60q4` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `3flWoQdYrWyqUsHbURIJby` |
| 134.01 | 570318 | 0.95 | 0.74 | 2m25 | Stephanie - HNTR Remix | ['Cloonee', 'Young M.A', 'InntRaw', 'HNTR'] ·new | `4Ko4SzgkfEOw2aestyWDVn` |
| 133.97 | 526443 | 0.54 | 0.49 | 4m11 | Ride | ['COMA', 'Moscoman'] ·new | `3r2hLjNyBFME6AAaoNMunE` |
| 134.02 | 362966 | 0.91 | 0.47 | 6m44 | Higher State of Consciousness - Dex & Jonesey's Higher Stated Mix | ['Josh Wink'] ·new | `3pnpjbvUzX9nBXmeMVuA3e` |
| 133.99 | 353046 | 0.94 | 0.04 | 3m23 | Obsidian | ['Kevin de Vries', 'Juan Elvadin'] | `7s87x3nioZJO4Yt1YIxqhQ` |
| 133.98 | 309080 | 0.20 | 0.04 | 1m13 | Peace of Mind - Intro | ['Max Specter'] ·new | `1kZlnfAL6IFrgIf6Oqd87v` |
| 133.97 | 297885 | 0.95 | 0.08 | 3m49 | Obsidian (ASOT 1302) | ['Kevin de Vries', 'Juan Elvadin'] | `6R4tNwwTgAkiXM551xBx0S` |
| 134.60 | 452549 | 0.60 | 0.51 | 5m06 | Creep On Me (feat. French Montana & DJ Snake) | ['GASHI', 'French Montana', 'DJ Snake'] ·new | `4s1HdR4GZb9OQtfTq1avcq` |
| 134.80 | 403237 | 0.00 | 0.04 | 6m43 | Crawling Ashore | ['Kali Malone'] ·new | `2ZoS4bCNhoFKWDaVk5Y5vC` |
| 134.96 | 514191 | 0.94 | 0.61 | 2m56 | Tomala | ['Coyote 63', 'Kreizy k'] ·new | `5xxvO8ypXHjjBh16U3GRpN` |
| 134.96 | 468239 | 0.84 | 0.53 | 3m15 | After The Rain | ['Overmono'] ·new | `0rclr5nd7iwF4rJTYRLlJq` |
| 135.01 | 267084 | 0.89 | 0.60 | 7m27 | Back Home | ['Anthony Rother'] ·new | `7pIPQpZ3AuJhTvmy6eLQEZ` |
| 135.06 | 339036 | 0.39 | 0.33 | 4m11 | Rompecabezas | ['Aterciopelados'] ·new | `2Y2wnL1E0La36Rr2A0IF1g` |
| 135.46 | 187625 | 0.05 | 0.04 | 4m33 | Crown | ['Loscil'] ·new | `4PuiTEAljT0jb43L7nFim8` |
| 135.93 | 288350 | 0.68 | 0.21 | 4m07 | It's Over | ['Jesse McCartney'] ·new | `6KLAVFlcTrUt9IteOXzsT8` |
| 136.00 | 613172 | 0.04 | 0.04 | 3m40 | Eulogy | ['Kyle Dixon & Michael Stein'] ·new | `5SjLRpgI7LWFzy9ggSqlkO` |
| 136.00 | 212713 | 0.85 | 0.21 | 5m19 | Morgana | ['Len Faki', 'Jancen'] ·new | `27myzkMUyZTPaR6VBcxKwZ` |
| 136.00 | 196018 | 0.92 | 0.14 | 5m40 | Speedball | ['Dax J'] ·new | `7j6Luic6Dj7jjjlErUe4PY` |
| 136.00 | 158761 | 0.43 | 0.32 | 4m39 | Signal to Noise | ['efdemin'] ·new | `2Ceqh11ZEaxh092hTd8SJl` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/Music/spotify/plans/gilt-20261209.json` and print nothing else:
```json
{
  "lane": "Gilt",
  "playlist_id": "338FfSywmKSb1FBov53ali",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```