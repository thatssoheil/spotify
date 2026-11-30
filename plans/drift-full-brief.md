# Design brief — Drift

Lane file: `plans/drift-refresh-20261115.json`
Playlist id: `54wT4k3eOBKOpH0gTRMEvY`
Target length: **12 tracks**
Working BPM window: 60.0–100.0

## What this lane is
noir: dark jazz and night ambient, 60-100. Rewired 2026-11-14 away from polite wallpaper ambient (Frahm, Arnalds, Rani) toward weather: Bohren & der Club of Gore, Kilimanjaro Darkjazz Ensemble, Dictaphone, Dale Cooper Quartet, Svarte Greiner, Deaf Center, with Biosphere / Loscil / Davachi / Basinski as the ambient spine. Late-night horns, bowed strings, tape hiss, funeral pacing. Sorrow as seasoning, never as a wail. Long pieces are correct here.

## What is in it right now (measured tempo, reach)
-   86.0 BPM · pop  187683 — So That The City Can Begin To Exist — A Winged Victory for the Sullen, Adam Wiltzie, Dustin O'Halloran  `5EaAEXfa0YHt4wf0r3O0ua`
-   85.2 BPM · pop       ? — White Lake — Deaf Center  `6lNUewdE3ZY4vUMxXpHtIC`
-  119.9 BPM · pop       ? — Embers — The Kilimanjaro Darkjazz Ensemble  `28kFbeS43berzA8BOzBAA0`
-   80.0 BPM · pop  228754 — Last Night The Moon Came — Jon Hassell  `7EVB8TpxzTh6llHIcPANAi`
-   74.0 BPM · pop       ? — Constant Fear — Bohren & Der Club Of Gore  `3KJeOdlwj5W0c9XIrjqzY0`
-   82.6 BPM · pop  184120 — Canto Duo — Sarah Davachi  `2OgcWXwTLxlFb1nuyQkBw3`
-      ? BPM · pop       ? — Une Cellier — The Dale Cooper Quartet  `0FaVlbuY15EljynrzCw7Fx`
-   84.9 BPM · pop  130152 — In a studded procession — Abul Mogard  `6f8oPer4BSAmcGeWJJI1sp`
-  152.0 BPM · pop       ? — Lobby — The Kilimanjaro Darkjazz Ensemble  `0gwMlY7SeSB7IwkeGq1sYU`
-      ? BPM · pop       ? — Midnight Radio Track 1 — Bohren & Der Club Of Gore  `6shFSMxTjCAK20k5N3LeRA`
-  126.4 BPM · pop       ? — Final Sleep — Svarte Greiner  `7IF5qCvNQvk8DCJsglqlmU`
-   67.2 BPM · pop  337979 — A Meaningful Moment Through a Meaning(less) Process — Stars Of The Lid  `4TrCvd1PrqI14lZb7tEtYo`

## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop is retired forever, so choose as if the lane had no history at all.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 120,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 197 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **The 2-BPM window rule is waived for this lane** — it is sequenced by feel, not by tempo step, so there is no tempo band to pad. The density table below is context, not a constraint; the tail-reach rule and the end-first order still apply in full.

| 2-BPM window | legal candidates |
|---|---|
| 60-61 | 1 |
| 62-63 | 1 |
| 64-65 | 1 |
| 66-67 | 10 |
| 68-69 | 11 |
| 70-71 | 11 |
| 72-73 | 3 |
| 74-75 | 6 |
| 76-77 | 3 |
| 78-79 | 4 |
| 80-81 | 6 |
| 82-83 | 2 |
| 84-85 | 3 |
| 86-87 | 3 |
| 88-89 | 2 |
| 90-91 | 4 |
| 92-93 | 1 |
| 94-95 | 1 |
| 96-97 | 3 |
| 98-99 | 1 |
| 100-101 | 1 |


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

