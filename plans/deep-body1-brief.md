# Design brief — Deep

Lane file: `plans/deep2-body1-20261103.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **3 tracks**
Working BPM window: 120.0–124.6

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
- The next block starts at **124.9 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 74 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

Reserved by other blocks (do not use): artbat, dj seinfeld, dennis quin, harrison bdp, jan blomqvist, rodriguez jr., vitess, whomadewho, harrison bdp, dennis quin, vitess, luuk van dijk, cinthie, kolter.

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
| 120.0 | 623218 | Spanish Guitar | ['Toni Braxton'] | `1ieouFxB2A3JjKEt1OoEiB` |
| 120.0 | 579725 | Juno Love | ['Nico Morano', 'Mewhy'] | `3FLkS2oPHsvaQUBRCU7pFc` |
| 120.0 | 440777 | Out of Touch - Avangart Tabldot Remix | ['Daryl Hall & John Oates', 'Avangart Tabldot'] | `7kLcweCtDiEDN52QEEAmrw` |
| 120.0 | 301130 | 100 Miles | ['Nico Morano', 'Mewhy'] | `5IqNCdyxhuwpgdwSoN6xEx` |
| 120.0 | 220201 | The World Retreats - Marino Canal Remix | ["David O'Dowda", 'Marino Canal'] | `5dyVrDue2N9ArxW34JyeO4` |
| 120.0 | 196414 | Kala | ['Roy Rosenfeld'] | `3g1jQEYJMHrJO9MWc6EBj9` |
| 120.0 | 176698 | Chaleur, Pt. 2 | ['Sames'] | `5iFW2iWkRnjwfGtJlCB8P5` |
| 120.0 | 166204 | Ciquita - Ransom Note Edit | ['Bawrut'] | `1KPGvULUdEJyuVNrsm7Izg` |
| 120.0 | 153109 | Moongazer | ['Guy Mantzur', 'Tamir Regev'] | `12PI7eWdw4fQAOY1sHixL5` |
| 120.0 | 114991 | Flores - Meera (NO) Remix | ['Emanuel Satie', 'Maga', 'meera'] | `7hJdfNjNHfzXMEmO5PIObo` |
| 120.0 | 89212 | Reach | ['Marino Canal', "David O'Dowda"] | `2jcUY91lEoh1eYA2jDGJw4` |
| 120.0 | 32386 | Adama - Scott Nice Remix | ['The Dogon Lights', 'Scott Nice'] | `3fi46QkSeBWrl0l3Ie7efF` |
| 120.0 | ? | Home | ['Adriatique', 'Marino Canal', 'Delhia De France'] | `6jYXP1jrYIHkEYglFgeL2Q` |
| 120.1 | 123293 | Utopioid | ['Fantastic Man'] | `3xtJiTwghSqFSWqcenrth8` |
| 120.5 | 110807 | False Consciousness - Mixed | ['Fantastic Man'] | `0T3sO67401wX8LCvykGrBk` |
| 121.0 | 304208 | Panko Day | ['Sébastien Léger', 'Roy Rosenfeld'] | `7uTnU6npz09UgqCYA29bnK` |
| 121.0 | 117027 | Nana | ['Roy Rosenfeld'] | `6mL7QPwNJg6INkpY0ksRcM` |
| 121.0 | 33814 | 1234 | ['Bawrut'] | `6QuUJdiUXulD2Toxd9Aygk` |
| 121.9 | 247178 | Children With No Name | ['Khen', 'Guy Mantzur', 'Kamila'] | `4otX54r0wgQTPMn2k1ayjK` |
| 121.9 | 110793 | Epika | ['Guy Mantzur', 'Roy Rosenfeld'] | `415Nm7jpf92f7sUm0xhUE8` |
| 122.0 | 419461 | Never Let Go (Of Me) | ['Baltra'] | `2IxPD80hhWrq9mwYYW8ge7` |
| 122.0 | 345109 | I Don't Wanna Leave - Innellea Remix | ['RÜFÜS DU SOL', 'Innellea'] | `5TKl0PjZyqUFocUWR3rQ7v` |
| 122.0 | 199851 | The Great Escape | ['Volen Sentir'] | `6W9ZPdsIzcJnex6HQxxmaQ` |
| 122.0 | 188094 | Honey | ['Roy Rosenfeld'] | `1jeNPMgQ8aC48PA5edZYTV` |
| 122.0 | 186392 | Esc - Prins Thomas Diskomiks | ['Lauer', 'Prins Thomas'] | `5Se07Pvjv6wy51S50HjEXV` |
| 122.0 | 151422 | Neunivai | ['Volen Sentir'] | `7HStZcjzsLpTX3U0uLdVzb` |
| 122.0 | 142158 | Inkel Jet 880 | ['Lauer'] | `0zEYlOFB50kDHnCBKo5Miv` |
| 122.0 | 142152 | Dreamt of Tomorrow | ['Marino Canal'] | `3z0t1g7utTn732hVEBgOoT` |
| 122.0 | 117434 | Labyrinth - Club Mix | ['Tuff City Kids', 'Gerd Janson', 'Lauer', 'Annie'] | `2yAvXEwpz2p5nqk4sPla0l` |
| 122.0 | 116203 | Nothing Lasts | ['Guy Mantzur', 'Khen'] | `26a6ECnX9wEaLgHoUFdfWe` |
| 122.0 | 102728 | Pronto Arpeggio | ['Bawrut'] | `1gvl8nI6ZxkKmXOPM3D4Kq` |
| 122.0 | 95458 | Tears Drop | ['Baltra'] | `7eCimJGL6bdTonzItE9xLQ` |
| 122.0 | 90119 | Youth | ['Baril'] | `7A9hbRAiHFC74aZLjZYIio` |
| 122.0 | 72361 | I'll Take That Back | ['Avangart Tabldot', 'Yet More'] | `38CcKXqgvCECLdfpbyHOHW` |
| 122.0 | 41855 | My Golden Cage - Kasper Koman 4AM remix | ['Guy Mantzur', 'Khen', 'Kasper Koman'] | `0QlJMVYmzrsmQoFckmDfjM` |
| 122.0 | 8857 | The Choice - Bawrut Remix | ["Catz 'n Dogz", 'Bawrut'] | `7vnK1xv1hthlKm87lncZPi` |
| 123.0 | 303666 | Trainmann - Tensnake Franceman Mix | ['Lauer', 'Tensnake'] | `0HpHGti6doPOUBz66MAduf` |
| 123.0 | 255450 | In My Head | ['Nico Morano', 'Mewhy'] | `2yJEXuseBBFIJ8f1yVdfjP` |
| 123.0 | 245157 | Ascension | ['Marsh', 'Volen Sentir'] | `6Gi53jMV1JLVFYOS2iywxA` |
| 123.0 | 236392 | Maya | ['Nico Morano', 'Mewhy'] | `7caycKUiLznuxYK1C9Wxd6` |
| 123.0 | 209516 | Parfume - Dosem Remix - Edit | ['Eli & Fur', 'Dosem'] | `4nxAZSsAGMlVzsBXPHsB6t` |
| 123.0 | 199197 | Alchemist | ['Makebo', 'Volen Sentir'] | `3ZSINKOsHPDMp39Ttqqjee` |
| 123.0 | 184697 | The Biggest Heart | ['Roy Rosenfeld'] | `2dRjN943r7OheWoXZwPprz` |
| 123.0 | 177683 | Accordia | ['Adriatique', 'Marino Canal'] | `19pZBVcKIpZe6DqpzTEPCM` |
| 123.0 | 176499 | Arrival | ['Volen Sentir'] | `5fyN2HN5aDGNmx5NIEo5di` |
| 123.0 | 175278 | All I Ever Wanted | ['Adriatique', 'Marino Canal'] | `73RyhUtQnXgHB0Ko51EniR` |
| 123.0 | 149118 | Cyclops - Volen Sentir & Izhevski Remix | ['Mathew Jonson', 'Quenum', 'Izhevski', 'Volen Sentir'] | `1KtsAL8BVJ29IN8CuSecxx` |
| 123.0 | 131131 | Something | ['Baril'] | `3O653RHGQsMRVRj6lXR7p7` |
| 123.0 | 106430 | Unfold | ['Marino Canal'] | `2ceAES8GVnawE9qylOXKsT` |
| 123.0 | 103007 | Higher | ['Yulia Niko', 'Yotam Avni'] | `4CEzuwFBhVZrsyN9dlXpbO` |
| 123.0 | 102128 | Shine Tomorrow | ['Guy Mantzur', 'Khen'] | `06HktHQN7PpGJubx1F6yKJ` |
| 123.0 | 81161 | Windspeak | ['Marino Canal'] | `5TzXZQrDCWsnDSfJYhqLTz` |
| 123.0 | 77583 | Fluminnese - Dub | ['Gorje Hewek', 'Lost Desert', 'Volen Sentir'] | `4rKjc7imRb8G7DWHuUcccH` |
| 123.0 | 76055 | Parfume - Dosem Remix | ['Eli & Fur', 'Dosem'] | `2WArrNYSGENpRw4jJXc5GH` |
| 123.0 | 62174 | Eternal Summer | ['Dosem'] | `7HIh7LJudJn8Jidbo7vtrW` |
| 123.0 | 55096 | Libra v9B | ['Baltra'] | `0KOgmHoxljZpdq9iTRXRBM` |
| 123.0 | 50201 | Revenge (Saw Edit) - Reeperbahn Festival Collide | ['Dina Summer', 'Kalipo', 'Local Suicide'] | `4UbAvsLhdDLAu80Am38d68` |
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

## Output contract
Write this JSON to `plans/deep2-body1-20261103.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```