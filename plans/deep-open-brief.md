# Design brief — Deep

Lane file: `plans/deep2-open-20261103.json`
Playlist id: `4Wa8OJMKtLtdZV28nP9ir2`
Target length: **2 tracks**
Working BPM window: 119.0–119.9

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
This is **the open** — the bottom of the range, the first thing he hears. It has to establish the lane in ten seconds and still be worth hearing on the tenth listen.

### Joining the neighbours
- The next block starts at **120 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 0 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

Reserved by other blocks (do not use): artbat, baltra, dj seinfeld, dennis quin, harrison bdp, jan blomqvist, marsh, mewhy, nico morano, rodriguez jr., vitess, volen sentir, whomadewho, harrison bdp, dennis quin, vitess, luuk van dijk, cinthie, kolter.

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

## Output contract
Write this JSON to `plans/deep2-open-20261103.json` and print nothing else:
```json
{
  "lane": "Deep",
  "playlist_id": "4Wa8OJMKtLtdZV28nP9ir2",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```