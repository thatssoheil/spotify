# Design brief — Haze

Lane file: `plans/haze-body2-20261103.json`
Playlist id: `5Da14GhMSe8MEtyzEUM9ul`
Target length: **3 tracks**
Working BPM window: 120.0–126.5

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
Whole-lane design.

### Joining the neighbours
- The previous block ends at **120 BPM**. Your first track must be within 2.5 of it.
- The next block starts at **126 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 35 candidates. Headroom needed: 2.5x the slots.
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
| 120.0 | Aforgeti - Euro Mix | ['Terekke'] | `4inUE268cRyaWMeZHmSP2b` |
| 120.0 | Blurry (feat. Sampa the Great) | ['Petite Noir', 'Sampa the Great'] | `5Kc6PlCqX0arVgoku6lwtO` |
| 120.0 | Boy I Can Dance | ['Palmbomen II', 'Kid From Amazon'] | `75e1AXNbdxy1VAbmrgq7Jd` |
| 120.0 | By My Side | ['Jeigo'] | `2gLmSpDCMMVcYbt6GmodFH` |
| 120.0 | Come Here, Let's Commune | ['Octo Octa'] | `3l6ox5Gh2JJFCLezqS1llQ` |
| 120.0 | Leo/ Mirjam | ['Betonkust', 'Palmbomen II'] | `5Evpc3sUQSvOda9tnK5CYE` |
| 120.1 | Iińzhiid | ['Huerco S.'] | `15SVhc7cMhhuvWSQrmKLJf` |
| 121.0 | Between Summers | ['Aleksandir'] | `13DXZIONTc2FTW2W7jfGAG` |
| 121.0 | Warming Up | ['Galcher Lustwerk'] | `7mkGyBb7Bhftg5St3Aka5K` |
| 121.0 | Yamaha | ['Aleksandir'] | `11lbXJg7UJGxZrJnEMLlHL` |
| 121.3 | Cubist Camouflage | ['Huerco S.'] | `1f3kmsZ8nFWtAsAWsubF5c` |
| 121.5 | Put On | ['Galcher Lustwerk'] | `2qMdBjb1wlIaxXlhaH2mxf` |
| 122.0 | For Joy | ['Tom VR'] | `3MQ7VuMUDk0NNvgOI5456n` |
| 122.0 | Kaint | ['Galcher Lustwerk'] | `277BXkIU5k8P71P5OP3Om4` |
| 122.0 | Take Them | ['DJ Counselling'] | `6r95YWCNAKEp3YslzwRTn0` |
| 122.0 | Wing Systems | ['Jeigo'] | `3zFYl1LtnRN7OUorbSWXTB` |
| 122.0 | Youth | ['Baril'] | `7A9hbRAiHFC74aZLjZYIio` |
| 123.0 | An Ode to Midnight | ['Jeigo'] | `0aphLiTn4qhPVbDIq5fvuJ` |
| 123.0 | Call Me | ['Octo Octa'] | `6WoF7xygBsu3tGnsgTNWXe` |
| 123.0 | Something | ['Baril'] | `3O653RHGQsMRVRj6lXR7p7` |
| 123.5 | Hold Me - Synth-a-pella | ['Eris Drew'] | `401IoxkzMv0h4kkuNWyyfZ` |
| 123.5 | Hold Me - T4T Embrace Mix | ['Eris Drew'] | `1igRDinuruKXDDLHFqOYvL` |
| 124.0 | This is How We Roll | ['Galcher Lustwerk'] | `7yU4u8zpi19634JmRgI80O` |
| 124.0 | Time to Move Close | ['Eris Drew'] | `5MHudIEHwFzQXxdrMRChzJ` |
| 125.0 | Bodies Meld Together | ['Octo Octa'] | `72uvl0MlLHMt8f4jbjhere` |
| 125.0 | I'm Trying | ['Octo Octa'] | `28vQdg4AnfUMNsPZDbM1at` |
| 125.0 | Lime Hawk | ['Jeigo'] | `59EW32tNgRF5WCFiKQdQPK` |
| 125.0 | poly_ana summers [schoolyard surph beat] | ['Brainwaltzera'] | `5q4Wheul6G9LglCTVpoQxs` |
| 126.0 | Chapel | ['Jeigo'] | `6iiLojUOziVrZfWHkTbiOa` |
| 126.0 | Dark Arches | ['Jeigo'] | `0OQJPt6A1C4O9dfwG7pAl6` |
| 126.0 | I Need You | ['Baril'] | `6jdTPxT1szOGXm3TQn6lLZ` |
| 126.0 | Running Around | ['Regularfantasy'] | `37NR490MYqduiih6alFoKH` |
| 126.0 | Running Around - Priori's Definitely Canadian House Remix | ['Regularfantasy', 'Priori'] | `4V0EafCX8ThmYaofW4xqIt` |
| 126.0 | See You When I See You | ['Galcher Lustwerk'] | `3fjB63YnyMhA7qW7iz4qVV` |
| 126.0 | tracing Rays [reality glo] | ['Brainwaltzera'] | `2ZnWEF2N3vs2DvS4WWBoPp` |

## Output contract
Write this JSON to `plans/haze-body2-20261103.json` and print nothing else:
```json
{
  "lane": "Haze",
  "playlist_id": "5Da14GhMSe8MEtyzEUM9ul",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```