# Design brief — Haze

Lane file: `plans/haze-open-20261103.json`
Playlist id: `5Da14GhMSe8MEtyzEUM9ul`
Target length: **3 tracks**
Working BPM window: 100.0–113.5

## What this lane is
woozy, vocal-fragment electronica. Winners have a voice or a melodic/string hook over the fog; hookless dub loses him (Loidis x2, Khotin). It is the one lane he finishes at full length.

## What is in it right now (with measured tempo)
-  118.8 — One More Rush — Baril  `6NLD3MEG76JQTXZXdmewgI`
-  122.0 — Every Day the Sun Comes Up — DJ Counselling  `6IgxlOpJ1o16NqJtNQwAUo`
-  124.0 — Everybody — DJ Counselling  `6o1BLNPAcJNiCLJVLRqGrN`
-  124.0 — FS Melody — Jeigo  `5OVVWBjDB3TPhLyt44A37k`
-  125.0 — consent — Brainwaltzera  `1VxVCIYbC1qA2GFLTqLks9`
-  125.0 — Idle Away — Tropics  `1mfN4vj2zOSpfx4TiPDT0X`
-  126.0 — tracing Rays [reality glo] — Brainwaltzera  `4YTXY7Ze4njWYH4nDutz4q`
-  126.0 — The Party that Never Ends — Headache  `2dKZPlqXJ8Y4I1yfnDyCbY`
-  128.0 — String Game — Aleksandir, Leyla  `0J5Ug7LvA0yjInnuDaeAjN`
-  128.0 — Inhale, Exhale — Roza Terenzi, D. Tiffany, Tapestry Of Sound  `5CNc6PhdEmUw46Bc01hCev`
-  130.0 — So Sweet (Spriitzz Remix) - Club Mix — Regularfantasy, Spriitzz  `1L42KSPM9ca2IQF6pKLMx3`
-  130.0 — Hot Gossip — Regularfantasy  `0nLFQcS7W3DDTUbd3hPBbX`

## Your block
This is **the open** — the bottom of the range, the first thing he hears. It has to establish the lane in ten seconds and still be worth hearing on the tenth listen.

### Joining the neighbours
- The next block starts at **113 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 20 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.

## What he actually played (most recent first — this is the evidence)

- 2026-11-03T12:27 — **Mirror Phase** — efdemin  [Room]
- 2026-11-03T12:14 — **Lower Wacker Drive** — DVS1  [Room]
- 2026-11-03T07:55 — **None** — None  
- 2026-11-03T07:48 — **Sinkhole** — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  [Broken]
- 2026-11-02T20:41 — **None** — None  
- 2026-11-02T20:30 — **Dog Is Calling You** — Moderna, Theus Mago  [Sun]
- 2026-11-02T20:23 — **Sinkhole** — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  [Broken]
- 2026-11-02T20:17 — **Porcupine** — ['Objekt']  
- 2026-11-02T20:14 — **We Are Not Nothing** — ['Jeigo']  
- 2026-11-02T20:11 — **Illumination** — ['Pugilist']  
- 2026-11-02T20:07 — **I.Y.E.F.U** — ['Jeigo']  
- 2026-11-02T20:02 — **Modularity** — ['Cignol']  
- 2026-11-02T19:56 — **Future State** — ['Cignol']  
- 2026-11-02T19:30 — **Da Fonk (feat. Joni) - Cinthie Remix** — ['Mochakk', 'CINTHIE', 'Joni']  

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
- ['CINTHIE'] (3 plays)
- efdemin (2 plays)
- ['Sames'] (2 plays)
- ['Rodriguez Jr.'] (2 plays)
- ['Mochakk', 'CINTHIE', 'Joni'] (2 plays)
- ['Jeigo'] (2 plays)
- ['DJ Seinfeld', 'Mona Yim'] (2 plays)

## The candidate pool (never served, measured tempo)

| bpm | track | artist | id |
|---|---|---|---|
| 100.0 | It Should Be (Free) | ['Huerco S.', 'Perko', 'Fergus Jones'] | `2pmesl0JcIE7L68lLKBt9u` |
| 100.0 | Take Ur Time | ['Baril'] | `6kYfkZMRWI6t0dvfHilSv3` |
| 100.0 | That Thing with the Rabbit | ['Headache'] | `3omdHDf6LTJVnHDUKS9kN7` |
| 101.1 | Stock | ['Palmbomen'] | `7vohiPrLvuuLdgRhvhcgqZ` |
| 102.5 | A Sea Of Love | ['Huerco S.'] | `7feFMZxaNV6km5QZAXYyv0` |
| 103.6 | Cmd Ctrl - Brainwaltzera Remix | ['Principles Of Geometry', 'Brainwaltzera'] | `68CbLa7gvYP7ztw2dLynUT` |
| 105.8 | Lavender (NF) | ['Ulla', 'U.e.'] | `6U28Mj52aUji7b88Qt553j` |
| 107.0 | Kelly Watch the Stars - Vegyn Remix | ['Air', 'Vegyn'] | `65HglZ8oT5RoiXit0sweZP` |
| 107.0 | Tímbrame | ['DJ Python'] | `6iGX3yzHJXRnUOf1O4k37o` |
| 108.0 | Pure Tibet | ['Palmbomen II'] | `4fjIgwChGPXIm6UasXTa1X` |
| 108.0 | Truffles Sprinkles | ['Salamanda'] | `6IcvrVg1YFoLGH6mcuZtZL` |
| 109.0 | Nintendo Pantera | ['Betonkust', 'Palmbomen II'] | `3WSeUvMMJ0ZvNg6dhKsUUV` |
| 109.6 | Latautii | ['Huerco S.'] | `2KgxlEJHOQUk3WlqBpj0HJ` |
| 110.0 | Eyes (take two) | ['Baril'] | `3OhWolTMOUVGmshjDgVSDh` |
| 110.0 | Lost In London | ['The Shoes', 'Petite Noir'] | `40v6yqYFGdN2BWveonhtQz` |
| 110.0 | Mockingbird | ['Salamanda'] | `6BNPuxL7wzw6QZSBNGtwsD` |
| 112.0 | Sinews | ['Gi Gi', 'Hysterical Love Project'] | `6fgvI0RZ3fcFJoxrorcImD` |
| 112.1 | Sexy Boy - Vegyn Remix | ['Air', 'Vegyn'] | `4LtgB8Rg2PJXqNuRs97rXl` |
| 112.4 | Heaven - DJ Lostboi Edit | ['CFCF', 'DJ Lostboi'] | `1blx9Z3jg2tGiRDtC3rcqS` |
| 113.0 | In Trance | ['Palmbomen II'] | `45BbvAVQz4ArP31cEvRmsP` |

## Output contract
Write this JSON to `plans/haze-open-20261103.json` and print nothing else:
```json
{
  "lane": "Haze",
  "playlist_id": "5Da14GhMSe8MEtyzEUM9ul",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```