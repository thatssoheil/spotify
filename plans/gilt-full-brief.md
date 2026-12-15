# Design brief — Gilt

Lane file: `/home/thatssoheil/Music/spotify/plans/gilt-20261215.json`
Playlist id: `338FfSywmKSb1FBov53ali`
Target length: **8 tracks**
Working BPM window: 119.0–130.0

## What this lane is
high-confidence tech house and melodic techno that smells like money, 122-134. Peggy Gou (Italo-tinged tech funk) and Adriatique (Zurich melodic weight: Home, Horizon, Vera, Accordia) are the poles; the body is the Afterlife / Diynamic / Innervisions orbit that Deep deliberately excludes - ARTBAT, Innellea, Colyn, Fideles, Agents Of Time, Undercatt, Marino Canal, Mind Against, Tale Of Us, Konstantin Sibold, Kevin de Vries, Mathame, Trikk, Ame, Dixon, DJ Tennis, Mano Le Tough, Marc Romboy, Stephan Bodzin. Glossy and expensively produced: a motif, a bassline or a voice treated as an instrument, not a drop. Hard negatives: radio edits and 3-minute single versions, festival EDM drops, toy/plink melody, compilation-advert vocal toplines, wedding-EDM chord stacks, Anyma/Monolink/CamelPhat/Meduza. Peggy Gou's euphoric peaks (Find The Way 0.96, Han Jan 0.92 valence) fail the 0.72 ceiling on purpose - her daytime tech-funk side is the play. Confidence is the register, not brightness: pick by what the record IS (motif, bassline, arrangement), never by tempo arithmetic, and a record justified only by fitting the step is an elimination pick - leave it out. Measured setup: 120-131 material is played 12:00-22:00 with peaks at 14-15h and 20h - afternoon into evening, never a 02:00 club and never a whisper-quiet headphone set.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 124.03 |  438118 | 0.53 | 0.11 | 3m37 | More — Jan Blomqvist, Elena Pitoulis  `7CuXB3Dr61IvDFEWfqG3sE`
| 122.00 |  143093 | 0.50 | 0.07 | 6m13 | Vanishing — Tale Of Us, Fideles  `0ycTj4BB8FFmFL6tWw7m6N`
| 124.04 |  146435 | 0.45 | 0.04 | 4m43 | Gordon - Atmo Version — DJ Tennis  `3iC3Ih4Z4zok0iak2IxYZQ`
| 124.01 |  372157 | 0.61 | 0.08 | 7m45 | Zulu — Stephan Bodzin  `3MDEbfPekrI2EzxFTUzu5m`
| 126.00 |  287188 | 0.86 | 0.48 | 3m20 | Do It Again - Massano Remix — The Chemical Brothers, Massano  `02f2n3usAnFXyRejWROsHs`
| 123.99 |       ? | 0.82 | 0.11 | 5m08 | Respect Me - Rodriguez Jr. Remix — 8Kays, Lazarusman, Rodriguez Jr.  `3idzZymcIlk0Icn8zeq5pX`
| 123.00 |  151205 | 0.77 | 0.06 | 6m54 | All The Little Things - Undercatt Remix — Giorgia Angiuli, Undercatt  `6pxGh4VRJmkswOKKpmepbs`
| 123.00 |  243929 | 0.80 | 0.06 | 3m56 | Real, You Know?! — Mano Le Tough, DJ Koze  `5sjsIBzfE5cfRj8XBkk5B8`
| 122.01 |  415674 | 0.66 | 0.04 | 4m14 | The Space In Between - Ben Böhmer Remix — Jan Blomqvist, Ben Böhmer  `6QcU4iwfLjjsrW7zsqyc1D`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop **rests for 7 days and then returns** — the registry is a rest window, not a ban (his rule, 2026-11-30: he does not relisten to a record inside a month). It may come back in a later cycle; it may not come back in the next one, and the live set is never kept.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **SCORED MODE (2026-12-15 trial): reach is a prior, not a veto.** Config floor 110,000 is the prior's anchor; sub-floor picks are allowed and cost score (see the scored pool below). Set-median reach target 150,000. The referee reports taste numbers and ships; the critic judges world + arc. Validity still hard-fails: duplicates, live holds, served <3d, never_again, compilation/radio renderings, count bounds.
- The pool below holds 134 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 3 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 126, 128. **Honest maximum for this lane at the window rule: ~8 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 118-119 | 3 |
| 120-121 | 10 |
| 122-123 | 8 |
| 124-125 | 8 |
| 126-127 | 1 ⛔ |
| 128-129 | 2 ⛔ |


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

