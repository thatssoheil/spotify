# Design brief — Drift

Lane file: `plans/drift-open-20261103.json`
Playlist id: `54wT4k3eOBKOpH0gTRMEvY`
Target length: **3 tracks**
Working BPM window: 58.0–78.0

## What this lane is
ambient / no drums. Patient and textural: unwinding, low light, nothing to do. Long pieces are correct here.

## What is in it right now (with measured tempo)
-   68.4 — Bibo no Aozora — Ryuichi Sakamoto  `2wWBJrfkvZRrYD9ek8wU1W`
-   71.0 — 1 Room — Perila  `0aO0VzGOXaamluotV8aD3U`
-   73.1 — Dream Song Of The Woman — Pendant  `3aLGTrQERQAPvudtI1VEjZ`
-   76.6 — Petals — Bibio  `2wQlywnCQG88drPNdEOuRO`
-   77.5 — The Idyllic Gate Between Realms — Ebony Pendant  `7IUj3w9qbHVPXl1ApW19yi`
-   78.0 — Continuum 3 — Nala Sinephro  `0AXfx8KBcjY3TlrHmApvNr`
-   81.3 — Conversation 1 — Alva Noto, Ryuichi Sakamoto  `0bMixpUhrbM5gLI1QBwBDm`
-   82.5 — XRAY — Actress  `2424itFKDyceMRejjiQugg`
-   84.9 — What Is It That Breaks - Oklou's Version — Malibu, Oklou  `292cAPI9bAJZseQb9ZsaTq`
-   85.7 — Enough — Fred again.., Brian Eno  `2qMLbeUM1IunPifKpvzqDx`

## Your block
This is **the open** — the bottom of the range, the first thing he hears. It has to establish the lane in ten seconds and still be worth hearing on the tenth listen.

### Joining the neighbours
- The next block starts at **78.8 BPM**. Your last track must be within 2.5 of it.

## Quality floor — read this before you pick
- The pool below holds 29 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

Reserved by other blocks (do not use): alva noto, brian eno, fred again.., gigi masin, hiroshi yoshimura, kali malone, sarah davachi, steve roach, susumu yokota, tempelhof, khotin, loidis, huerco s..

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below, **plus the tracks currently in the lane** (listed above). The pool is material that has never been served; a current track you keep is not a repeat, it is a hold. Anything you drop is retired forever.
1a. **Read the current lane before you write.** Any current track he has played, praised or kept through several rebuilds outranks an unserved unknown for the same slot: it is the only evidence you have that this lane works on him. Holding a track that fits is better than inventing a stranger, and dropping one retires it permanently. Say in `rationale` which held tracks you kept and why.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.

## What he actually played (most recent first — this is the evidence)

- 2026-11-03T12:27 — **Mirror Phase** — ['efdemin']  
- 2026-11-03T12:14 — **Lower Wacker Drive** — ['DVS1']  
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
- ['Jeigo'] (3 plays)
- ['CINTHIE'] (3 plays)
- ['efdemin'] (2 plays)
- ['Sames'] (2 plays)
- ['Rodriguez Jr.'] (2 plays)
- ['Mochakk', 'CINTHIE', 'Joni'] (2 plays)
- ['DVS1'] (2 plays)

## The candidate pool (never served, measured tempo)

| bpm | track | artist | id |
|---|---|---|---|
| 60.4 | Heliconia | ['Fennesz'] | `3ohYAC4qiN3DwpYzain1gu` |
| 61.1 | Nia | ['Perila'] | `0ZbUsVTjgbeq4Uhj9k7N9J` |
| 61.3 | Mute | ['Ulla', 'U.e.'] | `3xfmTHI8fnJj5LtumdEzrj` |
| 62.7 | Sit Around The Fire | ['Jon Hopkins', 'East Forest', 'Ram Dass'] | `7Bl1GdYbcJ0QSffErVWOnv` |
| 62.7 | Sit Around The Fire | ['Jon Hopkins', 'Ram Dass', 'East Forest'] | `5kdXiiF8MxyLVhRjkVv9jQ` |
| 62.8 | Fandn | ['Terekke'] | `2D6pw523esPQaRfqASs0Dt` |
| 66.9 | NMQ-HYT | ['Pendant'] | `2UjAZqP94BYfsL8zBBqVUu` |
| 67.2 | A Meaningful Moment Through a Meaning(less) Process | ['Stars Of The Lid'] | `4TrCvd1PrqI14lZb7tEtYo` |
| 67.3 | Piano Aquieu | ['Stars Of The Lid'] | `3sLgMuBTIEp761Zi7bl5im` |
| 67.9 | Looking You In Silence | ['Suso Saiz'] | `6nIVSeN1LtdGW7pngh7lrq` |
| 68.5 | Motorbåt - Biosphere Remix | ['Ævestaden', 'Biosphere'] | `1NhidkgDigx4Gz9sVlZb4h` |
| 69.1 | Formula To Attract Affections | ['Pendant'] | `1JgXgqUmRM0lzWHtz5tKPA` |
| 69.9 | unother | ['Terekke'] | `363mTP8zzRAr36wlbcdHRP` |
| 71.1 | Watching Walk | ['Suso Saiz'] | `4iqRnXRaiVUYvxXZnZiJH1` |
| 71.8 | Brushed Thoughts | ['Suso Saiz'] | `6KsGYqYZ20azENM3GSc7q7` |
| 72.1 | Healthy Digestion | ['Suso Saiz'] | `3vXrDq7fFi1LJBefd19G5q` |
| 72.2 | El Espejo | ['Suso Saiz'] | `5buiBX8vR8hPEcx0GBe9hw` |
| 73.7 | On Plateau | ['Suso Saiz', 'Suzanne Kraft'] | `5SpQc9ByjLPrycqSBdPRKU` |
| 73.8 | Oto | ['Fennesz', 'Ryuichi Sakamoto'] | `0VhkCytrhq2EjntoAkbjvZ` |
| 74.4 | Tortoise And Hare | ['Suso Saiz', 'Suzanne Kraft'] | `2QdH4GiO77uhJdDNyaF1rd` |
| 75.0 | On My Mind | ['King Midas Sound', 'Fennesz'] | `77mUbfjjDRv5sOmjf2TdVy` |
| 75.0 | Requiem for Dying Mothers, Pt. 2 | ['Stars Of The Lid'] | `7m2iqOIBuCT0XvMkv4wYNv` |
| 75.3 | ambien | ['Terekke'] | `5f7IfqWOcW3MY9q2i3yuNZ` |
| 75.6 | Don't Bother They're Here | ['Stars Of The Lid'] | `477naywDON3t1iAF4COlOV` |
| 75.9 | Space 5 | ['Nala Sinephro'] | `5qQiAyGH1zJtCwPDRvs1wa` |
| 76.6 | Outskirts | ['Suso Saiz'] | `0HiR3vA08r9r2dm6pZGLHe` |
| 77.9 | Requiem for Dying Mothers, Pt. 1 | ['Stars Of The Lid'] | `4iCjh6ybA5uiLSIAlcrFuV` |
| 78.0 | Ichor Drenches My Athame. | ['Ebony Pendant'] | `5uwiauksoNadxjmqn6LFry` |
| 78.0 | l8r h8r | ['Terekke'] | `77tLlkMyrgvMYb8T9kd7YL` |

## Output contract
Write this JSON to `plans/drift-open-20261103.json` and print nothing else:
```json
{
  "lane": "Drift",
  "playlist_id": "54wT4k3eOBKOpH0gTRMEvY",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```