- 2026-11-15T10:59 — **Dreamt of Tomorrow** — Marino Canal  
- 2026-11-15T10:54 — **Epika** — Guy Mantzur, Roy Rosenfeld  
- 2026-11-15T10:49 — **The Artist** — Fahlberg  
- 2026-11-15T10:40 — **Phoenix Rising** — Chaim, NOM4DS  [Deep #6] — deep play, strong signal
- 2026-11-15T08:13 — **Home - Konstantin Sibold Remix** — Adriatique, Marino Canal, Delhia De France, Konstantin Sibold  [Deep #5]
- 2026-11-15T08:08 — **Au Revoir Paris** — Rodriguez Jr., Liset Alea, RJLA  [Deep #4]
- 2026-11-15T08:00 — **Honey** — Roy Rosenfeld  [Deep #3]
- 2026-11-15T07:46 — **Waste Tomorrow** — Rodriguez Jr., Liset Alea, RJLA  [Deep #2]
- 2026-11-15T07:41 — **Utopioid** — Fantastic Man  [Deep #1] — top of set, routine
- 2026-11-15T06:57 — **Au Revoir Paris** — Rodriguez Jr., Liset Alea, RJLA  [Deep #4]
- 2026-11-15T06:27 — **Waste Tomorrow** — Rodriguez Jr., Liset Alea, RJLA  [Deep #2]
- 2026-11-15T06:22 — **Utopioid** — Fantastic Man  [Deep #1] — top of set, routine
- 2026-11-15T06:19 — **The World Retreats - Marino Canal Remix** — David O'Dowda, Marino Canal  [Deep #0] — top of set, routine
- 2026-11-14T22:31 — **Dance of the Droids** — Sync24  [Broken #3]

## Tracks he rejected (never design near these)

- U Gotta Believe — ['CINTHIE'] (any lane): U Gotta Believe (removed by Soheil)
- Das Ende — ['Lauer', 'Fabrizio Mammarella', 'Black Spuma'] (any lane): Das Ende (removed by Soheil)
- A Fine Line — ['Loidis'] (any lane): Loidis — A Fine Line (removed by Soheil, 2026-11-02)
- Towlift — ['Loidis'] (any lane): Loidis — Towlift (removed by Soheil, 2026-11-02)
- Loss Day — ['Khotin', 'Area 3'] (any lane): Area 3, Khotin — Loss Day (removed by Soheil, 2026-11-02)
- Just Us — ['CINTHIE'] (any lane): CINTHIE — Just Us (strip-club vocal, Soheil 2026-11-02)
- Good 4 U — ['Luuk Van Dijk', 'Kolter'] (any lane): Luuk Van Dijk, Kolter — Good 4 U (strip-clubby, Soheil 2026-11-02)

## Artists in his recent rotation

- ['Anthony Rother'] (17 plays)
- ['Nico Morano', 'Mewhy'] (15 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- Rodriguez Jr., Liset Alea, RJLA (12 plays)
- ['RÜFÜS DU SOL'] (9 plays)
- Erik Satie, Philippe Entremont (9 plays)
- Arvo Pärt, Staatsorchester Stuttgart, Dennis Russell Davies (9 plays)
- Drexciya (8 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| 60.4 | 146536 | Heliconia | ['Fennesz'] | `3ohYAC4qiN3DwpYzain1gu` |
| 62.2 | 112385 | Aura | ['Loscil'] | `2RdnObAMYvq0NZEScw8HDO` |
| 63.0 | 348456 | My Eve My Dawn | ['Kali Malone'] | `5s1zHK7DS2Z702RbVMNvgq` |
| 64.4 | 113115 | Despair Dialogue | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `1WvVM53mhV33Gr3nPFNe9M` |
| 65.0 | 140740 | In a studded procession / Along the river - Live at Norbergfestival | ['Abul Mogard'] | `2rimYkUhxYGsoEB7iMksQH` |
| 66.0 | ? | Worn, Pt. I - Single Version | ['Benoît Pioulard', 'zakè'] | `1sAOsj944J8ZWlgUTnEGEC` |
| 66.1 | 140435 | The Very Center Of Its Flame | ['Benoît Pioulard'] | `1gSp1vrtFTvurXQZVb6GCd` |
| 67.0 | 236245 | Moon Is Sharp | ['Grouper'] | `16CMp2RKshLATGZnpjPPgB` |
| 67.3 | 178216 | Piano Aquieu | ['Stars Of The Lid'] | `3sLgMuBTIEp761Zi7bl5im` |
| 67.7 | 231045 | Angle of List | ['Loscil'] | `6lgDvkxcWNnCefaT2qeJPf` |
| 67.7 | 146710 | Stella | ['Loscil'] | `5mLW5O3CYgg2ms9PI2r15F` |
| 67.8 | 29761 | Waking | ['Sarah Davachi'] | `1iLJV5tiJClACgW4ZYrPCm` |
| 67.9 | 156934 | Passing the Cup of Sorrows 1.4 | ['William Basinski'] | `0Rre2XFM3DA75kuyqxsxfY` |
| 67.9 | 138160 | Looking You In Silence | ['Suso Saiz'] | `6nIVSeN1LtdGW7pngh7lrq` |
| 68.5 | 188326 | Madrigal | ['Benoît Pioulard'] | `3wjDWSLTG6bkCeUzvpg2vh` |
| 68.9 | 32536 | Stonefax | ['Benoît Pioulard', 'Sean Curtis Patrick'] | `3XsuReD2jG8VkIgHAby8ZZ` |
| 68.9 | 21658 | Eidetic | ['Benoît Pioulard'] | `5PCddiWA3D1U1FlJkMieyW` |
| 69.2 | 121914 | Adios, Florida | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `7ihwGiBDcSFAnbqtVdPCfr` |
| 69.5 | 278717 | An Arc Of Doves - Remastered 2004 | ['Harold Budd', 'Brian Eno'] | `244AfRQzVwSOzkkRHGPWge` |
| 69.6 | 259441 | Against The Sky - 2005 Digital Remaster | ['Harold Budd', 'Brian Eno'] | `50mwGp3PgKoZldhBvfy2cf` |
| 69.6 | 106017 | The Rhythm Of A Dividing Pair | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `3c8mNUeqbasEt6BvzYtxNb` |
| 69.6 | ? | Requiem for the Static King, Pt. One | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran", 'A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `4aLwV6Is0xK7HH1BuX0Wo1` |
| 70.0 | 186037 | The Celestial City | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `6Xa0RxvShSfYldK4nlrY81` |
| 70.0 | 176097 | Our Lord Debussy | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `7BdSxtBckXiTHebkeRWM17` |
| 70.2 | 53408 | Two Chambers | ['Loscil'] | `442mGdH9pCBKByOuC6z0V5` |
| 70.6 | 214386 | Reflector | ['Warmth'] | `7KReeqzDWnzpz1jma5q5GM` |
| 70.7 | 59318 | Zenava | ['Benoît Pioulard', 'Sean Curtis Patrick'] | `1mgoJr3bigfHmIiookzraG` |
| 71.1 | 167645 | Aqualung, Motherfucker | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `5rcRRL4g1qDT4P4SVwUgzo` |
| 71.1 | 152064 | Amsterdam Blue | ['Jon Hassell', 'Jamie Muhoberac', 'Peter Freeman', 'Gregg Arreguin'] | `718TYrpVu69StJUaZZs3j3` |
| 71.1 | 21492 | Watching Walk | ['Suso Saiz'] | `4iqRnXRaiVUYvxXZnZiJH1` |
| 71.4 | 220185 | . . . on reflection (two) | ['William Basinski', 'Janek Schaefer'] | `470NxPWA8wcHELZTDH00VD` |
| 71.5 | 139946 | Mono No Aware 1.1 | ['William Basinski', 'Lawrence English'] | `6iGNMNHHbsdSh0f14q3jcS` |
| 71.8 | 113180 | Night Horns (edit) | ['Sarah Davachi'] | `3N8r3G6oEM125249xMIsPV` |
| 72.1 | 105525 | Healthy Digestion | ['Suso Saiz'] | `3vXrDq7fFi1LJBefd19G5q` |
| 72.2 | 8944 | El Espejo | ['Suso Saiz'] | `5buiBX8vR8hPEcx0GBe9hw` |
| 72.5 | 142239 | Sleeping And Listening On The Beach | ['Chihei Hatakeyama'] | `5ZbogTxgCSFk6tjok4lFs3` |
| 73.6 | 94958 | Dance Of The Ghosts | ['Chihei Hatakeyama', 'Cucina Povera'] | `7IZtkfX0jSVlbzVzK88aq8` |
| 73.7 | 142365 | What a day II | ['Chihei Hatakeyama'] | `4dreokc8vzhK9Uj4yVouyO` |
| 73.7 | 92259 | On Plateau | ['Suso Saiz', 'Suzanne Kraft'] | `5SpQc9ByjLPrycqSBdPRKU` |
| 73.8 | 256159 | No Sun To Burn (for brass) | ['Kali Malone'] | `537mVBuMmwMGk29mXYnYlD` |
| 74.0 | 361368 | Why Do You Love Me? | ['Cocteau Twins', 'Harold Budd'] | `6mnDez8mWJqlTyp6GjCKKR` |
| 74.4 | 40008 | Tortoise And Hare | ['Suso Saiz', 'Suzanne Kraft'] | `2QdH4GiO77uhJdDNyaF1rd` |
| 74.6 | 231943 | Dissolving Clouds | ['Biosphere'] | `2IB1P4oT2EHRFJA5O7eRnC` |
| 74.8 | 176232 | Stave Peak | ['Loscil'] | `1zkg1Iy9lFRF5ZQHMEiR9y` |
| 75.0 | 212107 | Requiem for Dying Mothers, Pt. 2 | ['Stars Of The Lid'] | `7m2iqOIBuCT0XvMkv4wYNv` |
| 75.0 | 176918 | On My Mind | ['King Midas Sound', 'Fennesz'] | `77mUbfjjDRv5sOmjf2TdVy` |
| 75.1 | ? | Displacement - KMRU rework | ['KMRU', 'Rafael Anton Irisarri'] | `2wUujeRMhcXXettDljS5Hl` |
| 75.6 | 377243 | Sounding A Void | ['Kali Malone'] | `4AfknbFS9CCIZyUm9lIPcq` |
| 75.6 | 227335 | Different Sorts | ['Headie One', '36'] | `0XXTLG5NfNcFHPOJoSTcAb` |
| 76.0 | 425253 | Alien Observer | ['Grouper'] | `35VfLKymw2iZKWnLTvm8Xv` |
| 76.1 | 153511 | Promise | ['Grouper'] | `1Kvrqt00lnQgjgHOWku4lF` |
| 76.6 | 23943 | Outskirts | ['Suso Saiz'] | `0HiR3vA08r9r2dm6pZGLHe` |
| 76.7 | 110924 | FEEL | ['Hiroshi Yoshimura'] | `2PD0LlTSuho5bqqJvrROqm` |
| 77.5 | 164769 | Lux | ['Loscil'] | `6Jg3CGUHB9nt9N0SOBj6Fs` |
| 77.8 | 70798 | Play The Ghost | ['Sarah Davachi'] | `0xtJvcniZ7aQmKFOikkh84` |
| 78.2 | 61843 | Madison (2025 Remaster) | ['Stars Of The Lid', 'Brian McBride', 'Adam Wiltzie'] | `5PVdJxrst7ucTQfopCDaR7` |
| 78.2 | 41393 | The Rotunda | ['Biosphere', 'Higher Intelligence Agency'] | `73sp8vma8ARaYDkIlIFmKq` |
| 78.6 | 30644 | Mathematic Of Light - Bonus Track | ['Gigi Masin'] | `1bVdQ99rJ01qlQucxrgPC4` |
| 78.7 | 220054 | Disengaged | ['Grouper'] | `3c7CEnNLplZu4C11H6xBkl` |
| 78.7 | 9508 | Ersatz immortality | ['Benoît Pioulard'] | `39njE4KLt47x79Jv9Nf7nD` |
| 79.6 | 160133 | She Will Destroy You - 2024 Remaster | ['Cocteau Twins', 'Harold Budd'] | `6kaaRaJwSW0E7yWf709zej` |
| 79.6 | 153536 | The Haunted Victorian Pencil | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `1onuiNSXonc5vOJU9igdFk` |
| 79.7 | 87649 | Blue Ba-Ya - Excerpt | ['Jon Hassell'] | `6GeMx5tMFsp1Qs877S8PKp` |
| 79.8 | 329051 | She Will Destroy You | ['Cocteau Twins', 'Harold Budd'] | `2cWc4NJ2WYAZllS4VWFcHs` |
| 80.0 | ? | Delta Rain Dream | ['Brian Eno', 'Jon Hassell'] | `1mMMpiuaPQe9I6RIqtFWql` |
| 80.2 | 149618 | In the Eastern Wild | ['Abul Mogard', 'Rafael Anton Irisarri'] | `0T5TOmR4kSYHWioYmU72bH` |
| 80.3 | 184430 | Why Do You Love Me? - 2024 Remaster | ['Cocteau Twins', 'Harold Budd'] | `6XHPopST2nFYKd0ZVE2zmV` |
| 80.4 | 48950 | Adamord (2025 Remaster) | ['Stars Of The Lid', 'Brian McBride', 'Adam Wiltzie'] | `6f0UivPpDvDbjUIMkYOVvc` |
| 80.6 | 97543 | In My Room | ['Fennesz'] | `1zwwxOIiSjupqtfdUDh4ot` |
| 80.7 | 278150 | A Stream With Bright Fish - 2005 Digital Remaster | ['Harold Budd', 'Brian Eno'] | `4IN34Iq5T9x1vN6MASxvS9` |
| 81.6 | 228412 | dlp 1.1.1 | ['William Basinski'] | `77gj5XEd5AdpCnIgGtYBqh` |
| 81.9 | 42288 | Nunca | ['Suso Saiz', 'Suzanne Kraft'] | `5vcONWuIIFxlWy8nnKrunw` |
| 82.0 | 614351 | Sea, Swallow Me | ['Cocteau Twins', 'Harold Budd'] | `7vPHiwgCOAjSBRjAirbMvS` |
| 82.0 | 317592 | Sea, Swallow Me - 2024 Remaster | ['Cocteau Twins', 'Harold Budd'] | `2kwKk1pkWM6ywaC4gQaByB` |
| 82.3 | 61841 | Your Name Is My Infinite | ['Gigi Masin'] | `755WrjmPf8yE0unL67dsI6` |
| 83.0 | 174317 | Peaceful Morning | ['Warmth of Muba'] | `7DyF6UY3xiVmoLncNaCAtg` |
| 83.4 | 205210 | Warm Rain in June I | ['Chihei Hatakeyama'] | `6Le1Cc6RGvSJjOcqNmrVL0` |
| 83.6 | 88933 | Endless Summer | ['Fennesz'] | `2DYGS6lBV7lId0oviQaeJL` |
| 83.7 | 16071 | Adamord (Edit) 2025 Remaster | ['Stars Of The Lid', 'Brian McBride', 'Adam Wiltzie'] | `38dnWjEktlBattrZaUWDdj` |
| 84.1 | 193311 | Chukhung | ['Biosphere'] | `6bsaqjuk7KIxAU8CNXc26t` |
| 84.4 | 128505 | SHEEP | ['Hiroshi Yoshimura'] | `1O847OL0w3lsSJmrvLt2qA` |
| 84.9 | 26730 | The Swellsong (2025 Remaster) | ['Stars Of The Lid', 'Brian McBride', 'Adam Wiltzie'] | `1nvJQuNglZtbiMWAFyTVHk` |
| 85.0 | 94811 | Xerrox Topia | ['Alva Noto'] | `6aylF6vU6CDz7lHStdEBpy` |
| 85.5 | 356811 | Stone In Focus | ['Benoît Pioulard'] | `5YB0bqHv7rDYhkzIW8VQmq` |
| 86.0 | 90093 | Love and the Framed Insects | ['Fennesz'] | `58y66qr6jc5eMTFbrXacL7` |
| 86.0 | 52688 | Bastion | ['Rafael Anton Irisarri'] | `2Ll92jScuXmYtdZCL8iuJr` |
| 86.3 | 226339 | An Ocean of Time | ['Abul Mogard', 'Anna von Hausswolff'] | `6fqVoU4VHqw5tK1VsFTGy6` |
| 86.4 | 228279 | Xerrox Xenonym | ['Alva Noto'] | `4n0QjuXdaSTQD484TYCzUM` |
| 86.5 | 147006 | Thirteenth Century Travelogue | ['A Winged Victory for the Sullen', 'Adam Bryanbaum Wiltzie', "Dustin O'Halloran"] | `6cmkWnEXAF1lA0MeWkeMoh` |
| 86.6 | 110380 | The Point of It All | ['Fennesz'] | `7L91TzFocp9ridztsLLAsH` |
| 87.0 | 91747 | Caecilia | ['Fennesz'] | `7BMmOgvx42D7Xn3K9wivSH` |
| 87.0 | 76058 | Le Renard Bleu | ['Midori Takada', 'Lafawndah'] | `1IGvw7GVq2woXl9KgGEqUp` |
| 87.2 | 154148 | A Blue Descent | ['Abul Mogard', 'Rafael Anton Irisarri', 'Martina Bertoni'] | `0Q2uvPNXHGIi6cHAcfuJkj` |
| 87.3 | 71836 | Chateau Rouge | ['Fennesz'] | `2DG5IVX5k7BI96F2hyY5wh` |
| 88.0 | 181068 | Passing the Cup of Sorrows 1.5 | ['William Basinski'] | `5PJ2sT7KKeGIhYKnmSXCdg` |
| 88.1 | ? | Nukleus - Rafael Anton Irisarri Rework | ['Rafael Anton Irisarri', 'Markus Guentner', 'Joachim Spieth'] | `49zg0uS6JUHU5YApER5hdz` |
| 89.0 | 213189 | Over the Domes | ['Abul Mogard', 'Rafael Anton Irisarri'] | `4pgv2SAaz2v5l61lWeD7Zu` |
| 89.0 | 90492 | let's be lazy together | ['biosphere'] | `55hgAzy1kaC0Cn7EFxDeUz` |
| 89.5 | 50424 | The Cage | ['Suso Saiz', 'Menhir'] | `5PhKqxHWmlpygmNOIQuAL7` |
| 90.0 | 592299 | Snooze (feat. Ryuichi Sakamoto, WOOSUNG of The Rose) | ['Ryuichi Sakamoto', 'Agust D', 'WOOSUNG'] | `4j3M8NrbGSXdMPwEVsnfHE` |
| 90.1 | 115614 | 04.24 p.m. | ['alva noto', 'Opto', 'Opiate'] | `0k3UFBqWTauAfcS1sOZYyF` |
| 90.1 | 115308 | Kelso (Blue sky) | ['Grouper'] | `5gJOdVKBXmyXLHQzLxNDbD` |
| 90.1 | 86472 | Delta Function | ['Biosphere'] | `5BU2xQh5hTf2hvs3MF1vcD` |
| 90.3 | 72875 | Augusta Road & Daddylonglegs | ['Biosphere', 'Higher Intelligence Agency'] | `0ryBnm8Nxz02QJNefgUpbn` |
| 90.5 | 121937 | Maple Seed | ['Benoît Pioulard'] | `0rZa2GnKCs1p622yxAnYs5` |
| 90.8 | 67523 | Sky Burial | ['Rafael Anton Irisarri'] | `4aQ2ElQWGv0fPeE6OXMNb8` |
| 90.9 | 32824 | Fog dialect | ['Benoît Pioulard'] | `1vXIH1qzceM6QlZrxzdtY3` |
| 91.0 | 244669 | Pale Interior | ['Grouper'] | `6nI1FAfYETS7qtrPpyg3d7` |
| 91.6 | ? | Avril 14th (Aphex Twin) - Loscil Remix | ['Aphex Twin', 'Loscil', 'Murcof', 'Vanessa Wagner'] | `16446ijNpBULgaJELUsJ3r` |
| 91.7 | 238383 | Moon In Your Eye | ['Kaitlyn Aurelia Smith', 'Emile Mosseri'] | `2H5hsIskRNVnO5IIbOfcko` |
| 93.3 | 161194 | Dust Circles | ['Loscil'] | `3r4UNYCmm9FvGEYn6wAtIt` |
| 93.6 | 108138 | Beethoven 250 | ['A Winged Victory for the Sullen'] | `4F4XbR8oZKp4iNj1WAq11d` |
| 93.7 | 148193 | Unclean mind | ['Grouper'] | `1KoXckcdNDUFPu0MPMIG9Y` |
| 93.8 | 26184 | Tape Hiss Makes Me Happy (2025 Remaster) | ['Stars Of The Lid', 'Brian McBride', 'Adam Wiltzie'] | `7uCadARWYtoFEizMnhVQeH` |
| 95.2 | 134417 | Ode to the blue | ['Grouper'] | `6XtReyR9KbyDt8J3Va1UCM` |
| 96.0 | 143782 | Corner Song - Jex Opolis Remix | ['Tempelhof', 'Gigi Masin', 'Jex Opolis'] | `0bFmcVfvE4RrzcplyWKAg7` |
| 96.0 | ? | Corner Song - Jex Remix | ['Tempelhof & Gigi Masin', 'JEX'] | `32kd9NYmFUT8Yq13k8Z4Eu` |
| 96.3 | 210360 | Club Gris-Gris | ['Jon Hassell'] | `4UxI8Os3CLTNCTBLYm1cKT` |
| 96.5 | 183614 | Toucan Ocean | ['Jon Hassell'] | `1an4tDLE2eH2a21bBpuBh5` |
| 96.7 | 178769 | Conversation 6 | ['Ryuichi Sakamoto', 'alva noto'] | `5jG6heD4NDRpvtK9ieYNKX` |
| 98.0 | 305656 | By Chance | ['TWO LANES', 'Kaitlyn Aurelia Smith'] | `0lEfOrrV1Vq0Qzh0JQyErI` |
| 98.0 | 26666 | Buena Onda - Balearic Gabba Sound System Remix | ['Gigi Masin', 'Tempelhof & Gigi Masin', 'Balearic Gabba Sound System', 'Tempelhof'] | `2gmSdNRXw5YATpSTJXyN6i` |
| 99.8 | 221083 | dlp 1.1.2 - Remastered | ['William Basinski'] | `3LdTYTNOg3rA1GzrCcKtig` |
| 100.0 | 87553 | Long Light | ['Benoît Pioulard', 'Lusine'] | `4bYjQj95pkjPdAVAg8LTwR` |
| 100.0 | 8394 | Bow Down - Ptaki Remix | ['Gigi Masin', 'Ptaki', 'Tempelhof & Gigi Masin', 'Tempelhof'] | `3rx1OKL2j2jH39Oe4bObaf` |
| ? | 430889 | Butterfly | ['Vegas (Brazil)'] | `46nGBoGjWpf8Y5X2IzC3gT` |
| ? | 406142 | Conversation | Alva Noto | `2TXvb5E57bpFwtUr4UcZtU` |
| ? | 363555 | Bad Route | 36 | `0ty8IfZJMWyd1TRAs6hFX1` |
| ? | 345120 | FEEL | Hiroshi Yoshimura | `33KD9v12cGnfD2GOwQaDcN` |
| ? | 335569 | Steep Hills of Vicodin Tears | A Winged Victory for the Sullen, Adam Wiltzie, Dustin O'Halloran | `0w63OgyF5w5TByQRLySBBs` |
| ? | 319877 | Heavy With Fruit | Kali Malone | `2O7wHNJty74i0v4WHV37U9` |
| ? | 318924 | An Arc of Doves - Remastered | Harold Budd, Brian Eno, Julia Rovinsky | `2oIN3Ta5RvbDMXvTeGUd8e` |
| ? | 318924 | An Arc Of Doves - Remastered 2004 | Harold Budd, Brian Eno | `1V8E7SOBoLrKSGgtd97t92` |
| ? | 315604 | My Eve My Dawn | Kali Malone | `2X4ikTyVMbGeXmpt4krlpE` |
| ? | 313056 | Clouds | Hiroshi Yoshimura | `1AtSuESBYyMOHDq4zWJRHh` |
| ? | 312968 | View from My Window | Hiroshi Yoshimura | `65Ysd3JTAjB4nojkFLeEPY` |
| ? | 299363 | Deep Echoes | Hiroshi Yoshimura | `1wOQnrIj5tM45aVXq03G1n` |
| ? | 296955 | Energy Flow | Ryuichi Sakamoto, Célimène Daudet | `2UdKkutneuH5AWOV8Kn2Vv` |
| ? | 290395 | Among Fields Of Crystal - Remastered 2004 | Harold Budd, Brian Eno | `4Cmd1VtINcoXtXjlrie0TG` |
| ? | 288282 | A Stream With Bright Fish - 2005 Digital Remaster | Harold Budd, Brian Eno | `3TEYEmlJqcsU8jw2s7A2OE` |
| ? | 288282 | A Stream With Bright Fish - 2005 Digital Remaster | Harold Budd, Brian Eno | `7djpymS6rWpTFT2yRVbD3P` |
| ? | 275394 | Wind In Lonely Fences - Remastered 2004 | Harold Budd, Brian Eno | `2RitHzVqdyfdU6TUsxnXDE` |
| ? | 272964 | Not Yet Remembered - Remastered 2004 | Harold Budd, Brian Eno | `2KOmyz40IVLeHkznt94Ihq` |
| ? | 267251 | Ruin | Kaitlyn Aurelia Smith | `6FS3zsx6838qWG4OScBprn` |
| ? | 240122 | Lullaby For You / あなたへの子守歌 | Midori Takada, Jakob Bro | `3tEtUjac7As7NB2zG879gM` |
| ? | 226909 | A Voice Calling In The Sea / 海からの呼び声 | Jakob Bro, Midori Takada | `5D8OKYxxSUs6PNGO2obgDr` |
| ? | 223977 | Flowering Tree | Jakob Bro, Midori Takada | `6zXEQFLdQNssVve8ce98sx` |
| ? | 223977 | Flowering Tree | Jakob Bro, Midori Takada | `6ySJCIpzgwGGRV9WGd8Fig` |
| ? | 223139 | Falling and Fragmentation | ['Jakob Bro', 'Midori Takada'] | `5uE7CpImPBnxvseuMcFEHh` |
| ? | 223139 | Falling and Fragmentation | Midori Takada, Jakob Bro | `1AOLH6YKJhTwiCANRYdrQv` |
| ? | 215085 | Breatharian | Midori Takada, Jakob Bro | `3ol9ZFWTWBZzK954dTC94x` |
| ? | 202380 | Broadway Boogie-Woogie | Jon Hassell | `5CSlxDnahWLG5Qv9UGQbrV` |
| ? | 201430 | Tears Of Clown | Gigi Masin | `7uWaglJYDTLHQ5KbXgivH2` |
| ? | 190439 | Three Unisons for Four Voices | Sarah Davachi, NO HAY BANDA | `7JTSYAilJ8UOYCgWIIVyd7` |
| ? | 184601 | Quiet Dreams | Abul Mogard | `5aZ4Ndbyho3fbuoShwh28T` |
| ? | 183505 | Passing the Cup of Sorrows 1.1 | William Basinski | `2VSYzKJJQNKreL4KV17Zuu` |
| ? | 183505 | Passing the Cup of Sorrows 1.1 | William Basinski | `4XBabOsUmMQb8N06GQy5hr` |
| ? | 176443 | Unendable Dream / 終わりなき夢 | Jakob Bro, Midori Takada | `7GIxRZlpIysp93upAQqf7u` |
| ? | 151795 | Morocco | 36 | `6rg8OtSC7qxuguEJHrG1S9` |
| ? | 110842 | First Departure | Chihei Hatakeyama | `6PthvT7olgWykKpbqTKY8i` |
| ? | 110842 | First Departure | Chihei Hatakeyama | `6KOnfAhRYhp86MAwDvY2hK` |
| ? | 108884 | Blue Ba-Ya - Excerpt | Jon Hassell | `7wWoL52UC5IcVWd28LnUBJ` |
| ? | 102712 | La Casa Bruja | Harold Budd, Vanessa Wagner | `3brllZPmtTylImQ78y7WKa` |
| ? | 87476 | Upon The Smallish Circulation | Abul Mogard | `7yEuW1hjmTM8TFrGpSvj8t` |
| ? | 81836 | Aurora | Jon Hassell | `4eW1jF6boRNCzW8BXnY8k0` |
| ? | 78249 | Breaking the Unison | Rafael Anton Irisarri | `2h8rBNuhRrt5WGsiTW80X1` |
| ? | 72644 | Stairway to Enoshima | Chihei Hatakeyama | `4KYxazq96k4YnJbyJnARQ2` |
| ? | 69040 | The First Tuning | ['Sarah Davachi'] | `0JgjdmBcylKDChfB1lKmLZ` |
| ? | 68619 | Angel's Flight | Biosphere | `5xoXNRaW1JQZMdLWQrpIh3` |
| ? | 67511 | Beneath the Earth | Chihei Hatakeyama | `5gsWcO2bxkTpJBKhRntova` |
| ? | 62628 | After the Silence | Fennesz, Bajune Tobeta | `2cr0AJ48Xk94H0UNjJA1BQ` |
| ? | 44031 | Secretly Wishing for Rain - William Basinski & Gary Thomas Wright rework | Rafael Anton Irisarri, William Basinski, Gary Thomas Wright | `15xb29CzsgPmDRgcSqkx3O` |
| ? | 42254 | The Purpose of Peace | Abul Mogard | `6gWzoOzTSKkjlXNLXEyy4b` |
| ? | 40178 | Blurred | KMRU, Fennesz | `3Gn8ZpND7Oi82D8aK9mZs9` |
| ? | 29936 | The Last Days of May | Fennesz | `1eEUSbJAsysZYpLW9x5tgl` |
| ? | 26658 | The Word Love - Original Mix | Gigi Masin | `5TIluiNOAsDCQ05SkmLire` |
| ? | 639 | Fata Morgana - Original Mix | Gigi Masin | `5A2pB9jtIIjfoTx1GwqFwW` |
| ? | ? | Aoneko no Torso | ['Ryuichi Sakamoto'] | `0ClmaylWZ3rPJ41nmiPq1D` |
| ? | ? | Songs of the Smile's Fig: I. Hours | ['Sarah Davachi'] | `7qsz1VF6KbTHkvv9gLkh34` |
| ? | ? | The Second Tuning | ['Sarah Davachi'] | `0DZeTdOEs9ZgPj1JESWBnv` |
| ? | ? | Airless Linger | Abul Mogard | `3hMbyFDYLO6wGvxWJV4nb7` |
| ? | ? | Sand | Abul Mogard | `3ZyihBuS000dv6TSdmccgn` |
| ? | ? | Emerald Boat | Chihei Hatakeyama | `03gxpxYgYWWBlZ9FV8OogV` |
| ? | ? | Berceuse Op. 57 (Fennesz Rework) | Mariusz Szypura, Fennesz | `10w93Qau9HhERowO7iPjvp` |
| ? | ? | Berceuse Op. 57 - Fennesz Rework | Mariusz Szypura, Fennesz | `50sAatIRiM5dkzXdkZWJh4` |
| ? | ? | Nighthawks | St-Amour, Gaston, cezanne | `1iFlWcwPEH4uGvnVekDLOS` |
| ? | ? | Call Me | Gigi Masin | `3KEjqz0kXInHGqMYRKAiew` |
| ? | ? | Swallow's Tempest | Gigi Masin | `2XiWu4fIAAxIKIxe2A4qrh` |
| ? | ? | Silver Wheel - Bonus Track | Gigi Masin | `3zpk7Vhagow7qo5S7Jluv0` |
| ? | ? | The Wind Song | Gigi Masin | `4x1KkGNOYgZoAsQskNYenO` |
| ? | ? | Consequences Of Goodbye | Gigi Masin | `6ZjohD4Vyyb3amXKTvA0kQ` |
| ? | ? | The Room - Remastered | Harold Budd, Julia Rovinsky | `7FJb74B8c5vdKpOnRNj8Fo` |
| ? | ? | Blink | Hiroshi Yoshimura | `7t3VZQzCG5IW3PHRHT6Tip` |
| ? | ? | Constants & Changes - Rafael Anton Irisarri Remix | Kodomo, Rafael Anton Irisarri | `2JIH0oL1SbOyay0Am85uEs` |
| ? | ? | In the Eastern Wild | Abul Mogard, Rafael Anton Irisarri | `4dhgXsMXG78REhj0FP6nx9` |
| ? | ? | Energy Flow | Ryuichi Sakamoto, Célimène Daudet | `4zJun1htBasNn12ntajRDR` |
| ? | ? | Canto Solo | Sarah Davachi | `6DPeXb4AM2rNxWPRrT5hC7` |

## Output contract
Write this JSON to `plans/drift-refresh-20261115.json` and print nothing else:
```json
{
  "lane": "Drift",
  "playlist_id": "54wT4k3eOBKOpH0gTRMEvY",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```