- 2026-12-15T00:28 — **TST** — Yo Speed  
- 2026-12-14T21:57 — **Muita** — Yo Speed  
- 2026-12-14T21:52 — **San Junipero - Edmondson Remix** — Kassian, Edmondson  
- 2026-12-14T21:47 — **Only Thing** — Debba  
- 2026-12-14T21:37 — **Memento** — Saaren, Keymonkey  
- 2026-12-14T21:34 — **Liquid Reflections** — Yo Speed  
- 2026-12-14T21:27 — **City of Atlantis** — Molly Nilsson  [Trip #6] — deep play, strong signal
- 2026-12-14T21:24 — **Zulu** — Stephan Bodzin  [Gilt #3]
- 2026-12-14T21:16 — **Big Devil Energy** — Fonzo  
- 2026-12-14T21:10 — **Zone 1 to 6000** — Nabihah Iqbal  
- 2026-12-14T21:06 — **Freeway Crush** — Ruby Haunt  
- 2026-12-14T21:01 — **Nite Eye** — Jimmy Whoo, Sabrina Bellaouel, Loubenski  
- 2026-12-14T20:58 — **Mystified** — System Olympia  
- 2026-12-14T20:53 — **City of Atlantis** — Molly Nilsson  [Trip #6] — deep play, strong signal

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
- My God, You Never Loved Me — ['Avangart Tabldot'] (Deep): Avangart Tabldot — My God, You Never Loved Me (removed from the lane by Soheil 2026-12-08: pos 1/10 (opener), 120.0 BPM, E=0.49 vs set 0.63, 5.2 min vs 4.15 between the rest, no plays since delivery)
- Clapa — ['Bawrut'] (Deep): Bawrut — Clapa (removed from the lane by Soheil 2026-12-08: pos 3/10 (front third), 120.0 BPM, E=0.91 vs set 0.63, 7.0 min vs 4.15 between the rest, no plays since delivery)
- What Else Is There? - DJ Tennis Remix — ['Röyksopp', 'Fever Ray', 'DJ Tennis'] (Gilt): Röyksopp, Fever Ray, DJ Tennis — What Else Is There? - DJ Tennis Remix (removed from the lane by Soheil 2026-12-10: pos 4/10 (middle), 124.0 BPM, E=0.71 vs set 0.76, 4.0 min vs 5.3 between the rest, no plays since delivery)
- Spanish Guitar — ['Toni Braxton'] (Deep): Toni Braxton — Spanish Guitar (removed from the lane by Soheil 2026-12-11: pos 4/10 (middle), 120.0 BPM, E=0.56 vs set 0.70, 4.8 min vs 5.9 between the rest, no plays since delivery)
- Felicity — ['Recondite'] (Deep): Recondite — Felicity (removed from the lane by Soheil 2026-12-13: pos 2/20 (front third), 121.0 BPM, E=0.45 vs set 0.71, no plays since delivery)
- Der Abend Birgt Keine Ruh — ['WhoMadeWho', 'Perel'] (Deep): WhoMadeWho, Perel — Der Abend Birgt Keine Ruh (removed from the lane by Soheil 2026-12-13: pos 4/20 (front third), 120.0 BPM, E=0.49 vs set 0.71, 6.5 min vs 5.0 between the rest, no plays since delivery)
- Those Words — ['Xinobi', 'Adana Twins', 'FRISO'] (Deep): Xinobi, Adana Twins, FRISO — Those Words (removed from the lane by Soheil 2026-12-13: pos 6/20 (front third), 120.0 BPM, E=0.85 vs set 0.71, 3.1 min vs 5.0 between the rest, no plays since delivery)
- Where Is Home - Matthias Meyer remix — ['Guy Mantzur', 'Khen', 'Matthias Meyer'] (Deep): Guy Mantzur, Khen, Matthias Meyer — Where Is Home - Matthias Meyer remix (removed from the lane by Soheil 2026-12-13: pos 7/20 (middle), 124.0 BPM, E=0.79 vs set 0.71, 7.4 min vs 5.0 between the rest, no plays since delivery)
- Whisper To Me — ['Jimi Jules', 'Modern Tales'] (Deep): Jimi Jules, Modern Tales — Whisper To Me (removed from the lane by Soheil 2026-12-13: pos 10/20 (middle), 125.0 BPM, E=0.93 vs set 0.71, 3.8 min vs 5.0 between the rest, no plays since delivery)
- Dauerlutscher — ['Kollektiv Turmstrasse'] (Deep): Kollektiv Turmstrasse — Dauerlutscher (removed from the lane by Soheil 2026-12-13: pos 11/20 (middle), 126.0 BPM, E=0.58 vs set 0.71, no plays since delivery)
- Tarantism — ['YokoO', 'Retza'] (Deep): YokoO, Retza — Tarantism (removed from the lane by Soheil 2026-12-13: pos 12/20 (middle), 120.0 BPM, E=0.52 vs set 0.71, 7.0 min vs 5.0 between the rest, no plays since delivery)
- Madre Noche - Mariano Mellino Remix — ['Henry Saiz', 'Mariano Mellino'] (Deep): Henry Saiz, Mariano Mellino — Madre Noche - Mariano Mellino Remix (removed from the lane by Soheil 2026-12-13: pos 14/20 (back third), 122.0 BPM, E=0.89 vs set 0.71, 6.3 min vs 5.0 between the rest, no plays since delivery)
- Ascension — ['Marsh', 'Volen Sentir'] (Deep): Marsh, Volen Sentir — Ascension (removed from the lane by Soheil 2026-12-13: pos 15/20 (back third), 123.0 BPM, E=0.90 vs set 0.71, no plays since delivery)
- Never Alone — ['WhoMadeWho'] (Deep): WhoMadeWho — Never Alone (removed from the lane by Soheil 2026-12-13: pos 18/20 (back third), 120.0 BPM, E=0.86 vs set 0.71, no plays since delivery)
- Asking For A Friend — ['Cignol'] (Broken): Cignol — Asking For A Friend (removed from the lane by Soheil 2026-12-13: pos 1/16 (opener), 132.0 BPM, E=0.69 vs set 0.76, no plays since delivery)
- At Les - Christian Smith's Hypnotica Remix — ['Carl Craig', 'Christian Smith'] (Broken): Carl Craig, Christian Smith — At Les - Christian Smith's Hypnotica Remix (removed from the lane by Soheil 2026-12-13: pos 5/16 (front third), 126.0 BPM, E=0.50 vs set 0.76, 9.2 min vs 5.0 between the rest, no plays since delivery)
- Hichi Nist — ['Cnjim', 'Erph', 'Ellora'] (Broken): Cnjim, Erph, Ellora — Hichi Nist (removed from the lane by Soheil 2026-12-13: pos 6/16 (middle), 134.0 BPM, E=0.72 vs set 0.76, 2.8 min vs 5.0 between the rest, 1 play(s) since delivery, dwell 0.97 (through))
- When The Sun Goes Down — ['Anthony Rother'] (Broken): Anthony Rother — When The Sun Goes Down (removed from the lane by Soheil 2026-12-13: pos 7/16 (middle), 134.0 BPM, E=0.72 vs set 0.76, 8.7 min vs 5.0 between the rest, 1 play(s) since delivery, dwell 0.99 (through))
- Convex — ['Aloka'] (Broken): Aloka — Convex (removed from the lane by Soheil 2026-12-13: pos 8/16 (middle), 136.0 BPM, E=0.91 vs set 0.76, no plays since delivery)
- Enigma — ['Aloka'] (Broken): Aloka — Enigma (removed from the lane by Soheil 2026-12-13: pos 9/16 (middle), 138.0 BPM, E=0.64 vs set 0.76, no plays since delivery)
- Futuros — ['The Exaltics', 'Helena Hauff'] (Broken): The Exaltics, Helena Hauff — Futuros (removed from the lane by Soheil 2026-12-13: pos 10/16 (middle), 142.0 BPM, E=0.79 vs set 0.76, no plays since delivery)
- Botnet — ['Cignol'] (Broken): Cignol — Botnet (removed from the lane by Soheil 2026-12-13: pos 11/16 (back third), 128.0 BPM, E=0.54 vs set 0.76, no plays since delivery)
- Red Light District — ['Anthony Rother'] (Broken): Anthony Rother — Red Light District (removed from the lane by Soheil 2026-12-13: pos 15/16 (back third), 130.0 BPM, E=0.87 vs set 0.76, 6.9 min vs 5.0 between the rest, 1 play(s) since delivery, dwell 1.42 (loop))
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 1/24 (opener), 100.0 BPM, E=0.80 vs set 0.63, no plays since delivery)
- Detune — Kaleida (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 3/24 (front third), 129.0 BPM, E=0.41 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 4/24 (front third), 130.0 BPM, E=0.58 vs set 0.63, no plays since delivery)
- A New Error — Moderat (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 5/24 (front third), 111.0 BPM, E=0.46 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 10/24 (middle), 120.0 BPM, E=0.71 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 13/24 (middle), 74.9 BPM, E=0.33 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 15/24 (middle), 114.0 BPM, E=0.63 vs set 0.63, no plays since delivery)
- Within You — GusGus (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 16/24 (middle), 115.2 BPM, E=0.50 vs set 0.63, 1 play(s) since delivery, dwell 2.99 (loop))
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 17/24 (back third), 145.0 BPM, E=0.70 vs set 0.63, no plays since delivery)
- Sorry About the Carpet — Agar Agar (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 19/24 (back third), 95.0 BPM, E=0.40 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 21/24 (back third), 83.2 BPM, E=0.58 vs set 0.63, no plays since delivery)
- None — None (Trip): ? — None (removed from the lane by Soheil 2026-12-13: pos 22/24 (back third), 130.0 BPM, E=0.72 vs set 0.63, no plays since delivery)
- Where We At - Version 1 — ['Âme', 'Henrik Schwarz', 'Dixon', 'Derrick Carter'] (Gilt): Âme, Henrik Schwarz, Dixon, Derrick Carter — Where We At - Version 1 (removed from the lane by Soheil 2026-12-13: pos 2/21 (front third), 124.1 BPM, E=0.67 vs set 0.75, 7.5 min vs 5.35 between the rest, no plays since delivery)
- Zodiac — ['Agents Of Time'] (Gilt): Agents Of Time — Zodiac (removed from the lane by Soheil 2026-12-13: pos 4/21 (front third), 126.0 BPM, E=0.84 vs set 0.75, no plays since delivery)
- River - Adriatique Remix — ['Stephan Bodzin', 'Adriatique'] (Gilt): Stephan Bodzin, Adriatique — River - Adriatique Remix (removed from the lane by Soheil 2026-12-13: pos 5/21 (front third), 123.0 BPM, E=0.51 vs set 0.75, 6.4 min vs 5.35 between the rest, 1 play(s) since delivery, dwell 0.93 (through))
- Exhilaration - Shall Ocin Remix — ['Solee', 'Shall Ocin'] (Gilt): Solee, Shall Ocin — Exhilaration - Shall Ocin Remix (removed from the lane by Soheil 2026-12-13: pos 6/21 (front third), 125.0 BPM, E=0.74 vs set 0.75, 7.7 min vs 5.35 between the rest, no plays since delivery)
- Horizon — ['Adriatique', 'Undercatt'] (Gilt): Adriatique, Undercatt — Horizon (removed from the lane by Soheil 2026-12-13: pos 7/21 (front third), 124.0 BPM, E=0.73 vs set 0.75, 1 play(s) since delivery, dwell 0.84 (through))
- Safe - Joris Voorn Remix — ['Joris Voorn', 'Monkey Safari'] (Gilt): Joris Voorn, Monkey Safari — Safe - Joris Voorn Remix (removed from the lane by Soheil 2026-12-13: pos 9/21 (middle), 126.0 BPM, E=0.64 vs set 0.75, no plays since delivery)
- Closer (Adriatique x GENESI) — ['GENESI', 'Emmit Fenn', 'Adriatique'] (Gilt): GENESI, Emmit Fenn, Adriatique — Closer (Adriatique x GENESI) (removed from the lane by Soheil 2026-12-13: pos 10/21 (middle), 128.0 BPM, E=0.87 vs set 0.75, 3.1 min vs 5.35 between the rest, no plays since delivery)
- See You In Dreams — ['Fideles', 'Be No Rain'] (Gilt): Fideles, Be No Rain — See You In Dreams (removed from the lane by Soheil 2026-12-13: pos 12/21 (middle), 123.0 BPM, E=0.55 vs set 0.75, 2 play(s) since delivery)
- Born Like That — ['Kevin de Vries', 'Jas/t'] (Gilt): Kevin de Vries, Jas/t — Born Like That (removed from the lane by Soheil 2026-12-13: pos 13/21 (middle), 126.0 BPM, E=0.95 vs set 0.75, 3.8 min vs 5.35 between the rest, no plays since delivery)
- Inside - Jerome Isma-Ae Remix — ['Jerome Isma-Ae', '8Kays', 'Diana Miro'] (Gilt): Jerome Isma-Ae, 8Kays, Diana Miro — Inside - Jerome Isma-Ae Remix (removed from the lane by Soheil 2026-12-13: pos 18/21 (back third), 124.0 BPM, E=0.67 vs set 0.75, 3.9 min vs 5.35 between the rest, 2 play(s) since delivery, dwell 0.90 (through))
- Split — ['Undercatt'] (Gilt): Undercatt — Split (removed from the lane by Soheil 2026-12-13: pos 19/21 (back third), 124.0 BPM, E=0.75 vs set 0.75, pop 105,542 under the lane floor, no plays since delivery)

## Artists in his recent rotation

- ['Drexciya'] (28 plays)
- ['Anthony Rother'] (25 plays)
- ['Baril'] (23 plays)
- ['YokoO', 'Retza'] (18 plays)
- ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] (17 plays)
- Yo Speed (17 plays)
- ['Nico Morano', 'Mewhy'] (16 plays)
- ['Client_03'] (16 plays)

## What he did to the last set (delivered 2026-12-12, scanned 2026-12-13)

