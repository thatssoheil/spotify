# Design brief — Drift

Lane file: `plans/drift-close2-20261103.json`
Playlist id: `54wT4k3eOBKOpH0gTRMEvY`
Target length: **3 tracks**
Working BPM window: 88.0–96.0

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
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 15 candidates. Headroom needed: 2.5x the slots.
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
| 89.2 | IBX-BZC | ['Pendant'] | `0VvzBwZNeMm3DSaXdyW6Ef` |
| 89.5 | Long Long Silk Bridge | ['Susumu Yokota'] | `1V5Dp4puHLcNQqwPjnldNE` |
| 89.9 | Frog Fractions | ['Khotin'] | `5IrQwd8F9oTkDNxSPrkJSy` |
| 90.0 | Dialogue 6 | ['Khotin'] | `5wTlZkOJOnCNlIFb14hexF` |
| 90.8 | I Saw You | ['Fred again..', 'Brian Eno'] | `4LYwnQN8yP032iEZLHpN6g` |
| 91.2 | Blue Sky And Yellow Sunflower | ['Susumu Yokota'] | `6Mk96t3t5qR5YJ8ftCW18V` |
| 91.7 | Moon In Your Eye | ['Kaitlyn Aurelia Smith', 'Emile Mosseri'] | `2H5hsIskRNVnO5IIbOfcko` |
| 92.0 | Barrons Hotel (I, To, Thee.) | ['Purelink', 'Rainy Miller'] | `0eeyCEOLKsVVWxfZP0zA8k` |
| 92.9 | A Forest | ['Alva Noto'] | `6MB7zOLjSrtY06e5ykZVGw` |
| 93.0 | Druid Dance | ['Khotin', 'Nik 7'] | `50y1d4HIhB2giP0mdE6gAy` |
| 93.3 | In The Great Night My Heart Will Go Out | ['Pendant'] | `4GY0z7vXXWa0N17GMO9r8N` |
| 94.0 | Sing To - Khotin Remix | ['Emily A. Sprague', 'Khotin'] | `2on9Qx0i7XjUicfxPca2ha` |
| 94.8 | Old Graffiti | ['Bibio'] | `3uKuL94RnvekaDsDLHPOMD` |
| 95.0 | Something blue | ['Hiroshi Yoshimura'] | `2TFFRyPHLMp9b5d6SPBHRG` |
| 95.7 | AAE-KZT | ['Pendant'] | `6kHS5vk5QLUlxy2qbCMlop` |

## Output contract
Write this JSON to `plans/drift-close2-20261103.json` and print nothing else:
```json
{
  "lane": "Drift",
  "playlist_id": "54wT4k3eOBKOpH0gTRMEvY",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```