# Design brief — Deep

Lane file: `plans/deep2-close-20261103.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **3 tracks**
Working BPM window: 126.0–131.0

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
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 57 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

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
| 126.0 | 152300 | No Worries - Dennis Quin Remix | ['Butch', 'Dennis Quin'] | `63G26wyRVzWcfCIUa8WUUM` |
| 126.0 | 141698 | Dark Water | ['Harrison BDP'] | `0XgdbsOPiGjAc5AaHG2LNO` |
| 126.0 | 123182 | Jorniel | ['Yotam Avni'] | `2QBMxByChhXHhlzFLz58Ys` |
| 126.0 | 112013 | Perspective | ['Harrison BDP'] | `01VCUpI3pgLJXDabXHUlyG` |
| 126.0 | 105774 | Midas Touch | ['Yotam Avni'] | `7bhp992MbLQU8QKxT4DXZy` |
| 126.0 | 100990 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.0 | 41562 | Talking Walls | ['Jaden Thompson', 'Seth Troxler'] | `1Xm8QHqfVdSu609ZoYWnsm` |
| 126.0 | 31911 | Skettino | ['Black Spuma', 'Lauer', 'Fabrizio Mammarella'] | `6pBQDTr19lqV8khGVAhlW8` |
| 126.0 | 28582 | Biscotti | ['Bawrut'] | `3MDkTioCBBmLXjQsbATP5x` |
| 126.0 | 18307 | Acid Martin | ['Fantastic Man'] | `6zX0Ygvwt90u2mnQHvC0e6` |
| 127.0 | 264581 | Closer | ['Jaden Thompson'] | `2vLfpC66OKHOZMJyCwURIv` |
| 127.0 | 250627 | Mellifluous | ['CINTHIE'] | `5sNURUpXbljEAEcbfeOPin` |
| 127.0 | 179864 | Heat - Hot Since 82 Remix | ['Prunk', 'Hot Since 82'] | `1l6yZtbSONcATuswhd2Hcq` |
| 127.0 | 111263 | Sweet Dreams | ['Harrison BDP'] | `5smcBVcUk7KKEnCqFPmhZd` |
| 127.0 | 109484 | Black Roses | ['Ferra Black'] | `5Qq296T9c4i4WvHhL48GbY` |
| 127.0 | 106140 | Invisible in the Dark | ['Harrison BDP'] | `2ijS9kMW7nnGvtUBZz4F7V` |
| 127.0 | 76946 | Saturated Thing - Edit | ['Dennis Quin'] | `1ezMWDCHwncefDXNtGOekS` |
| 128.0 | 950329 | Free Your Mind | ['Prospa', 'Cloonee', 'Sybil'] | `39hHUnYBmyMwprzRaPODCX` |
| 128.0 | 813793 | Good Girl | ['Cloonee', 'Prospa', 'Tristan Henry'] | `263Ecah3YA4hVZHxR2Ex9p` |
| 128.0 | 598999 | You Are In My System - Club Mix | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] | `63IgbFgnPSWCQWzyH3ipAs` |
| 128.0 | 598999 | You Are In My System | ['Kerri Chandler', 'Dennis Quin', 'Troy Denari'] | `3mFxa40cBrV52tHF9xJ740` |
| 128.0 | 361399 | Fine Night | ['Cloonee'] | `5BoA4ehsprvSzDBuFOPgdA` |
| 128.0 | 323136 | Seeing & Believing - Kolter Remix | ['CHRIS STASSY', 'Kolter'] | `5ofPzkJ57L6IWXPmnb4f0C` |
| 128.0 | 291805 | Heat | ['Prunk'] | `1Q09LzROZCdwuPtvtKGd0f` |
| 128.0 | 290628 | Midnight Train | ['Ferra Black', 'Warren Blake'] | `5Pjzz6xQTDpKzj68jK9E4M` |
| 128.0 | 245401 | Treat You Right | ['Dennis Quin', 'Cheshy'] | `5CbzOUi8hm8UTQoG6kYmtp` |
| 128.0 | 219576 | Parallax | ['Harrison BDP'] | `0K60r7QmZ0eHcVzGQxlcGz` |
| 128.0 | 207385 | Eternal Space | ['Harrison BDP'] | `5Zemvx9rfDrJG6FMyOIrKR` |
| 128.0 | 191903 | Soulseeker - Edit | ['M-High'] | `2f6THNNAOmlYnJfNtvT2qO` |
| 128.0 | 191009 | Da Revolution | ['Luuk Van Dijk'] | `6W73mUJoTeNXvbVOSoZvs3` |
| 128.0 | 174830 | Hard Boiled | ['Harrison BDP'] | `2W54C4XvATBRGNSPn3pLew` |
| 128.0 | 174584 | Confusion Of Sound | ['Harrison BDP'] | `4Sr1jjiOepncJ81CpRHdIC` |
| 128.0 | 155850 | Vibra | ['Ferra Black'] | `2zDRd03uz04B7DQUhvWjQh` |
| 128.0 | 141321 | Still Doesn't Care | ['Luuk Van Dijk'] | `3nLbkW4eNtzU4an7VAbphe` |
| 128.0 | 137017 | The Flow | ['Harrison BDP'] | `6XEtddxACgaM3ykcvgoIAw` |
| 128.0 | 41426 | Closer (The Martinez Brothers & Jesse Calosso Remix) | ['Jaden Thompson', 'The Martinez Brothers', 'Jesse Calosso'] | `4hwLPsjnaqTvLAz7cEbFhA` |
| 129.0 | 226035 | Can't Get Enough! - Prunk Remix | ['Soulsearcher', 'Prunk'] | `2UZqXgfXXB6IwYcpd7U31W` |
| 129.0 | 222960 | Get My Luv | ['Luuk Van Dijk'] | `2IH0H4yalA3adrcOiniBJF` |
| 129.0 | 213176 | Everything | ['Luuk Van Dijk'] | `1BJyVpblYEmeYberEVmOWM` |
| 129.0 | 169485 | Only One | ['Jaden Thompson'] | `3y8UYe62ldlvxRgAFGovZq` |
| 129.0 | 51961 | Only One - Extended Version | ['Jaden Thompson'] | `3QxjsS5xzxcIYPLSNDCKfO` |
| 129.0 | 16958 | About Love - Jaden Thompson Remix | ['Roy Davis Jr.', 'Jaden Thompson'] | `3qIuaXyESsZTxEd1eDebqC` |
| 129.0 | 7669 | Triple X | ['Ammo Avenue'] | `0F0hsNmDMJ5yJ2ROj6Zp1W` |
| 129.0 | ? | Beyond Control | ['Fantastic Man'] | `3lfStsT7oIPpNC0oB7hM96` |
| 129.0 | ? | Beyond Control | ['Fantastic Man'] | `6WhTKGrJaMbTbEtQvU5yKR` |
| 129.7 | 37154 | I Don't Wanna Wait | ['Fantastic Man'] | `0US55p90OYTG9LOHv5f55v` |
| 130.0 | 419935 | Moth To A Flame | ['Jazzy', 'Luuk Van Dijk'] | `78EK9fx47IpXsp0wqtONjK` |
| 130.0 | 262219 | Dedication To House Music | ['Dennis Quin'] | `6kIhCX9g6lUgOvNheDYmk9` |
| 130.0 | 129532 | karma - Baltra Remix - Edit | ['Gab Ferreira', 'Baltra'] | `6Snjsnb9hRELIBLaVbOLsc` |
| 130.0 | 114775 | Nothing So Blue - Fantastic Man Remix | ['Occibel', 'Fantastic Man'] | `2UnK0jxU0Ccq9OYUdciTbf` |
| 130.0 | 114270 | Modern Bliss | ['Roza Terenzi', 'Ivy Barkakati'] | `0bQ6rz7W6OQGFCY1UelCq7` |
| 130.0 | 110452 | karma - Baltra Remix | ['Gab Ferreira', 'Baltra'] | `53pyqoTGHPNRzHSxb2Pckj` |
| 130.0 | 6924 | No Rules | ['Ale De Tuglie'] | `61kG2EmNUjtqE9gW8rpQFz` |
| 130.1 | 26605 | Vodka fragola (feat. Atipica) | ['3D', 'Atipica'] | `2f2iz5a5LuPlIFT2569Dcs` |
| 131.0 | 399633 | Blue Vision | ['Vitess'] | `6CuOPPm0CihFGZEGhme2y1` |
| 131.0 | 224847 | Runner | ['Vitess'] | `2pw4ovt1E5aTVXOyr8CJAz` |
| 131.0 | ? | Gondwana Dance | ['Fantastic Man'] | `53gmGNC4ntumOGXN5pq5DO` |

## Output contract
Write this JSON to `plans/deep2-close-20261103.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```