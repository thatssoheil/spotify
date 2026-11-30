# Design brief — Deep

Lane file: `/home/thatssoheil/.hermes/spotify/plans/deep-20261116.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **10 tracks**
Working BPM window: 117.0–130.0

## What this lane is
warm melodic house, but the standard is quiet luxury rather than hooks: mid-band energy instead of the top, low valence, murmurs and spoken fragments instead of toplines, long arrangements, nothing that sings along. Two recorded rejections are the strip-club vocal (Cinthie - Just Us; Luuk van Dijk / Kolter - Good 4 U) - treat bright diva vocals as a hard negative. Popularity is not a virtue here. Reference names: Marino Canal, Rodriguez Jr., Fantastic Man, Baltra, Harrison BDP, Roy Rosenfeld. Gate 0.45 valence, design to median <= 0.30 (the live <= 0.31 set ran #9/#8/#6/#6; the previous set stopped exactly at a 0.52-0.63 vocal block). 118-127 only - above 127 the pool is tech-house. No vocal-led records: a topline singer in the credit (feat., remix of a vocal single) is out by name even when valence passes. Sessions never pass #9 - 10 tracks.

## What is in it right now (measured tempo, reach)
-  120.0 BPM · pop  250060 — Around One — Petar Dundov  `4CkuYeUgX6NdJKe8j4327i`
-  120.0 BPM · pop  104120 — Tarantism — Retza, YokoO  `58zYpJ1sE0nuSZgtwRjRTa`
-  121.0 BPM · pop   81273 — After Dark — Hraach  `2ROhi2EHKwlBcHWyylPJa4`
-  121.0 BPM · pop  213037 — Pachamama — YokoO, Retza  `6dQqBZrWOzrQtTENStfHrH`
-  122.0 BPM · pop   87353 — Menq - Nick Warren & Nicolas Rada Remix — Hraach, Armen Miran, Nick Warren, Nicolas Rada  `4uWFK5qbPLrwuoTZipEPmz`
-  123.0 BPM · pop  337817 — Better Than This — Bedouin, Iveta Mukuchyan  `12W6ykZdXtGPmNfgJzJmEP`
-  123.0 BPM · pop   81161 — Windspeak — Marino Canal  `5TzXZQrDCWsnDSfJYhqLTz`
-  124.0 BPM · pop  297137 — Luna — TWO LANES, Recondite  `4LLpiFfpE2N88GXETASspt`
-  124.0 BPM · pop  175941 — Love Is All You Need — Sasha, Henry Saiz  `2YgoqabVqFY4BhOBsBQ7zs`
-  126.0 BPM · pop  154410 — One Too Many Times — Nico Morano, Mewhy  `1oFjDjMtZCbcwmBrnD7PUg`

## Your block
Whole-lane design.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 80,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 28 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 4 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 126. **Honest maximum for this lane at the window rule: ~10 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 116-117 | 5 |
| 118-119 | 4 |
| 120-121 | 9 |
| 122-123 | 6 |
| 124-125 | 5 |
| 126-127 | 2 ⛔ |


5. **Register — the shape of the set, not just its steps.** **at least 8 of 10 records must sit in 0.35–0.65 energy** — this lane lives in the middle of the range, not at the top; the **median energy may not exceed 0.55**; at most **0 record(s) at 0.7+ energy**; a step may drop at most **0.1** energy (a sawtooth is not an arc); **no compilation or radio renderings** — "(Mixed)", "ABGT###" and friends are a festival edit of the record, not the record. A plan that misses any of these is rejected outright, so check your set against them before you write the file.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
1a. **Read the current lane before you write.** A current track he has played, praised or kept through several rebuilds outranks an unserved unknown for the same slot: it is the only evidence you have that this lane works on him, and dropping one retires it permanently.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.
6a. **Popularity is a quality signal, and he asked for it explicitly.** `pop` is Deezer's rank (0-1,000,000 streams-weighted, roughly comparable across tracks). Inside a tempo window, the most listened track that still fits the lane is usually the one worth his ears: sorted descending, aim for the top half of the window and never fill a slot from the bottom quartile. `?` means unscored — treat it as unproven, not as bad. A held track with plays always outranks a popular stranger.

## What he actually played (most recent first — this is the evidence)

**Read the position, not just the play.** He runs a set from the top, so positions 0-1 are heard by default and a play there is routine, not preference. A play past the halfway point, or a repeat anywhere, is the real signal. A tail track with no plays says nothing about taste — he simply did not get that far.

- 2026-11-16T13:25 — **Les Tendres Plaintes** — Jean-Philippe Rameau, Jiwon Choi  
- 2026-11-16T13:22 — **Les tendres plaintes** — Jean-Philippe Rameau, Víkingur Ólafsson  
- 2026-11-16T13:20 — **Pärt: Cantus in memoriam Benjamin Britten** — Arvo Pärt, Paavo Järvi, Estonian National Symphony Orchestra  
- 2026-11-16T13:10 — **Gymnopédie No. 1** — Erik Satie, Philippe Entremont  
- 2026-11-16T13:06 — **Menq - Nick Warren & Nicolas Rada Remix** — Hraach, Armen Miran, Nick Warren, Nicolas Rada  [Deep #4]
- 2026-11-16T12:39 — **Pachamama** — YokoO, Retza  [Deep #3]
- 2026-11-16T12:33 — **Pachamama** — YokoO, Retza  [Deep #3]
- 2026-11-16T12:26 — **After Dark** — Hraach  [Deep #2]
- 2026-11-16T12:24 — **After Dark** — Hraach  [Deep #2]
- 2026-11-16T12:16 — **Tarantism** — Retza, YokoO  [Deep #1] — top of set, routine
- 2026-11-16T11:45 — **Aqua Worm Hole** — Drexciya  [Broken #8] — deep play, strong signal
- 2026-11-16T11:41 — **Still Flowing Water** — Pangaea  [Broken #7] — deep play, strong signal
- 2026-11-16T11:36 — **Yew Got 2 B Yew** — Radioactive Man  [Broken #6] — deep play, strong signal
- 2026-11-16T11:31 — **You & I** — Pangaea  [Broken #5]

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
- ['Nico Morano', 'Mewhy'] (15 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- ['Drexciya'] (12 plays)
- Erik Satie, Philippe Entremont (10 plays)
- ['RÜFÜS DU SOL'] (9 plays)
- Arvo Pärt, Staatsorchester Stuttgart, Dennis Russell Davies (9 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| 117.0 | 148034 | Lockdown | ['Baril'] | `4lqiX5e9QW0W5F5c5X8oEV` |
| 118.0 | 249279 | Hologram | ['Bedouin'] | `1KhiXD8SDMXTdjaFZpYj6x` |
| 118.0 | 197331 | Walk Away | ['Bedouin'] | `783kXN9tusrzVvfxK0rUjq` |
| 118.0 | ? | Rabbit Hole - Beatless Intro & Stripped Out Edit | ['YokoO', 'Seabourne'] | `4zNacwPzDKNP8X8JEHYdeQ` |
| 120.0 | 352780 | 9 Days | ['Julia Church', 'Nils Hoffmann'] | `32fdWZrgtAX2VRqCGkIuaF` |
| 120.0 | 340556 | Second Sun | ['Ben Böhmer', 'Nils Hoffmann'] | `1hchcXyOsDcLOM6AA0nFsx` |
| 120.0 | 183980 | Distant Shores | ['Petar Dundov'] | `1ict89NEwXPIoyNqbKTaGq` |
| 120.0 | 87896 | Rave Flute | ['Henry Saiz'] | `4A4Q7oe9jOpRdXM8dTqBxh` |
| 120.0 | ? | Put All Your Faith In Me - Tensnake Remix | ['Tensnake', 'Henrik Schwarz', 'Richard Judge'] | `4x0JmMnNWwdF01latFGxJe` |
| 121.0 | 394226 | Moments - Ben Böhmer & Nils Hoffmann Remix | ['Kidnap', 'Ben Böhmer', 'Nils Hoffmann', 'Leo Stannard'] | `4F6dlpCLyi8jWWFEjdxCQ0` |
| 121.0 | 230631 | Buteo | ['Recondite'] | `2j9LkYpcExkrmmfHKzVOGy` |
| 121.0 | 202922 | Felicity | ['Recondite'] | `18jBaFUwyhKymDDDVHX6l6` |
| 121.0 | 117027 | Nana | ['Roy Rosenfeld'] | `6mL7QPwNJg6INkpY0ksRcM` |
| 121.0 | 111091 | Kiczo | ['Recondite'] | `4Dl3Q7oz5wfIq0hdYT37LE` |
| 122.0 | 420532 | At The End | ['Viken Arman'] | `6Mx1BuRjrYZeKqEDkEG6wX` |
| 122.0 | ? | Reignite the Flame | ['YokoO', 'Kate Austin'] | `2PzFQiWv8YuqX19x5y42Qa` |
| 122.0 | ? | Nefelibata feat. Seabourne - Original Mix | ['YokoO'] | `1XwJ8SJsPl4KNtkEOOaDg8` |
| 123.0 | 361939 | Levo - (Club Edit) | ['Recondite', 'Recondite'] | `1oRWajDDMOomxjqyCEL4u1` |
| 124.0 | 320640 | In Spite Of Everything | ['Henrik Schwarz', 'Bugge Wesseltoft'] | `6pJ7aIum1zU5MsrC5GI0JK` |
| 124.0 | 235457 | Lonely Raver | ['Viken Arman'] | `7cmnxZinUFs7jyjdHh9vY8` |
| 124.0 | ? | Loving You Like Always - Sainte Vie Remix | ['Tricky', 'NTO', 'Sainte Vie'] | `4wp5DGGbvBcalN7rq8Dn2d` |
| 125.0 | 297010 | Dance Machine | ['Stereoclip', 'Jim Henderson'] | `3CuZD2maWsyM00rBiTDNuW` |
| 125.0 | 139682 | Indigo Seat - Viken Arman Remix | ['Stavroz', 'Viken Arman'] | `0bOmdhkHHfYBiTjPaEexwR` |
| 125.0 | ? | Took My Time | ['Elif (TR)', 'Fur Coat'] | `0WbQgzTReXIT502IxQuPKJ` |
| 125.0 | ? | Hold Me Close - Extended | ['Elif (TR)', 'Fur Coat'] | `7dsYOamE8LqyssuheY8qrg` |
| 125.0 | ? | Hold Me Close | ['Elif (TR)', 'Fur Coat'] | `3VHBZMtsbyx8siEUQZjCn1` |
| 126.0 | 175362 | Cleric | ['Recondite'] | `4bGr8OqIy8bpi0Z670bH06` |
| 126.0 | ? | Romantic Schizophremic - Henrik Schwarz Remix | ['Henrik Schwarz', 'Das SPEZIAL'] | `6wq1rfTnR40WWwk9YmfLmN` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/deep-20261116.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```