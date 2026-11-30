# Design brief — Haze

Lane file: `plans/haze-body1-20261103.json`
Playlist id: `5Da14GhMSe8MEtyzEUM9ul`
Target length: **3 tracks**
Working BPM window: 113.0–120.5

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
- The previous block ends at **113 BPM**. Your first track must be within 2.5 of it.
- The next block starts at **120 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 38 candidates. Headroom needed: 2.5x the slots.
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
| 113.0 | In Trance | ['Palmbomen II'] | `45BbvAVQz4ArP31cEvRmsP` |
| 114.1 | Personal Velocity | ['Purelink'] | `6QCG5L1q5UO4YYcs4o8J9Q` |
| 115.0 | Fwd: Re: late (Ref.: karoshi) | ['Brainwaltzera'] | `2d2IGL8Q7a4a4uKMDXOx2n` |
| 115.0 | Fwd: Re: late (Ref.: karoshi) | ['Brainwaltzera'] | `5c2SQSf1dqDgzjg2F29ONo` |
| 115.5 | Get Back To You Soon | ['D. Tiffany'] | `27tjcZ22rdeqmrYwets9vU` |
| 115.6 | Plucked From the Ground, Towards the Sun | ['Huerco S.'] | `6hXVUWYyvvpFgW7BIwtNYx` |
| 116.0 | 4k Murmurs (feat. J) | ['Purelink', 'J'] | `1SnP2NbqomO3OFPyyvF7bI` |
| 116.0 | 4k Murmurs - Mixed | ['Purelink', 'J'] | `1aXf82MQNv7lPAKZkp8aY6` |
| 116.0 | 4k Murmurs - Mixed | ['Purelink', 'J'] | `43ZW2j6jrpb5wY6dI57bCz` |
| 116.5 | Hubble | ['Actress', 'London Contemporary Orchestra'] | `0SxrRiPi9jqOhISdjBelfU` |
| 117.0 | Another Story | ['Galcher Lustwerk'] | `0AW4hkKsAgn8pU7pGPnu9Y` |
| 117.0 | Lockdown | ['Baril'] | `4lqiX5e9QW0W5F5c5X8oEV` |
| 117.0 | Ultimate Lovestory Fantasy | ['Palmbomen II'] | `3Ba7ahAMwSTg8FvMyY0bdJ` |
| 117.0 | Vocales | ['Baril'] | `0HEsOTp9hayqqu6gTYPuch` |
| 117.4 | Cashmere Carey | ['Rats On Rafts', 'Palmbomen'] | `4mNxUFmxaviNRRZUmdflmn` |
| 117.8 | Quivira | ['Huerco S.'] | `0sZRmTq4UMgXW3AAnGaIWV` |
| 118.0 | Cindy Savalas | ['Palmbomen II'] | `4tOxksan4S0QuKWHxPawn8` |
| 118.0 | How RU Plush | ['Regularfantasy', 'D. Tiffany'] | `26rm78lV6dKITIbpjVYsaL` |
| 118.0 | I Neva Seen | ['Galcher Lustwerk'] | `1TO9ukBcwFvQnTLxOqnach` |
| 118.0 | I Neva Seen | ['Galcher Lustwerk'] | `3qGGMGlMmSOufEbb5LKApZ` |
| 118.0 | I Neva Seen (Dub) | ['Galcher Lustwerk'] | `2Ks5oVIrFtQNqoDBJXy1xP` |
| 118.0 | Loops For Healing | ['Octo Octa'] | `1RL9gghbn6lqDyCTPteNfB` |
| 118.0 | Who I Will Become | ['Octo Octa'] | `0QufLChGOfHXdpTrp1p8pG` |
| 119.0 | Bit | ['Galcher Lustwerk'] | `6iXbXmRXqnmpn63mbgj1Sv` |
| 119.0 | Dreams | ['Aleksandir'] | `2odeBencPKlXKsB1z0ilZF` |
| 119.0 | Lowdown | ['Aleksandir'] | `0DMOAMHZM2MkdVVeUjgnT8` |
| 119.0 | Parlay | ['Galcher Lustwerk'] | `4pOGHiVeBuMP0v3Uc4qsiJ` |
| 119.2 | Swnerve | ['Cid Rim', 'Petite Noir'] | `5YQUg6ziiXUFstP8jjOUZz` |
| 120.0 | Aforgeti - Euro Mix | ['Terekke'] | `4inUE268cRyaWMeZHmSP2b` |
| 120.0 | Blurry (feat. Sampa the Great) | ['Petite Noir', 'Sampa the Great'] | `5Kc6PlCqX0arVgoku6lwtO` |
| 120.0 | Boy I Can Dance | ['Palmbomen II', 'Kid From Amazon'] | `75e1AXNbdxy1VAbmrgq7Jd` |
| 120.0 | By My Side | ['Jeigo'] | `2gLmSpDCMMVcYbt6GmodFH` |
| 120.0 | Come Here, Let's Commune | ['Octo Octa'] | `3l6ox5Gh2JJFCLezqS1llQ` |
| 120.0 | Lampshade | ['Tom VR', 'Louf'] | `3ERpMfLfYP4q33VUusrptK` |
| 120.0 | Leo/ Mirjam | ['Betonkust', 'Palmbomen II'] | `5Evpc3sUQSvOda9tnK5CYE` |
| 120.0 | Ride Free | ['Eris Drew'] | `6Xyg6caeWPc4sP8kRtkRAL` |
| 120.0 | Trans Love Vibration (Eris Goes to Church) | ['Eris Drew'] | `2pu66iltKEpEmVx1aK8wRh` |
| 120.1 | Iińzhiid | ['Huerco S.'] | `15SVhc7cMhhuvWSQrmKLJf` |

## Output contract
Write this JSON to `plans/haze-body1-20261103.json` and print nothing else:
```json
{
  "lane": "Haze",
  "playlist_id": "5Da14GhMSe8MEtyzEUM9ul",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```