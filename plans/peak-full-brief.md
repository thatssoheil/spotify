# Design brief — Peak

Lane file: `/home/thatssoheil/.hermes/spotify/plans/peak-20261110.json`
Playlist id: `14BX2DRNEXBYFt5GYKKrBW`
Target length: **12 tracks**
Working BPM window: 118.0–131.0

## What this lane is
melodic peak-time. **Situational lane** — hard party nights. Quiet in the log because most of his listening is work and driving, not because it is wrong. Keep it stocked for the occasion.

## What is in it right now (measured tempo, reach)
-  120.0 BPM · pop  313581 — Day One — Stereoclip  `6zQnJ8yHqFpvlwXqrQKZkB`
-  120.1 BPM · pop  498884 — Dream, Ivory — Dream, Ivory  `6Hzle86uYcpy3QkcCmMKgE`
-  122.0 BPM · pop  261327 — Venere - Fideles Remix — BOg, GHEIST, Fideles  `6Z1yGU0zcUdlq2pwMGExxc`
-  123.0 BPM · pop  722746 — Magic — Innellea, Astrø, Afnan Prince, XIRA  `3q8D7O6GOuiNMBX8SJSt8K`
-  124.0 BPM · pop  260961 — Wir — Stephan Bodzin  `2Cx2WzE9G1JrKBv6TzEP7x`
-  125.0 BPM · pop  530089 — Kittys Journey — Boris Brejcha  `1jZCPqbAvQQIZQQvnLtTZB`
-  125.0 BPM · pop  610411 — Purple Noise — Boris Brejcha  `6MoTeX5dtuPZ3hwaecuBkz`
-  126.0 BPM · pop  350954 — Life — Kevin de Vries, SLVR, Stella von Lingen  `1Pf8x4VO66NuliT2EFwhep`
-  128.0 BPM · pop  567700 — 7 Days — MEDUZA, Kevin de Vries  `7Dukh87qwI5c0IB1UEAp73`
-  128.0 BPM · pop  600974 — La La Land — Green Velvet, MEDUZA, GENESI, ESSENTIA  `5hYSsLVQ6Isk6YZrnsBj4E`
-  129.0 BPM · pop  388861 — Hot Sauce — Miss Monique, Kapuchon, GLZ  `4NQfTDDQ6NshgWnGz3YZeF`
-  130.0 BPM · pop       ? — Red In The Desert - Joseph Capriati Remix — Boris Brejcha, Poppy Baskcomb, Joseph Capriati  `2s65MIW86O3HQqMSisJUe6`

## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop is retired forever, so choose as if the lane had no history at all.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 136 candidates. Headroom needed: 2.5x the slots.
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
| 118.0 | 106177 | Lost In Fades | ['Innellea', 'Ameli (DE)'] | `6RhLucuBZEv4IuBvkpLdAM` |
| 120.0 | 626795 | Numb | ['Marshmello', 'Khalid'] | `10xV5l9nhLvFpR8mqzs0bL` |
| 120.0 | 278902 | Everyday | ['Adana Twins'] | `7A03KORUIbh0hPUBlgiO78` |
| 120.0 | 194901 | Strange - Acid Pauli & Nu Remix | ['Adana Twins', 'Acid Pauli', 'Nu'] | `7oGpDFkWJdq0l4rRG6fGiO` |
| 120.0 | 193163 | Never Alone | ['WhoMadeWho'] | `7i04EIGhl9IUhHyUnJIMpJ` |
| 120.0 | 183902 | A Different Frame | ['Echonomist', 'Alexandros Miaris'] | `0pk4GJ9REs9fRFlUweWVgs` |
| 120.0 | 145092 | Those Words | ['Xinobi', 'Adana Twins', 'FRISO'] | `3gviotIG0pkbYqBC7l1ZGf` |
| 120.0 | 98178 | Kindness - Ann Clue Remix | ['Giorgia Angiuli', 'Ann Clue'] | `053FOrIRjARWjqnsecCIve` |
| 120.0 | 73849 | Der Abend Birgt Keine Ruh | ['WhoMadeWho', 'Perel'] | `1l32kez2302xH4qgnpBHpQ` |
| 120.0 | 41320 | Nimbus | ['Adana Twins'] | `1clTJy6A3bjlCsdy1FxkfP` |
| 121.0 | 273190 | Don't Come Back (feat. JOSEFINA) | ['Miss Monique', 'Nahue Sintes', 'JOSEFINA'] | `1tvYWv4r2XR2zDy3CfWGbZ` |
| 121.0 | 154739 | Oze | ['Stereoclip', 'DIM KELLY'] | `1C8JLFbJ59YxIqK6A5W6gI` |
| 121.0 | ? | Ordinary - Lake People's Circle Motive Remix | ['Kollektiv Turmstrasse'] | `5esTnUp3cLgKsU2Etci2Ao` |
| 122.0 | 234697 | Breathing - Boris Brejcha Remix | ['Ben Böhmer', 'Nils Hoffmann', 'Malou', 'Boris Brejcha'] | `5FkHBxNOl2ajTrnAIUv8g7` |
| 122.0 | 143093 | Vanishing | ['Tale Of Us', 'Fideles'] | `0ycTj4BB8FFmFL6tWw7m6N` |
| 122.0 | 129203 | The Big Sun - Massimiliano Pagliara Telephone Call Remix | ['Benjamin Fröhlich', 'Massimiliano Pagliara'] | `4Flc2uiglOchibA7rlWJjW` |
| 122.0 | 110197 | Your Love Away (with Jules Etienne) - Bonus Instrumental | ['Massimiliano Pagliara'] | `3Nc9knbEfLCMapRVRWKwfW` |
| 122.0 | 14273 | You Belong To No-One - Massimiliano Pagliara Remix | ['WhoMadeWho', 'Massimiliano Pagliara'] | `6nGLyyCOCW1g8vI8r3syTq` |
| 122.0 | ? | 10 Breaths - Francis Mercier Remix | ['Francis Mercier', 'Fideles', '88Birds'] | `5JxaVkaCKwXuQFnSgJdU6C` |
| 122.2 | 35454 | Jupiter - Kollektiv Turmstrasse Remix [Mixed] | ['Adana Twins', 'Kollektiv Turmstrasse'] | `7bHJ643aEH88ShBViy0v3e` |
| 123.0 | 268349 | Last Night - Fideles Remix | ['Rivo', 'Fideles'] | `3hLynaOFj7Pj8rYUj5ujpP` |
| 123.0 | 267204 | Ordinary - Live Version | ['Kollektiv Turmstrasse'] | `4f6JENKUGM3V51OUFfwe5f` |
| 123.0 | 263766 | Heartless - Fideles Remix | ['WhoMadeWho', 'Kölsch', 'Fideles'] | `5BrwxI9AW4hnPBMshABftQ` |
| 123.0 | 230026 | See You In Dreams | ['Fideles', 'Be No Rain'] | `3Qpu1wWIAot60NJc2gbUUW` |
| 123.0 | 228154 | Futura | ['Undercatt'] | `7qIKh1DjIxP5WLFAFIqqyj` |
| 123.0 | 224134 | Higher State Of Consciousness (Adana Twins Remix Two) | ['Josh Wink', 'Adana Twins'] | `5h1y0Ah4mwwCWTSSUbCQSP` |
| 123.0 | 220501 | Moonlight - Radio Edit | ['Space Motion', 'Angel Sanchez', 'MAGNUS'] | `5lO22JLbzf8K8nSRMXR5A2` |
| 123.0 | 216451 | Bridges In The Sky (feat. Maurits Colijn) | ['Colyn', 'Maurits Colijn'] | `2r9YISB3SpXkEsNF1iceu6` |
| 123.0 | 203666 | Relentless (feat. Jeppe Kjellberg) - Original Mix | ['Adana Twins', 'Jeppe Kjellberg'] | `3Hxf0dKJNKVArzOhaByqbJ` |
| 123.0 | 157601 | Relentless - Radio Edit | ['Adana Twins', 'Jeppe Kjellberg'] | `2x6LKi1fNxcccIBpJqyqx6` |
| 123.0 | 154952 | River - Adriatique Remix | ['Stephan Bodzin', 'Adriatique'] | `215z00CrTsmjBop1O4kbWz` |
| 123.0 | 151205 | All The Little Things - Undercatt Remix | ['Giorgia Angiuli', 'Undercatt'] | `6pxGh4VRJmkswOKKpmepbs` |
| 123.0 | 148926 | Martian | ['Colyn'] | `1RGeDvetEUCGQBlGsBQHdq` |
| 123.0 | 124468 | Reboot | ['Stereo Express'] | `6zHxVa7DdiFqmS4M2ihAdH` |
| 123.0 | 112678 | Boreal | ['Shall Ocin'] | `2jhNFsCzqbgxFzg2ogvjFk` |
| 123.0 | 90560 | Fading Time | ['Stereo Express', 'Felix Raphael'] | `3zx3EZWy77gcFSHKi1JsID` |
| 123.0 | 73830 | Alone | ['Adana Twins'] | `3nZgoaaTq9Y79gsZsGoqEh` |
| 123.0 | 53702 | I Know | ['Adana Twins', 'Upercent'] | `75TCFoLDgCDSRRwIYaOWMd` |
| 123.0 | 39417 | Blue Eyes | ['Massimiliano Pagliara'] | `7fVmuHYUd7L3aaANhzhkvr` |
| 123.0 | 26968 | Try | ['Adana Twins'] | `57A4FadRwIa41JsdGxh0w3` |
| 123.0 | ? | Lapacha - Original Live Mix | ['Kollektiv Turmstrasse'] | `60SXh7HWwIy4ZeiQAE8tmK` |
| 123.0 | ? | Different - Album Edit | ['XIRA', 'Marsh', 'Volen Sentir'] | `6KCFEkP7dhw4xvrgXBuy3m` |
| 123.0 | ? | Ascension - Radio MIX | ['Marsh', 'Volen Sentir'] | `5OTWj9xWyluwTYjUe9fSZF` |
| 123.9 | 144198 | Distant Love | ['Kollektiv Turmstrasse'] | `6cJ28NBdNSFrwAvp1sBL6F` |
| 124.0 | 262991 | Healing | ['Jem Cooke', 'Stephan Bodzin', 'Massano'] | `1tRD1LXAAy2VPKwdVoHIMI` |
| 124.0 | 255627 | Horizon | ['Adriatique', 'Undercatt'] | `2P6RQguS7aEMz5wfJupyzQ` |
| 124.0 | 251549 | Away With Me - Fideles Remix | ['Ross Quinn', 'Fideles'] | `2i2jrx6EIQCSQx1SquJ2l0` |
| 124.0 | 240969 | Talking | ['Massano'] | `53pGJNOTQbGhDSgETn8h1K` |
| 124.0 | 235984 | Rise Of The 2nd Sun | ['Stereo Express'] | `12cknKcAEanf3PlwPOYvg5` |
| 124.0 | 225727 | Vera | ['Adriatique', 'Undercatt'] | `4XAvYkbflV8cmZdqynMM60` |
| 124.0 | 222758 | Reflected Wisdom - Five Phases Project - 4 / 5 | ['Innellea'] | `7yU6xmRV36pHpsGTO9QMli` |
| 124.0 | 217517 | Trigger Your Sense - Undercatt Remix | ['Glowal', 'Undercatt'] | `0TWFRTwUl84ZRGvZOlcpYW` |
| 124.0 | 201339 | Never (Colyn Remix) | ['Joris Voorn', 'Colyn'] | `2LAgN5956cEbkUARGV4xaE` |
| 124.0 | 175426 | We Could Be Love - Fideles Remix | ['Hayden James', 'AR/CO', 'Fideles'] | `6u4O8qYi83mw1ECH8UkDjD` |
| 124.0 | 175024 | Say It Right - Adana Twins Remix | ['Nelly Furtado', 'Adana Twins'] | `669L7X7c7gcJx134zqGrSE` |
| 124.0 | 161837 | The Sun Can't Compare | ['Space Motion', 'Kashovski'] | `68XKhvhz0DSQ3oj4wOkgzp` |
| 124.0 | 150386 | Obris | ['Shall Ocin'] | `4sMZRdsxNpAN5zmUOmYFXd` |
| 124.0 | 149060 | Feel My Body - Extended Mix | ['Space Motion'] | `1kUikFtSK0nHjxIOD5TqQc` |
| 124.0 | 147136 | Next to Me - Adana Twins 'A Night At Revolver' Version | ['RÜFÜS DU SOL', 'Adana Twins'] | `46t35n9EPoBfbombVdXKFM` |
| 124.0 | 111448 | Icon - Shall Ocin Remix | ['Betical', 'Shall Ocin'] | `0vT7fkRnp7y7qiEmYHVKUz` |
| 124.0 | 105542 | Split | ['Undercatt'] | `6DToNuNUNCnksssin8KomZ` |
| 124.0 | 97328 | Avenue of the Palms - Night Mix | ['Massimiliano Pagliara'] | `5kld69l0yFHDZUPjATPQY2` |
| 124.0 | 93445 | Intense Affectionate - Paramida Remix | ['Massimiliano Pagliara', 'PARAMIDA'] | `0cjH60I2somWIf6aIa474I` |
| 124.0 | 92538 | Solaris - Undercatt Remix | ['Moonwalk', 'Undercatt'] | `64R5nizEfE6iDvt6lQj27v` |
| 124.0 | 86850 | Betwixt 2 | ['Kollektiv Turmstrasse'] | `7aw99EiqNsmBQzev2FJJQo` |
| 124.0 | 82736 | Vortex - Edit | ['Undercatt'] | `4fzLlGTbWilFNHLwniPzCx` |
| 124.0 | 70977 | Avenue of the Palms - Sunset Mix | ['Massimiliano Pagliara'] | `7GfjdYamcK4FCahABeE7FD` |
| 124.0 | 62539 | Reset | ['Massimiliano Pagliara', 'Fort Romeau', 'Coloray'] | `69XBLvNPFQZPEFtQvmhDes` |
| 124.0 | 40182 | The Realm | ['Stereo Express'] | `42djiALe7RkrnedM4gk2tu` |
| 124.0 | 37474 | The Story Behind | ['Echonomist', 'OVEOUS'] | `4vGCn4GY1qhQFzREzW5mf3` |
| 124.0 | 27138 | Let's Play - Echonomist Remix | ['Argy', 'Echonomist'] | `0ZQi2tKUM38rX0JyOIHVkP` |
| 124.1 | 171919 | Night Wire | ['Kollektiv Turmstrasse'] | `2gbRYQwkLSu7I3lF08WoiZ` |
| 125.0 | 515750 | Gravity (feat. Laura Korinth) - Edit | ['Boris Brejcha', 'Laura Korinth'] | `30WnQsvwFeYEd9k08vV7Dl` |
| 125.0 | 466908 | 16 Red Even | ['Boris Brejcha'] | `2NCjGW8O00JQJykdc6v0Tb` |
| 125.0 | 414616 | Ginger | ['Boris Brejcha'] | `16lQpZjF3WfsPOo7tJJ8rF` |
| 125.0 | 388855 | Spicy (feat. Ginger) - Edit | ['Boris Brejcha', 'Ginger'] | `6UhZJArgiJb82pkfOuQ54a` |
| 125.0 | 349131 | Timelapse | ['Boris Brejcha'] | `2ivnsOi3RcEbskFvTS9zt3` |
| 125.0 | 347316 | Britannia | ['Undercatt'] | `74Yrlq2CTZMeOD9mi6HPQN` |
| 125.0 | 314051 | Earth | ['Stephan Bodzin'] | `2oWH91tkAwqagb43kimlVM` |
| 125.0 | 275316 | Roadtrip - Moritz Hofbauer Remix | ['Ann Clue', 'Boris Brejcha', 'Moritz Hofbauer'] | `2IJZWPp6TnMWHyGqjrz3Ci` |
| 125.0 | 268490 | Sunset Drive | ['Stereoclip'] | `7zybSU9tFO9HNlwmGF7stc` |
| 125.0 | 250669 | Streets of Gold | ['Boris Brejcha', 'Ann Clue'] | `6iYLrMiV3lIt3ONjH8waM8` |
| 125.0 | 228528 | Everything You Have Done | ['MEDUZA', 'GENESI'] | `44lgAk4wJN8ObrFSglxui5` |
| 125.0 | 224293 | Nothing Like You | ['Stephan Bodzin', 'Luna Semara'] | `7ujvbItuOqPEA659UYI6xh` |
| 125.0 | 219289 | Hideaway (feat. Vania) | ['Miss Monique', 'Vania', 'The Alexsander'] | `6fYlPbzHKZDPZelE7gQRyA` |
| 125.0 | 203892 | Take Off | ['Deniz Bul'] | `1LhNBqrFwuo8NT9K7Bgzom` |
| 125.0 | 202453 | It's All Over | ['Colyn'] | `72TEUKkFT1sBWGG4jw5QTD` |
| 125.0 | 180033 | Fata Morgana - Extended Mix | ['Deniz Bul'] | `6BJepZGVYdmCqlI48R2UKh` |
| 125.0 | 172370 | The Gates Of Babylonia | ['Stereo Express'] | `4JaCQuCXKEMo3jVDql5pqY` |
| 125.0 | 166928 | Exhilaration - Shall Ocin Remix | ['Solee', 'Shall Ocin'] | `2Hslrcg7tm6YRP4f7ohSHG` |
| 125.0 | 161257 | Ice Cold - Edit | ['Moritz Hofbauer'] | `5iQlCoBbKrjc3Ka6ouHsT3` |
| 125.0 | 146350 | Popcorn Beats - umami Remix | ['Stereo Express', 'Stavroz'] | `6QAgGdavQJaNsEcUrN6QDz` |
| 125.0 | 143277 | Luna - Extended Mix | ['Ann Clue'] | `0OLkB5tkgu23M0VCi1MCzr` |
| 125.0 | 143155 | Part Of Me | ['Kevin de Vries', 'Y do I'] | `1RU86zP9rjDtmrOZ2DSJ8H` |
| 125.0 | 142915 | Forgiveness - Innellea's CP Needs More Interfering Noise Remix | ['Max von Sternberg', 'Innellea'] | `5FvDi7pnXcsTGxyzIEcpl1` |
| 125.0 | 140051 | Six For Gold | ['Ann Clue'] | `5x7FKrpE3JBVbOSQ9O7cSn` |
| 125.0 | 125962 | Lost In Complexity | ['Moritz Hofbauer', 'ILAYO'] | `45tvwhiwD9ADDxz8c4VnuE` |
| 125.0 | 102017 | Mauro Picasso | ['Adana Twins', 'Phunkadelica'] | `6U88rsH1TuGp0ZJgV6wKFq` |
| 125.0 | 99390 | At Sixes And Sevens | ['Moritz Hofbauer'] | `4tG64TPxTY7Ke2qKJc4yAk` |
| 125.0 | 83177 | Roccodrillo - Shall Ocin remix | ['Fiberroot', 'Shall Ocin'] | `1D6F7vYMlHW3Zm7c8RVsq1` |
| 125.0 | 69194 | Aphrodisia | ['Stereo Express'] | `3clHC3ytegk3kR7E5cZ1Gp` |
| 125.0 | 64128 | Snap Out | ['Massimiliano Pagliara', 'Snax'] | `1NSL9l3FVezZcX6fp0cuMC` |
| 125.0 | 56209 | VIBIN | ['Deniz Bul'] | `3rbG1qQlzkijc5tfGvjNJC` |
| 125.0 | 53962 | Two Hearts | ['Moritz Hofbauer', 'PHEA'] | `66hMR6bDcRdG7LLdLA287n` |
| 125.0 | ? | Black Ice - Boris Brejcha Remix | ['Boris Brejcha', 'Moritz Hofbauer'] | `4oKpdNCActjFU2kDbY3iLi` |
| 125.0 | ? | Callisto - Ben Böhmer Remix | ['Ben Böhmer', 'Stephan Bodzin', 'Marc Romboy'] | `325VVodN2bVcByGxLyybTK` |
| 126.0 | 402154 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] | `3YxirtiBfwkRpdkqlEosoL` |
| 126.0 | 291254 | Born Like That | ['Kevin de Vries', 'Jas/t'] | `3pCnL6BOtSueW8XaF63gDN` |
| 126.0 | 287188 | Do It Again - Massano Remix | ['The Chemical Brothers', 'Massano'] | `02f2n3usAnFXyRejWROsHs` |
| 126.0 | 228219 | Silence feat. Sarah McLachlan - Stereo Express Remix | ['Delerium', 'Sarah McLachlan', 'Stereo Express'] | `1hbChDNHgkTollxDkMR9VK` |
| 126.0 | 213387 | Hailstorm - Ann Clue Remix | ['Theydream', 'Ann Clue'] | `4INsV87wHXViqJRAmbOo8t` |
| 126.0 | 204116 | Closure | ['Colyn', 'Fahlberg'] | `6PitxWTqmMuEAHVJI6REky` |
| 126.0 | 195929 | Atlas - Shall Ocin & Artbat Remix | ['Marc Romboy', 'Stephan Bodzin', 'ARTBAT', 'Shall Ocin'] | `1CgZ0pKxdBB9trUYULmKSs` |
| 126.0 | 195929 | Atlas - Shall Ocin & ARTBAT Remix | ['Marc Romboy', 'Stephan Bodzin', 'Shall Ocin', 'ARTBAT'] | `4YaUvrLxqKLCyLPpPbSdfs` |
| 126.0 | 185855 | We Are Your Friends | ['Undercatt'] | `3qAElDyuiy12mNq441pRRk` |
| 126.0 | 165030 | KIDS - Undercatt Remix | ['Kölsch', 'Neon Capital', 'Undercatt'] | `38AQsCtT6RScepHqFA43ds` |
| 126.0 | 147950 | Transcendence | ['Stereo Express'] | `2OlB9XozcuSSC65y5dHenE` |
| 126.0 | 117891 | Dauerlutscher | ['Kollektiv Turmstrasse'] | `4wB9H3ZmyGhPnLy8wJlzlv` |
| 126.0 | 116805 | Colapso | ['Shall Ocin'] | `7nQG8LCK4GlYL0cPUW7v6C` |
| 126.0 | 93691 | External | ['Shall Ocin'] | `78cqRhOvekGl76Pdn7t2rq` |
| 126.0 | 93691 | External | ['Shall Ocin'] | `6LxFU4hWDevWgpl8C70pD4` |
| 126.0 | 22716 | Jackin - Shall Ocin Remix | ['Christian Smith', 'John Selway', 'Shall Ocin'] | `3zIBoyqzG3S8UobIPt0wY3` |
| 126.0 | ? | Liquid Bodies - Perel Remix | ['Digitalism', 'Adana Twins', 'Perel', '2FA'] | `4QDmWrLKTlFDwefEsoej7V` |
| 127.0 | 141815 | Go - Anfisa Letyago Remix | ['Moby', 'Anfisa Letyago'] | `2DILDB3AW4KcxN1zyOVw3s` |
| 127.0 | 137075 | Hey Bro | ['Fideles'] | `3PGwNzt7sph4PFuTgMYZH2` |
| 127.0 | 95408 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| 127.0 | 77281 | Ameva | ['Moritz Hofbauer'] | `00bFP8bbFKSlI4ltmEn27r` |
| 127.0 | 17861 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| 128.0 | 465490 | Rajada | ['Miss Monique', 'Agents Of Time'] | `2TfQdeD0hXYLV6Nco71GJm` |
| 128.0 | 400448 | Woop Woop | ['Space Motion'] | `6ZANC8pf6BWj5riTyk2eYc` |
| 128.0 | 389325 | Meet Me | ['Mathame', 'Son Of Son', 'JONOS'] | `5NIh6RvA8hOV31OnQGdk4d` |
| 128.0 | 325992 | Believe | ['CamelPhat', 'Mathame'] | `7tXSceUXIkr1OvNPCQKdT5` |
| 128.0 | 64190 | Last Kiss On Acid - Edit | ['Massimiliano Pagliara'] | `4f5K0e4N5Wp11pot7VAeto` |
| 128.0 | 15748 | Whirlwind - Extragalactic Mix | ['Massimiliano Pagliara', 'Fabrizio Mammarella'] | `69KMiIXCR0aoqxohHWzokt` |
| 128.1 | 482831 | 17 | ['Miss Monique', 'Henri Bergmann', 'Mario Eighta'] | `1H3ognNITW8bmuYl2BEdf1` |
| 130.0 | 119699 | Never Forget | ['Deniz Bul'] | `4qq3PGw2BJWBtdTUVwLQkd` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/peak-20261110.json` and print nothing else:
```json
{
  "lane": "Peak",
  "playlist_id": "14BX2DRNEXBYFt5GYKKrBW",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```