# Design brief — Deep

Lane file: `/home/thatssoheil/.hermes/spotify/plans/deep-20261130.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **10 tracks**
Working BPM window: 117.0–129.3

**DISCOVERY MODE (Soheil, 2026-11-23: 'don't put hard limits on the discovery journey').** The taste gates — reach floor, valence ceiling, loudness ceiling, register band, energy arc, artist cap, window minimum, tail reach — are ADVISORY here: `apply_plan.py` reports them and still ships the plan. What still rejects a plan is what makes a mix invalid rather than unfashionable: a missing id, a duplicate, a track from the version currently live, the track-count bounds, and the read-back after the write. **BPM, loudness, tempo order, the 2.5 BPM step and the energy arc are reported numbers, not gates — music is about the vibe; use the tempo column as a compass, not a law.** Records marked `·new` are outside the lane's hand-kept artist list — that is the discovery surface, judge them on the record itself.

## What this lane is
QUIET LUXURY (re-identified 2026-11-30, superseding the 2026-11-18 "character" reading): warm melodic house as restraint with weight — deep low end, patient unfolding, minor and sorrowful, a groove that does not perform, voices used as texture rather than topline. Expensive is neither soft nor clever: he rejected softness on 11-18 ("too soft for my taste, i need more character to the songs ... i want more class") and rejected cleverness on 11-30 ("i did not like the new deep, too much fanciness and happy vibe away from the quiet luxury i seek. quality music is always #1 priority thus rotate it toward that"). The 11-30 failure was in the records, not the numbers — that set measured energy 0.57 / valence 0.26 / -12.0 dB, quieter and darker than both sets he praised, so no register gate can catch it. True Crime (Boman/Superpitcher), Fingers of Steel - Hypnolove Remix (Tellier), The Melody - Versus Edit (Tristano/Craig), better (Joy Orbison) and From The Sea/It Looms (Vynehall) are indie-dance-adjacent, piano-led or ironic: tasteful rather than expensive, and several of them smile. HARD NEGATIVES: that clever/stylish family; anything that grins at the listener; bright diva toplines and strip-club vocals; radio edits and compilation renderings; anything outside 118-127 BPM; anything over 8 minutes without a stated reason. QUALITY FIRST: a pick that cannot be described without naming how clever it is is not a Deep record — between two that fit the band, take the deeper groove and the plainer arrangement. Loved references: plans/deep-character-20261118.json and plans/deep-20261121.json (Monkey Safari, Guy J, Henrik Schwarz, Dominik Eulberg, Hraach, Nils Hoffmann, Satori, Sainte Vie, Recondite, Harrison BDP). Median valence 0.26-0.32, above 0.45 needs a stated reason and nothing above 0.50. Sessions never pass #9 — 10 tracks. The neighbouring lanes own the other worlds: electro and Detroit to Broken, dub techno to Haze, ambient/noir to Drift, glossy tech house and melodic techno to Gilt.

## What is in it right now (measured tempo, reach)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 120.00 |  275041 | 0.49 | 0.12 | 6m08 | The Finishing - Viken Arman Remix — Stavroz, Viken Arman  `70G0rxN6t88G7GvsyJYePg`
| 120.00 |  224425 | 0.58 | 0.34 | 5m20 | Keep Watch — Adult Karate  `0HKc38AohQheX9atnVv50F`
| 120.01 |  246613 | 0.61 | 0.32 | 7m33 | True Crime — Axel Boman, Superpitcher  `4NEbn0dceX0uBU0DD7aXOi`
| 122.00 |  104186 | 0.62 | 0.12 | 6m24 | I See Myself in You — Mano Le Tough  `1JASHNmZJE33YmshRRV5eI`
| 123.00 |  163473 | 0.48 | 0.47 | 3m29 | The Melody - Versus Edit Version — Carl Craig, Francesco Tristano, Les Siècles, François-Xavier Roth  `02SB9k6u4il86z4kDRV2UC`
| 123.01 |  335040 | 0.55 | 0.13 | 5m06 | Pieces — Howling, RY X, Frank Wiedemann  `5FqkzIYfV8lCZzO61wou0D`
| 123.99 |  203578 | 0.68 | 0.33 | 5m44 | Fingers of Steel - Hypnolove Remix — Sébastien Tellier, Hypnolove  `4ONYOHGWHmHSCxngiR01X2`
| 124.00 |  319284 | 0.58 | 0.14 | 5m02 | better — Joy Orbison, Léa Sen  `7oNOKWpTqTnTJeyLwkwWqN`
| 124.02 |  109610 | 0.48 | 0.32 | 5m46 | Bird — Boddhi Satva, Kisi  `0TiVLXFOyv3osnoMIrWlQ5`
| 125.30 |  214252 | 0.45 | 0.20 | 6m19 | From The Sea/It Looms (Chapters I & II) — Leon Vynehall  `0lDKZO6dS927plsK7SGmh4`

Raw tempo is printed at two decimals because the 2.5 BPM step cap is checked against the cache, not against the rounded figure — four tracks at 120.0 may sit next to each other. **A step of 0.0 BPM is legal**; what is banned is a descending order.
## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop **rests for 30 days and then returns** — the registry is a rest window, not a ban (his rule, 2026-11-30: he does not relisten to a record inside a month). It may come back in a later cycle; it may not come back in the next one, and the live set is never kept.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 693 candidates. Headroom needed: 2.5x the slots.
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
| 116-117 | 9 |
| 118-119 | 11 |
| 120-121 | 27 |
| 122-123 | 27 |
| 124-125 | 21 |
| 126-127 | 2 ⛔ |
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

- 2026-11-30T08:27 — **Starlight - Echospace Unreleased Mix** — Model 500  
- 2026-11-30T07:55 — **Cassandra - Original Mix** — Donato Dozzy  
- 2026-11-30T07:47 — **Starlight - Echospace Unreleased Mix** — Model 500  
- 2026-11-30T07:40 — **Ocean** — Kid Wise  [Trip #6] — deep play, strong signal
- 2026-11-30T07:40 — **OVERWHELMING FEAR** — Sofia and the Antoinettes  [Trip #5]
- 2026-11-29T20:10 — **Open Season - Une Autre Saison** — Josef Salvat  [Trip #4]
- 2026-11-29T20:06 — **Fool of Me (feat. Chet Faker)** — Say Lou Lou, Chet Faker  [Trip #3]
- 2026-11-29T20:00 — **The Wheel** — SOHN  [Trip #1] — top of set, routine
- 2026-11-29T19:56 — **Say You Will** — Yellow House  [Trip #0] — top of set, routine
- 2026-11-29T19:53 — **The Wheel** — SOHN  [Trip #1] — top of set, routine
- 2026-11-29T18:59 — **Say You Will** — Yellow House  [Trip #0] — top of set, routine
- 2026-11-29T18:56 — **Say You Will** — Yellow House  [Trip #0] — top of set, routine
- 2026-11-29T18:46 — **Traceless Tracks - Animal Trainer Extended Remix** — Jan Blomqvist, Animal Trainer  
- 2026-11-29T18:41 — **Make You Feel** — Fahlberg  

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
- DA TI (13 plays)

## The candidate pool (not resting — nothing served in the last 30 days, measured tempo)

| raw bpm | pop | energy | valence | len | track | artist | id |
|---|---|---|---|---|---|---|---|
| 113.00 | 370025 | 0.73 | 0.04 | 5m24 | Kin | ['Tourist'] ·new | `3RID7FNOsH3XqUcEsgpq5v` |
| 113.00 | 206466 | 0.55 | 0.23 | 7m18 | Der Schmelz - David August Revision | ['DAVID AUGUST', 'Stimming'] ·new | `0nCsDTqpfXwWxti2uVDoK2` |
| 113.00 | 183203 | 0.78 | 0.31 | 6m56 | Just a Lonely Night Eating Sushis | ['Folamour'] ·new | `2caXYNcHBWqcWW7SFTqVIN` |
| 113.00 | 148286 | 0.79 | 0.03 | 4m42 | Curtains | ['Randomer'] ·new | `5AWudLwexcjj0zNLAiCKwW` |
| 113.00 | 121011 | 0.86 | 0.94 | 5m32 | Tes Yeux - Dance Edit | ['Palmbomen II'] ·new | `3yIlfvWO6AWKM7Dsf4EpKd` |
| 113.10 | 156059 | 0.86 | 0.77 | 3m11 | Soundtrack to Confusion | ['Salaam Remi', 'Black Thought'] ·new | `4aLSwglKt4nE1EKmXM78J4` |
| 113.19 | 69929 | 0.93 | 0.17 | 5m56 | Seaside Special | ['Fantastic Man'] | `6vogElzloVdYidr3XodGNo` |
| 113.89 | 178860 | 0.20 | 0.27 | 2m36 | K-Cloche | ['Datassette'] ·new | `5X6ng9tpM3U2VWccbdZWld` |
| 114.01 | 397202 | 0.44 | 0.68 | 6m28 | Can't Get You Out Of My Head | ['Desire', 'Guy Gerber'] | `0M6U4A9fKr3uBecUnY4bsY` |
| 114.01 | 374926 | 0.83 | 0.44 | 6m36 | Desperado | ['Polo & Pan', 'Red Axes', 'Sunoco'] ·new | `5QiiRVrLieGw72JbMJEY2M` |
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
| 115.02 | 189760 | 0.83 | 0.53 | 10m06 | Balearic Incarnation (Todd Terjes Extra Døll Mix) | ['Dølle Jølle', 'Todd Terje', 'Dølle Jølle'] ·new | `3VKRnsK9P7A2XgNexK6lap` |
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
| 116.01 | 273908 | 0.66 | 0.07 | 4m18 | Surrender | ['Curses'] ·new | `1MPyU6qmpliPLcmQS6MY4c` |
| 116.01 | 252847 | 0.36 | 0.59 | 7m51 | Bad Looking Trouble (Hraach Remix) | ['Hraach', 'Satori', 'Horrevorts'] | `0Jap1Zts5JUVTMNCbBbNOQ` |
| 116.00 | 189321 | 0.63 | 0.16 | 3m26 | Disconnected - Album Mix | ['Stereoclip'] | `6LlmFHVYJR1bx4BiVY7rA9` |
| 116.00 | 137935 | 0.83 | 0.63 | 7m48 | Volpi Polari | ['Skatebård', 'Lauer'] | `4RVhp9KUMiu9OwvHk5g3bf` |
| 116.01 | ? | 0.48 | 0.35 | 6m08 | Una Mattina - Original Mix | ['Hraach'] | `2mNJADsO7l51mVhoCEESz7` |
| 116.01 | ? | 0.69 | 0.29 | 7m14 | Silver Cord | ['Hraach'] | `0HbSrhvUNoesTOyNUdqyUN` |
| 115.99 | ? | 0.73 | 0.80 | 4m51 | Give Me Light - Marten Lou Remix | ['Marten Lou', 'Marti West'] | `48xvuZEbdClrwgvHI89fzl` |
| 116.05 | 280307 | 0.05 | 0.20 | 1m56 | have you ever loved somebody so much | ['acronym.', 'golden dust'] ·new | `64clR8xPCIOCWTHBYqfLL6` |
| 116.26 | 827186 | 0.50 | 0.11 | 3m26 | Against All Odds (Take a Look at Me Now) - 2016 Remaster | ['Phil Collins'] ·new | `63CHa6rmamv9OsehkRD8oz` |
| 116.99 | 414025 | 0.73 | 0.82 | 7m02 | These Are Just Places To Me Now | ['Folamour'] ·new | `5kAwEqCAJ4yHdHmlAMSczs` |
| 116.99 | 311741 | 0.71 | 0.81 | 2m21 | Холодный подонок | ['NEEL'] ·new | `675g8OrT6xpBv2Bl64c054` |
| 117.01 | 267709 | 0.49 | 0.58 | 7m11 | Can't Stop | ['Eagles & Butterflies', 'Coloray'] | `3M9rcIxTMj35qPyqtNeLe5` |
| 117.00 | 206489 | 0.59 | 0.49 | 7m14 | Agatha - Original | ['DAVID AUGUST', 'DAVID AUGUST'] ·new | `22QqdID63vXQ8rqT4TKwSy` |
| 116.98 | 164187 | 0.76 | 0.26 | 9m54 | Enough to Believe - Eagles & Butterflies Remix | ['Bob Moses', 'Eagles & Butterflies'] | `5EU8zef0iJH3xc39SbynXc` |
| 116.99 | 159531 | 0.84 | 0.35 | 3m05 | Trap [Feat. Lil Baby] | ['Lil Baby', 'SAINt JHN'] ·new | `46KjZQkVOB5rvzSCGKJrIO` |
| 117.03 | 148034 | 0.61 | 0.10 | 5m24 | Lockdown | ['Baril'] | `4lqiX5e9QW0W5F5c5X8oEV` |
| 117.00 | 124176 | 0.67 | 0.23 | 2m31 | Avion | ['Sames'] | `5dW2B0JNLoETsZy5dOPuuG` |
| 117.03 | 117112 | 0.90 | 0.47 | 6m42 | Can't Stop - Gerd Janson Trax Shop Remix | ['Eagles & Butterflies', 'Gerd Janson', 'Coloray'] | `3EfhXcO2t5tMHxxNPN64b5` |
| 117.01 | 91556 | 0.54 | 0.17 | 5m22 | Vocales | ['Baril'] | `0HEsOTp9hayqqu6gTYPuch` |
| 116.98 | ? | 0.90 | 0.04 | 6m47 | Winter Sleep - Kalipo Remix | ['Kalipo', 'Bongbeck'] | `3xRq390DqqvBWS7WLvD29U` |
| 117.07 | 78084 | 0.92 | 0.17 | 4m21 | Across the Universe - Mixed | ['Biesmans', 'Shubostar'] | `5fWR4R1V6U3N9TBSP7scis` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0IqkWXCRcAAyZm0GsijtEA` |
| 117.38 | 211508 | 0.32 | 0.20 | 5m53 | Conversation 3 | ['Ryuichi Sakamoto', 'alva noto'] ·new | `0nIbSZ4o2L2gtwWtKwmnZP` |
| 117.97 | 513087 | 0.69 | 0.77 | 2m06 | LOCA LOCA | ['RUSSI', 'Palm Monkey'] ·new | `40BiHLp1GLzVwa48xbGQn3` |
| 117.98 | 410586 | 0.42 | 0.14 | 4m32 | Forever (feat. The Hacker & Electric Youth) | ['Gesaffelstein', 'The Hacker', 'Electric Youth'] ·new | `61aw1V0KLPD4XIjqNsGqo9` |
| 118.00 | 392339 | 0.91 | 0.04 | 9m56 | High Seas | ['Sainte Vie'] | `3vIN77NsPlbqUOYC0DZBvo` |
| 118.00 | 355997 | 0.26 | 0.05 | 3m02 | The Big Ship - 2004 Remaster | ['Brian Eno'] ·new | `2d9KBVxb6bUfVCjjv1JAVe` |
| 118.01 | 349415 | 0.90 | 0.45 | 4m53 | Naboo - Dorothys Fortress Remix | ['Hot Since 82', 'Miss Kittin', 'Dorothys Fortress'] ·new | `3bmWxCjl9dTRLyW9mRwLvB` |
| 118.00 | 306667 | 0.56 | 0.53 | 7m41 | Love Rehab | ['Chaim', 'Meital De Razon'] | `0QqexX8RENBLirZ8W1qMvY` |
| 118.00 | 275208 | 0.89 | 0.10 | 8m39 | Whale | ['Sainte Vie'] | `0uC2thGlkxN9ley6Fz0U3X` |
| 118.00 | 249279 | 0.54 | 0.16 | 8m09 | Hologram | ['Bedouin'] | `1KhiXD8SDMXTdjaFZpYj6x` |
| 118.02 | 235269 | 0.58 | 0.04 | 4m34 | Mori Shej | ['Peia', 'Satori'] | `6xP9DPvBHvyNGlARsRs0Vg` |
| 118.00 | 221277 | 0.42 | 0.24 | 6m09 | Pink & Orange Sky | ['Satori', 'Miou Amadée'] | `45ueaBF3PKVpDI4h04r4yk` |
| 118.01 | 197331 | 0.40 | 0.28 | 7m37 | Walk Away | ['Bedouin'] | `783kXN9tusrzVvfxK0rUjq` |
| 118.00 | 157760 | 0.84 | 0.89 | 7m46 | Feeling You (Henrik Schwarz Remix) | ['Stevie Wonder', 'Henrik Schwarz', 'Omar'] | `6qIx6ftFMgnGeW5kyUWd33` |
| 117.99 | 93357 | 0.73 | 0.64 | 6m01 | Tiyami | ['Satori', 'Laska'] | `12tfRcDDjbZs8xrXrVpdjF` |
| 118.00 | 72867 | 0.52 | 0.40 | 6m51 | The Akashic Records | ['YokoO', 'Retza'] | `0dEltPN4zAHEKiARt0gdMC` |
| 118.00 | 27074 | 0.69 | 0.69 | 2m45 | Future Romanze | ['Fiorious', 'Dumar', 'Bawrut'] | `2I1ZR01zrrdviinp5z9aHp` |
| 118.00 | ? | 0.81 | 0.23 | 6m15 | Tutan Jamon - Chaim & Ozart Remix | ['Local Suicide', 'Franz Matthews', 'Chaim', 'Ozart'] | `2wXf4D7LOsvqNe66HrlqHv` |
| 117.97 | ? | 0.07 | 0.07 | 7m27 | Rabbit Hole - Beatless Intro & Stripped Out Edit | ['YokoO', 'Seabourne'] | `4zNacwPzDKNP8X8JEHYdeQ` |
| 118.06 | 486533 | 0.47 | 0.43 | 3m59 | lovers’ carvings | ['Bibio'] ·new | `2cRYvcyWfz7jieYIBkI7JR` |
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
| 119.22 | 429139 | 0.25 | 0.08 | 6m20 | Space 4 | ['Nala Sinephro'] ·new | `11lcWjr6YXEH0EOCcU7Pfp` |
| 119.19 | 93632 | 0.41 | 0.25 | 4m26 | Swnerve | ['Cid Rim', 'Petite Noir'] ·new | `5YQUg6ziiXUFstP8jjOUZz` |
| 119.94 | 337092 | 0.79 | 0.50 | 4m47 | Baby Run | ['Jimi Jules'] | `44COSTXHkxPVGfeyA038Qq` |
| 120.04 | 688333 | 0.57 | 0.29 | 4m21 | On My Knees | ['RÜFÜS DU SOL'] | `2ouFrmMwYik8nQX2n9SeZu` |
| 119.98 | 662036 | 0.13 | 0.07 | 2m38 | Kids | ['Kyle Dixon & Michael Stein'] ·new | `68gzf3AleOyt4NlKwpV0MY` |
| 119.97 | 626795 | 0.77 | 0.63 | 2m36 | Numb | ['Marshmello', 'Khalid'] ·new | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.02 | 623218 | 0.56 | 0.36 | 4m49 | Spanish Guitar | ['Toni Braxton'] ·new | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.00 | 579725 | 0.79 | 0.17 | 7m27 | Juno Love | ['Nico Morano', 'Mewhy'] | `3FLkS2oPHsvaQUBRCU7pFc` |
| 120.03 | 547884 | 0.85 | 0.38 | 3m16 | Wherever You Are | ['Nitefreak', 'Vidojean X Oliver Loenn'] ·new | `4FspiRiJy5dtV2jaqsBMS5` |
| 119.99 | 537860 | 0.76 | 0.89 | 6m59 | Inspector Norse | ['Todd Terje'] ·new | `0kAbddk6eKXc4NIpkoSW9J` |
| 119.98 | 537860 | 0.78 | 0.89 | 6m41 | Inspector Norse | ['Todd Terje'] ·new | `1NHd4UVxT5d5EGYzlDq17T` |
| 120.00 | 440777 | 0.83 | 0.58 | 4m28 | Out of Touch - Avangart Tabldot Remix | ['Daryl Hall & John Oates', 'Avangart Tabldot'] | `7kLcweCtDiEDN52QEEAmrw` |
| 120.02 | 433238 | 0.89 | 0.23 | 3m50 | Believe | ['Super Flu'] | `5JIC3AqDuyFtva4oExpNcx` |
| 120.01 | 427197 | 0.66 | 0.77 | 7m05 | Strange | ['Adana Twins'] | `3d8PbKZmaZmDJxsO5hH3Qm` |
| 120.01 | 397253 | 0.69 | 0.08 | 6m57 | UUUU - &ME Remix | ['WhoMadeWho', '&ME', 'Rampa'] | `0rfLJGjPdvqHXgvDCTdGc6` |
| 119.97 | 372031 | 0.76 | 0.07 | 3m36 | All The Love | ['WhoMadeWho', 'Everything Is Art'] | `3hAfmM8O1VgtFmSfbm5FSc` |
| 120.04 | 365377 | 0.70 | 0.20 | 4m51 | Luxor | ['Marino Canal'] | `2GPMiGUblJN7TV9ZIkLBJN` |
| 120.00 | 353753 | 0.74 | 0.04 | 7m18 | Home - Mind Against Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Mind Against'] | `42dFL1w9kTKqzPriRwv0dd` |
| 120.01 | 352780 | 0.57 | 0.07 | 3m58 | 9 Days | ['Julia Church', 'Nils Hoffmann'] | `32fdWZrgtAX2VRqCGkIuaF` |
| 120.00 | 340556 | 0.41 | 0.18 | 3m44 | Second Sun | ['Ben Böhmer', 'Nils Hoffmann'] | `1hchcXyOsDcLOM6AA0nFsx` |
| 120.00 | 313581 | 0.57 | 0.04 | 4m24 | Day One | ['Stereoclip'] | `6zQnJ8yHqFpvlwXqrQKZkB` |
| 119.98 | 307750 | 0.81 | 0.63 | 5m54 | Sometimes | ['Monkey Safari', 'DJ Island'] | `7vApqfnpLqrKeR6VISh0wH` |
| 120.02 | 301130 | 0.52 | 0.28 | 8m38 | 100 Miles | ['Nico Morano', 'Mewhy'] | `5IqNCdyxhuwpgdwSoN6xEx` |
| 119.99 | 300671 | 0.80 | 0.25 | 8m01 | Rainchecks In Montreal - Roy Rosenfeld Remix | ['Guy Gerber', 'Roy Rosenfeld'] | `5GkhUSAoSz7Pp4F6VIUbVw` |
| 120.00 | 292349 | 0.81 | 0.27 | 8m52 | Goldene Acht | ['Dominik Eulberg'] | `6XGGVqdwaMUL6ck7WmdOV5` |
| 120.01 | 278902 | 0.44 | 0.41 | 6m52 | Everyday | ['Adana Twins'] | `7A03KORUIbh0hPUBlgiO78` |
| 119.99 | 275591 | 0.72 | 0.04 | 8m38 | Purpurreiher | ['Dominik Eulberg'] | `0aNEWht4v7T61S8uREhERE` |
| 119.99 | 250060 | 0.40 | 0.04 | 9m40 | Around One | ['Petar Dundov'] | `4CkuYeUgX6NdJKe8j4327i` |
| 120.00 | 247178 | 0.88 | 0.06 | 10m05 | Children With No Name | ['Khen', 'Guy Mantzur', 'kamila'] | `2F6cwbTmQpI8Vho1ZGbbCh` |
| 120.00 | 247178 | 0.88 | 0.06 | 10m05 | Children With No Name | ['Khen', 'Guy Mantzur', 'kamila'] | `3f7ca4FIjhyuZDPQQ6mLIZ` |
| 120.00 | 226113 | 0.93 | 0.12 | 8m40 | Small Alarms | ['Guy J'] | `0lV0amQfQSWnERJKhmkxIa` |
| 120.00 | 220201 | 0.46 | 0.17 | 7m06 | The World Retreats - Marino Canal Remix | ["David O'Dowda", 'Marino Canal'] | `5dyVrDue2N9ArxW34JyeO4` |
| 119.99 | 218848 | 0.82 | 0.43 | 3m19 | Desire | ['Adriatique', 'Marino Canal'] | `4RK3K3tMjzyLbszKzqyAsi` |
| 120.00 | 196414 | 0.86 | 0.46 | 8m33 | Kala | ['Roy Rosenfeld'] | `3g1jQEYJMHrJO9MWc6EBj9` |
| 120.01 | 195521 | 0.71 | 0.76 | 6m56 | Delirio | ['Hraach'] | `7viD5dkEm7eaeGuvi4ZWBv` |
| 120.00 | 193163 | 0.86 | 0.05 | 5m09 | Never Alone | ['WhoMadeWho'] | `7i04EIGhl9IUhHyUnJIMpJ` |
| 120.00 | 183980 | 0.63 | 0.07 | 12m28 | Distant Shores | ['Petar Dundov'] | `1ict89NEwXPIoyNqbKTaGq` |
| 120.00 | 183902 | 0.82 | 0.90 | 3m12 | A Different Frame | ['Echonomist', 'Alexandros Miaris'] | `0QiofYKq68YJFnwB7PLl9G` |
| 120.00 | 183902 | 0.82 | 0.90 | 3m12 | A Different Frame | ['Echonomist', 'Alexandros Miaris'] | `0pk4GJ9REs9fRFlUweWVgs` |
| 120.02 | 178064 | 0.56 | 0.54 | 4m22 | Walls | ['Monkey Safari'] | `1lftkpNYXFdB5R04LfXsL3` |
| 120.02 | 176698 | 0.68 | 0.10 | 3m48 | Chaleur, Pt. 2 | ['Sames'] | `5iFW2iWkRnjwfGtJlCB8P5` |
| 120.00 | 166204 | 0.59 | 0.84 | 7m37 | Ciquita - Ransom Note Edit | ['Bawrut'] | `1KPGvULUdEJyuVNrsm7Izg` |
| 120.00 | 153109 | 0.79 | 0.24 | 8m38 | Moongazer | ['Guy Mantzur', 'Tamir Regev'] | `12PI7eWdw4fQAOY1sHixL5` |
| 119.97 | 148470 | 0.60 | 0.64 | 5m26 | Mein Glück | ['Kalipo'] | `4VAdq9M22v99JHIXNv8TZ6` |
| 120.00 | 145092 | 0.85 | 0.35 | 3m08 | Those Words | ['Xinobi', 'Adana Twins', 'FRISO'] | `3gviotIG0pkbYqBC7l1ZGf` |
| 119.97 | 137333 | 0.92 | 0.77 | 3m54 | My Magic Number - Lauer Remix - Edit | ['Daddy Squad', 'Lauer', 'Dita Von Teese'] | `2BRJrNoSPeKwVrrwWdxlkL` |
| 120.01 | 116139 | 0.88 | 0.52 | 3m15 | Sweat Drip | ['Avangart Tabldot'] | `7spOWFsvDJITKHB0AuCd7Z` |
| 120.00 | 114991 | 0.79 | 0.09 | 8m16 | Flores - Meera (NO) Remix | ['Emanuel Satie', 'Maga', 'meera'] | `7hJdfNjNHfzXMEmO5PIObo` |
| 119.99 | 113990 | 0.60 | 0.26 | 8m08 | The Artist | ['Fahlberg'] | `5cqnF2ZnMMvlqnghj2LP0m` |
| 120.00 | 110243 | 0.81 | 0.73 | 7m15 | More Cowbell - Jimpster Remix | ['Bawrut', 'Jimpster'] | `2j1Q2bi7C9BWkO6y3GfSFJ` |
| 120.00 | 105988 | 0.93 | 0.09 | 4m06 | Sense | ['Baril'] | `6S9fwblHAkALIrnlqOn5kh` |
| 120.01 | 104120 | 0.52 | 0.32 | 6m57 | Tarantism | ['YokoO', 'Retza'] | `58zYpJ1sE0nuSZgtwRjRTa` |
| 119.99 | 104052 | 0.78 | 0.36 | 7m29 | The Trip | ['Eagles & Butterflies'] | `31zTeINz22W9ttYsWqnng1` |
| 120.00 | 89887 | 0.48 | 0.47 | 3m42 | Of Muses and Slaves | ['Henry Saiz'] | `63XQAKlZDwweHUzoLeEibo` |
| 119.99 | 89379 | 0.88 | 0.09 | 8m36 | Tremolo Man | ['Guy Mantzur'] | `5bOadGJ9qNGeeEReqtDfKH` |
| 120.00 | 89212 | 0.61 | 0.03 | 6m22 | Reach | ['Marino Canal', "David O'Dowda"] | `2jcUY91lEoh1eYA2jDGJw4` |
| 120.02 | 89125 | 0.96 | 0.68 | 3m38 | Closer To You | ['Sébastien Léger', 'Roy Rosenfeld', 'Lost Miracle'] | `3WHDzLmx5Nndrh9mHvx1gQ` |
| 119.99 | 88462 | 0.49 | 0.12 | 5m14 | My God, You Never Loved Me | ['Avangart Tabldot'] | `3KSQ7Qu7094gKAJayYciII` |
| 120.01 | 87896 | 0.55 | 0.06 | 5m55 | Rave Flute | ['Henry Saiz'] | `4A4Q7oe9jOpRdXM8dTqBxh` |
| 120.00 | 76145 | 0.91 | 0.48 | 6m59 | Clapa | ['Bawrut'] | `4qoOy1JM2jsd6l1vs8DRuq` |
| 120.02 | 74661 | 0.42 | 0.48 | 6m48 | Love | ['Richard Judge', 'Eagles & Butterflies'] | `54gRc762s28jxDX4x0ulZA` |
| 120.01 | 73849 | 0.49 | 0.34 | 6m27 | Der Abend Birgt Keine Ruh | ['WhoMadeWho', 'Perel'] | `1l32kez2302xH4qgnpBHpQ` |
| 120.01 | 69889 | 0.81 | 0.21 | 4m04 | Is This Love | ['Roy Rosenfeld', 'Lost Miracle'] | `2LABRbNpQWBpzG9frhJEOG` |
| 120.00 | 62496 | 0.74 | 0.45 | 5m54 | Monkey Mind | ['Hraach'] | `1MxeXqqsCYq6wnWHEriBGn` |
| 120.00 | 57737 | 0.56 | 0.20 | 3m48 | Velours | ['Sames'] | `5V8lxgmj9RCs0zL2rVRj77` |
| 120.01 | 52886 | 0.68 | 0.47 | 7m35 | Fall Away | ['Nicolas Rada', 'Armen Miran'] | `053Ewopea6DgRM2EB1PLEs` |
| 120.00 | 41320 | 0.94 | 0.49 | 6m32 | Nimbus | ['Adana Twins'] | `1clTJy6A3bjlCsdy1FxkfP` |
| 119.96 | 37442 | 0.58 | 0.85 | 7m20 | Keep Me In My Plane; Hunt You Down - Dj Koze Hudson River Dub | ['WhoMadeWho', 'Claro Intelecto'] | `2fz6IvZFthjSM8UHngUF3Y` |
| 120.01 | 33522 | 0.90 | 0.10 | 4m00 | Hello | ['Roy Rosenfeld'] | `2kvYfDwJvFbfAGJyOT1tt5` |
| 120.02 | ? | 0.77 | 0.05 | 5m30 | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| 120.00 | ? | 0.83 | 0.60 | 8m33 | Wish You Were - Guy Mantzur Remix | ['Black Coffee', 'Msaki', 'Guy Mantzur'] | `6UrmBbjUITM6pSFsKNj0f8` |
| 120.02 | ? | 0.81 | 0.06 | 3m26 | Put All Your Faith In Me - Tensnake Remix | ['Tensnake', 'Henrik Schwarz', 'Richard Judge'] | `4x0JmMnNWwdF01latFGxJe` |
| 120.00 | ? | 0.80 | 0.28 | 4m00 | Nawa - Nils Hoffmann Remix | ['Nils Hoffmann', 'Thylacine'] | `1LTXj4yruyQj9x7G2ZsJnY` |
| 120.01 | ? | 0.68 | 0.18 | 11m51 | Bad Love (Eagles & Butterflies Remix) | ['RY X', 'Eagles & Butterflies'] | `6Ags4Ckg8RmY9D8gNSMJ5o` |
| 120.06 | 123293 | 0.48 | 0.10 | 3m54 | Utopioid | ['Fantastic Man'] | `3xtJiTwghSqFSWqcenrth8` |
| 120.53 | 110807 | 0.77 | 0.82 | 2m26 | False Consciousness - Mixed | ['Fantastic Man'] | `0T3sO67401wX8LCvykGrBk` |
| 121.02 | 631079 | 0.91 | 0.08 | 3m48 | Your Body | ['Marten Lou'] | `1NKjc6bRHutPoaVtYclFC3` |
| 121.01 | 523852 | 0.83 | 0.50 | 5m03 | Another Life (Marten Lou Remix) | ['Naomi Sharon', 'Marten Lou'] | `5EtqS2ue330CHHO1b9AHYS` |
| 121.04 | 429389 | 0.75 | 0.38 | 4m50 | Safe | ['Monkey Safari'] | `4PKp0KbO2W70oAXc43O3RG` |
| 121.00 | 394226 | 0.52 | 0.28 | 4m10 | Moments - Ben Böhmer & Nils Hoffmann Remix | ['Kidnap', 'Ben Böhmer', 'Nils Hoffmann', 'Leo Stannard'] | `4F6dlpCLyi8jWWFEjdxCQ0` |
| 121.00 | 373450 | 0.74 | 0.30 | 3m48 | Hide U | ['Marten Lou', 'Kosheen', 'Isidoros'] | `4V5CI7i0zZJxXUgwzfjuDI` |
| 121.01 | 349415 | 0.95 | 0.92 | 5m13 | Naboo | ['Hot Since 82', 'Miss Kittin'] ·new | `4USLGNbRll2M1H9WFuNF6M` |
| 121.00 | 304208 | 0.96 | 0.37 | 3m07 | Panko Day | ['Sébastien Léger', 'Roy Rosenfeld'] | `7uTnU6npz09UgqCYA29bnK` |
| 121.00 | 291673 | 0.90 | 0.40 | 9m19 | Son of Sun | ['Sébastien Léger'] ·new | `5PCboIae5YKw20tANozE2f` |
| 121.00 | 277412 | 0.52 | 0.19 | 8m06 | Sansula - Max Cooper's "Lost in Sound" Mix | ['Dominik Eulberg', 'Dominik Eulberg'] | `64TNpXsQO1uX6E1aY4OuWd` |
| 121.00 | 274579 | 0.69 | 0.26 | 6m57 | Secret Places - Club Version | ['Echonomist', 'Avangart Tabldot', 'Alexandros Miaris'] | `0eTCzX1GD26oRixREZSz96` |
| 120.99 | 274579 | 0.75 | 0.38 | 3m17 | Secret Places | ['Echonomist', 'Avangart Tabldot', 'Alexandros Miaris'] | `48U6cp1sssGQCsi6ElhqVs` |
| 121.00 | 273190 | 0.65 | 0.07 | 4m45 | Don't Come Back (feat. JOSEFINA) | ['Miss Monique', 'Nahue Sintes', 'JOSEFINA'] ·new | `1tvYWv4r2XR2zDy3CfWGbZ` |
| 120.98 | 242272 | 0.30 | 0.17 | 11m23 | Blue Ba-Ya | ['Jon Hassell'] ·new | `5dStEB8lv0IYravjnzfMWS` |
| 121.01 | 230631 | 0.29 | 0.18 | 5m54 | Buteo | ['Recondite'] | `2j9LkYpcExkrmmfHKzVOGy` |
| 121.03 | 213037 | 0.48 | 0.35 | 8m26 | Pachamama | ['YokoO', 'Retza'] | `6dQqBZrWOzrQtTENStfHrH` |
| 120.99 | 202922 | 0.45 | 0.11 | 5m39 | Felicity | ['Recondite'] | `18jBaFUwyhKymDDDVHX6l6` |
| 121.03 | 201199 | 0.76 | 0.48 | 4m09 | Never Alone (ft. Dix_On The Phone) | ['Jimi Jules', 'Dixon'] | `3nvbuSK7WPDwpyXNAv5sYO` |
| 121.00 | 189220 | 0.89 | 0.11 | 5m15 | Riga | ['Super Flu', 'Marc Werner'] | `4J0gDIw2chzeWkzkOZphHX` |
| 121.00 | 174104 | 0.66 | 0.33 | 6m29 | Nervous Tics - DJ Tennis Remix | ['Maribou State', 'DJ Tennis', 'Holly Walker'] ·new | `6FEDMxhIewYQdzxFuB5640` |
| 121.02 | 157931 | 0.40 | 0.65 | 7m59 | Oneness - Live Take | ['YokoO'] | `6ytD5JCiKqs1v9dtBqmfUT` |
| 120.99 | 154739 | 0.55 | 0.19 | 4m57 | Oze | ['Stereoclip', 'DIM KELLY'] | `1C8JLFbJ59YxIqK6A5W6gI` |
| 121.00 | 134112 | 0.89 | 0.39 | 9m32 | Redemtion | ['Kamilo Sanclemente', 'Giovanny Aparicio'] | `3YBIGUYAa1WlNzosBjMmp0` |
| 120.99 | 117027 | 0.94 | 0.11 | 4m31 | Nana | ['Roy Rosenfeld'] | `6mL7QPwNJg6INkpY0ksRcM` |
| 121.01 | 111091 | 0.57 | 0.24 | 5m09 | Kiczo | ['Recondite'] | `4Dl3Q7oz5wfIq0hdYT37LE` |
| 120.98 | 107120 | 0.37 | 0.26 | 4m44 | Fill Me Up | ['Henry Saiz', 'Cornelia'] | `6qB3U3IsEQvYiRCA6klIKr` |
| 121.01 | 104085 | 0.60 | 0.46 | 9m04 | There's No Time | ['Fur Coat', 'Fur Coat'] | `50S31EmFBfCgwWht3UwhpA` |
| 121.01 | 81273 | 0.54 | 0.42 | 7m26 | After Dark | ['Hraach'] | `2ROhi2EHKwlBcHWyylPJa4` |
| 121.01 | 68128 | 0.62 | 0.40 | 7m48 | Cumulonimbus | ['Nicolas Rada'] | `5sFx6SyVsHpumNO83hqDvX` |
| 121.00 | 64671 | 0.89 | 0.49 | 9m19 | Temporary Sanity - Cornucopia Remix | ['Guy Mantzur', 'Sahar Z', 'Cornucopia'] | `4GQfFRqC61oocbjfLy84bN` |
| 121.00 | 33814 | 0.96 | 0.77 | 8m52 | 1234 | ['Bawrut'] | `6QuUJdiUXulD2Toxd9Aygk` |
| 121.01 | 31390 | 0.86 | 0.69 | 6m29 | Sweet Ease | ['Matthias Meyer', 'Budakid'] | `5y4ZwMULVqETold1f1g3sM` |
| 121.02 | 15253 | 0.80 | 0.52 | 7m33 | Condor | ['Nicolas Rada'] | `2qB80F2LIFCj7cJhV94xsY` |
| 121.00 | 2631 | 0.71 | 0.42 | 7m08 | Amethyst - Deepness Remix | ['Kamilo Sanclemente', 'Deepness'] | `7e12lmQyOvHsBlcGFYaEK6` |
| 121.00 | ? | 0.49 | 0.10 | 8m19 | Ordinary - Lake People's Circle Motive Remix | ['Kollektiv Turmstrasse'] | `5esTnUp3cLgKsU2Etci2Ao` |
| 121.10 | 212051 | 0.04 | 0.06 | 2m36 | The way her hair falls | ['Grouper'] ·new | `0uwDgbSX1wIBVMSv4yHUKN` |
| 121.30 | 136381 | 0.40 | 0.38 | 6m00 | Oblivion | ['Mano Le Tough', 'WhoMadeWho'] | `2hM018N10PBVAfWKOnKY6K` |
| 121.92 | 247178 | 0.92 | 0.11 | 9m51 | Children With No Name | ['Khen', 'Guy Mantzur', 'Kamila'] | `4otX54r0wgQTPMn2k1ayjK` |
| 121.94 | 110793 | 0.75 | 0.20 | 6m34 | Epika | ['Guy Mantzur', 'Roy Rosenfeld'] | `415Nm7jpf92f7sUm0xhUE8` |
| 122.01 | 827777 | 0.72 | 0.04 | 9m38 | Innerbloom | ['RÜFÜS DU SOL'] | `6CGMZijOAZvTXG21T8t6R0` |
| 122.04 | 599215 | 0.43 | 0.41 | 3m44 | Sorry I Am Late - Summer 2016 Version | ['Kollektiv Turmstrasse'] | `4HubaPJdFWVTWzgHCeeW2f` |
| 122.00 | 595498 | 0.78 | 0.13 | 6m12 | More Love - Rampa &ME Remix | ['Moderat', 'Keinemusik', '&ME', 'Rampa'] | `70ofkwt6aIb4bPQ51OQMQO` |
| 122.03 | 554493 | 0.72 | 0.90 | 5m48 | My Love for You (Yebba's Heartbreak) | ['Marten Lou'] | `1Oj4UgoSBQWUPaUVakr8sc` |
| 121.98 | 478587 | 0.65 | 0.05 | 5m37 | Surrender (feat. Curtis Harding) | ['RÜFÜS DU SOL', 'Curtis Harding'] | `1qX3kSjUNJkUlVSPDXGGP1` |
| 122.02 | 420532 | 0.64 | 0.20 | 4m34 | At The End | ['Viken Arman'] | `6Mx1BuRjrYZeKqEDkEG6wX` |
| 122.00 | 419724 | 0.83 | 0.04 | 4m37 | Disappear Again | ['Jan Blomqvist', 'Beobê'] ·new | `4oPSYpWsIeoE63CCIC9Jul` |
| 121.99 | 419461 | 0.72 | 0.09 | 6m55 | Never Let Go (Of Me) | ['Baltra'] | `2IxPD80hhWrq9mwYYW8ge7` |
| 122.01 | 400192 | 0.89 | 0.69 | 4m28 | Strandbar | ['Todd Terje'] ·new | `2j0dO7PzxiZxa5RDUl5IuV` |
| 121.98 | 345109 | 0.63 | 0.06 | 6m23 | I Don't Wanna Leave - Innellea Remix | ['RÜFÜS DU SOL', 'Innellea'] | `5TKl0PjZyqUFocUWR3rQ7v` |
| 122.00 | 323117 | 0.75 | 0.20 | 7m21 | Drown (Massano Remix) | ['Massano', 'Øostil', 'Juan Hansen'] ·new | `4sm8VExBOkWbqwygAXnO4z` |
| 122.02 | 284771 | 0.43 | 0.53 | 4m54 | Maybe Not | ['Jan Blomqvist'] ·new | `4YlPfwx8aqehj7eSAhtS23` |
| 121.99 | 267216 | 0.78 | 0.54 | 6m38 | Leave Me | ['Guy Gerber'] | `0BuxyBvuePBGL88XiEXFX7` |
| 122.03 | 264990 | 0.62 | 0.22 | 5m09 | The Only One - Radio Edit | ['Bedouin', 'Karl Williams', 'Luch'] | `3eEdbkAYt1mYKDoHYzc4Ig` |
| 122.01 | 254318 | 0.41 | 0.41 | 5m34 | Deep Strings | ['Hraach'] | `0nsncaknBg9eWke0e7FPZJ` |
| 122.01 | 252467 | 0.85 | 0.33 | 8m35 | My Computer | ['Adana Twins', 'Glowal'] | `1gOXDP9vNetHU8O9wUxVEN` |
| 122.00 | 250223 | 0.47 | 0.71 | 8m00 | Monday | ['Fur Coat'] | `6ExtMXCUpv2xc8XyqKsbW8` |
| 122.00 | 236042 | 0.65 | 0.20 | 7m40 | Replicants - Edu Imbernon & Coyu Remix | ['Dosem'] | `5x65WhmiFDbY6ix6fm1u5H` |
| 122.00 | 235782 | 0.72 | 0.13 | 7m57 | No Distance | ['Guy Gerber', 'Dixon'] | `7ugIm8ReiveXtrK9jpqOJ4` |
| 122.00 | 234697 | 0.67 | 0.06 | 3m50 | Breathing - Boris Brejcha Remix | ['Ben Böhmer', 'Nils Hoffmann', 'Malou', 'Boris Brejcha'] | `5FkHBxNOl2ajTrnAIUv8g7` |
| 122.00 | 234346 | 0.58 | 0.35 | 7m36 | Birdsong - Super Flu Remix | ['Claptone', 'Zola Blood', 'Super Flu'] | `4wmtjVvJE2EkHfJDa5IILU` |
| 122.00 | 232612 | 0.89 | 0.20 | 4m54 | Human Rights | ['Jimi Jules'] | `4VEzfo8GKXvW1f5oviqM1c` |
| 121.99 | 231492 | 0.86 | 0.71 | 3m01 | Boom | ['Baltra'] | `28OL1J1hQcsSk6vNGZGIuo` |
| 121.99 | 218351 | 0.79 | 0.31 | 3m37 | Where Are U Now | ['Super Flu'] | `2MLxSmPF5KRXpmPe1SRVoX` |
| 122.00 | 199851 | 0.73 | 0.46 | 8m59 | The Great Escape | ['Volen Sentir'] | `6W9ZPdsIzcJnex6HQxxmaQ` |
| 122.00 | 192540 | 0.96 | 0.04 | 8m32 | Worlds Apart | ['Guy J'] | `3mtiGwAl0rFEaxTuA8EEd8` |
| 121.99 | 189102 | 0.40 | 0.09 | 5m47 | Waste Tomorrow | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `5p3WIW5T9HQLG1Rb5lVuht` |
| 122.00 | 188094 | 0.70 | 0.45 | 9m15 | Honey | ['Roy Rosenfeld'] | `1jeNPMgQ8aC48PA5edZYTV` |
| 122.01 | 186392 | 0.63 | 0.81 | 7m30 | Esc - Prins Thomas Diskomiks | ['Lauer', 'Prins Thomas'] | `5Se07Pvjv6wy51S50HjEXV` |
| 122.00 | 176641 | 0.57 | 0.84 | 3m52 | Make It Stay (Gerd Janson Remix) | ['Lauer', 'Gerd Janson', 'Dena', 'Lauer', 'Gerd Janson', 'Dena'] | `3CDcPx2e1fWeZpLMmkMCdf` |
| 122.00 | 151609 | 0.70 | 0.31 | 4m21 | Stalker: Cold Love | ['Kollektiv Turmstrasse'] | `0LpPhbUeBxuPlw02CLh0k0` |
| 122.03 | 151422 | 0.87 | 0.50 | 7m19 | Neunivai | ['Volen Sentir'] | `7HStZcjzsLpTX3U0uLdVzb` |
| 122.01 | 147341 | 0.88 | 0.10 | 4m01 | Nibbana - Volen Sentir's Pink Sky Retouch | ['PROFF', 'Volen Sentir'] | `2g1kcSv6wz70zl7lhWpJzx` |
| 121.99 | 146609 | 0.88 | 0.14 | 8m07 | Heart | ['Sainte Vie'] | `29JC6lfjNNF3nZI80ooAXb` |
| 122.00 | 142158 | 0.82 | 0.62 | 7m56 | Inkel Jet 880 | ['Lauer'] | `0zEYlOFB50kDHnCBKo5Miv` |
| 122.00 | 142152 | 0.75 | 0.07 | 6m35 | Dreamt of Tomorrow | ['Marino Canal'] | `3z0t1g7utTn732hVEBgOoT` |
| 122.00 | 136222 | 0.86 | 0.06 | 7m54 | Alive Again | ['Guy J'] | `2R5eXInJs150NlbnW8kEo8` |
| 122.01 | 117434 | 0.70 | 0.72 | 6m40 | Labyrinth - Club Mix | ['Tuff City Kids', 'Gerd Janson', 'Lauer', 'Annie'] | `2yAvXEwpz2p5nqk4sPla0l` |
| 122.01 | 116203 | 0.86 | 0.17 | 7m38 | Nothing Lasts | ['Guy Mantzur', 'Khen'] | `26a6ECnX9wEaLgHoUFdfWe` |
| 122.00 | 113137 | 0.91 | 0.25 | 4m51 | DIK | ['Kollektiv Turmstrasse'] | `6wTja2UORayGZxVJMWLM2m` |
| 122.01 | 102728 | 0.74 | 0.04 | 10m53 | Pronto Arpeggio | ['Bawrut'] | `1gvl8nI6ZxkKmXOPM3D4Kq` |
| 122.00 | 97952 | 0.68 | 0.72 | 4m18 | Make It Stay | ['Lauer', 'Dena'] | `60R2C0PhXpQ1Ro0KZNqujp` |
| 122.01 | 95458 | 0.63 | 0.53 | 6m36 | Tears Drop | ['Baltra'] | `7eCimJGL6bdTonzItE9xLQ` |
| 122.00 | 87353 | 0.63 | 0.30 | 8m34 | Menq - Nick Warren & Nicolas Rada Remix | ['Hraach', 'Nick Warren', 'Nicolas Rada', 'Armen Miran'] | `4uWFK5qbPLrwuoTZipEPmz` |
| 121.99 | 87347 | 0.89 | 0.17 | 6m20 | Madre Noche - Mariano Mellino Remix | ['Henry Saiz', 'Mariano Mellino'] | `5gAWrtAMj4SGiu5eLJyTLd` |
| 121.97 | 80743 | 0.64 | 0.06 | 6m26 | How Can I Let Go | ['Monkey Safari', 'Verboten Berlin'] | `1StFabgkE3HjyWzbCsS9fK` |
| 122.00 | 74157 | 0.45 | 0.18 | 6m08 | Uvanet | ['Chris Avantgarde', 'Recondite'] | `6VgC7VWTfOJauZRjkwA6ZU` |
| 121.99 | 73956 | 0.97 | 0.59 | 7m10 | Mantura | ['Kamilo Sanclemente', 'Juan Pablo Torrez'] | `48Rms9KgpajCJHR1ffmyxs` |
| 122.01 | 72361 | 0.63 | 0.22 | 6m00 | I'll Take That Back | ['Avangart Tabldot', 'Yet More'] | `38CcKXqgvCECLdfpbyHOHW` |
| 122.00 | 71444 | 0.63 | 0.08 | 3m15 | Crossroads | ['Kollektiv Turmstrasse'] | `6stWd5rdc9qUSyzTVx3ggL` |
| 121.97 | 64893 | 0.65 | 0.41 | 6m06 | End Of The World | ['Jimi Jules'] | `52h4gBemygTJwwPfVcASsr` |
| 122.00 | 55144 | 0.63 | 0.36 | 8m31 | Pull | ['Nicolas Rada', 'Armen Miran'] | `57QlZU1KYXnoDNZLuvFK4e` |
| 122.02 | 50404 | 0.56 | 0.79 | 5m47 | Rebel - Club Mix | ['Eagles & Butterflies', 'Shey Baba'] | `2At9Hs0JkmKrf8ocRPAnH1` |
| 122.00 | 41855 | 0.78 | 0.63 | 7m23 | My Golden Cage - Kasper Koman 4AM remix | ['Guy Mantzur', 'Khen', 'Kasper Koman'] | `0QlJMVYmzrsmQoFckmDfjM` |
| 121.99 | 39642 | 0.63 | 0.03 | 6m18 | Beyond The Dance | ['Yotam Avni'] | `5nPDwVCHIUxOAyiEkQqzk4` |
| 122.00 | 39166 | 0.87 | 0.50 | 7m38 | New Life | ['Roy Rosenfeld'] | `0Dj7vd3MoRqvWIVm0y7UG8` |
| 122.00 | 31062 | 0.71 | 0.18 | 8m10 | Honest | ['Kamilo Sanclemente'] | `3U7uR1jCwIdzDa1o4Z0oPY` |
| 122.01 | 27082 | 0.81 | 0.24 | 8m30 | Crossroads | ['Fahlberg'] | `4D1JVNCyVW6XoClwDobl50` |
| 121.99 | 26679 | 0.45 | 0.46 | 6m03 | Buried Lakes | ['Fur Coat', 'Julian Wassermann'] | `2xxgOj48O3qC4Aw8Xgr5fG` |
| 122.00 | 25199 | 0.46 | 0.33 | 3m42 | THIRST | ['Sames'] | `1u7HONURwvAf67LUAWIZkR` |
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
| 123.01 | 778524 | 0.84 | 0.69 | 3m20 | Wo, man - Edit | ['Ayra Starr', 'Peggy Gou'] ·new | `1SF8DK4wmqKcxehSfheLPS` |
| 123.04 | 722746 | 0.84 | 0.43 | 5m00 | Magic | ['XIRA', 'Innellea', 'Afnan Prince', 'Astrø'] ·new | `3q8D7O6GOuiNMBX8SJSt8K` |
| 123.01 | 618945 | 0.82 | 0.90 | 6m39 | Starry Night | ['Peggy Gou'] ·new | `46KG2wmw38sYm1GoRHIsOW` |
| 122.99 | 537007 | 0.38 | 0.30 | 5m41 | Hypnotized | ['Oliver Koletzki', 'Fran'] ·new | `0V2GX0aukyZMt6nSMxfOJk` |
| 123.03 | 521836 | 0.81 | 0.73 | 3m58 | Trippy Yeah | ['Black Coffee', 'Jimi Jules'] | `1CM0kiqrtCSHClFjTccTOb` |
| 123.03 | 475960 | 0.45 | 0.13 | 4m12 | Airplane Lesson | ['Stereoclip'] | `2SxeNZphx2bH5kju5Ntu8P` |
| 123.03 | 474802 | 0.94 | 0.14 | 4m14 | Like A Dream | ['Adriatique', 'Rivo'] ·new | `5BfmbGA0K89froxm1kNBF1` |
| 123.00 | 425243 | 0.83 | 0.16 | 3m39 | Far Away Place - Rampa Remix | ['Xinobi', 'Rampa', 'Vaarwell', 'Xinobi', 'Rampa', 'Vaarwell'] | `4SpESjSScmJyuMamD9MKOL` |
| 123.01 | 361939 | 0.46 | 0.04 | 6m15 | Levo - (Club Edit) | ['Recondite', 'Recondite'] | `1oRWajDDMOomxjqyCEL4u1` |
| 123.00 | 337817 | 0.66 | 0.22 | 3m54 | Better Than This | ['Bedouin'] | `12W6ykZdXtGPmNfgJzJmEP` |
| 123.01 | 305766 | 0.61 | 0.13 | 3m55 | Far Behind | ['Panama', 'Nils Hoffmann'] | `4bPXeyETDREX5DiU1zMoes` |
| 123.00 | 303666 | 0.53 | 0.55 | 7m37 | Trainmann - Tensnake Franceman Mix | ['Lauer', 'Tensnake'] | `0HpHGti6doPOUBz66MAduf` |
| 123.01 | 276586 | 0.87 | 0.04 | 8m14 | Roar - Adana Twins Remix | ['Patrice Bäumel', 'Adana Twins'] | `5cWtZM21FH4YL0aWq3Syfv` |
| 122.98 | 268622 | 0.66 | 0.34 | 3m43 | What Is Real | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `1isJw5gyjVlU6KmaKYXO7s` |
| 123.02 | 267204 | 0.51 | 0.31 | 9m22 | Ordinary - Live Version | ['Kollektiv Turmstrasse'] | `4f6JENKUGM3V51OUFfwe5f` |
| 122.99 | 263766 | 0.73 | 0.05 | 6m18 | Heartless - Fideles Remix | ['WhoMadeWho', 'Kölsch', 'Fideles'] | `5BrwxI9AW4hnPBMshABftQ` |
| 122.97 | 255450 | 0.77 | 0.04 | 3m10 | In My Head | ['Nico Morano', 'Mewhy'] | `2yJEXuseBBFIJ8f1yVdfjP` |
| 123.00 | 245157 | 0.90 | 0.06 | 4m05 | Ascension | ['Marsh', 'Volen Sentir'] | `6Gi53jMV1JLVFYOS2iywxA` |
| 123.03 | 236392 | 0.39 | 0.22 | 3m59 | Maya | ['Nico Morano', 'Mewhy'] | `7caycKUiLznuxYK1C9Wxd6` |
| 123.00 | 224134 | 0.97 | 0.50 | 6m56 | Higher State Of Consciousness (Adana Twins Remix Two) | ['Josh Wink', 'Adana Twins'] | `5h1y0Ah4mwwCWTSSUbCQSP` |
| 123.00 | 221658 | 0.62 | 0.09 | 6m02 | Au Revoir Paris | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `5pNQpkL9IkTIlXrdWKqsUz` |
| 122.98 | 220292 | 0.97 | 0.67 | 8m14 | Looking For You - Extended Mix | ['Kamilo Sanclemente', 'Mauro Aguirre'] | `1kWkQ61kJ4p7nBgiHentth` |
| 123.01 | 220128 | 0.51 | 0.49 | 8m14 | Together | ['CINTHIE'] | `7dyoyoetrANuq9z2KdknbD` |
| 123.00 | 210804 | 0.78 | 0.67 | 5m15 | Getaway - Henrik Schwarz Dub | ['Agoria', 'Henrik Schwarz'] | `1FP8vyefRRmWchnsrd9g3w` |
| 122.96 | 206943 | 0.49 | 0.49 | 7m42 | The Melody - Henrik Schwarz Remix | ['Carl Craig', 'Henrik Schwarz', 'Francesco Tristano', 'Les Siècles', 'François-Xavier Roth'] | `5k1S9YYZUlxD8R57KFjh8p` |
| 123.00 | 203666 | 0.70 | 0.44 | 7m56 | Relentless (feat. Jeppe Kjellberg) - Original Mix | ['Adana Twins', 'Jeppe Kjellberg'] | `3Hxf0dKJNKVArzOhaByqbJ` |
| 123.02 | 199197 | 0.68 | 0.40 | 8m35 | Alchemist | ['Makebo', 'Volen Sentir'] | `3ZSINKOsHPDMp39Ttqqjee` |
| 123.02 | 185433 | 0.43 | 0.60 | 7m54 | You & I (feat. Cari Golden) | ['Fur Coat', 'Cari Golden'] | `4KQuLyM6pogXMVtH1ruNUz` |
| 122.99 | 185202 | 0.97 | 0.34 | 4m25 | All Locations - Edit | ['Dosem'] | `5ffs3eqRqJGAcQan1Mk0jB` |
| 123.01 | 184697 | 0.75 | 0.50 | 8m52 | The Biggest Heart | ['Roy Rosenfeld'] | `2dRjN943r7OheWoXZwPprz` |
| 123.00 | 177683 | 0.60 | 0.28 | 6m08 | Accordia | ['Adriatique', 'Marino Canal'] | `19pZBVcKIpZe6DqpzTEPCM` |
| 123.01 | 176499 | 0.68 | 0.34 | 7m28 | Arrival | ['Volen Sentir'] | `5fyN2HN5aDGNmx5NIEo5di` |
| 123.00 | 171793 | 0.61 | 0.03 | 9m30 | The Last Dance | ['Eagles & Butterflies'] | `6rlVW1pUazyFiyDsiavxt3` |
| 123.01 | 157601 | 0.79 | 0.47 | 4m17 | Relentless - Radio Edit | ['Adana Twins', 'Jeppe Kjellberg'] | `2x6LKi1fNxcccIBpJqyqx6` |
| 123.00 | 149118 | 0.90 | 0.29 | 8m12 | Cyclops - Volen Sentir & Izhevski Remix | ['Mathew Jonson', 'Quenum', 'Izhevski', 'Volen Sentir'] | `1KtsAL8BVJ29IN8CuSecxx` |
| 123.00 | 124024 | 0.93 | 0.56 | 7m03 | Trust | ['CINTHIE'] | `4I7lym13GzhKodtWXr1iNJ` |
| 123.00 | 116071 | 0.94 | 0.47 | 3m52 | U Wanna | ['Tim Engelhardt'] | `3L4hwHXh2LYb7e2xGAIs8b` |
| 123.00 | 106430 | 0.23 | 0.15 | 7m41 | Unfold | ['Marino Canal'] | `2ceAES8GVnawE9qylOXKsT` |
| 123.00 | 103007 | 0.56 | 0.20 | 3m32 | Higher | ['Yulia Niko', 'Yotam Avni'] | `4CEzuwFBhVZrsyN9dlXpbO` |
| 123.00 | 102128 | 0.97 | 0.51 | 7m35 | Shine Tomorrow | ['Guy Mantzur', 'Khen'] | `06HktHQN7PpGJubx1F6yKJ` |
| 122.99 | 91029 | 0.79 | 0.17 | 6m53 | The Pulse | ['Henry Saiz'] | `5CRQfrehCe9D1xmdOGWF0I` |
| 123.00 | 81161 | 0.76 | 0.12 | 8m36 | Windspeak | ['Marino Canal'] | `5TzXZQrDCWsnDSfJYhqLTz` |
| 123.01 | 77583 | 0.71 | 0.61 | 6m46 | Fluminnese - Dub | ['Gorje Hewek', 'Lost Desert', 'Volen Sentir'] | `4rKjc7imRb8G7DWHuUcccH` |
| 122.99 | 73830 | 0.73 | 0.56 | 7m40 | Alone | ['Adana Twins'] | `3nZgoaaTq9Y79gsZsGoqEh` |
| 122.97 | 70495 | 0.97 | 0.65 | 7m50 | Inner Motion | ['Kamilo Sanclemente', 'Jossem'] | `3LbnsalYkpg8OcRKispLuH` |
| 123.03 | 67588 | 0.90 | 0.33 | 3m42 | Sun Will Rise - Edit | ['Marten Lou', 'Sasson (FR)'] | `0vS9fkI3eI1JYjR1JuffHE` |
| 123.00 | 62174 | 0.93 | 0.04 | 4m33 | Eternal Summer | ['Dosem'] | `7HIh7LJudJn8Jidbo7vtrW` |
| 123.00 | 59583 | 0.60 | 0.12 | 6m06 | Au Revoir Paris - Instrumental | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `20TlBGsyKHFUg9mSKrFrS5` |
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
| 123.06 | 26745 | 0.37 | 0.04 | 3m43 | Hornissenjagd | ['Dominik Eulberg', 'Hannes Kretzer'] | `6UADfXAcWB0kvxATznFjlq` |
| 123.20 | ? | 0.76 | 0.06 | 3m38 | Maelstrom (ABGT701) - Braxton Remix (Mixed) | ['Braxton', 'Dhumen'] | `0nckZOvAxgG9pbAfFwXSUM` |
| 124.00 | 569093 | 0.90 | 0.62 | 3m02 | Lose My Mind | ['Jamie Jones', 'Constance Power'] ·new | `5cJZzpcqdwkUvD2f88wcgS` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling (2022 Remaster) | ['Massano'] ·new | `1unXvavR2QS22taOlliPeI` |
| 124.00 | 517741 | 0.86 | 0.04 | 6m09 | The Feeling - 2022 Remaster | ['Massano'] ·new | `6IPjMtSY2fR6GtW9ezdfaY` |
| 124.00 | 516737 | 0.54 | 0.26 | 6m32 | Johnny and Mary | ['Todd Terje', 'Bryan Ferry'] ·new | `4DpDrLYI6CQIYw1VFeBR4o` |
| 123.98 | 508159 | 0.91 | 0.12 | 5m00 | The Coup | ['MEUTE', 'Henrik Schwarz'] | `7mY1LR71yeCJWYcNGT5xMF` |
| 123.96 | 496447 | 0.71 | 0.51 | 3m49 | Both Of Us - Edit | ['Jayda G'] ·new | `75rGONmoi48LLYBFaGiYsv` |
| 124.01 | 469956 | 0.82 | 0.73 | 3m47 | Don't Waste My Time | ['Âme', 'Jens Kuross', 'Trikk'] | `2fczhPC8VXDGpDJDzesG3e` |
| 123.98 | 459895 | 0.84 | 0.56 | 3m33 | Mind Off | ['WhoMadeWho', 'Carlita', 'Orsay'] | `1NW7RoUrFx7H9H5k258BVM` |
| 124.01 | 454270 | 0.87 | 0.35 | 3m55 | Looking For You | ['Jimi Jules', 'Trikk', 'Dixon', 'Tri/xon'] | `0XBjuhpiYKYObByQrud95Z` |
| 124.03 | 438118 | 0.53 | 0.11 | 3m37 | More | ['Jan Blomqvist', 'Elena Pitoulis'] ·new | `7CuXB3Dr61IvDFEWfqG3sE` |
| 124.00 | 429389 | 0.72 | 0.60 | 8m22 | Safe | ['Monkey Safari'] | `7v2iUsHqHR1VNLODNUkTOz` |
| 123.97 | 401358 | 0.83 | 0.35 | 3m54 | Chemical (feat. Ross Quinn) | ['Ross Quinn', 'Marten Lou'] | `1HcMzDtW4fgP7s0BZLVNBp` |
| 123.97 | 394146 | 0.49 | 0.35 | 8m23 | The Space Between Us - Original Mix | ['Dominik Eulberg', 'Gabriel Ananda', 'Dominik Eulberg, Gabriel Ananda'] | `0aKwL27ihyHJrmfAYKqB84` |
| 124.00 | 323673 | 0.91 | 0.51 | 3m24 | Knockout | ['Maga', 'Emanuel Satie', 'Mâhfoud'] | `27Vxc5UngiYQ3LbuOKqfa7` |
| 123.95 | 320640 | 0.63 | 0.12 | 5m32 | In Spite Of Everything | ['Henrik Schwarz', 'Bugge Wesseltoft'] | `6pJ7aIum1zU5MsrC5GI0JK` |
| 124.00 | 297137 | 0.83 | 0.08 | 4m45 | Luna | ['TWO LANES', 'Recondite'] | `4LLpiFfpE2N88GXETASspt` |
| 124.02 | 283765 | 0.75 | 0.52 | 3m48 | I Get Deep - Roy Rosenfeld Remix | ['Roland Clark', 'Roy Rosenfeld'] | `55KvXcPg9HulcjlTbhVxRE` |
| 124.00 | 263437 | 0.60 | 0.11 | 6m04 | Goodbye | ['Monkey Safari'] | `6bM8DrDD0hOuU0e06LKehN` |
| 124.00 | 251533 | 0.74 | 0.41 | 4m26 | Lost In Mind - Volen Sentir Vision | ['Ben Böhmer', 'Malou', 'Volen Sentir'] | `75iPqrBdyUSziSBEXfSoPe` |
| 123.99 | 245212 | 0.69 | 0.53 | 9m59 | It's Foggy Outside | ['Harrison BDP'] | `5dqEqouqA43TjFl9X5Y5hr` |
| 124.00 | 235457 | 0.56 | 0.21 | 7m10 | Lonely Raver | ['Viken Arman'] | `7cmnxZinUFs7jyjdHh9vY8` |
| 124.00 | 226107 | 0.66 | 0.14 | 3m28 | Tell Me One More Time - Mona Yim Remix | ['DJ Seinfeld', 'Mona Yim'] | `6eHm8kpxPwQfYhaZ6FbVvY` |
| 124.00 | 216550 | 0.92 | 0.52 | 7m37 | Hurricane | ['Sidney Charles'] | `1pY0xt2c2NCnkEYbuWQjUG` |
| 124.02 | 211681 | 0.55 | 0.09 | 6m14 | Heal Me | ['Rodriguez Jr.'] | `3mJSYWBMTMkeKhc3dztimX` |
| 123.95 | 205585 | 0.66 | 0.07 | 5m37 | Home - Konstantin Sibold Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Konstantin Sibold'] | `1mhQoHvJl0BGS0P61alj5k` |
| 124.00 | 202927 | 0.89 | 0.91 | 3m27 | Change Is Gonna Come - Edit | ['Dennis Quin', 'Tony Sherman'] | `6lKuoSEyKaar3KsWvEalXE` |
| 124.00 | 201371 | 0.81 | 0.47 | 3m10 | Welcome To The People - Baltra Remix | ['JADED', 'Baltra'] | `3QRji4m3jZKoJHHDfYEvFf` |
| 124.02 | 190943 | 0.63 | 0.71 | 9m24 | Eye Nyam Nam 'A' Mensuro - Henrik Schwarz Blend | ['Ebo Taylor', 'Pat Thomas', 'Henrik Schwarz'] | `3mNtJ94LS5gTrclSCE9w9r` |
| 124.00 | 175941 | 0.76 | 0.05 | 4m16 | Love Is All You Need | ['Henry Saiz', 'Sasha'] | `2YgoqabVqFY4BhOBsBQ7zs` |
| 124.00 | 175635 | 0.97 | 0.38 | 3m29 | Set You Free | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie', 'Rosbeh'] | `7IPTiWKgw7SO5HWfodiCF6` |
| 123.99 | 175024 | 0.91 | 0.08 | 5m11 | Say It Right - Adana Twins Remix | ['Nelly Furtado', 'Adana Twins'] | `669L7X7c7gcJx134zqGrSE` |
| 123.99 | 165062 | 0.81 | 0.04 | 3m29 | There's Still Time | ['Braxton'] | `5mJHRZWDywaS3UYUGUGs3A` |
| 124.00 | 156307 | 0.92 | 0.35 | 5m43 | Feeling It | ['Maga', 'Sean Doron', 'Tim Engelhardt'] | `1zz4GSOFhmxjkicfBFfsIG` |
| 123.97 | 150498 | 0.88 | 0.45 | 6m15 | Don't Mind - Extended Mix | ['Super Flu'] | `7p3pgdwvXi87U1mJKi5dF5` |
| 124.00 | 146690 | 0.77 | 0.38 | 3m25 | Phoenix Rising | ['Chaim', 'Mads Paige'] | `41fJh00ZsMhshHonFDS9ST` |
| 124.00 | 142679 | 0.94 | 0.36 | 7m45 | Hello Infinite - Kamilo Sanclemente Remix | ['Henry Saiz', 'Kamilo Sanclemente'] | `409j0jAf8cRR77PAmFS7zv` |
| 124.00 | 136342 | 0.64 | 0.19 | 7m29 | A Fire In The Sun | ['Marino Canal'] | `5ZV9CpFAbrsCOpXXFi4GMQ` |
| 123.99 | 114848 | 0.79 | 0.23 | 7m21 | Where Is Home - Matthias Meyer remix | ['Guy Mantzur', 'Khen', 'Matthias Meyer'] | `3u5Imfbf87QIaaNttacLpJ` |
| 124.02 | 106822 | 0.85 | 0.04 | 7m14 | Celestial Realm | ['Lexer', 'Fur Coat'] | `4u0eIAaSdy6aiZVYwQT96m` |
| 123.99 | 104222 | 0.81 | 0.83 | 6m45 | Piano Heaven | ['CINTHIE'] | `3d9kTlmQovWE7sNxuNMxEI` |
| 124.00 | 102335 | 0.69 | 0.50 | 6m12 | IFEELU | ['Kollektiv Turmstrasse'] | `4f63PH5pkIruiDqNfCv5DQ` |
| 124.01 | 90973 | 0.72 | 0.16 | 5m12 | Computer Controlled (this is s.e.x) | ['Avangart Tabldot'] | `3o2AbXkYExiWOkAawtsrrR` |
| 124.01 | 86850 | 0.92 | 0.97 | 1m18 | Betwixt 2 | ['Kollektiv Turmstrasse'] | `7aw99EiqNsmBQzev2FJJQo` |
| 123.99 | 76189 | 0.74 | 0.07 | 6m13 | Nighthawk - Dosem Remix | ['Mat.Joe', 'Dosem'] | `5AOuy4P24oD7quMlBswsGF` |
| 124.00 | 75641 | 0.49 | 0.47 | 6m04 | Empty Hours | ['Echonomist', 'Alexandros Miaris'] | `6nnLUzmXArmWvtEEzfkqk5` |
| 124.03 | 74325 | 0.55 | 0.32 | 4m28 | Far Behind (feat. Panama) - [Mixed] | ['Nils Hoffmann', 'Panama'] | `39fzx6WsypoamyOeOr28Hr` |
| 123.98 | 65110 | 0.93 | 0.03 | 3m37 | No Tears | ['Tim Engelhardt', 'Andrea Oliva'] | `2luq1362FUJQ3oCKhmOuLR` |
| 124.00 | 59817 | 0.76 | 0.34 | 8m08 | Atreyu | ['Biesmans', 'Nico Morano'] | `56G6BB9ICHGKEFSXgObA3T` |
| 124.00 | 55659 | 0.65 | 0.44 | 6m44 | Retro | ['Khen', 'Yotam Avni'] | `6cwFDG3zFru9eCZgqMLAx3` |
| 123.97 | 37474 | 0.95 | 0.62 | 3m30 | The Story Behind | ['Echonomist', 'OVEOUS'] | `4vGCn4GY1qhQFzREzW5mf3` |
| 124.01 | 35605 | 0.59 | 0.51 | 8m31 | One Day In May | ['Guy Gerber', 'Original'] | `4i0p472waZeUWYDlUZ2u6E` |
| 123.99 | 30128 | 0.70 | 0.29 | 7m01 | It Was What It Was | ['Yotam Avni'] | `2hn8ZeS4n8Ze8IbbtWOrwP` |
| 123.97 | 28736 | 0.64 | 0.21 | 4m46 | You Don't Hurt Me | ['Viken Arman'] | `5vZFFeR5TC8SNFicU0TPI8` |
| 123.98 | 27138 | 0.83 | 0.20 | 7m03 | Let's Play - Echonomist Remix | ['Argy', 'Echonomist'] | `0ZQi2tKUM38rX0JyOIHVkP` |
| 123.98 | 23479 | 0.77 | 0.11 | 4m01 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `7CiWEQNwE0h4RthPaTRgKO` |
| 123.98 | 23479 | 0.77 | 0.10 | 4m01 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `4MXqIElBvN9K6GK1GXJ7yj` |
| 124.01 | 22086 | 0.83 | 0.33 | 7m21 | Wake Me - Bawrut Remix | ['Adam Ten', 'Bawrut'] | `58R1XQRTU1DlBdcsuAdkvx` |
| 123.99 | ? | 0.92 | 0.17 | 3m42 | Hino - Andrea Oliva Remix | ['Maga', 'Emanuel Satie', 'Rosbeh', 'Andrea Oliva'] | `5ZacC5acQwi5kIDaOyh037` |
| 124.02 | ? | 0.89 | 0.33 | 7m31 | I Get Deep - Late Nite Tuff Guy Remix - Emanuel Satie Rework | ['Emanuel Satie', 'Roland Clark', 'DJ Le Roi', 'Late Nite Tuff Guy', 'Emanuel Satie', 'Roland Clark', 'DJ Le Roi', 'Late Nite Tuff Guy'] | `2KlceNytPzYWN0sjGwmi4Y` |
| 123.98 | ? | 0.90 | 0.37 | 6m29 | Tres - Fahlberg Remix | ['Fahlberg', 'Sainte Vie'] | `3bWGWA6EGpZKKfO10nTjxD` |
| 123.98 | ? | 0.79 | 0.37 | 6m53 | Loving You Like Always - Sainte Vie Remix | ['Tricky', 'NTO', 'Sainte Vie'] | `4wp5DGGbvBcalN7rq8Dn2d` |
| 124.00 | ? | 0.55 | 0.28 | 6m57 | The Lattice - Frank Wiedemann Remix | ['Frank Wiedemann', 'Petar Dundov'] | `0MwZ8Tu0oFIbm85sq8I7Tr` |
| 124.00 | ? | 0.80 | 0.18 | 3m19 | Your Body - Tim Engelhardt Remix | ['Tim Engelhardt', 'Marten Lou'] | `7dEea1Hr6naBpyf8aE0Y6r` |
| 123.99 | ? | 0.89 | 0.34 | 3m08 | Phantasy - Edit | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie'] | `3GNe0wtYUutSqk0ZEue6l6` |
| 123.99 | ? | 0.82 | 0.11 | 5m08 | Respect Me - Rodriguez Jr. Remix | ['Rodriguez Jr.', 'Lazarusman', '8Kays'] | `3idzZymcIlk0Icn8zeq5pX` |
| 124.10 | 171919 | 0.92 | 0.86 | 3m18 | Night Wire | ['Kollektiv Turmstrasse'] | `2gbRYQwkLSu7I3lF08WoiZ` |
| 124.08 | 103637 | 0.95 | 0.93 | 5m43 | Night Wire - Extended Version | ['Kollektiv Turmstrasse'] | `73EfB5BrqsRctL4PO6uqKW` |
| 124.43 | 78193 | 0.94 | 0.33 | 2m21 | Up in Smoke - Mixed | ['Roza Terenzi'] | `1AMqNME2qf34IkwqZLifou` |
| 124.41 | ? | 0.65 | 0.31 | 5m28 | Injured Heaven - Hraach Remix - Mixed | ['Hraach', 'Doyeq'] | `5Q8vA0zrnJaShtvqdrT0CR` |
| 124.93 | 319353 | 0.80 | 0.23 | 3m39 | Destination Lost | ['Jan Blomqvist', 'Rodriguez Jr.'] | `2YpD9Go9kzxCc325pgJTjM` |
| 124.88 | ? | 0.63 | 0.55 | 8m24 | Kuar - Henrik Schwarz Remix | ['Henrik Schwarz', 'Emmanuel Jal'] | `70VmUkk5ytklDtSkSUVDxF` |
| 125.00 | 904635 | 0.74 | 0.13 | 4m07 | I Really Want to Stay at Your House | ['Rosa Walton', 'Hallie Coggins'] ·new | `7mykoq6R3BArsSpNDjFQTm` |
| 124.99 | 881873 | 0.40 | 0.94 | 2m00 | LUNCH | ['Billie Eilish'] ·new | `629DixmZGHc7ILtEntuiWE` |
| 125.02 | 737772 | 0.25 | 0.15 | 4m58 | BITTERSUITE | ['Billie Eilish'] ·new | `7DpUoxGSdlDHfqCYj0otzU` |
| 125.02 | 610411 | 0.48 | 0.21 | 8m00 | Purple Noise | ['Boris Brejcha'] ·new | `6MoTeX5dtuPZ3hwaecuBkz` |
| 125.00 | 595926 | 0.60 | 0.55 | 3m04 | Dirty Beat | ['Boris Brejcha', 'MC Flipside'] ·new | `3DSY7B0roAopGKkCQGut3K` |
| 125.01 | 574125 | 0.92 | 0.93 | 7m45 | Breather | ['S.A.M.', 'Chris Stussy'] | `2d5i2HUJpBVgM9aRkoQpVj` |
| 125.00 | 550464 | 0.65 | 0.12 | 7m12 | Up Down Jumper | ['Boris Brejcha'] ·new | `0evYoPRWnnQ6ACNC0LJPul` |
| 125.00 | 480413 | 0.59 | 0.19 | 7m41 | Closer | ['ARTBAT', 'WhoMadeWho'] | `1rGnpPG0QHfqjDgM8cIf4A` |
| 125.01 | 470654 | 0.93 | 0.27 | 3m47 | Whisper To Me | ['Jimi Jules', 'Modern Tales'] | `4fJj5d2sms5UUsFyvrNjwr` |
| 124.98 | 408274 | 0.61 | 0.34 | 5m59 | Lost in Brussels | ['Stereoclip'] | `24VEUvUO29kl6DgdmgvFNs` |
| 124.98 | 349593 | 0.91 | 0.36 | 3m31 | Hotline - Edit | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie'] | `29U2ADbo8pVNOjsLw0ClDJ` |
| 124.99 | 323136 | 0.88 | 0.76 | 3m32 | Seeing & Believing | ['Chris Stussy'] | `0Ew1FsLRoWy3RX677AEYim` |
| 125.01 | 317377 | 0.44 | 0.37 | 4m32 | Soñando Contigo - Kiko's Rework Of Yotam Avni Remix Edit | ['Kiko Navarro', 'Buika', 'Yotam Avni'] | `6FM7prTIgZCPVNAIfIaERA` |
| 125.00 | 297010 | 0.50 | 0.04 | 5m40 | Dance Machine | ['Stereoclip', 'Jim Henderson'] | `3CuZD2maWsyM00rBiTDNuW` |
| 125.01 | 286518 | 0.41 | 0.48 | 7m02 | Grillen im Garten - Gerberei Version | ['Kollektiv Turmstrasse'] | `3WTSVuJewaXTakNZlSiIMx` |
| 124.99 | 278220 | 0.91 | 0.16 | 5m40 | Hypnotised | ['Tinlicker', 'Dosem'] | `3o5P6TF0Gop8MiuuuTtttl` |
| 125.00 | 272584 | 0.78 | 0.44 | 3m39 | Shadow Of Love | ['Âme', 'Curses'] | `5vpWgoN0ekCvFitRUw9cZO` |
| 125.00 | 268490 | 0.83 | 0.15 | 3m54 | Sunset Drive | ['Stereoclip'] | `7zybSU9tFO9HNlwmGF7stc` |
| 125.00 | 261852 | 0.80 | 0.07 | 7m00 | Kilian | ['Rodriguez Jr.'] | `3q0bx1u5sP4KYE3XldP0PP` |
| 124.97 | 246936 | 0.81 | 0.04 | 4m11 | Lonely | ['Nils Hoffmann', 'Rae Morris'] | `1FTrDODUS6bWx3eSCWu1Ym` |
| 125.02 | 246866 | 0.83 | 0.32 | 3m36 | Jus Dance - Dennis Quin Remix | ['Mr. V', 'Dennis Quin'] | `1g6XdxKEGZZ7sqmnxWPpbu` |
| 125.01 | 226858 | 0.69 | 0.46 | 5m30 | Gravity | ['Delhia De France', 'Monkey Safari'] | `5EGaUEnzZjoNiIlFzbyNK1` |
| 125.00 | 205181 | 0.86 | 0.32 | 8m16 | Omen | ['Monkey Safari'] | `623tC04cAwTvmOfrrhsTO5` |
| 124.99 | 196934 | 0.58 | 0.19 | 6m57 | Fade Away - Vocal | ['Baltra'] | `5KkRMv91vbi3rJ44HDpeih` |
| 124.99 | 178625 | 0.79 | 0.51 | 6m02 | Everything I Say | ['CINTHIE'] | `1CfkMJc4zp8TzbcoSVKu1Z` |
| 124.99 | 160674 | 0.84 | 0.13 | 5m34 | AMA | ['Super Flu', 'Mar+Mer'] | `4aJo4L06xodly3Gam3MSoP` |
| 125.01 | 143644 | 0.78 | 0.69 | 4m49 | Amplify | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `20wRcpmj9kluNADFm7X1r7` |
| 125.01 | 139682 | 0.32 | 0.21 | 7m42 | Indigo Seat - Viken Arman Remix | ['Stavroz', 'Viken Arman'] | `0bOmdhkHHfYBiTjPaEexwR` |
| 125.02 | 138953 | 0.72 | 0.42 | 5m02 | Destination Lost - Extended Mix | ['Jan Blomqvist', 'Rodriguez Jr.'] | `0v5PIy22vY76r9qUEVCEMc` |
| 124.97 | 102931 | 0.93 | 0.30 | 4m12 | Levitize | ['Dosem'] | `4zvvaeK1lKZ7m4iUE1E6i6` |
| 125.00 | 102017 | 0.76 | 0.58 | 7m33 | Mauro Picasso | ['Adana Twins', 'Phunkadelica'] | `6U88rsH1TuGp0ZJgV6wKFq` |
| 125.01 | 100991 | 0.73 | 0.77 | 7m42 | Through The Walls - JT Donaldson Remix | ['Prunk', 'JT Donaldson'] | `5V2PsPsLlm57WZNY9PUtCv` |
| 125.02 | 96451 | 0.51 | 0.49 | 8m56 | All That Remains | ['Harrison BDP'] | `6SWbKY7mrtDJnMq3yriudU` |
| 125.01 | 83433 | 0.97 | 0.07 | 3m39 | Tranced House | ['Dosem'] | `67pklsrPkjGQkCgcFV6gPg` |
| 124.99 | 65521 | 0.78 | 0.27 | 2m57 | Giro D'Italia - Johannes Albert Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7AGW2xJRpMKrQJ1t4ikzwx` |
| 124.99 | 53420 | 0.64 | 0.48 | 3m37 | Closer (Derrick Carter Remix) | ['Jaden Thompson', 'Derrick Carter'] | `4Y61q4pIGKqkpHgkNU5aAw` |
| 125.02 | 50765 | 0.60 | 0.04 | 7m45 | Hybrid Sounds | ['Yotam Avni', 'Tiefschwarz', 'Schwarz Avni'] | `73LEqnV0JnO1a41qxdkgn3` |
| 124.99 | 41907 | 0.82 | 0.04 | 3m39 | Morning Runner | ['Dosem'] | `3TzdAptrboz9BXmJrd1hKk` |
| 125.00 | 38948 | 0.94 | 0.53 | 5m30 | 12 Tsuki | ['Bawrut'] | `3RJRG34MYmh028ba4zUf7g` |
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
| 125.91 | ? | 0.52 | 0.23 | 3m25 | Howling - Âme Remix | ['RY X', 'Âme', 'Frank Wiedemann'] | `2G2xPagxfid41ngZD9ySi2` |
| 126.00 | 769952 | 0.89 | 0.08 | 6m06 | So Good | ['Matt Sassari', 'Anfisa Letyago', 'Carl Cox', 'Jon Rundell', 'UMEK', 'Nicole Moudaber', 'Harvey McKay', 'Jim Rivers'] ·new | `38HxLnLtE8V9sYmvrSqofu` |
| 126.00 | 600991 | 0.90 | 0.59 | 4m06 | Verano En NY | ['Toman'] | `7DxrTNmUprBMQ0RV45xreb` |
| 126.02 | 530486 | 0.77 | 0.48 | 4m20 | Believe in yourself | ['CHRIS STASSY'] ·new | `4tRCKUkdpbcTvnFW57CX9C` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time - feat. Jules Buckley | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `4d2Gndzn9dnmUC8jIzI9d4` |
| 126.00 | 492254 | 0.83 | 0.04 | 5m11 | Time (feat. Jules Buckley) | ['Tale Of Us', 'Pete Tong', 'Jules Buckley'] ·new | `0f69kmykZGERLzywXJQ983` |
| 126.05 | 423585 | 0.87 | 0.84 | 3m11 | Verano Azul | ['Juan Magán'] ·new | `5kFCvx7eXC6zNaJXQm3fM9` |
| 126.00 | 402154 | 0.41 | 0.12 | 7m18 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] ·new | `3YxirtiBfwkRpdkqlEosoL` |
| 125.99 | 348625 | 0.94 | 0.71 | 3m02 | Moving On | ['Maga', 'Sean Doron', 'Emanuel Satie'] | `0Ey2dkFC72NoYbSBPMq6a0` |
| 126.00 | 346141 | 0.73 | 0.54 | 3m59 | Drive | ['Prunk', 'Dennis Quin'] | `61k7UiVsYL4S19A2XgJYhi` |
| 126.00 | 275964 | 0.74 | 0.17 | 4m56 | These Things Will Come To Be | ['DJ Seinfeld'] | `27cgqh0VRhVeM61ugTnorD` |
| 126.02 | 267216 | 0.88 | 0.64 | 3m46 | Leave Me - Darco Remix | ['Guy Gerber', 'darco'] | `4Uh2Fq0WMoHT6zoPX3vAeH` |
| 125.99 | 252023 | 0.72 | 0.56 | 3m05 | Keep It Simple | ['Prunk', 'Rona Ray'] | `5F8juskYm9VyRlQLXDaCqO` |
| 125.99 | 248408 | 0.56 | 0.81 | 6m48 | Humma Kavula | ['Harrison BDP'] | `2Bt82v1Dt14xoqz4Rt902F` |
| 125.99 | 204116 | 0.67 | 0.09 | 4m13 | Closure | ['Colyn', 'Fahlberg'] | `6PitxWTqmMuEAHVJI6REky` |
| 126.00 | 198351 | 0.87 | 0.67 | 2m55 | A Gira (with Emanuel Satie, Maga, Sean Doron, Tim Engelhardt & Scenarios) - Remix | ['Maga', 'Sean Doron', 'Tim Engelhardt', 'Emanuel Satie', 'Scenarios', 'unfazed'] | `77kExLr3RKN77SYcVEZZ14` |
| 125.98 | 194103 | 0.58 | 0.63 | 5m54 | O'Neal | ['Baltra'] | `4sWJCVOn705QUBCDt81bPB` |
| 126.00 | 193885 | 0.93 | 0.06 | 3m07 | Body To Body | ['Maga', 'Emanuel Satie'] | `4JS2cv7AXUUbHujLvN7YrC` |
| 126.00 | 175362 | 0.56 | 0.04 | 8m16 | Cleric | ['Recondite'] | `4bGr8OqIy8bpi0Z670bH06` |
| 126.00 | 154410 | 0.73 | 0.19 | 6m21 | One Too Many Times | ['Nico Morano', 'Mewhy'] | `1oFjDjMtZCbcwmBrnD7PUg` |
| 126.02 | 152300 | 0.73 | 0.27 | 3m33 | No Worries - Dennis Quin Remix | ['Butch', 'Dennis Quin'] | `63G26wyRVzWcfCIUa8WUUM` |
| 126.01 | 147285 | 0.68 | 0.64 | 6m10 | Crème Brûlée | ['Biesmans', 'Mala Ika'] | `7HLtDCVqTmejidcLJW09Dc` |
| 126.01 | 141698 | 0.56 | 0.63 | 7m56 | Dark Water | ['Harrison BDP'] | `0XgdbsOPiGjAc5AaHG2LNO` |
| 126.01 | 138377 | 0.85 | 0.56 | 3m54 | Delano Nights | ['Fur Coat', 'Morab'] | `6ecjFzr7tdpwuryvAss5KO` |
| 126.02 | 123182 | 0.60 | 0.05 | 7m02 | Jorniel | ['Yotam Avni'] | `2QBMxByChhXHhlzFLz58Ys` |
| 126.00 | 117891 | 0.58 | 0.48 | 5m28 | Dauerlutscher | ['Kollektiv Turmstrasse'] | `4wB9H3ZmyGhPnLy8wJlzlv` |
| 126.01 | 114550 | 0.85 | 0.16 | 4m19 | Ornamentz (ABGT696) - Mixed | ['Dosem'] | `7EfHVbCw8z7z1xCl2VQL6V` |
| 126.01 | 112013 | 0.44 | 0.31 | 8m20 | Perspective | ['Harrison BDP'] | `01VCUpI3pgLJXDabXHUlyG` |
| 126.04 | 105774 | 0.59 | 0.31 | 6m43 | Midas Touch | ['Yotam Avni'] | `7bhp992MbLQU8QKxT4DXZy` |
| 126.00 | 104222 | 0.68 | 0.64 | 6m53 | Piano Heaven - St. David Remix | ['CINTHIE', 'St. David'] | `20yzeg3YfEGeO4TYiJpJOY` |
| 125.99 | 103354 | 0.42 | 0.72 | 3m51 | True Romance (Maja Edit) | ['Bella Boo'] | `16a08DG2rAjlpaFoWqRPkd` |
| 126.01 | 101780 | 0.92 | 0.30 | 8m32 | Stylus | ['Jeremy Olander'] | `6hYHiXNPZBeCKL0yMB58kP` |
| 126.00 | 100990 | 0.66 | 0.35 | 3m30 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.00 | 74676 | 0.85 | 0.50 | 4m38 | No More Push-Backs | ['Lauer'] | `5Td9pB0LDRLMs1kio8wQXB` |
| 126.00 | 72456 | 0.57 | 0.20 | 4m32 | The Right Place (feat. Teira) | ['DJ Seinfeld', 'Teira'] | `3BOoEOCwmEw0c7C9UXGkwH` |
| 126.01 | 68652 | 0.72 | 0.46 | 5m41 | Wall | ['Fur Coat', 'Olivier Giacomotto'] | `7gN41eRbzEDiPVe4JVlZXP` |
| 126.00 | 61753 | 0.75 | 0.15 | 4m08 | Show Me The Echo | ['Fur Coat', 'Olivier Giacomotto'] | `0pkJaytE8r2ocz9QNOgoc7` |
| 126.00 | 54670 | 0.89 | 0.16 | 13m09 | Stoppage Time - Reshuffle remix | ['Guy Gerber'] | `0Nzefc2pCz0OHbrCSx4ids` |
| 125.99 | 48270 | 0.90 | 0.93 | 5m57 | Diaspora | ['Fantastic Man'] | `2nWlv5eGarGPiZCoRcNJu5` |
| 126.00 | 41562 | 0.80 | 0.66 | 6m39 | Talking Walls | ['Jaden Thompson', 'Seth Troxler'] | `1Xm8QHqfVdSu609ZoYWnsm` |
| 126.00 | 34463 | 0.52 | 0.65 | 4m41 | Alex | ['Bella Boo'] | `794t8xjE1odkdLmNb42nqu` |
| 125.99 | 33192 | 0.85 | 0.03 | 6m07 | Ens Lucis | ['Recondite'] | `4sk6hDeVfL3nBLCnCyfqhm` |
| 126.00 | 33021 | 0.95 | 0.56 | 6m27 | Perception Of Groove | ['Prunk', 'Djebali'] | `08j5TwJvYrDcutTWfdK7nA` |
| 126.00 | 31965 | 0.69 | 0.41 | 5m39 | She Wants It | ['CINTHIE'] | `5yEycNTh0FVoLZDvqTRaTX` |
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
| 126.84 | 344118 | 0.53 | 0.39 | 5m29 | Leather Forever | ['Miss Kittin', 'The Hacker'] ·new | `4OI5s4goBTLbEdTO5ELQe7` |
| 127.00 | 794754 | 0.89 | 0.89 | 3m47 | Houdini | ['Eminem'] ·new | `2HYFX63wP3otVIvopRS99Z` |
| 127.01 | 471592 | 0.89 | 0.86 | 4m48 | Music is Life | ['Folamour'] ·new | `4blPk8aWh2odUS0ENW2gfr` |
| 126.98 | 469056 | 0.62 | 0.34 | 3m27 | Half On a Sack | ['Three 6 Mafia'] ·new | `0KXO9R8yUd1BJjkEWXtor4` |
| 126.98 | 458894 | 0.56 | 0.35 | 7m37 | Alkitran - Original Mix | ['Jonas Kopp'] ·new | `4GG1GssO3nNtSnxox9aBDw` |
| 127.00 | 417496 | 0.92 | 0.29 | 2m00 | Give It All | ['Emanuel Satie'] | `1IPrjsTNfq2sMuMrDuiGBP` |
| 127.01 | 361110 | 0.94 | 0.51 | 4m37 | Lifegame (Record Of The Week) [ABGT701] - Mixed | ['Dosem'] | `63HUyJcLj9SCHAhHaPaYwD` |
| 127.02 | 344972 | 0.87 | 0.77 | 2m57 | Forever Now | ['Jayda G'] ·new | `09OPfu1Xy5fD0a9L93hhIh` |
| 126.99 | 264581 | 0.72 | 0.88 | 6m33 | Closer | ['Jaden Thompson'] | `2vLfpC66OKHOZMJyCwURIv` |
| 127.01 | 250627 | 0.79 | 0.29 | 6m03 | Mellifluous | ['CINTHIE'] | `5sNURUpXbljEAEcbfeOPin` |
| 126.98 | 231852 | 0.97 | 0.24 | 2m35 | Lifegame | ['Dosem'] | `7xa08WQouRXXLnwMC5whsW` |
| 127.01 | 184556 | 0.90 | 0.80 | 2m57 | Closer - Edit | ['Jaden Thompson'] | `6PslLP8aOsBre5vzdXKEQr` |
| 127.02 | 179864 | 0.92 | 0.57 | 3m35 | Heat - Hot Since 82 Remix | ['Prunk', 'Hot Since 82'] | `1l6yZtbSONcATuswhd2Hcq` |
| 127.00 | 178646 | 0.87 | 0.29 | 7m05 | Da Fonk (feat. Joni) - Cinthie Remix | ['Mochakk', 'CINTHIE', 'Joni'] | `67f07fNst1iq3wxhlAF4A9` |
| 127.00 | 136836 | 0.92 | 0.74 | 3m20 | Say It Now - Cinthie Remix | ['Shadow Child', 'CINTHIE'] | `2Mua4TZiiqzYTdFIzwfUhs` |
| 127.01 | 119958 | 0.75 | 0.52 | 5m23 | Turnover | ['Sidney Charles'] | `5l6ipCZdNaa6hXM8HgClDn` |
| 127.00 | 112647 | 0.63 | 0.13 | 9m25 | Dust | ['Harrison BDP'] | `4q6GWOra2QtvBmTv2KsDl7` |
| 127.00 | 111263 | 0.76 | 0.08 | 8m57 | Sweet Dreams | ['Harrison BDP'] | `5smcBVcUk7KKEnCqFPmhZd` |
| 127.00 | 109484 | 0.89 | 0.91 | 2m27 | Black Roses | ['Ferra Black'] | `5Qq296T9c4i4WvHhL48GbY` |
| 126.99 | 106140 | 0.78 | 0.81 | 7m36 | Invisible in the Dark | ['Harrison BDP'] | `2ijS9kMW7nnGvtUBZz4F7V` |
| 127.01 | 91329 | 0.87 | 0.71 | 6m09 | Mushy Peas | ['Harrison BDP'] | `3He2K6ZpKlxRO4N1mcnVhd` |
| 127.01 | 82614 | 0.81 | 0.91 | 6m43 | Thirsty Eyes | ['Jaden Thompson'] | `48Vy9phxXLjdsWbTkFb6LR` |
| 127.01 | 76946 | 0.71 | 0.46 | 2m56 | Saturated Thing - Edit | ['Dennis Quin'] | `1ezMWDCHwncefDXNtGOekS` |
| 126.96 | 73464 | 0.85 | 0.10 | 4m06 | Ornamentz | ['Dosem'] | `13KHM37DXfWlEDVsaOiCQO` |
| 127.00 | 71544 | 0.58 | 0.21 | 6m50 | Übermod | ['Gregor Tresher', 'Petar Dundov'] | `5L0Zzom4fSF9vpgGXHCc8I` |
| 127.01 | 48938 | 0.56 | 0.13 | 7m20 | Rohrdommel | ['Dominik Eulberg'] | `5dp3GmE5fxaVpU1Txh7CrE` |
| 127.00 | 33249 | 0.86 | 0.33 | 6m33 | Pronto Arpeggio - KiNK Remix | ['Bawrut', 'Kink'] | `0MKY1CRH1QkS05cERt3qUJ` |
| 126.99 | 33133 | 0.71 | 0.14 | 3m24 | Lean Into Light - Dosem Remix | ['Qrion', 'Dosem', 'pinkpirate'] | `79kyt7H7G3J0nNCUOAI6sV` |
| 127.00 | 27023 | 0.67 | 0.68 | 6m43 | The Juice | ['Harrison BDP'] | `6B0JfuCvscj7KENDyhoKri` |
| 127.02 | 13180 | 0.57 | 0.68 | 7m34 | Shake Them | ['Hraach'] | `36RvMVghowYBonzEOcKbXA` |
| 127.02 | 6063 | 0.84 | 0.78 | 4m25 | SNNO | ['Lauer'] | `1L8KVqNPBMyTIYYlWmvFtO` |
| 127.01 | ? | 0.94 | 0.37 | 6m24 | West Coast | ['Fantastic Man'] | `5X0UooIdk6SnYmqYT4VARD` |
| 126.99 | ? | 0.93 | 0.36 | 3m27 | SUPA FLY - Jaden Thompson Remix | ['Jaden Thompson', 'Elliot Schooling', 'Trainer RED', 'Matteo Celenza'] | `7HHt5IAH7bl725WpYzafRm` |
| 127.01 | ? | 0.64 | 0.41 | 8m28 | Wasting My Young Years - Henrik Schwarz Remix | ['London Grammar', 'Henrik Schwarz'] | `58JTbvsnQV9k4dPBqUwVxK` |
| 127.01 | ? | 0.66 | 0.82 | 5m51 | Outrun - Original Club Mix | ['Fahlberg', 'Jeremy Olander'] | `3d1vpryobdCibdzjCgla8V` |
| 127.94 | 537171 | 0.95 | 0.03 | 3m21 | Hollow (feat. Bonn) | ['Bonn', 'MORTEN', 'ARTBAT'] ·new | `7EdPWyTm6EtO5httz2Dcoa` |
| 128.04 | 600974 | 0.90 | 0.82 | 3m08 | La La Land | ['Green Velvet', 'MEDUZA', 'GENESI', 'ESSENTIA'] ·new | `5hYSsLVQ6Isk6YZrnsBj4E` |
| 128.00 | 598999 | 0.85 | 0.70 | 3m06 | You Are In My System - Club Mix | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] | `63IgbFgnPSWCQWzyH3ipAs` |
| 128.00 | 598999 | 0.85 | 0.70 | 3m06 | You Are In My System | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] | `3mFxa40cBrV52tHF9xJ740` |
| 128.00 | 567700 | 0.87 | 0.53 | 3m27 | 7 Days | ['MEDUZA', 'Kevin de Vries'] ·new | `7Dukh87qwI5c0IB1UEAp73` |
| 127.98 | 548447 | 0.87 | 0.43 | 3m07 | Closer (Adriatique x GENESI) | ['GENESI', 'Emmit Fenn', 'Adriatique'] ·new | `2vXLAk4PXwX6MFdyaiZ3Xg` |
| 128.04 | 503683 | 0.91 | 0.63 | 3m46 | Rumpta | ['Skrillex', 'Solomun'] ·new | `2Rvi0CiuXzYyYRd3i9wxqM` |
| 128.01 | 475442 | 0.91 | 0.73 | 2m40 | Tell You | ['Prunk', 'Retrouve'] | `6NNPkxt8BuE0e9RAGeVYhL` |
| 127.98 | 291805 | 0.89 | 0.39 | 3m53 | Heat | ['Prunk'] | `1Q09LzROZCdwuPtvtKGd0f` |
| 128.01 | 290628 | 0.93 | 0.32 | 3m35 | Midnight Train | ['Ferra Black', 'Warren Blake'] | `5Pjzz6xQTDpKzj68jK9E4M` |
| 127.99 | 290337 | 0.86 | 0.86 | 3m17 | Go | ['Chris Stussy', 'Moby'] | `2gDrHDbGKwrParcsSa8uWl` |
| 128.00 | 245401 | 0.63 | 0.41 | 3m56 | Treat You Right | ['Dennis Quin', 'Cheshy'] | `5CbzOUi8hm8UTQoG6kYmtp` |
| 128.01 | 219576 | 0.78 | 0.57 | 9m00 | Parallax | ['Harrison BDP'] | `0K60r7QmZ0eHcVzGQxlcGz` |
| 128.00 | 207385 | 0.64 | 0.25 | 7m23 | Eternal Space | ['Harrison BDP'] | `5Zemvx9rfDrJG6FMyOIrKR` |
| 128.00 | 191903 | 0.87 | 0.54 | 3m26 | Soulseeker - Edit | ['M-High'] | `2f6THNNAOmlYnJfNtvT2qO` |
| 128.00 | 174830 | 0.76 | 0.47 | 8m49 | Hard Boiled | ['Harrison BDP'] | `2W54C4XvATBRGNSPn3pLew` |
| 127.98 | 174584 | 0.73 | 0.29 | 7m46 | Confusion Of Sound | ['Harrison BDP'] | `4Sr1jjiOepncJ81CpRHdIC` |
| 128.00 | 165795 | 0.99 | 0.43 | 4m01 | I Want Your Love | ['Riva Starr', 'Prunk', 'Danny Losito'] | `3maBFltdmodeTDz82ZqeLU` |
| 128.01 | 155850 | 0.83 | 0.68 | 3m19 | Vibra | ['Ferra Black'] | `2zDRd03uz04B7DQUhvWjQh` |
| 128.02 | 137017 | 0.64 | 0.32 | 10m04 | The Flow | ['Harrison BDP'] | `6XEtddxACgaM3ykcvgoIAw` |
| 127.99 | 118973 | 0.53 | 0.80 | 4m10 | Shake Down | ['Bella Boo', 'KURT.'] | `4XN2WN6Y2MUYfBAmhIlpId` |
| 127.98 | 109658 | 0.78 | 0.57 | 4m02 | New York - Eagles & Butterflies Remix | ['RÜFÜS DU SOL', 'Eagles & Butterflies'] | `7xNVCnHJ7d4G3N9OZMw5pL` |
| 128.02 | 96607 | 0.72 | 0.96 | 3m47 | Valentino III | ['Lauer'] | `5lVbcBYfIKXY6viZzcAVS7` |
| 128.00 | 59522 | 0.70 | 0.91 | 5m25 | Sunshine Easy | ['Lauer'] | `6VbXNbFCAJYvJEOh1kBUpI` |
| 128.03 | 55539 | 0.81 | 0.28 | 4m08 | Any Compromises | ['Kalipo'] | `5nXAXgTth8LL5Qg8vwRcY6` |
| 128.01 | 50273 | 0.92 | 0.63 | 4m06 | Overgrafik | ['Dosem'] | `1XLRadLMHfEoJP7iTq0GVU` |
| 128.00 | 44990 | 0.43 | 0.75 | 3m40 | Shake Down - Regrette Rien Mix | ['Bella Boo', 'KURT.'] | `70tSdH7QeLCoiEsq4gzxAk` |
| 127.99 | 41426 | 0.77 | 0.65 | 3m39 | Closer (The Martinez Brothers & Jesse Calosso Remix) | ['Jaden Thompson', 'The Martinez Brothers', 'Jesse Calosso'] | `4hwLPsjnaqTvLAz7cEbFhA` |
| 128.00 | 37546 | 0.83 | 0.37 | 5m30 | Breathe Deep | ['Baltra'] | `19f9HfywJkfvFa9gaYg6XZ` |
| 127.98 | 26156 | 0.67 | 0.84 | 2m57 | Turks - Original Mix | ['Ferra Black'] | `5HyFPy08hKPsetJMYQ948k` |
| 128.02 | 24997 | 0.93 | 0.88 | 2m53 | Pleasure Is Close | ['Ale De Tuglie'] | `4PXbReh5Y3k1TSsJZuOugI` |
| 128.00 | 16035 | 0.92 | 0.40 | 6m16 | Box Clever - Cinthie & Meat Remix | ['Huxley', 'CINTHIE', 'Meat'] | `6RAKWfVfQ3Z8vvSPan9403` |
| 127.98 | 2806 | 0.88 | 0.76 | 3m40 | Star - Original Mix | ['Ferra Black'] | `7AMuTN6ke5btnP4HBI9K05` |
| 127.98 | ? | 0.95 | 0.68 | 3m11 | Take My Love - Prunk Remix | ['Kyle Walker', 'Prunk', "Murphy's Law (UK)"] | `6iVOj4c1eQIDv2AKBn2NdI` |
| 128.01 | ? | 0.84 | 0.75 | 6m16 | Loot - Jaden Thompson Remix | ['Jaden Thompson', 'Mafikizolo'] | `1iW1OSxuQKAdVwPe8pFyQL` |
| 128.01 | ? | 0.46 | 0.26 | 7m34 | Please - Echonomist Remix | ['Echonomist', 'Frankey & Sandrino'] | `5xlAJEpHQs4B6f5wbl9Gep` |
| 128.10 | 482831 | 0.99 | 0.61 | 2m46 | 17 | ['Miss Monique', 'Henri Bergmann', 'Mario Eighta'] ·new | `1H3ognNITW8bmuYl2BEdf1` |
| 128.49 | 31764 | 0.85 | 0.05 | 6m12 | Tannenheim - Map.ache Remix | ['Budakid', 'Map.ache'] | `3A6bkQ5uZrGPxc7Fj0eAow` |
| 128.61 | 358656 | 0.55 | 0.26 | 2m26 | Temptations | ['Kendall'] ·new | `46tEk7diFFBCaq7aqFRd68` |
| 128.87 | 889811 | 0.92 | 0.93 | 5m06 | Easy Lover | ['Philip Bailey', 'Phil Collins'] ·new | `5LYJ631w9ps5h9tdvac7yP` |
| 129.01 | 562120 | 0.84 | 0.62 | 3m10 | High On Me | ['Jazzy', 'Rossi.'] | `3Z23sDc2J9ZkmFiMStRoIp` |
| 129.00 | 388861 | 0.91 | 0.48 | 2m18 | Hot Sauce | ['Miss Monique', 'Kapuchon', 'GLZ'] ·new | `4NQfTDDQ6NshgWnGz3YZeF` |
| 128.99 | 346722 | 0.94 | 0.80 | 3m18 | All Night Long | ['Ferra Black', 'Chico Rose (NL)'] | `1jT4glGFI0KxKDrxteGEo7` |
| 129.00 | 291744 | 0.75 | 0.63 | 4m07 | High On Me - Extended Mix | ['Jazzy', 'Rossi.'] | `70NY9swhx4q4ItqngxGVUX` |
| 129.00 | 270210 | 0.34 | 0.46 | 5m32 | Introspect | ['Recondite'] | `1DalxNHdHxzT6YIUDNd7HH` |
| 128.98 | 226035 | 0.93 | 0.96 | 3m25 | Can't Get Enough! - Prunk Remix | ['Soulsearcher', 'Prunk'] | `2UZqXgfXXB6IwYcpd7U31W` |
| 129.00 | 180375 | 0.81 | 0.26 | 5m03 | Nasty 2 | ['Aurora Halal'] ·new | `3IAGAL95zApgexboGlJ3ig` |
| 129.03 | 169485 | 0.84 | 0.72 | 3m02 | Only One | ['Jaden Thompson'] | `3y8UYe62ldlvxRgAFGovZq` |
| 129.01 | 159809 | 0.62 | 0.33 | 6m43 | This One's For You | ['Harrison BDP'] | `67NYhCEWGmtRn8HDTLnIza` |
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
| 130.00 | 826454 | 0.88 | 0.96 | 6m08 | (It Goes Like) Nanana | ['Peggy Gou'] ·new | `5Hijdt7rmbj9fUJdXEs6Nz` |
| 129.99 | 756996 | 0.79 | 0.95 | 2m13 | Party Funk | ['Young Madz'] ·new | `2WOC880HHZcDB2YRgiPRuX` |
| 129.97 | 624881 | 0.73 | 0.97 | 3m00 | Bailando por Ahi | ['Juan Magán'] ·new | `0VamAmertqIxKM5axPSkCy` |
| 129.97 | 593669 | 0.63 | 0.96 | 2m51 | Ayer La Vi (BPA26) | ['Juan Magán', 'Omar Montes'] ·new | `50SSJV9VPpvO7bZwK5ZjRa` |
| 129.99 | 430717 | 0.43 | 0.29 | 3m30 | Familiar | ['Nils Frahm'] ·new | `5Yy0R2CLFPXfrBPLnsI1zN` |
| 129.97 | 405526 | 0.84 | 0.53 | 3m15 | U know me | ['Chris Stussy', 'Marz Fay'] | `4HIyXZ63ucWnHXCfrlWWOq` |
| 130.00 | 262219 | 0.65 | 0.53 | 3m31 | Dedication To House Music | ['Dennis Quin'] | `6kIhCX9g6lUgOvNheDYmk9` |
| 130.00 | 215071 | 0.79 | 0.91 | 3m30 | All On You | ['Ammo Avenue'] | `2uzecHW1Iep8WPWOUrHY12` |
| 130.00 | 162372 | 0.85 | 0.70 | 2m42 | Tecuila Sunset | ['Ferra Black'] | `7a4eRjcj0m0jjy3HbUvVNE` |
| 129.97 | 144882 | 0.75 | 0.84 | 3m11 | Stay | ['Prunk'] | `338TIKCI7nyNsARr0bxSVX` |
| 130.01 | 144145 | 0.41 | 0.53 | 3m30 | Retro Dance | ['Ammo Avenue'] | `5bUNDjp6keNuG1ejQLLlet` |
| 130.03 | 129532 | 0.57 | 0.07 | 4m02 | karma - Baltra Remix - Edit | ['Gab Ferreira', 'Baltra'] | `6Snjsnb9hRELIBLaVbOLsc` |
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
| 130.99 | 399633 | 0.81 | 0.93 | 5m10 | Blue Vision | ['Vitess'] | `6CuOPPm0CihFGZEGhme2y1` |
| 131.04 | 348486 | 0.79 | 0.79 | 4m41 | The Beach - Bonus Track | ['Miss Kittin', 'The Hacker'] ·new | `0FCUZdyI2UvVscNAnKHopR` |
| 131.02 | 300400 | 0.98 | 0.78 | 3m34 | Take It Back (To The Old School) | ['Sidney Charles'] | `63ECwoYcmpAiY57qTZGLtO` |
| 130.98 | 287150 | 0.93 | 0.51 | 3m59 | What's Going On | ['M-High'] | `6uQvNeVRlCltMrJVPRE2I4` |
| 131.05 | 267612 | 0.89 | 0.83 | 3m43 | Charles List | ['Sidney Charles'] | `6Y15zfIyNgpixjpBvbav54` |
| 131.01 | 247911 | 0.69 | 0.04 | 8m56 | Raging Earth | ['Paula Temple'] ·new | `1HtxzquFkwKr64tOmArANs` |
| 130.98 | 224847 | 0.94 | 0.91 | 6m34 | Runner | ['Vitess'] | `2pw4ovt1E5aTVXOyr8CJAz` |
| 131.00 | 218197 | 0.56 | 0.17 | 6m37 | Quantum | ['Etapp Kyle'] ·new | `7qGtrAil6Y0DT137JHPoFo` |
| 131.00 | 196821 | 0.62 | 0.57 | 6m58 | In The Noise We Found A Signal | ['Vril', 'AZARI'] ·new | `7mMdF2sUgI8X1qpfA2dTC7` |
| 131.00 | 150775 | 0.95 | 0.97 | 2m46 | On A Roll | ['Ferra Black', 'Landis LaPace'] | `2C3zS7DHsAwhQkvNPIkpLI` |
| 131.01 | 148545 | 0.93 | 0.65 | 3m06 | Reso Riddim | ['Sidney Charles'] | `3gGEy7cLjmQbJuiLP9pHz9` |
| 131.01 | 98733 | 0.68 | 0.14 | 6m30 | Sun Express - Emergency Mix | ['Fantastic Man'] | `5Is2fHETxX7APV5U8WEUgG` |
| 131.00 | 31720 | 0.82 | 0.17 | 8m26 | Solar Surfing | ['Fantastic Man'] | `4BM3KA2CB7LId0fn4LGXv9` |
| 130.99 | ? | 0.74 | 0.44 | 5m42 | Gondwana Dance | ['Fantastic Man'] | `53gmGNC4ntumOGXN5pq5DO` |
| 130.99 | ? | 0.86 | 0.71 | 5m39 | Your Touch - Fantastic Man Remix | ['Fantastic Man', 'Aldonna'] | `25jTt5YjiBZ2XE7rINqOLP` |
| 131.07 | 199158 | 0.81 | 0.57 | 5m02 | The One | ['Ross from Friends'] ·new | `1HEAdiEtqfNwRiWLBflKgn` |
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
| 133.03 | 376799 | 0.58 | 0.97 | 3m19 | Father | ['Anthony Rother'] ·new | `5xrWAghzKsJAHUk62sqV5j` |
| 133.01 | 376799 | 0.56 | 0.97 | 6m33 | Father | ['Anthony Rother'] ·new | `1ETsp0TFf8fHK77ibwe1xw` |
| 133.00 | 270716 | 0.83 | 0.08 | 7m05 | Escape | ['DVS1'] ·new | `7EauDvx8dVgukJgCpsMTIR` |
| 132.98 | 187249 | 0.90 | 0.06 | 5m19 | Ignition | ['HAAi', 'Echonomist'] | `7zdkHd3pJ1Fo7N3FSiF0gN` |
| 133.01 | 69276 | 0.92 | 0.49 | 5m52 | Goodbye - Regularfantasy Remix | ['Baltra', 'Regularfantasy'] | `4zkY37P4EOElBmo7xzj1WQ` |
| 132.99 | 38639 | 0.90 | 0.44 | 3m40 | This Is The Way | ['Sidney Charles'] | `3CM7e7Hwqk3144p0jS8P9p` |
| 132.99 | 26946 | 0.60 | 0.42 | 5m06 | Numerical Deviant | ['Roza Terenzi'] | `3o1E9vO5nNNI2DeioSkjiW` |
| 133.18 | 435890 | 0.06 | 0.09 | 2m46 | Because This Must Be | ['Nils Frahm'] ·new | `4CJUL27qGiX5MfHFcFpr38` |
| 133.30 | 523820 | 0.88 | 0.65 | 3m57 | Stay Fly | ['Three 6 Mafia'] ·new | `5MYFw4T2gy52pOGBN4EYHS` |

`?` in energy/valence means the record has no trackify audio features — treat it as unproven on the register rule rather than as a safe pick, and never lean on one to satisfy `register_in_band_min`.
## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/deep-20261130.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```