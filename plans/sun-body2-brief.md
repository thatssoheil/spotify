# Design brief — Sun

Lane file: `plans/sun2-body2-20261103.json`
Playlist id: `67XUka6BK834WAu2LwWxMM`
Target length: **3 tracks**
Working BPM window: 118.0–123.9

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
Whole-lane design.

### Joining the neighbours
- The next block starts at **124 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 66 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

Reserved by other blocks (do not use): todd terje, bryan ferry, zombies in miami.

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
| 118.0 | 95813 | Gilgamesh | ['Simple Symmetry', 'Iñigo Vontier'] | `5PgxrcPtcWrQYwPhlJh0zu` |
| 118.0 | 77354 | Green Karma - Roe Deers Remix | ['Cabaret Nocturne', 'Roe Deers'] | `3QMVfVUCUpHTeoIe5GeqRN` |
| 118.0 | 55669 | Attention - (Moscoman Remix) [Mixed] | ['Cagedbaby', 'Dorothys Fortress', 'Moscoman'] | `5VJ36UNfewTYBha9nJaHmy` |
| 118.0 | 21483 | Back to Vid | ['Khidja'] | `2BclTFokxdCAfvWcRC03Pc` |
| 118.0 | 13225 | Fucked Up Mama - Autarkic Remix | ['Kimshies', 'Autarkic'] | `3tTSviu6S5EJxqasBx3VKy` |
| 119.0 | ? | Bump | ['Brioski'] | `10GizZHZSgHgzE6FzZxaSs` |
| 119.1 | 4875 | Pickle Juice | ['Figi', 'San Proper'] | `0aquL5NTTSqzc4XhxOXmW4` |
| 119.8 | 25246 | Eerie | ['Borusiade'] | `7q1vTw54U9iiGew6boiTMj` |
| 120.0 | 353874 | Confusion - Laolu Remix | ['&ME', 'Rampa', 'Adam Port', 'Keinemusik', 'Ali Love', 'Laolu'] | `2Ov9dDRvhPHKieyVFam5TM` |
| 120.0 | 337453 | Confusion | ['&ME', 'Rampa', 'Adam Port', 'Ali Love'] | `4dUIinlaify3Z3DAZmPkc7` |
| 120.0 | 337453 | Confusion | ['&ME', 'Rampa', 'Adam Port', 'Ali Love'] | `5i3Rv4Y9kWVBX00zaZbuSE` |
| 120.0 | 291234 | Flawless - Club Mix | ['Red Axes', 'ECHO'] | `2siUiwi7N8paNehEMIz3WM` |
| 120.0 | 291234 | Flawless | ['Red Axes', 'ECHO'] | `6mMhF0ubvWg3fWN5hsgVNj` |
| 120.0 | 219341 | Buck Wild | ['San Proper'] | `0Wpj0p3mPc3XpjWR4N25N1` |
| 120.0 | 183869 | Enkidu - Adam Port's Tulum By Night Edit | ['Simple Symmetry'] | `29pOt2lvD5D5EVwrjRyqo3` |
| 120.0 | 166204 | Ciquita - Ransom Note Edit | ['Bawrut'] | `1KPGvULUdEJyuVNrsm7Izg` |
| 120.0 | 159075 | Beam Me Up (Perel Remix - Edit) | ['Midnight Magic', 'Perel'] | `6uTKsiZF2yjp5ftFMG6JZz` |
| 120.0 | 147078 | In The Clouds - Simple Symmetry Remix | ['Drugface', 'Simple Symmetry'] | `56IwIF4WW7nhPlu5K1VGb2` |
| 120.0 | 137333 | My Magic Number - Lauer Remix - Edit | ['Daddy Squad', 'Lauer', 'Dita Von Teese'] | `2BRJrNoSPeKwVrrwWdxlkL` |
| 120.0 | 110243 | More Cowbell - Jimpster Remix | ['Bawrut', 'Jimpster'] | `2j1Q2bi7C9BWkO6y3GfSFJ` |
| 120.0 | 102658 | Indecis - Red Axes Remix | ['Khidja', 'Red Axes'] | `1iCJTG4WsLSJsCNvH7bZjj` |
| 120.0 | 88946 | Swoon - Lindstrøm & Prins Thomas Remix | ['The Chemical Brothers', 'Lindstrøm', 'Prins Thomas'] | `431UlCqwfi80f25Quook9x` |
| 120.0 | 78131 | Hocus Pocus | ['Iñigo Vontier', 'Simple Symmetry'] | `3hrZy6SPYdTOWUtbns0BCM` |
| 120.0 | 73849 | Der Abend Birgt Keine Ruh | ['WhoMadeWho', 'Perel'] | `1l32kez2302xH4qgnpBHpQ` |
| 120.0 | 70726 | Disco Star Machine - Freudenthal Remix | ['Daniel Monaco', 'Shubostar', 'Freudenthal'] | `0Qqu1bNG16iMqAOlnhIP33` |
| 120.0 | 67893 | The Return | ['San Proper'] | `2xJQEgB40BQBGnj6g82O34` |
| 120.0 | 59509 | Chasing Bliss | ['Jesse Kendal'] | `4qKMpKiVp4dnpkQKThNMjE` |
| 120.0 | 44905 | Margit Mono | ['Ichisan'] | `2bZkxZmGzVVbuXLf7AY0HA` |
| 120.0 | 42670 | Funeral of Past Affections | ['Simple Symmetry'] | `5cOPfMLSvC8zs3N4ownE7E` |
| 120.0 | 33114 | Wipe the Shame - Red Axes Remix | ['Autarkic', 'Xen', 'Red Axes'] | `72eFN2z7rH3mXg1iZg3pRr` |
| 120.0 | 31250 | Manctalo Beach - Original | ['Ruf Dug'] | `7b7vdThKeCKIzOUGAQNGkb` |
| 120.0 | 18247 | Jugoton | ['Ichisan'] | `3VCJQGR8Tpx1jaIkTUrFeo` |
| 120.0 | 18157 | Lament (Fortunate Isolation) | ['Borusiade'] | `7jfe61EDBgNHmm8Qjh8eaC` |
| 120.0 | 11502 | Myths Still Exist - Omri. Remix | ['Moscoman', 'OMRI.', 'Niki Kini'] | `0pC6O2MDab5wkMuhHTkTZn` |
| 120.0 | 8832 | You Can Not Vote For Yourself | ['Roe Deers'] | `3sg1JAC9W5D3pjkONr8waF` |
| 120.0 | 6144 | Berliner Heartbeat | ['Tempelhof'] | `4RblQKaV7RBo6IyewmYxbb` |
| 120.0 | 3314 | Late Night | ['Brioski'] | `67G0gO7Qq3rBozRCaqdi2E` |
| 121.0 | 75746 | Breathe - Moscoman Remix | ['Télépopmusik', 'Moscoman'] | `2IZiPZx0QVvw9eRCn0HJQU` |
| 121.0 | 33814 | 1234 | ['Bawrut'] | `6QuUJdiUXulD2Toxd9Aygk` |
| 121.0 | 30069 | Sunday Morning | ['Brioski', 'Andrea Noce'] | `4yPMOdkgmWssuGKX5Q3ixJ` |
| 121.0 | ? | Dribbling Disco - Brioski Bonus Beat | ['Guxi', 'Brioski'] | `3KfgxQEFyVDsKn7RiSHSCK` |
| 122.0 | 259411 | Hue | ['Red Axes', 'Music Acadamy Students'] | `7McdYczkJu76zhnphGgcWh` |
| 122.0 | 197057 | Near - Far | ['Jesse Kendal'] | `2uKOMeWN5Eiy2MdPl4hbNw` |
| 122.0 | 186392 | Esc - Prins Thomas Diskomiks | ['Lauer', 'Prins Thomas'] | `5Se07Pvjv6wy51S50HjEXV` |
| 122.0 | 161208 | Ella | ['Theus Mago', 'Doog'] | `1e2YCZu41b6z9dhkul7iO8` |
| 122.0 | 142366 | Jingo | ['Theus Mago'] | `5dFacG3guLAgW8rQAHqDCj` |
| 122.0 | 142158 | Inkel Jet 880 | ['Lauer'] | `0zEYlOFB50kDHnCBKo5Miv` |
| 122.0 | 117434 | Labyrinth - Club Mix | ['Tuff City Kids', 'Gerd Janson', 'Lauer', 'Annie'] | `2yAvXEwpz2p5nqk4sPla0l` |
| 122.0 | 105103 | Pastaga | ['Kendal', 'David Carretta'] | `4McLhjrJGp6ZiaTa6V8mhY` |
| 122.0 | 102728 | Pronto Arpeggio | ['Bawrut'] | `1gvl8nI6ZxkKmXOPM3D4Kq` |
| 122.0 | 92838 | Paola | ['Captain Mustache'] | `3k5NaojXJm1uTKeirRrojd` |
| 122.0 | 8857 | The Choice - Bawrut Remix | ["Catz 'n Dogz", 'Bawrut'] | `7vnK1xv1hthlKm87lncZPi` |
| 122.0 | ? | Blue Pyramid - Khidja Remix | ['Virginia', 'Khidja'] | `5Er8DmRDcFi6XmqELWqBIA` |
| 122.8 | ? | Tabu - Ruf Dugs Extended Caribbean Dub | ['Bianca', 'Ruf Dug'] | `5xczTisgLCtc0zDSXcSJcz` |
| 123.0 | 303666 | Trainmann - Tensnake Franceman Mix | ['Lauer', 'Tensnake'] | `0HpHGti6doPOUBz66MAduf` |
| 123.0 | 255450 | In My Head | ['Nico Morano', 'Mewhy'] | `2yJEXuseBBFIJ8f1yVdfjP` |
| 123.0 | 236392 | Maya | ['Nico Morano', 'Mewhy'] | `7caycKUiLznuxYK1C9Wxd6` |
| 123.0 | 118008 | Rave Dave | ['Theus Mago'] | `6IYfyvu6GZYvR4QE2tL3Ax` |
| 123.0 | 50201 | Revenge (Saw Edit) - Reeperbahn Festival Collide | ['Dina Summer', 'Kalipo', 'Local Suicide'] | `4UbAvsLhdDLAu80Am38d68` |
| 123.0 | 37731 | Beesle & the Beauty | ['Martinesque', 'San Proper'] | `1mvAVOXuZhsEJwHtP4hKST` |
| 123.0 | 25283 | Back and Again | ['Moscoman'] | `3jueNuJqlrpCGxgxljcSAi` |
| 123.0 | 11805 | Villa Angiolina | ['Ichisan'] | `1d1naT7imoW7PmxUYEnHVy` |
| 123.0 | 2485 | You Dust - (Roe Deers Remix) | ['Kimshies', 'Roe Deers'] | `0Sjmun62cRU8T1numCCykp` |
| 123.0 | 967 | Tobacco Smile | ['Autarkic'] | `4AhaUgjbXZZG7WX4Ls9c2i` |
| 123.0 | ? | Czars In My Eyes - Prins Thomas Diskomiks | ['Simple Symmetry', 'Lord Fascinator', 'Prins Thomas'] | `1bDOHOtdtJGdQsZA4D2Cns` |
| 123.0 | ? | Czars In My Eyes - Prins Thomas Diskomiks | ['Simple Symmetry', 'Lord Fascinator', 'Prins Thomas'] | `5PTMAptqXG8f4O8TTHSpl6` |

## Output contract
Write this JSON to `plans/sun2-body2-20261103.json` and print nothing else:
```json
{
  "lane": "Sun",
  "playlist_id": "67XUka6BK834WAu2LwWxMM",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```