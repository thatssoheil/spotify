# Design brief — Deep

Lane file: `plans/deep2-body2-20261103.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **3 tracks**
Working BPM window: 123.0–127.9

## What this lane is
warm melodic house with real hooks. No diva or shouty toplines (two rejections: "strip clubby"). This is his most-loved electronic register: Marsh, RÜFÜS DU SOL, WhoMadeWho, Stereoclip, Nico Morano, Mewhy, Fahlberg sit in his liked canon next to Biesmans, Echonomist, Sames and Rodriguez Jr. Popular, well-loved records are preferred over obscure album cuts.

## What is in it right now (with measured tempo)
-  120.0 — A Different Frame — Echonomist, Alexandros Miaris  `0QiofYKq68YJFnwB7PLl9G`
-  121.0 — Secret Places — Echonomist, Avangart Tabldot, Alexandros Miaris  `48U6cp1sssGQCsi6ElhqVs`
-  122.0 — Beyond The Dance — Yotam Avni  `5nPDwVCHIUxOAyiEkQqzk4`
-  123.0 — Au Revoir Paris - Instrumental — Rodriguez Jr., Liset Alea, RJLA  `20TlBGsyKHFUg9mSKrFrS5`
-  124.0 — It Was What It Was — Yotam Avni  `2hn8ZeS4n8Ze8IbbtWOrwP`
-  125.0 — All That Remains — Harrison BDP  `6SWbKY7mrtDJnMq3yriudU`
-  127.0 — Pronto Arpeggio - KiNK Remix — Bawrut, Kink  `0MKY1CRH1QkS05cERt3qUJ`
-  127.0 — West Coast — Fantastic Man  `5X0UooIdk6SnYmqYT4VARD`
-  128.0 — Breathe Deep — Baltra  `19f9HfywJkfvFa9gaYg6XZ`

## Your block
Whole-lane design.

### Joining the neighbours
- The next block starts at **128 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 63 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

Reserved by other blocks (do not use): harrison bdp, dennis quin, vitess, luuk van dijk, cinthie, kolter.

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
| 123.0 | 303666 | Trainmann - Tensnake Franceman Mix | ['Lauer', 'Tensnake'] | `0HpHGti6doPOUBz66MAduf` |
| 123.0 | 236392 | Maya | ['Nico Morano', 'Mewhy'] | `7caycKUiLznuxYK1C9Wxd6` |
| 123.0 | 221658 | Au Revoir Paris | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `5pNQpkL9IkTIlXrdWKqsUz` |
| 123.0 | 209516 | Parfume - Dosem Remix - Edit | ['Eli & Fur', 'Dosem'] | `4nxAZSsAGMlVzsBXPHsB6t` |
| 123.0 | 199197 | Alchemist | ['Makebo', 'Volen Sentir'] | `3ZSINKOsHPDMp39Ttqqjee` |
| 123.0 | 184697 | The Biggest Heart | ['Roy Rosenfeld'] | `2dRjN943r7OheWoXZwPprz` |
| 123.0 | 176499 | Arrival | ['Volen Sentir'] | `5fyN2HN5aDGNmx5NIEo5di` |
| 123.0 | 175278 | All I Ever Wanted | ['Adriatique', 'Marino Canal'] | `73RyhUtQnXgHB0Ko51EniR` |
| 123.0 | 131131 | Something | ['Baril'] | `3O653RHGQsMRVRj6lXR7p7` |
| 123.0 | 103007 | Higher | ['Yulia Niko', 'Yotam Avni'] | `4CEzuwFBhVZrsyN9dlXpbO` |
| 123.0 | 102128 | Shine Tomorrow | ['Guy Mantzur', 'Khen'] | `06HktHQN7PpGJubx1F6yKJ` |
| 123.0 | 77583 | Fluminnese - Dub | ['Gorje Hewek', 'Lost Desert', 'Volen Sentir'] | `4rKjc7imRb8G7DWHuUcccH` |
| 123.0 | 76055 | Parfume - Dosem Remix | ['Eli & Fur', 'Dosem'] | `2WArrNYSGENpRw4jJXc5GH` |
| 123.0 | 39148 | Baby - Extended Mix | ['Baltra'] | `5ZpBbz1lZ8dYi7zO8PNsP6` |
| 124.0 | 283765 | I Get Deep - Roy Rosenfeld Remix | ['Roland Clark', 'Roy Rosenfeld'] | `55KvXcPg9HulcjlTbhVxRE` |
| 124.0 | 251533 | Lost In Mind - Volen Sentir Vision | ['Ben Böhmer', 'Malou', 'Volen Sentir'] | `75iPqrBdyUSziSBEXfSoPe` |
| 124.0 | 216550 | Hurricane | ['Sidney Charles'] | `1pY0xt2c2NCnkEYbuWQjUG` |
| 124.0 | 205585 | Home - Konstantin Sibold Remix | ['Adriatique', 'Marino Canal', 'Delhia De France', 'Konstantin Sibold'] | `1mhQoHvJl0BGS0P61alj5k` |
| 124.0 | 201371 | Welcome To The People - Baltra Remix | ['JADED', 'Baltra'] | `3QRji4m3jZKoJHHDfYEvFf` |
| 124.0 | 147136 | Next to Me - Adana Twins 'A Night At Revolver' Version | ['RÜFÜS DU SOL', 'Adana Twins'] | `5BXbxMsVG0q9cGs3OGSDeb` |
| 124.0 | 147136 | Next to Me - Adana Twins 'A Night At Revolver' Version | ['RÜFÜS DU SOL', 'Adana Twins'] | `46t35n9EPoBfbombVdXKFM` |
| 124.0 | 136342 | A Fire In The Sun | ['Marino Canal'] | `5ZV9CpFAbrsCOpXXFi4GMQ` |
| 124.0 | 114848 | Where Is Home - Matthias Meyer remix | ['Guy Mantzur', 'Khen', 'Matthias Meyer'] | `3u5Imfbf87QIaaNttacLpJ` |
| 124.0 | 76189 | Nighthawk - Dosem Remix | ['Mat.Joe', 'Dosem'] | `5AOuy4P24oD7quMlBswsGF` |
| 124.0 | 37474 | The Story Behind | ['Echonomist', 'OVEOUS'] | `4vGCn4GY1qhQFzREzW5mf3` |
| 124.0 | 27138 | Let's Play - Echonomist Remix | ['Argy', 'Echonomist'] | `0ZQi2tKUM38rX0JyOIHVkP` |
| 124.0 | 23479 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `7CiWEQNwE0h4RthPaTRgKO` |
| 124.0 | 23479 | Higher - Emanuel Satie Remix | ['Yulia Niko', 'Yotam Avni', 'Emanuel Satie'] | `4MXqIElBvN9K6GK1GXJ7yj` |
| 124.0 | 22086 | Wake Me - Bawrut Remix | ['Adam Ten', 'Bawrut'] | `58R1XQRTU1DlBdcsuAdkvx` |
| 124.4 | 78193 | Up in Smoke - Mixed | ['Roza Terenzi'] | `1AMqNME2qf34IkwqZLifou` |
| 124.9 | 319353 | Destination Lost | ['Jan Blomqvist', 'Rodriguez Jr.'] | `2YpD9Go9kzxCc325pgJTjM` |
| 125.0 | 480413 | Closer | ['ARTBAT', 'WhoMadeWho'] | `1rGnpPG0QHfqjDgM8cIf4A` |
| 125.0 | 317377 | Soñando Contigo - Kiko's Rework Of Yotam Avni Remix Edit | ['Kiko Navarro', 'Buika', 'Yotam Avni'] | `6FM7prTIgZCPVNAIfIaERA` |
| 125.0 | 278220 | Hypnotised | ['Tinlicker', 'Dosem'] | `3o5P6TF0Gop8MiuuuTtttl` |
| 125.0 | 196934 | Fade Away - Vocal | ['Baltra'] | `5KkRMv91vbi3rJ44HDpeih` |
| 125.0 | 143644 | Amplify | ['Rodriguez Jr.', 'Liset Alea', 'RJLA'] | `20wRcpmj9kluNADFm7X1r7` |
| 125.0 | 138953 | Destination Lost - Extended Mix | ['Jan Blomqvist', 'Rodriguez Jr.'] | `0v5PIy22vY76r9qUEVCEMc` |
| 125.0 | 100991 | Through The Walls - JT Donaldson Remix | ['Prunk', 'JT Donaldson'] | `5V2PsPsLlm57WZNY9PUtCv` |
| 125.0 | 65521 | Giro D'Italia - Johannes Albert Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7AGW2xJRpMKrQJ1t4ikzwx` |
| 125.0 | 53420 | Closer (Derrick Carter Remix) | ['Jaden Thompson', 'Derrick Carter'] | `4Y61q4pIGKqkpHgkNU5aAw` |
| 125.0 | 38217 | What Is Dance | ['Bawrut'] | `75hXHlMd4DrSS3XL3eS3dY` |
| 125.0 | 28750 | Just Another Day (feat. dOP & Greg Paulus) | ['Yotam Avni', 'dOP', 'Greg Paulus'] | `6uMHEPcwP1wKSucfD62grz` |
| 125.0 | 26345 | Giro D'Italia - Johannes Albert Extended Remix | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella', 'Johannes Albert'] | `7ed3BF50RHqXDCEGGbNdyx` |
| 125.0 | 19587 | Flash - Dosem Remix | ['My Friend', 'Dosem', 'Darla Jade'] | `1MVOC493IYDo0oUKelRCN2` |
| 125.0 | 16514 | Island Hopper (feat. Georg Levin) | ['Yotam Avni', 'Georg Levin'] | `0vBujj9O6f5ZYJbfWiqAoR` |
| 125.0 | 13749 | Regis is for Regisford | ['Yotam Avni'] | `71cwbIghqGfC88diqUYX0m` |
| 125.0 | 4041 | Simon - Bawrut Remix | ['Mishell', 'Bawrut'] | `5XlFHdMxeGEzODSfSHhqzv` |
| 125.0 | ? | Go Gangsta | ['Ale De Tuglie', 'VARX', 'DAYRO'] | `3FdqgbNEw2MUGesetge7L5` |
| 126.0 | 275964 | These Things Will Come To Be | ['DJ Seinfeld'] | `27cgqh0VRhVeM61ugTnorD` |
| 126.0 | 252023 | Keep It Simple | ['Prunk', 'Rona Ray'] | `5F8juskYm9VyRlQLXDaCqO` |
| 126.0 | 194103 | O'Neal | ['Baltra'] | `4sWJCVOn705QUBCDt81bPB` |
| 126.0 | 123182 | Jorniel | ['Yotam Avni'] | `2QBMxByChhXHhlzFLz58Ys` |
| 126.0 | 105774 | Midas Touch | ['Yotam Avni'] | `7bhp992MbLQU8QKxT4DXZy` |
| 126.0 | 103354 | True Romance (Maja Edit) | ['Bella Boo'] | `16a08DG2rAjlpaFoWqRPkd` |
| 126.0 | 100990 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.0 | 48270 | Diaspora | ['Fantastic Man'] | `2nWlv5eGarGPiZCoRcNJu5` |
| 126.0 | 41562 | Talking Walls | ['Jaden Thompson', 'Seth Troxler'] | `1Xm8QHqfVdSu609ZoYWnsm` |
| 126.0 | 31911 | Skettino | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella'] | `6pBQDTr19lqV8khGVAhlW8` |
| 126.0 | 28582 | Biscotti | ['Bawrut'] | `3MDkTioCBBmLXjQsbATP5x` |
| 126.0 | 18307 | Acid Martin | ['Fantastic Man'] | `6zX0Ygvwt90u2mnQHvC0e6` |
| 127.0 | 264581 | Closer | ['Jaden Thompson'] | `2vLfpC66OKHOZMJyCwURIv` |
| 127.0 | 179864 | Heat - Hot Since 82 Remix | ['Prunk', 'Hot Since 82'] | `1l6yZtbSONcATuswhd2Hcq` |
| 127.0 | 109484 | Black Roses | ['Ferra Black'] | `5Qq296T9c4i4WvHhL48GbY` |

## Output contract
Write this JSON to `plans/deep2-body2-20261103.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```