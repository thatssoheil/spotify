# Design brief — Peak

Lane file: `plans/peak-close-20261103.json`
Playlist id: `14BX2DRNEXBYFt5GYKKrBW`
Target length: **3 tracks**
Working BPM window: 126.0–132.0

## What this lane is
melodic peak-time. **Situational lane** — hard party nights. Quiet in the log because most of his listening is work and driving, not because it is wrong. Keep it stocked for the occasion.

## What is in it right now (with measured tempo)
-  122.0 — Stalker: Cold Love — Kollektiv Turmstrasse  `0LpPhbUeBxuPlw02CLh0k0`
-  123.0 — Subterranean — Miss Monique, AVIRA, LUNA  `1e21WWJUeqFhZhDuakGkdd`
-  124.0 — Dissensions - Moritz Hofbauer Remix — Ben Böhmer, Moritz Hofbauer  `4TR9UtpelpQFR8sLUglYkB`
-  124.0 — Callisto - Ben Böhmer Remix (Live At The Roundhouse, London) — Stephan Bodzin, Marc Romboy, Ben Böhmer  `1LOgOYqtN79mzVCy7DADuF`
-  124.0 — Touch Me — Massano, TH;EN, Carlo Whale  `1rBhIXBniWaeGINWQORMTH`
-  124.0 — Boavista - Innellea's Arp Attachement — Stephan Bodzin, Innellea  `0h467C8iLWdgfW58aj0X0o`
-  124.0 — IFEELU — Kollektiv Turmstrasse  `4f63PH5pkIruiDqNfCv5DQ`
-  124.0 — The Feeling - 2022 Remaster — Massano  `1unXvavR2QS22taOlliPeI`
-  125.0 — Nothing Like You - Agents Of Time Remix — Stephan Bodzin, Luna Semara, Agents Of Time  `7Bp9rKKDf7Ay1LBNmEU2Bl`
-  125.0 — Luna — Ann Clue  `19nIwUJ2K8fSF2VUoOXEUM`

## Your block
This is **the close** — the top of the tempo range, the tracks that end the session. It is designed FIRST, before the body, precisely so the ending is chosen rather than scavenged from leftovers. Take the strongest, most certain material in the pool. A great closer leaves him wanting the next session; a cheap one undoes everything before it.

## Quality floor — read this before you pick
- The pool below holds 17 candidates. Headroom needed: 2.5x the slots.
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
| 126.0 | Dauerlutscher | ['Kollektiv Turmstrasse'] | `4wB9H3ZmyGhPnLy8wJlzlv` |
| 126.0 | Do It Again - Massano Remix | ['The Chemical Brothers', 'Massano'] | `02f2n3usAnFXyRejWROsHs` |
| 126.0 | Don't Tease Me | ['Misstress Barbara', 'Carl Cox', 'Jon Rundell', 'Marco Bailey', 'Darren Emerson', 'Avision', 'Anfisa Letyago', 'Ramiro Lopez'] | `3YxirtiBfwkRpdkqlEosoL` |
| 126.0 | Jackin - Shall Ocin Remix | ['Christian Smith', 'John Selway', 'Shall Ocin'] | `3zIBoyqzG3S8UobIPt0wY3` |
| 126.0 | Joy | ['Ann Clue'] | `17yYSZdxIfNNlI0Brpfvk0` |
| 126.0 | KIDS - Undercatt Remix | ['Kölsch', 'Neon Capital', 'Undercatt'] | `38AQsCtT6RScepHqFA43ds` |
| 126.0 | Origin | ['ARTBAT', 'Shall Ocin', 'braev'] | `5MmDAFQa8SP9bA5J3f5vYc` |
| 126.0 | Silence feat. Sarah McLachlan - Stereo Express Remix | ['Delerium', 'Sarah McLachlan', 'Stereo Express'] | `1hbChDNHgkTollxDkMR9VK` |
| 126.0 | Transcendence | ['Stereo Express'] | `2OlB9XozcuSSC65y5dHenE` |
| 127.0 | Broken Hearts | ['Shall Ocin', 'braev'] | `1cJmgV9NhvQCBjYAtYobPN` |
| 127.0 | Go - Anfisa Letyago Remix | ['Moby', 'Anfisa Letyago'] | `2DILDB3AW4KcxN1zyOVw3s` |
| 127.0 | Oneironaut - Lauren Mia Remix | ['Moritz Hofbauer', 'Lauren Mia'] | `0DQALJLSUMUDjk7G5c5X6b` |
| 127.0 | Secret Ways - Shall Ocin Remix | ['Fred Lenix', 'Shall Ocin'] | `4EVrPksbQEneWN3VWK1K9t` |
| 128.0 | Haze - Original Mix | ['Anfisa Letyago'] | `5BzsY9SIZapFmhjQgb1W3F` |
| 128.0 | Last Kiss On Acid - Edit | ['Massimiliano Pagliara'] | `4f5K0e4N5Wp11pot7VAeto` |
| 129.0 | Hot Sauce | ['Miss Monique', 'Kapuchon', 'GLZ'] | `4NQfTDDQ6NshgWnGz3YZeF` |
| 130.0 | Red In The Desert - Joseph Capriati Remix | ['Poppy Baskcomb', 'Boris Brejcha', 'Joseph Capriati'] | `2s65MIW86O3HQqMSisJUe6` |

## Output contract
Write this JSON to `plans/peak-close-20261103.json` and print nothing else:
```json
{
  "lane": "Peak",
  "playlist_id": "14BX2DRNEXBYFt5GYKKrBW",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```