**He removed these. Never design near them.**
- Âme, Henrik Schwarz, Dixon, Derrick Carter — Where We At - Version 1 (#2 of 21)
- Agents Of Time — Zodiac (#4 of 21)
- Stephan Bodzin, Adriatique — River - Adriatique Remix (#5 of 21)
- Solee, Shall Ocin — Exhilaration - Shall Ocin Remix (#6 of 21)
- Adriatique, Undercatt — Horizon (#7 of 21)
- Joris Voorn, Monkey Safari — Safe - Joris Voorn Remix (#9 of 21)
- GENESI, Emmit Fenn, Adriatique — Closer (Adriatique x GENESI) (#10 of 21)
- Fideles, Be No Rain — See You In Dreams (#12 of 21)
- Kevin de Vries, Jas/t — Born Like That (#13 of 21)
- Jerome Isma-Ae, 8Kays, Diana Miro — Inside - Jerome Isma-Ae Remix (#18 of 21)
- Undercatt — Split (#19 of 21)

**He changed this order** (earlier is positive):
- 0fTyEzi3tnz8z6VwNs7Mpf: #1 -> #9
- 1CgZ0pKxdBB9trUYULmKSs: #3 -> #7
- 2VI5o8Jvk37pQ7qvJMnU5i: #8 -> #6
- 38AQsCtT6RScepHqFA43ds: #11 -> #10
- 3z0t1g7utTn732hVEBgOoT: #14 -> #2
- 4oPSYpWsIeoE63CCIC9Jul: #15 -> #3
- 523wSycZHBw4R3qjCZl9qM: #16 -> #8
- 5BrwxI9AW4hnPBMshABftQ: #17 -> #4
- 6FEDMxhIewYQdzxFuB5640: #20 -> #1
- 6u4O8qYi83mw1ECH8UkDjD: #21 -> #5

**New likes outside every set — taste leads, direction only, never lane fit:**
- Saaren, Keymonkey — Memento (liked 2026-12-12)
- poobon, M.H PROJECT — DOORIM - M.H PROJECT REMIX (liked 2026-12-12)
- Debba — Only Thing (liked 2026-12-12)
- Kassian, Edmondson — San Junipero - Edmondson Remix (liked 2026-12-12)
- Yo Speed — Muita (liked 2026-12-12)
- Yo Speed — TST (liked 2026-12-12)
- Debba — You & I (liked 2026-12-12)
- Client_03 — TranSonicDelta_A5 (liked 2026-12-12)
- Tom Jarmey — split roads (liked 2026-12-12)
- Fugees, Ms. Lauryn Hill, Wyclef Jean, Pras — Manifest/Outro (liked 2026-12-12)

## New likes since 2026-12-12 that read like this lane

Lane profile measured today: 10 records live, energy median 0.792, tempo 120-130, valence ceiling 0.8.

No new like reads like this lane today — design from the pool and the feedback above.

## Scored pool — vibe centroid ranking (trial 2026-12-15)

Centroid from kept/played evidence (n=59); score = vibe-distance + log-reach prior + recency decay. Design from the top of this table; a low-scored pick must earn its slot in `why`.

| score | dist | bpm | pop | E | V | len | track | artist | id |
|---|---|---|---|---|---|---|---|---|---|
| +0.73 | 0.065 | 124.9 | 319353 | 0.80 | 0.23 | 3m39 | Destination Lost | ['Jan Blomqvist', 'Rodriguez Jr.'] | `2YpD9Go9kzxCc325pgJTjM` |
| +0.72 | 0.068 | 122.0 | 323117 | 0.75 | 0.20 | 7m21 | Drown (Massano Remix) | ['Massano', 'Øostil', 'Juan Hansen'] | `4sm8VExBOkWbqwygAXnO4z` |
| +0.69 | 0.108 | 120.0 | 365377 | 0.70 | 0.20 | 4m51 | Luxor | ['Marino Canal'] | `2GPMiGUblJN7TV9ZIkLBJN` |
| +0.65 | 0.131 | 123.0 | 277736 | 0.88 | 0.23 | 8m23 | Miracle - RÜFÜS DU SOL Remix | ['WhoMadeWho', 'RÜFÜS DU SOL', 'Adriatique'] | `2yTjbIZDwHO41HIwDNPB8K` |
| +0.64 | 0.105 | 126.0 | 116805 | 0.75 | 0.17 | 3m19 | Colapso | ['Shall Ocin'] | `7nQG8LCK4GlYL0cPUW7v6C` |
| +0.63 | 0.136 | 126.0 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & ARTBAT Remix | ['Marc Romboy', 'Stephan Bodzin', 'Shall Ocin', 'ARTBAT'] | `4YaUvrLxqKLCyLPpPbSdfs` |
| +0.63 | 0.17 | 126.0 | 350954 | 0.88 | 0.32 | 3m42 | Life | ['SLVR', 'Kevin de Vries', 'Stella von Lingen'] | `1Pf8x4VO66NuliT2EFwhep` |
| +0.62 | 0.192 | 128.0 | 465490 | 0.86 | 0.38 | 3m00 | Rajada | ['Miss Monique', 'Agents Of Time'] | `2TfQdeD0hXYLV6Nco71GJm` |
| +0.61 | 0.218 | 123.0 | 722746 | 0.84 | 0.43 | 5m00 | Magic | ['XIRA', 'Innellea', 'Afnan Prince', 'Astrø'] | `3q8D7O6GOuiNMBX8SJSt8K` |
| +0.61 | 0.165 | 121.0 | 241891 | 0.60 | 0.22 | 9m01 | Madeleine | ['Konstantin Sibold'] | `53ibRjjP5fWlD4yPp1OmKm` |
| +0.61 | 0.178 | 124.0 | 305049 | 0.94 | 0.28 | 3m47 | Overture | ['Mind Against', 'Jos & Eli'] | `49T4tjyFAyzi1CxRNeja89` |
| +0.60 | 0.188 | 125.0 | 322124 | 0.63 | 0.34 | 7m17 | Collider | ['Stephan Bodzin'] | `6fZmkmoUDRU5rDBbvNyLna` |
| +0.60 | 0.121 | 125.0 | 83177 | 0.70 | 0.18 | 6m11 | Roccodrillo - Shall Ocin remix | ['Fiberroot', 'Shall Ocin'] | `1D6F7vYMlHW3Zm7c8RVsq1` |
| +0.60 | 0.211 | 125.0 | 480413 | 0.59 | 0.19 | 7m41 | Closer | ['ARTBAT', 'WhoMadeWho'] | `1rGnpPG0QHfqjDgM8cIf4A` |
| +0.60 | 0.174 | 126.0 | 204116 | 0.67 | 0.09 | 4m13 | Closure | ['Colyn', 'Fahlberg'] | `6PitxWTqmMuEAHVJI6REky` |
| +0.59 | 0.159 | 124.0 | 136342 | 0.64 | 0.19 | 7m29 | A Fire In The Sun | ['Marino Canal'] | `5ZV9CpFAbrsCOpXXFi4GMQ` |
| +0.59 | 0.212 | 130.0 | 380112 | 0.83 | 0.42 | 4m06 | Wait So Long - Agents Of Time Remix | ['Swedish House Mafia', 'Agents Of Time'] | `5LNZWPb0G57moAnwDtXQuH` |
| +0.58 | 0.144 | 124.0 | 92538 | 0.63 | 0.25 | 6m20 | Solaris - Undercatt Remix | ['Moonwalk', 'Undercatt'] | `64R5nizEfE6iDvt6lQj27v` |
| +0.58 | 0.184 | 123.0 | 177683 | 0.60 | 0.28 | 6m08 | Accordia | ['Adriatique', 'Marino Canal'] | `19pZBVcKIpZe6DqpzTEPCM` |
| +0.57 | 0.208 | 124.0 | 262991 | 0.87 | 0.15 | 3m47 | Healing | ['Jem Cooke', 'Stephan Bodzin', 'Massano'] | `1tRD1LXAAy2VPKwdVoHIMI` |
| +0.57 | 0.166 | 122.0 | 112404 | 0.77 | 0.16 | 5m46 | Every Day | ['Marc Romboy', 'Bodai'] | `2pwlVdMGPKB23qWzjX63mq` |
| +0.57 | 0.239 | 126.0 | 426271 | 0.62 | 0.38 | 5m36 | Connection | ['Aera', 'Ivory (IT)'] | `4IwrYj9eqq6IFjmXqttipX` |
| +0.57 | 0.211 | 122.0 | 235782 | 0.72 | 0.13 | 7m57 | No Distance | ['Guy Gerber', 'Dixon'] | `7ugIm8ReiveXtrK9jpqOJ4` |
| +0.56 | 0.251 | 120.0 | 425191 | 0.77 | 0.51 | 3m33 | Back To Life | ['Adriatique', 'Jaimes', 'Samm (BE)'] | `1FA0Adwe8FnRNpja1KYyT5` |
| +0.55 | 0.211 | 123.0 | 175278 | 0.63 | 0.36 | 6m32 | All I Ever Wanted | ['Adriatique', 'Marino Canal'] | `73RyhUtQnXgHB0Ko51EniR` |
| +0.55 | 0.203 | 123.0 | 148926 | 0.74 | 0.10 | 4m16 | Martian | ['Colyn'] | `1RGeDvetEUCGQBlGsBQHdq` |
| +0.55 | 0.248 | 123.0 | 335040 | 0.55 | 0.13 | 5m06 | Pieces | ['RY X', 'Howling', 'Frank Wiedemann'] | `5FqkzIYfV8lCZzO61wou0D` |
| +0.54 | 0.226 | 121.0 | 201199 | 0.76 | 0.48 | 4m09 | Never Alone (ft. Dix_On The Phone) | ['Jimi Jules', 'Dixon'] | `3nvbuSK7WPDwpyXNAv5sYO` |
| +0.54 | 0.181 | 123.0 | 81161 | 0.76 | 0.12 | 8m36 | Windspeak | ['Marino Canal'] | `5TzXZQrDCWsnDSfJYhqLTz` |
| +0.54 | 0.281 | 127.1 | 541934 | 0.92 | 0.04 | 3m25 | Palm Of Your Hands | ['Adriatique'] | `2tYfPquoioikwqPSIotQAf` |
| +0.54 | 0.178 | 124.0 | 68966 | 0.81 | 0.41 | 7m03 | I Am a Dancer - Skatman Remix | ['Marc Romboy', 'Skatman', 'C.A.R.'] | `2Yf9B8lnLfZ4cLMuae38CG` |
| +0.54 | 0.25 | 120.0 | 275637 | 0.62 | 0.46 | 6m08 | All In A Dream - Extended Mix | ['LP Giobbi', 'DJ Tennis', 'Joseph Ashworth'] | `1IkPg6cCScDHqSbbq61IXA` |
| +0.53 | 0.278 | 123.0 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] | `5BfmbGA0K89froxm1kNBF1` |
| +0.53 | 0.201 | 124.0 | 102418 | 0.72 | 0.21 | 3m48 | Respect Me | ['Lazarusman', '8Kays'] | `4LmH6inyhNTxrEJvRxvXw8` |
| +0.53 | 0.252 | 125.0 | 272584 | 0.78 | 0.44 | 3m39 | Shadow Of Love | ['Âme', 'Curses'] | `5vpWgoN0ekCvFitRUw9cZO` |
| +0.53 | 0.249 | 120.0 | 256287 | 0.81 | 0.51 | 7m07 | Primative People - Tale Of Us Remix | ['Mano Le Tough', 'Tale Of Us'] | `447hIum9e6lQ5tLfa35a4y` |
| +0.53 | 0.171 | 130.0 | 53913 | 0.85 | 0.36 | 6m39 | Talking To You (Marc Romboy & André Winter Remix) | ['Josh Wink', 'Marc Romboy', 'André Winter'] | `0WAjrqMeLz454UkhCdU4lM` |
| +0.53 | 0.244 | 126.0 | 225459 | 0.88 | 0.40 | 3m26 | Only Human | ['Agents Of Time'] | `22uFagCnhvRwZ0zM1OtYbO` |
| +0.53 | 0.244 | 124.0 | 222758 | 0.80 | 0.08 | 4m59 | Reflected Wisdom - Five Phases Project - 4 / 5 | ['Innellea'] | `7yU6xmRV36pHpsGTO9QMli` |
| +0.52 | 0.273 | 124.0 | 333423 | 0.91 | 0.04 | 3m24 | Midnight Sun | ['Jan Blomqvist', 'Natascha Polké'] | `5H5wa2EQJyOkR0ghHZDcNI` |
| +0.52 | 0.253 | 120.0 | 218848 | 0.82 | 0.43 | 3m19 | Desire | ['Adriatique', 'Marino Canal'] | `4RK3K3tMjzyLbszKzqyAsi` |
| +0.52 | 0.205 | 121.0 | 81372 | 0.65 | 0.06 | 4m11 | Madeleine - Radio Edit | ['Konstantin Sibold'] | `1neODv80ik9Z8ou6eq2SKj` |
| +0.52 | 0.232 | 127.0 | 137075 | 0.60 | 0.24 | 4m17 | Hey Bro | ['Fideles'] | `3PGwNzt7sph4PFuTgMYZH2` |
| +0.51 | 0.237 | 129.0 | 140701 | 0.78 | 0.04 | 10m29 | Mutter | ['Konstantin Sibold'] | `0t3J66UKbK7whjKNimDkSt` |
| +0.51 | 0.273 | 122.0 | 261327 | 0.80 | 0.05 | 9m17 | Venere - Fideles Remix | ['BOg', 'GHEIST', 'Fideles'] | `6Z1yGU0zcUdlq2pwMGExxc` |
| +0.51 | 0.289 | 120.0 | 353753 | 0.74 | 0.04 | 7m18 | Home - Mind Against Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Mind Against'] | `42dFL1w9kTKqzPriRwv0dd` |
| +0.51 | 0.279 | 120.0 | 291690 | 0.45 | 0.31 | 6m50 | No One Gets Left Behind - Konstantin Sibold Remix | ['DJ Yellow', 'Konstantin Sibold', 'Flowers and Sea Creatures'] | `4XyU0ejVdU766tdJ0EnIiP` |
| +0.51 | 0.285 | 125.0 | 314051 | 0.80 | 0.04 | 7m33 | Earth | ['Stephan Bodzin'] | `2oWH91tkAwqagb43kimlVM` |
| +0.51 | 0.281 | 124.0 | 297137 | 0.83 | 0.08 | 4m45 | Luna | ['TWO LANES', 'Recondite'] | `4LLpiFfpE2N88GXETASspt` |
| +0.51 | 0.305 | 124.0 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| +0.50 | 0.154 | 126.0 | 22716 | 0.67 | 0.34 | 6m13 | Jackin - Shall Ocin Remix | ['Christian Smith', 'John Selway', 'Shall Ocin'] | `3zIBoyqzG3S8UobIPt0wY3` |
| +0.50 | 0.269 | 124.0 | 205585 | 0.66 | 0.07 | 5m37 | Home - Konstantin Sibold Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Konstantin Sibold'] | `1mhQoHvJl0BGS0P61alj5k` |
| +0.50 | 0.301 | 124.0 | 385938 | 0.69 | 0.04 | 6m18 | Atlas - Adriatique Remix | ['Marc Romboy', 'Stephan Bodzin', 'Adriatique'] | `1Ou1g6tCGdwp2SFnNyfZXw` |
| +0.50 | 0.124 | 128.0 | ? | 0.79 | 0.18 | 5m04 | Dots - Losless Remix | ['Samuel Miller', '8Kays', 'Losless'] | `4o8zLuWFHCYVC2aH0CxRmj` |
| +0.50 | 0.319 | 124.0 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling - 2022 Remaster | ['Massano'] | `6IPjMtSY2fR6GtW9ezdfaY` |
| +0.50 | 0.319 | 124.0 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling (2022 Remaster) | ['Massano'] | `1unXvavR2QS22taOlliPeI` |
| +0.49 | 0.27 | 126.0 | 189424 | 0.92 | 0.39 | 3m36 | Day 'N' Night | ['Konstantin Sibold', 'Adam Sellouk'] | `1nXJn2Sy4d1fdu1VHeJOnd` |
| +0.49 | 0.304 | 122.0 | 345109 | 0.63 | 0.06 | 6m23 | I Don't Wanna Leave - Innellea Remix | ['RÜFÜS DU SOL', 'Innellea'] | `5TKl0PjZyqUFocUWR3rQ7v` |
| +0.49 | 0.303 | 125.0 | 342759 | 0.83 | 0.04 | 9m08 | Diamant | ['Stephan Bodzin'] | `3RVDIfXRsuptH0nSVrsPsU` |
| +0.49 | 0.287 | 126.0 | 232496 | 0.77 | 0.04 | 7m41 | Origin | ['ARTBAT', 'Shall Ocin', 'braev'] | `5MmDAFQa8SP9bA5J3f5vYc` |
| +0.48 | 0.146 | 120.0 | ? | 0.82 | 0.11 | 6m30 | Moth To A Flame (feat. The Weeknd) - Adriatique Remix | ['The Weeknd', 'Swedish House Mafia', 'Adriatique'] | `1G3kwVs3JHqN5UPiFXcAID` |
| +0.48 | 0.325 | 124.0 | 387816 | 0.91 | 0.06 | 3m42 | Touch Me | ['Carlo Whale', 'Massano', 'TH;EN'] | `1rBhIXBniWaeGINWQORMTH` |
| +0.48 | 0.277 | 124.0 | 150386 | 0.89 | 0.42 | 6m55 | Obris | ['Shall Ocin'] | `4sMZRdsxNpAN5zmUOmYFXd` |
| +0.47 | 0.316 | 125.0 | 280913 | 0.95 | 0.04 | 4m42 | Perception | ['Chris Avantgarde'] | `1ekuYNPiJXmXqb92TORiPX` |
| +0.47 | 0.156 | 124.0 | ? | 0.77 | 0.14 | 6m48 | Boavista - Innellea's Arp Attachement | ['Innellea', 'Stephan Bodzin'] | `0h467C8iLWdgfW58aj0X0o` |
| +0.47 | 0.316 | 124.0 | 260961 | 0.59 | 0.05 | 10m50 | Wir | ['Stephan Bodzin'] | `2Cx2WzE9G1JrKBv6TzEP7x` |
| +0.46 | 0.272 | 122.0 | 104186 | 0.62 | 0.12 | 6m24 | I See Myself in You | ['Mano Le Tough'] | `1JASHNmZJE33YmshRRV5eI` |
| +0.46 | 0.279 | 125.5 | 112745 | 0.87 | 0.03 | 6m05 | Tide | ['Recondite'] | `7oDiMDVGDBPc05gOxMUn1D` |
| +0.46 | 0.293 | 125.0 | 142780 | 0.67 | 0.05 | 7m19 | Ataraxia | ['Stephan Bodzin'] | `6wIlFCtQHeC8UyljWYnMoI` |
| +0.46 | 0.164 | 121.0 | ? | 0.60 | 0.22 | 9m01 | Madeleine - Original Mix | ['Konstantin Sibold'] | `2u6eyFBB90k5zKIL3zNGHF` |
| +0.46 | 0.362 | 127.9 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] | `7EdPWyTm6EtO5httz2Dcoa` |
| +0.45 | 0.207 | 124.0 | 22975 | 0.88 | 0.09 | 5m11 | Unite (feat. Sandhaus) | ['SANDHAUS', 'Undercatt'] | `56sgFLEpybDF9AbXujAqse` |
| +0.45 | 0.333 | 128.0 | 264493 | 0.98 | 0.39 | 3m33 | Lost in Space | ['Konstantin Sibold', 'KAF3R'] | `2Qn6K6ytz5O3ckq4pH6oV3` |
| +0.45 | 0.307 | 124.0 | 148827 | 0.46 | 0.36 | 7m19 | As If To Say | ['Mano Le Tough'] | `5RFkE7ft6raJIzIhJCZ6yx` |
| +0.44 | 0.355 | 123.0 | 361939 | 0.46 | 0.04 | 6m15 | Levo - (Club Edit) | ['Recondite', 'Recondite'] | `1oRWajDDMOomxjqyCEL4u1` |
| +0.44 | 0.367 | 125.0 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] | `4bJ7hDIjOucR0hGDEaVBOr` |
| +0.44 | 0.3 | 124.0 | 111448 | 0.65 | 0.46 | 6m34 | Icon - Shall Ocin Remix | ['Betical', 'Shall Ocin'] | `0vT7fkRnp7y7qiEmYHVKUz` |
| +0.44 | 0.311 | 122.0 | 136176 | 0.86 | 0.51 | 3m19 | WORKOUT I | ['DAVID AUGUST'] | `5xDG76yP96AWoBMaX9Hfbs` |
| +0.43 | 0.379 | 125.0 | 483824 | 0.96 | 0.04 | 3m00 | Metro | ['Kevin de Vries', 'Mau P'] | `1YWLrDcr0yl0GfeDvuGX1z` |
| +0.43 | 0.3 | 120.0 | 89825 | 0.66 | 0.46 | 6m40 | Ricordi - Rødhåd Remix | ['Tale Of Us', 'Rødhåd'] | `2OmFoGiKQhaDddkxIyb4LI` |
| +0.42 | 0.2 | 125.0 | ? | 0.72 | 0.07 | 7m16 | Callisto - Ben Böhmer Remix | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `325VVodN2bVcByGxLyybTK` |
| +0.42 | 0.375 | 124.0 | 342469 | 0.96 | 0.05 | 5m06 | Along Came Polly (Konstantin Sibold, ZAC, CARMEE Remix) | ['Konstantin Sibold', 'Rebūke', 'ZAC', 'CARMEE'] | `5EkSIWWEX7zkFTtSO28vT7` |
| +0.42 | 0.303 | 124.0 | 82736 | 0.95 | 0.06 | 3m52 | Vortex - Edit | ['Undercatt'] | `4fzLlGTbWilFNHLwniPzCx` |
| +0.42 | 0.203 | 123.0 | ? | 0.60 | 0.24 | 5m00 | Around - Dixon Re-structure | ['Nandu', 'Ida Corr', 'Dixon'] | `3R0PBZGBL7YSTgmSYG1anY` |
| +0.42 | 0.357 | 124.0 | 225727 | 0.47 | 0.16 | 6m15 | Vera | ['Adriatique', 'Undercatt'] | `4XAvYkbflV8cmZdqynMM60` |
| +0.42 | 0.262 | 126.0 | 33192 | 0.85 | 0.03 | 6m07 | Ens Lucis | ['Recondite'] | `4sk6hDeVfL3nBLCnCyfqhm` |
| +0.41 | 0.326 | 121.0 | 115045 | 0.55 | 0.41 | 9m04 | Kerberos - Original Mix | ['Stephan Bodzin', 'Marc Romboy'] | `5dxVa2HfMjJ6UNCPsXJOdD` |
| +0.41 | 0.35 | 123.0 | 179134 | 0.57 | 0.51 | 9m47 | Counting Comets (Ruede Hagelstein Remix) | ['Marc Romboy'] | `5jwwn7vbq0RHF6IBOuPqC7` |
| +0.41 | 0.36 | 125.0 | 201626 | 0.93 | 0.03 | 7m31 | Earth - Mind Against Remix | ['Stephan Bodzin', 'Mind Against'] | `1cQCfrLGc5GpBC6bNPlsUm` |
| +0.41 | 0.365 | 124.0 | 217517 | 0.94 | 0.04 | 8m20 | Trigger Your Sense - Undercatt Remix | ['Glowal', 'Undercatt'] | `0TWFRTwUl84ZRGvZOlcpYW` |
| +0.41 | 0.367 | 120.0 | 220201 | 0.46 | 0.17 | 7m06 | The World Retreats - Marino Canal Remix | ["David O'Dowda", 'Marino Canal'] | `5dyVrDue2N9ArxW34JyeO4` |
| +0.40 | 0.326 | 126.0 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `6LxFU4hWDevWgpl8C70pD4` |
| +0.40 | 0.326 | 126.0 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `78cqRhOvekGl76Pdn7t2rq` |
| +0.40 | 0.219 | 122.0 | ? | 0.61 | 0.42 | 6m29 | Lover - Jimi Jules Electro Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `229h5RHIeGz83Wq3TtC2dw` |
| +0.40 | 0.352 | 125.0 | 153126 | 0.56 | 0.41 | 6m55 | Freakin' - Original | ['Marc Romboy', 'Blake Baxter'] | `3iyYkvYTaPTCK4NEKZxcci` |
| +0.40 | 0.219 | 124.0 | ? | 0.83 | 0.04 | 5m51 | Cafe Del Mar (VONYC Sessions 862) - Tale Of Us Remix | ['Tale Of Us', 'Paul van Dyk'] | `3HlgzwEeXWfryuhuB5k6Ok` |
| +0.40 | 0.379 | 125.0 | 224293 | 0.48 | 0.10 | 8m18 | Nothing Like You | ['Stephan Bodzin', 'Luna Semara'] | `7ujvbItuOqPEA659UYI6xh` |
| +0.39 | 0.446 | 123.0 | 778524 | 0.84 | 0.69 | 3m20 | Wo, man - Edit | ['Ayra Starr', 'Peggy Gou'] | `1SF8DK4wmqKcxehSfheLPS` |
| +0.39 | 0.233 | 125.9 | ? | 0.52 | 0.23 | 3m25 | Howling - Âme Remix | ['RY X', 'Âme', 'Frank Wiedemann'] | `2G2xPagxfid41ngZD9ySi2` |
| +0.39 | 0.428 | 128.0 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] | `2Rvi0CiuXzYyYRd3i9wxqM` |
| +0.39 | 0.332 | 130.0 | 72925 | 0.72 | 0.49 | 5m31 | Vait | ['Recondite'] | `7BXWu00eXFzvz7FLw9hkxy` |
| +0.38 | 0.382 | 126.0 | 175362 | 0.56 | 0.04 | 8m16 | Cleric | ['Recondite'] | `4bGr8OqIy8bpi0Z670bH06` |
| +0.38 | 0.389 | 124.0 | 198581 | 0.49 | 0.42 | 7m31 | Obnoxious Desire | ['Colyn', 'Innellea'] | `5uKwUXNoWgPONkdzuNuHpN` |
| +0.38 | 0.342 | 122.0 | 74157 | 0.45 | 0.18 | 6m08 | Uvanet | ['Chris Avantgarde', 'Recondite'] | `6VgC7VWTfOJauZRjkwA6ZU` |
| +0.37 | 0.254 | 125.0 | ? | 0.55 | 0.12 | 8m05 | Howling - Âme Remix | ['RY X', 'Âme', 'Howling', 'Frank Wiedemann', 'Frank Wiedemann', 'Ry'] | `78jIj6Ph2364zg1ZVIvbIN` |
| +0.37 | 0.437 | 124.0 | 407769 | 0.73 | 0.58 | 4m15 | Shadows | ['Tiësto', 'Undercatt'] | `3yx9FvpJyHrHd5CwONQUIM` |
| +0.36 | 0.366 | 127.0 | 95408 | 0.52 | 0.08 | 3m46 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| +0.36 | 0.282 | 127.0 | 17861 | 0.82 | 0.45 | 5m50 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| +0.36 | 0.358 | 125.0 | 77020 | 0.58 | 0.04 | 3m43 | Big Trip Believing | ['Mano Le Tough', 'Matador'] | `3xe8P71ZbZ7fc6UQbb8lfh` |
| +0.36 | 0.438 | 127.0 | 336936 | 0.53 | 0.60 | 7m47 | Prospect (feat. ÄTNA) (Carl Craig Late Island Mix) | ['Solomun', 'Carl Craig', 'ÄTNA'] | `6qqXoXGuO9TYvLUkNyC4yw` |
| +0.36 | 0.267 | 125.0 | ? | 0.84 | 0.07 | 8m50 | All That Matters - ARTBAT Remix | ['ARTBAT', 'Kölsch', 'Troels Abrahamsen'] | `6MUrwiKZCEc80rbKU7cvbd` |
| +0.35 | 0.394 | 121.3 | 136381 | 0.40 | 0.38 | 6m00 | Oblivion | ['Mano Le Tough', 'WhoMadeWho'] | `2hM018N10PBVAfWKOnKY6K` |
| +0.34 | 0.278 | 120.0 | ? | 0.77 | 0.05 | 5m30 | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| +0.34 | 0.446 | 126.0 | 292004 | 0.60 | 0.65 | 5m21 | Dark Song | ['Tale Of Us', 'Tale Of Us'] | `4O2xx1GL1WIhqZIwIJauPY` |
| +0.34 | 0.412 | 125.0 | 142915 | 0.46 | 0.09 | 6m35 | Forgiveness - Innellea's CP Needs More Interfering Noise Remix | ['Max von Sternberg', 'Innellea'] | `5FvDi7pnXcsTGxyzIEcpl1` |
| +0.33 | 0.397 | 120.0 | 81618 | 0.83 | 0.66 | 3m46 | So | ['Mano Le Tough'] | `14nUTHoq6kIzWaoKuhPQG9` |
| +0.32 | 0.3 | 124.0 | ? | 0.68 | 0.04 | 5m10 | Callisto - Ben Böhmer Remix (Live At The Roundhouse, London) | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `1LOgOYqtN79mzVCy7DADuF` |
| +0.32 | 0.308 | 125.0 | ? | 0.97 | 0.32 | 3m58 | We Are The People - ARTBAT Remix | ['ARTBAT', 'Empire of the Sun'] | `7p7gqBkkvDFIepji8U0Lgh` |
| +0.31 | 0.473 | 122.0 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] | `4YlPfwx8aqehj7eSAhtS23` |
| +0.30 | 0.319 | 122.0 | ? | 0.97 | 0.19 | 3m13 | 10 Breaths - Francis Mercier Remix | ['Francis Mercier', 'Fideles', '88Birds'] | `5JxaVkaCKwXuQFnSgJdU6C` |
| +0.29 | 0.525 | 125.0 | 507001 | 0.89 | 0.77 | 3m56 | It Makes You Forget (Itgehane) - Edit | ['Peggy Gou'] | `1GZJu6ciZ55S8Kp1s8Z5ex` |
| +0.28 | 0.509 | 129.0 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| +0.27 | 0.348 | 125.0 | ? | 0.53 | 0.42 | 6m32 | Nothing Like You - Agents Of Time Remix | ['Agents Of Time', 'Stephan Bodzin', 'Luna Semara'] | `7Bp9rKKDf7Ay1LBNmEU2Bl` |
| +0.27 | 0.352 | 120.0 | ? | 0.47 | 0.46 | 7m54 | 6 Degrees - Tale Of Us Remix | ['Fiora', 'Tale Of Us', 'Audiofly', 'Fiora', 'Tale Of Us', 'Audiofly'] | `3iEEFmpTWM5iX7IPYQpcp7` |
| +0.27 | 0.352 | 121.0 | ? | 0.48 | 0.47 | 6m17 | Come Easy (feat. Sarah Palin) - DAVID AUGUST Remix | ['DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker', 'DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker'] | `01EV7u4I8mUIs6p3GqnVwt` |
| +0.20 | 0.63 | 123.0 | 618945 | 0.82 | 0.90 | 6m39 | Starry Night | ['Peggy Gou'] | `46KG2wmw38sYm1GoRHIsOW` |
| +0.19 | 0.429 | 123.0 | ? | 0.39 | 0.24 | 4m10 | Oblivion - Mixed | ['Mano Le Tough', 'WhoMadeWho'] | `0DNSRgikyprnWT9nRLhuU1` |
| +0.15 | 0.691 | 130.0 | 826454 | 0.88 | 0.96 | 6m08 | (It Goes Like) Nanana | ['Peggy Gou'] | `5Hijdt7rmbj9fUJdXEs6Nz` |
| +0.13 | 0.49 | 126.0 | ? | 0.89 | 0.75 | 4m56 | MZ - Mano Le Tough Remix | ['Mano Le Tough', 'Sascha Funke'] | `5SGrfIAGnRnQSkw0hjTyox` |
| +0.13 | 0.661 | 126.0 | 332168 | 0.92 | 0.93 | 4m31 | Can't Get You out of My Head - Peggy Gou’s Midnight Remix | ['Kylie Minogue', 'Peggy Gou'] | `1Rnx52PUuhrLrj306hOZHb` |
| +0.12 | 0.659 | 123.0 | 226152 | 0.78 | 0.92 | 4m03 | Han Jan - Edit | ['Peggy Gou'] | `0R7KkoK3CRaKwb9gYeH1st` |
| +0.08 | 0.547 | 122.0 | ? | 0.47 | 0.74 | 4m12 | Lover - Jimi Jules Lo-Fi Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `5sbfNjEMrc7yzgKQUhDAgO` |
| -0.04 | 0.784 | 123.0 | 112678 | 0.47 | 0.78 | 5m00 | Boreal | ['Shall Ocin'] | `2jhNFsCzqbgxFzg2ogvjFk` |
| -0.34 | 1.12 | 119.6 | 238697 | 0.14 | 0.49 | 3m11 | HYMN IV | ['DAVID AUGUST'] | `3Af4YIMW3rqGvrAiKlAOcs` |

## The candidate pool (not resting — nothing served in the last 7 days, measured tempo)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 119.57 | 238697 | 0.14 | 0.49 | 3m11 | HYMN IV | ['DAVID AUGUST'] | `3Af4YIMW3rqGvrAiKlAOcs` |
| 120.03 | 425191 | 0.77 | 0.51 | 3m33 | Back To Life | ['Adriatique', 'Jaimes', 'Samm (BE)'] | `1FA0Adwe8FnRNpja1KYyT5` |
| 120.04 | 365377 | 0.70 | 0.20 | 4m51 | Luxor | ['Marino Canal'] | `2GPMiGUblJN7TV9ZIkLBJN` |
| 120.00 | 353753 | 0.74 | 0.04 | 7m18 | Home - Mind Against Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Mind Against'] | `42dFL1w9kTKqzPriRwv0dd` |
| 119.98 | 291690 | 0.45 | 0.31 | 6m50 | No One Gets Left Behind - Konstantin Sibold Remix | ['DJ Yellow', 'Konstantin Sibold', 'Flowers and Sea Creatures'] | `4XyU0ejVdU766tdJ0EnIiP` |
| 120.01 | 275637 | 0.62 | 0.46 | 6m08 | All In A Dream - Extended Mix | ['LP Giobbi', 'DJ Tennis', 'Joseph Ashworth'] | `1IkPg6cCScDHqSbbq61IXA` |
| 120.00 | 256287 | 0.81 | 0.51 | 7m07 | Primative People - Tale Of Us Remix | ['Mano Le Tough', 'Tale Of Us'] | `447hIum9e6lQ5tLfa35a4y` |
| 120.00 | 220201 | 0.46 | 0.17 | 7m06 | The World Retreats - Marino Canal Remix | ["David O'Dowda", 'Marino Canal'] | `5dyVrDue2N9ArxW34JyeO4` |
| 119.99 | 218848 | 0.82 | 0.43 | 3m19 | Desire | ['Adriatique', 'Marino Canal'] | `4RK3K3tMjzyLbszKzqyAsi` |
| 120.00 | 89825 | 0.66 | 0.46 | 6m40 | Ricordi - Rødhåd Remix | ['Tale Of Us', 'Rødhåd'] | `2OmFoGiKQhaDddkxIyb4LI` |
| 120.00 | 81618 | 0.83 | 0.66 | 3m46 | So | ['Mano Le Tough'] | `14nUTHoq6kIzWaoKuhPQG9` |
| 120.02 | ? | 0.77 | 0.05 | 5m30 | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| 120.01 | ? | 0.82 | 0.11 | 6m30 | Moth To A Flame (feat. The Weeknd) - Adriatique Remix | ['The Weeknd', 'Swedish House Mafia', 'Adriatique'] | `1G3kwVs3JHqN5UPiFXcAID` |
| 120.00 | ? | 0.47 | 0.46 | 7m54 | 6 Degrees - Tale Of Us Remix | ['Fiora', 'Tale Of Us', 'Audiofly', 'Fiora', 'Tale Of Us', 'Audiofly'] | `3iEEFmpTWM5iX7IPYQpcp7` |
| 121.00 | 241891 | 0.60 | 0.22 | 9m01 | Madeleine | ['Konstantin Sibold'] | `53ibRjjP5fWlD4yPp1OmKm` |
| 121.03 | 201199 | 0.76 | 0.48 | 4m09 | Never Alone (ft. Dix_On The Phone) | ['Jimi Jules', 'Dixon'] | `3nvbuSK7WPDwpyXNAv5sYO` |
| 121.00 | 115045 | 0.55 | 0.41 | 9m04 | Kerberos - Original Mix | ['Stephan Bodzin', 'Marc Romboy'] | `5dxVa2HfMjJ6UNCPsXJOdD` |
| 121.00 | 81372 | 0.65 | 0.06 | 4m11 | Madeleine - Radio Edit | ['Konstantin Sibold'] | `1neODv80ik9Z8ou6eq2SKj` |
| 121.00 | ? | 0.60 | 0.22 | 9m01 | Madeleine - Original Mix | ['Konstantin Sibold'] | `2u6eyFBB90k5zKIL3zNGHF` |
| 121.00 | ? | 0.48 | 0.47 | 6m17 | Come Easy (feat. Sarah Palin) - DAVID AUGUST Remix | ['DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker', 'DAVID AUGUST', 'Sarah Palin', 'High Heels Breaker'] | `01EV7u4I8mUIs6p3GqnVwt` |
| 121.30 | 136381 | 0.40 | 0.38 | 6m00 | Oblivion | ['Mano Le Tough', 'WhoMadeWho'] | `2hM018N10PBVAfWKOnKY6K` |
| 121.98 | 345109 | 0.63 | 0.06 | 6m23 | I Don't Wanna Leave - Innellea Remix | ['RÜFÜS DU SOL', 'Innellea'] | `5TKl0PjZyqUFocUWR3rQ7v` |
| 122.00 | 323117 | 0.75 | 0.20 | 7m21 | Drown (Massano Remix) | ['Massano', 'Øostil', 'Juan Hansen'] | `4sm8VExBOkWbqwygAXnO4z` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] | `4YlPfwx8aqehj7eSAhtS23` |
| 122.00 | 261327 | 0.80 | 0.05 | 9m17 | Venere - Fideles Remix | ['BOg', 'GHEIST', 'Fideles'] | `6Z1yGU0zcUdlq2pwMGExxc` |
| 122.00 | 235782 | 0.72 | 0.13 | 7m57 | No Distance | ['Guy Gerber', 'Dixon'] | `7ugIm8ReiveXtrK9jpqOJ4` |
| 122.00 | 136176 | 0.86 | 0.51 | 3m19 | WORKOUT I | ['DAVID AUGUST'] | `5xDG76yP96AWoBMaX9Hfbs` |
| 122.00 | 112404 | 0.77 | 0.16 | 5m46 | Every Day | ['Marc Romboy', 'Bodai'] | `2pwlVdMGPKB23qWzjX63mq` |
| 122.00 | 104186 | 0.62 | 0.12 | 6m24 | I See Myself in You | ['Mano Le Tough'] | `1JASHNmZJE33YmshRRV5eI` |
| 122.00 | 74157 | 0.45 | 0.18 | 6m08 | Uvanet | ['Chris Avantgarde', 'Recondite'] | `6VgC7VWTfOJauZRjkwA6ZU` |
| 122.00 | ? | 0.97 | 0.19 | 3m13 | 10 Breaths - Francis Mercier Remix | ['Francis Mercier', 'Fideles', '88Birds'] | `5JxaVkaCKwXuQFnSgJdU6C` |
| 122.00 | ? | 0.61 | 0.42 | 6m29 | Lover - Jimi Jules Electro Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `229h5RHIeGz83Wq3TtC2dw` |
| 122.04 | ? | 0.47 | 0.74 | 4m12 | Lover - Jimi Jules Lo-Fi Remix | ['RY X', 'Howling', 'Frank Wiedemann', 'Jimi Jules'] | `5sbfNjEMrc7yzgKQUhDAgO` |
| 123.01 | 778524 | 0.84 | 0.69 | 3m20 | Wo, man - Edit | ['Ayra Starr', 'Peggy Gou'] | `1SF8DK4wmqKcxehSfheLPS` |
| 123.04 | 722746 | 0.84 | 0.43 | 5m00 | Magic | ['XIRA', 'Innellea', 'Afnan Prince', 'Astrø'] | `3q8D7O6GOuiNMBX8SJSt8K` |
| 123.01 | 618945 | 0.82 | 0.90 | 6m39 | Starry Night | ['Peggy Gou'] | `46KG2wmw38sYm1GoRHIsOW` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] | `5BfmbGA0K89froxm1kNBF1` |
| 123.01 | 361939 | 0.46 | 0.04 | 6m15 | Levo - (Club Edit) | ['Recondite', 'Recondite'] | `1oRWajDDMOomxjqyCEL4u1` |
| 123.01 | 335040 | 0.55 | 0.13 | 5m06 | Pieces | ['RY X', 'Howling', 'Frank Wiedemann'] | `5FqkzIYfV8lCZzO61wou0D` |
| 123.00 | 277736 | 0.88 | 0.23 | 8m23 | Miracle - RÜFÜS DU SOL Remix | ['WhoMadeWho', 'RÜFÜS DU SOL', 'Adriatique'] | `2yTjbIZDwHO41HIwDNPB8K` |
| 123.00 | 226152 | 0.78 | 0.92 | 4m03 | Han Jan - Edit | ['Peggy Gou'] | `0R7KkoK3CRaKwb9gYeH1st` |
| 123.01 | 179134 | 0.57 | 0.51 | 9m47 | Counting Comets (Ruede Hagelstein Remix) | ['Marc Romboy'] | `5jwwn7vbq0RHF6IBOuPqC7` |
| 123.00 | 177683 | 0.60 | 0.28 | 6m08 | Accordia | ['Adriatique', 'Marino Canal'] | `19pZBVcKIpZe6DqpzTEPCM` |
| 123.02 | 175278 | 0.63 | 0.36 | 6m32 | All I Ever Wanted | ['Adriatique', 'Marino Canal'] | `73RyhUtQnXgHB0Ko51EniR` |
| 123.03 | 148926 | 0.74 | 0.10 | 4m16 | Martian | ['Colyn'] | `1RGeDvetEUCGQBlGsBQHdq` |
| 122.98 | 112678 | 0.47 | 0.78 | 5m00 | Boreal | ['Shall Ocin'] | `2jhNFsCzqbgxFzg2ogvjFk` |
| 123.00 | 81161 | 0.76 | 0.12 | 8m36 | Windspeak | ['Marino Canal'] | `5TzXZQrDCWsnDSfJYhqLTz` |
| 123.02 | ? | 0.39 | 0.24 | 4m10 | Oblivion - Mixed | ['Mano Le Tough', 'WhoMadeWho'] | `0DNSRgikyprnWT9nRLhuU1` |
| 123.01 | ? | 0.60 | 0.24 | 5m00 | Around - Dixon Re-structure | ['Nandu', 'Ida Corr', 'Dixon'] | `3R0PBZGBL7YSTgmSYG1anY` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling (2022 Remaster) | ['Massano'] | `1unXvavR2QS22taOlliPeI` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling - 2022 Remaster | ['Massano'] | `6IPjMtSY2fR6GtW9ezdfaY` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| 124.01 | 407769 | 0.73 | 0.58 | 4m15 | Shadows | ['Tiësto', 'Undercatt'] | `3yx9FvpJyHrHd5CwONQUIM` |
| 124.00 | 387816 | 0.91 | 0.06 | 3m42 | Touch Me | ['Carlo Whale', 'Massano', 'TH;EN'] | `1rBhIXBniWaeGINWQORMTH` |
| 124.00 | 385938 | 0.69 | 0.04 | 6m18 | Atlas - Adriatique Remix | ['Marc Romboy', 'Stephan Bodzin', 'Adriatique'] | `1Ou1g6tCGdwp2SFnNyfZXw` |
| 124.00 | 342469 | 0.96 | 0.05 | 5m06 | Along Came Polly (Konstantin Sibold, ZAC, CARMEE Remix) | ['Konstantin Sibold', 'Rebūke', 'ZAC', 'CARMEE'] | `5EkSIWWEX7zkFTtSO28vT7` |
| 123.98 | 333423 | 0.91 | 0.04 | 3m24 | Midnight Sun | ['Jan Blomqvist', 'Natascha Polké'] | `5H5wa2EQJyOkR0ghHZDcNI` |
| 124.01 | 305049 | 0.94 | 0.28 | 3m47 | Overture | ['Mind Against', 'Jos & Eli'] | `49T4tjyFAyzi1CxRNeja89` |
| 124.00 | 297137 | 0.83 | 0.08 | 4m45 | Luna | ['TWO LANES', 'Recondite'] | `4LLpiFfpE2N88GXETASspt` |
| 123.98 | 262991 | 0.87 | 0.15 | 3m47 | Healing | ['Jem Cooke', 'Stephan Bodzin', 'Massano'] | `1tRD1LXAAy2VPKwdVoHIMI` |
| 123.99 | 260961 | 0.59 | 0.05 | 10m50 | Wir | ['Stephan Bodzin'] | `2Cx2WzE9G1JrKBv6TzEP7x` |
| 124.01 | 225727 | 0.47 | 0.16 | 6m15 | Vera | ['Adriatique', 'Undercatt'] | `4XAvYkbflV8cmZdqynMM60` |
| 123.98 | 222758 | 0.80 | 0.08 | 4m59 | Reflected Wisdom - Five Phases Project - 4 / 5 | ['Innellea'] | `7yU6xmRV36pHpsGTO9QMli` |
| 123.99 | 217517 | 0.94 | 0.04 | 8m20 | Trigger Your Sense - Undercatt Remix | ['Glowal', 'Undercatt'] | `0TWFRTwUl84ZRGvZOlcpYW` |
| 123.95 | 205585 | 0.66 | 0.07 | 5m37 | Home - Konstantin Sibold Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Konstantin Sibold'] | `1mhQoHvJl0BGS0P61alj5k` |
| 124.00 | 198581 | 0.49 | 0.42 | 7m31 | Obnoxious Desire | ['Colyn', 'Innellea'] | `5uKwUXNoWgPONkdzuNuHpN` |
| 123.99 | 150386 | 0.89 | 0.42 | 6m55 | Obris | ['Shall Ocin'] | `4sMZRdsxNpAN5zmUOmYFXd` |
| 124.03 | 148827 | 0.46 | 0.36 | 7m19 | As If To Say | ['Mano Le Tough'] | `5RFkE7ft6raJIzIhJCZ6yx` |
| 124.00 | 136342 | 0.64 | 0.19 | 7m29 | A Fire In The Sun | ['Marino Canal'] | `5ZV9CpFAbrsCOpXXFi4GMQ` |
| 124.01 | 111448 | 0.65 | 0.46 | 6m34 | Icon - Shall Ocin Remix | ['Betical', 'Shall Ocin'] | `0vT7fkRnp7y7qiEmYHVKUz` |
| 124.00 | 102418 | 0.72 | 0.21 | 3m48 | Respect Me | ['Lazarusman', '8Kays'] | `4LmH6inyhNTxrEJvRxvXw8` |
| 124.01 | 92538 | 0.63 | 0.25 | 6m20 | Solaris - Undercatt Remix | ['Moonwalk', 'Undercatt'] | `64R5nizEfE6iDvt6lQj27v` |
| 124.01 | 82736 | 0.95 | 0.06 | 3m52 | Vortex - Edit | ['Undercatt'] | `4fzLlGTbWilFNHLwniPzCx` |
| 123.97 | 68966 | 0.81 | 0.41 | 7m03 | I Am a Dancer - Skatman Remix | ['Marc Romboy', 'Skatman', 'C.A.R.'] | `2Yf9B8lnLfZ4cLMuae38CG` |
| 124.00 | 22975 | 0.88 | 0.09 | 5m11 | Unite (feat. Sandhaus) | ['SANDHAUS', 'Undercatt'] | `56sgFLEpybDF9AbXujAqse` |
| 124.00 | ? | 0.68 | 0.04 | 5m10 | Callisto - Ben Böhmer Remix (Live At The Roundhouse, London) | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `1LOgOYqtN79mzVCy7DADuF` |
| 124.00 | ? | 0.77 | 0.14 | 6m48 | Boavista - Innellea's Arp Attachement | ['Innellea', 'Stephan Bodzin'] | `0h467C8iLWdgfW58aj0X0o` |
| 124.00 | ? | 0.83 | 0.04 | 5m51 | Cafe Del Mar (VONYC Sessions 862) - Tale Of Us Remix | ['Tale Of Us', 'Paul van Dyk'] | `3HlgzwEeXWfryuhuB5k6Ok` |
| 124.93 | 319353 | 0.80 | 0.23 | 3m39 | Destination Lost | ['Jan Blomqvist', 'Rodriguez Jr.'] | `2YpD9Go9kzxCc325pgJTjM` |
| 125.00 | 507001 | 0.89 | 0.77 | 3m56 | It Makes You Forget (Itgehane) - Edit | ['Peggy Gou'] | `1GZJu6ciZ55S8Kp1s8Z5ex` |
| 125.03 | 483824 | 0.96 | 0.04 | 3m00 | Metro | ['Kevin de Vries', 'Mau P'] | `1YWLrDcr0yl0GfeDvuGX1z` |
| 125.00 | 480413 | 0.59 | 0.19 | 7m41 | Closer | ['ARTBAT', 'WhoMadeWho'] | `1rGnpPG0QHfqjDgM8cIf4A` |
| 125.00 | 439798 | 0.94 | 0.04 | 3m49 | Best of Me - Radio Edit | ['ARTBAT', 'Sailor & I'] | `4bJ7hDIjOucR0hGDEaVBOr` |
| 125.00 | 342759 | 0.83 | 0.04 | 9m08 | Diamant | ['Stephan Bodzin'] | `3RVDIfXRsuptH0nSVrsPsU` |
| 125.00 | 322124 | 0.63 | 0.34 | 7m17 | Collider | ['Stephan Bodzin'] | `6fZmkmoUDRU5rDBbvNyLna` |
| 125.01 | 314051 | 0.80 | 0.04 | 7m33 | Earth | ['Stephan Bodzin'] | `2oWH91tkAwqagb43kimlVM` |
| 124.97 | 280913 | 0.95 | 0.04 | 4m42 | Perception | ['Chris Avantgarde'] | `1ekuYNPiJXmXqb92TORiPX` |
| 125.00 | 272584 | 0.78 | 0.44 | 3m39 | Shadow Of Love | ['Âme', 'Curses'] | `5vpWgoN0ekCvFitRUw9cZO` |
| 124.99 | 224293 | 0.48 | 0.10 | 8m18 | Nothing Like You | ['Stephan Bodzin', 'Luna Semara'] | `7ujvbItuOqPEA659UYI6xh` |
| 125.02 | 201626 | 0.93 | 0.03 | 7m31 | Earth - Mind Against Remix | ['Stephan Bodzin', 'Mind Against'] | `1cQCfrLGc5GpBC6bNPlsUm` |
| 124.99 | 153126 | 0.56 | 0.41 | 6m55 | Freakin' - Original | ['Marc Romboy', 'Blake Baxter'] | `3iyYkvYTaPTCK4NEKZxcci` |
| 125.02 | 142915 | 0.46 | 0.09 | 6m35 | Forgiveness - Innellea's CP Needs More Interfering Noise Remix | ['Max von Sternberg', 'Innellea'] | `5FvDi7pnXcsTGxyzIEcpl1` |
| 125.00 | 142780 | 0.67 | 0.05 | 7m19 | Ataraxia | ['Stephan Bodzin'] | `6wIlFCtQHeC8UyljWYnMoI` |
| 125.00 | 83177 | 0.70 | 0.18 | 6m11 | Roccodrillo - Shall Ocin remix | ['Fiberroot', 'Shall Ocin'] | `1D6F7vYMlHW3Zm7c8RVsq1` |
| 124.98 | 77020 | 0.58 | 0.04 | 3m43 | Big Trip Believing | ['Mano Le Tough', 'Matador'] | `3xe8P71ZbZ7fc6UQbb8lfh` |
| 125.00 | ? | 0.53 | 0.42 | 6m32 | Nothing Like You - Agents Of Time Remix | ['Agents Of Time', 'Stephan Bodzin', 'Luna Semara'] | `7Bp9rKKDf7Ay1LBNmEU2Bl` |
| 125.00 | ? | 0.84 | 0.07 | 8m50 | All That Matters - ARTBAT Remix | ['ARTBAT', 'Kölsch', 'Troels Abrahamsen'] | `6MUrwiKZCEc80rbKU7cvbd` |
| 125.01 | ? | 0.72 | 0.07 | 7m16 | Callisto - Ben Böhmer Remix | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `325VVodN2bVcByGxLyybTK` |
| 124.96 | ? | 0.97 | 0.32 | 3m58 | We Are The People - ARTBAT Remix | ['ARTBAT', 'Empire of the Sun'] | `7p7gqBkkvDFIepji8U0Lgh` |
| 124.98 | ? | 0.55 | 0.12 | 8m05 | Howling - Âme Remix | ['RY X', 'Âme', 'Howling', 'Frank Wiedemann', 'Frank Wiedemann', 'Ry'] | `78jIj6Ph2364zg1ZVIvbIN` |
| 125.50 | 112745 | 0.87 | 0.03 | 6m05 | Tide | ['Recondite'] | `7oDiMDVGDBPc05gOxMUn1D` |
| 125.91 | ? | 0.52 | 0.23 | 3m25 | Howling - Âme Remix | ['RY X', 'Âme', 'Frank Wiedemann'] | `2G2xPagxfid41ngZD9ySi2` |
| 126.00 | 426271 | 0.62 | 0.38 | 5m36 | Connection | ['Aera', 'Ivory (IT)'] | `4IwrYj9eqq6IFjmXqttipX` |
| 126.00 | 350954 | 0.88 | 0.32 | 3m42 | Life | ['SLVR', 'Kevin de Vries', 'Stella von Lingen'] | `1Pf8x4VO66NuliT2EFwhep` |
| 126.02 | 332168 | 0.92 | 0.93 | 4m31 | Can't Get You out of My Head - Peggy Gou’s Midnight Remix | ['Kylie Minogue', 'Peggy Gou'] | `1Rnx52PUuhrLrj306hOZHb` |
| 126.00 | 292004 | 0.60 | 0.65 | 5m21 | Dark Song | ['Tale Of Us', 'Tale Of Us'] | `4O2xx1GL1WIhqZIwIJauPY` |
| 126.02 | 232496 | 0.77 | 0.04 | 7m41 | Origin | ['ARTBAT', 'Shall Ocin', 'braev'] | `5MmDAFQa8SP9bA5J3f5vYc` |
| 125.97 | 225459 | 0.88 | 0.40 | 3m26 | Only Human | ['Agents Of Time'] | `22uFagCnhvRwZ0zM1OtYbO` |
| 125.99 | 204116 | 0.67 | 0.09 | 4m13 | Closure | ['Colyn', 'Fahlberg'] | `6PitxWTqmMuEAHVJI6REky` |
| 125.98 | 195929 | 0.79 | 0.16 | 6m21 | Atlas - Shall Ocin & ARTBAT Remix | ['Marc Romboy', 'Stephan Bodzin', 'Shall Ocin', 'ARTBAT'] | `4YaUvrLxqKLCyLPpPbSdfs` |
| 126.00 | 189424 | 0.92 | 0.39 | 3m36 | Day 'N' Night | ['Konstantin Sibold', 'Adam Sellouk'] | `1nXJn2Sy4d1fdu1VHeJOnd` |
| 126.00 | 175362 | 0.56 | 0.04 | 8m16 | Cleric | ['Recondite'] | `4bGr8OqIy8bpi0Z670bH06` |
| 126.00 | 116805 | 0.75 | 0.17 | 3m19 | Colapso | ['Shall Ocin'] | `7nQG8LCK4GlYL0cPUW7v6C` |
| 125.98 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `78cqRhOvekGl76Pdn7t2rq` |
| 125.98 | 93691 | 0.88 | 0.04 | 5m47 | External | ['Shall Ocin'] | `6LxFU4hWDevWgpl8C70pD4` |
| 125.99 | 33192 | 0.85 | 0.03 | 6m07 | Ens Lucis | ['Recondite'] | `4sk6hDeVfL3nBLCnCyfqhm` |
| 126.01 | 22716 | 0.67 | 0.34 | 6m13 | Jackin - Shall Ocin Remix | ['Christian Smith', 'John Selway', 'Shall Ocin'] | `3zIBoyqzG3S8UobIPt0wY3` |
| 126.02 | ? | 0.89 | 0.75 | 4m56 | MZ - Mano Le Tough Remix | ['Mano Le Tough', 'Sascha Funke'] | `5SGrfIAGnRnQSkw0hjTyox` |
| 126.99 | 336936 | 0.53 | 0.60 | 7m47 | Prospect (feat. ÄTNA) (Carl Craig Late Island Mix) | ['Solomun', 'Carl Craig', 'ÄTNA'] | `6qqXoXGuO9TYvLUkNyC4yw` |
| 126.98 | 137075 | 0.60 | 0.24 | 4m17 | Hey Bro | ['Fideles'] | `3PGwNzt7sph4PFuTgMYZH2` |
| 127.02 | 95408 | 0.52 | 0.08 | 3m46 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| 126.99 | 17861 | 0.82 | 0.45 | 5m50 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| 127.07 | 541934 | 0.92 | 0.04 | 3m25 | Palm Of Your Hands | ['Adriatique'] | `2tYfPquoioikwqPSIotQAf` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] | `7EdPWyTm6EtO5httz2Dcoa` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.04 | 465490 | 0.86 | 0.38 | 3m00 | Rajada | ['Miss Monique', 'Agents Of Time'] | `2TfQdeD0hXYLV6Nco71GJm` |
| 127.99 | 264493 | 0.98 | 0.39 | 3m33 | Lost in Space | ['Konstantin Sibold', 'KAF3R'] | `2Qn6K6ytz5O3ckq4pH6oV3` |
| 127.98 | ? | 0.79 | 0.18 | 5m04 | Dots - Losless Remix | ['Samuel Miller', '8Kays', 'Losless'] | `4o8zLuWFHCYVC2aH0CxRmj` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.99 | 140701 | 0.78 | 0.04 | 10m29 | Mutter | ['Konstantin Sibold'] | `0t3J66UKbK7whjKNimDkSt` |
| 130.00 | 826454 | 0.88 | 0.96 | 6m08 | (It Goes Like) Nanana | ['Peggy Gou'] | `5Hijdt7rmbj9fUJdXEs6Nz` |
| 129.99 | 380112 | 0.83 | 0.42 | 4m06 | Wait So Long - Agents Of Time Remix | ['Swedish House Mafia', 'Agents Of Time'] | `5LNZWPb0G57moAnwDtXQuH` |
| 129.99 | 72925 | 0.72 | 0.49 | 5m31 | Vait | ['Recondite'] | `7BXWu00eXFzvz7FLw9hkxy` |
| 129.99 | 53913 | 0.85 | 0.36 | 6m39 | Talking To You (Marc Romboy & André Winter Remix) | ['Josh Wink', 'Marc Romboy', 'André Winter'] | `0WAjrqMeLz454UkhCdU4lM` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/Music/spotify/plans/gilt-20261215.json` and print nothing else:
```json
{
  "lane": "Gilt",
  "playlist_id": "338FfSywmKSb1FBov53ali",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```