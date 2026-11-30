# Design brief — Broken

Lane file: `/home/thatssoheil/.hermes/spotify/plans/broken-20261116.json`
Playlist id: `0YdYdYdm6bUtWOIRhplWZu`
Target length: **10 tracks**
Working BPM window: 127.0–144.8

## What this lane is
electro and Detroit machine funk, 128-141 - Drexciya / Dopplereffekt / DJ Stingray 313 / E.R.P. / Morphology / Anthony Rother / The Hacker / Client_03 / Sansibar / Scanone / Helena Hauff are the spine. Cold, dry, precise, minor; no MC or sung toplines; no UK bass, garage, 2-step or hard techno, at any tempo. Radioactive Man is legal at the 40k floor and was his strongest reaction on record - use him. Two named rejects (Installation - a mid-set +0.41 energy cliff to 0.94, major key; Session 1 - 0.58 valence, 11.7 min): no mid-set jump into the 0.9s, and a record over 9 minutes needs a stated reason. The opener may lift into the body (<= 0.85 energy at track 2). Sessions since 11-14 stop by #9, so a 10-track set is the whole lane - design the close, but do not pad it.

## What is in it right now (measured tempo, reach)
-  130.0 BPM · pop   94418 — Colourful Language — Radioactive Man  `3gh8xQh0cQjzNtpqbg5FRO`
-  130.9 BPM · pop   87552 — Traces - Oxia Remix — The Hacker, Mount Sims  `6gTYVyxZqpIQzUA2s8jMYb`
-  133.0 BPM · pop  102948 — Mothra — Leon Vynehall  `4jKudQqZgoQMhOvpGdcnYi`
-  135.0 BPM · pop   62145 — Sonic Minds — Sansibar, Denzel  `5e8gR11lSpBCc7v0aiuDhd`
-  137.0 BPM · pop   57421 — Ojo de las Grayas — Animistic Beliefs  `6AmAJi2iBH0KZxf5FbDAVY`
-  138.0 BPM · pop  108070 — You & I — Pangaea  `6CjcbAFeubiRKz5OHv9yGs`
-  140.0 BPM · pop   68478 — Yew Got 2 B Yew — Radioactive Man  `44UwJOz8Ls8tw4bEF0V1dA`
-  140.0 BPM · pop  118318 — Still Flowing Water — Pangaea  `6mUcXOfpjOwlIeSZ7WXdkL`
-  140.6 BPM · pop   86279 — Aqua Worm Hole — Drexciya  `4A3XqEaU5LmlhuxHI9zcZG`
-  140.8 BPM · pop   91654 — Time Modulation-Graviton Pulse — Dopplereffekt  `1YdYtR922ValZwjX6xYggI`

## Your block
Whole-lane design.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 40,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 49 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 4 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 140. **Honest maximum for this lane at the window rule: ~14 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 126-127 | 8 |
| 128-129 | 12 |
| 130-131 | 5 |
| 132-133 | 8 |
| 134-135 | 10 |
| 136-137 | 4 |
| 138-139 | 4 |
| 140-141 | 1 ⛔ |


5. **Register — the shape of the set, not just its steps.** **at least 8 of 10 records must sit in 0.35–0.68 energy** — this lane lives in the middle of the range, not at the top; the **median energy may not exceed 0.58**; at most **0 record(s) at 0.75+ energy**; a step may drop at most **0.15** energy (a sawtooth is not an arc). A plan that misses any of these is rejected outright, so check your set against them before you write the file.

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

- 2026-11-16T14:09 — **Los Adioses De Mi Vida** — Jorge Oñate, Álvaro López  [Trip #5]
- 2026-11-16T14:05 — **El Testamento** — Rafael Escalona  
- 2026-11-16T14:02 — **The 5th Exotic** — Quantic  
- 2026-11-16T13:58 — **NIÑXS ROTXS** — Mabiland  
- 2026-11-16T13:56 — **Merceditas** — Los Visconti  
- 2026-11-16T13:53 — **La Pluma** — Peregoyo y su Combo Vacaná  
- 2026-11-16T13:51 — **Deja** — Sidestepper  
- 2026-11-16T13:46 — **La Serpiente** — La Muchacha  [Trip #4]
- 2026-11-16T13:40 — **Nunc Dimittis** — Arvo Pärt, Estonian Philharmonic Chamber Choir, Paul Hillier  
- 2026-11-16T13:25 — **Les Tendres Plaintes** — Jean-Philippe Rameau, Jiwon Choi  
- 2026-11-16T13:22 — **Les tendres plaintes** — Jean-Philippe Rameau, Víkingur Ólafsson  
- 2026-11-16T13:20 — **Pärt: Cantus in memoriam Benjamin Britten** — Arvo Pärt, Paavo Järvi, Estonian National Symphony Orchestra  
- 2026-11-16T13:10 — **Gymnopédie No. 1** — Erik Satie, Philippe Entremont  
- 2026-11-16T13:06 — **Menq - Nick Warren & Nicolas Rada Remix** — Hraach, Armen Miran, Nick Warren, Nicolas Rada  [Deep #4]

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
| 127.0 | 64952 | Fundamental Superstition | ['Legowelt'] | `6O0nWhkuhOtFgFIiPN0YFE` |
| 127.0 | ? | Starlight - Moritz Mix | ['Model 500', 'Moritz Von Oswald'] | `6S672BeUow5jTxxuHdU9EJ` |
| 127.1 | 71684 | Scientist | ['Dopplereffekt'] | `6u7uzFcfZXL9AeV7KWorJ9` |
| 127.5 | 72620 | Wavejumper | ['Drexciya'] | `3zDSNlxD62sMA7ymMy5SPM` |
| 127.6 | 105768 | Running From Love | ['The Other People Place'] | `1O4JW7JHDC2b8FIfD8zNJt` |
| 128.0 | 148967 | Concave 1 | ['Juan Atkins', 'Moritz Von Oswald'] | `5bvHQZlEKjOaMGiziCSz3j` |
| 128.2 | ? | Electronic - Remix | ['Model 500'] | `3EqUnoQ3W6vNyhbmRVp5m5` |
| 128.6 | 139353 | Bubble Metropolis | ['Drexciya'] | `1fdDasmoFSBRdsuCLL3ger` |
| 128.6 | 40669 | Powers of the Deep | ['Drexciya'] | `1qlUkYNrsRjabmUnTRAE0n` |
| 128.7 | 57885 | Mathematische Modelle | ['Der Zyklus'] | `4K9Weuz0nSd0EfLKBEiXYu` |
| 129.2 | 91116 | Soul of the Sea | ['Drexciya'] | `1FjRFW06sFavpmXi7nQI5n` |
| 129.5 | 129752 | Dr. Blowfins' Black Storm Stabilizing Spheres | ['Drexciya', 'Drexciya'] | `2RgZyBsD8UKBfywWFJ0Mtt` |
| 129.8 | 40357 | Elecktroids Bonus Circuit | ['Elecktroids'] | `0Lu3aE79Tb0zIVMe6oKOYo` |
| 129.9 | 90343 | The Last Transmission | ['Drexciya'] | `7DvibYkjEw9EYyMFW4b4Yw` |
| 129.9 | 41370 | Lardossen Funk | ['Drexciya'] | `09a0g18Z1CTgr8HdcJ4W8W` |
| 130.0 | 73021 | Reprise | ['Carl Finlow'] | `4o2JPdrx6awjDliDK5TUxo` |
| 130.0 | 73021 | Reprise | ['Carl Finlow'] | `3bTVsFl49czonx8Gb6alyT` |
| 130.0 | ? | Transport - Carl Craig Remix - DJ Deep & Roman Poncet Rework | ['Carl Craig', 'Juan Atkins', 'Moritz Von Oswald'] | `3Y3wN1aaMm3MXaBjpbRdBu` |
| 130.0 | ? | I Wanna Be There | ['Model 500'] | `2BvyBkG1b9vmTLV72Zl3wu` |
| 130.7 | 237242 | Let Me Be Me | ['The Other People Place'] | `55s7B24EXzo2oklyJcVQID` |
| 130.7 | 114108 | C to the Power of X+C to the Power of X=unknown | ['Drexciya'] | `5UyhEIbwazIQXghuGpq3dX` |
| 131.5 | ? | Computronium | ['Dopplereffekt'] | `67Y637t7ss6VuuEVEAFs37` |
| 132.0 | 102166 | Nosine (2025 Rework) | ['James Shinra'] | `2MRJ7gYtVdginsB1Tv2ITi` |
| 132.0 | 64622 | Telescope Array | ['Dopplereffekt', 'K-1'] | `79GwxbEyNYTEzlsXQZv5WR` |
| 132.7 | 54661 | Oval Moon - IBC mx | ['Autechre'] | `5bDoDCXsZmM9BSzr9qA38Y` |
| 132.8 | ? | Warning | ['Model 500'] | `3nKi108qWZGC4Ba7Fvtyt0` |
| 133.0 | 76537 | Mothra - Edit | ['Leon Vynehall'] | `0PIaYuOTABJPMOb6GxrDEm` |
| 133.0 | 48669 | Monolith | ['Reptant'] | `6njp5m0fyIGQo5QRH3WtD6` |
| 133.8 | 120615 | Drexcyen Star Chamber | ['Drexciya'] | `3WLCuV8rPYbYrjSsI31a4q` |
| 133.8 | 52314 | Depressurization | ['Drexciya'] | `7cYSQ4M48bgy8xWKkK8Yu8` |
| 134.0 | 77267 | At the End of the World | ['James Shinra'] | `5LetYRHnZK8T7SPgNAO2tz` |
| 134.5 | 65514 | Ociya Syndor | ['Drexciya'] | `1dCr21NK23sbqsPl16GiZ6` |
| 134.8 | 148114 | Lake Haze | ['Drexciya'] | `45NxlLhlt2eBKaUtUrGndN` |
| 135.0 | ? | Cracks In The Glass - PRZ Remix | ['PRZ', 'Captain Mustache', 'Dynarec'] | `7beoRG4NavkhAbOEXtqwpK` |
| 135.0 | ? | Zwoelf - Arpanet Helium Shell Remodel | ['Arpanet', 'The Exaltics'] | `7veTVdeR71PUc3lomwKCsm` |
| 135.2 | 57929 | Drexcyen R.E.S.T. Principle | ['Drexciya'] | `1dSgzCVfBieddmwBN8PIml` |
| 135.7 | 45307 | Scattering Pulsars | ['Shifted Phases'] | `29bzZNPQndfXjNOXfQ04V5` |
| 135.9 | 173310 | Hall Of Mirrors | ['B12'] | `5MpfKZh2pjNkCkaDlvPWAv` |
| 136.0 | 116708 | Remote Transmitter | ['Japanese Telecom'] | `72ynKgDv16qMABE3ItALes` |
| 136.0 | 78337 | Knocking | ['False Persona', 'Nite Fleit'] | `2txAAUAuXrZJIh3ys5uAwR` |
| 136.0 | ? | Easy - Der Zyklus - Quantum Matrix | ['Der Zyklus', 'Tiga'] | `7KJWb7cCVfchW4zRjvjgpJ` |
| 136.3 | 62259 | Speak & Spell | ['Dopplereffekt'] | `3UMEJQTuNYYHQqct7FuoMA` |
| 137.6 | 48394 | Trespasser | ['Radioactive Man'] | `1iTzckA5goBvgfPXIoIjxP` |
| 137.7 | 160550 | Under Sea Disturbances | ['Drexciya'] | `3adte8uQPu3I9krR0lmh6h` |
| 138.0 | 61898 | Strange Forms | ['Aloka'] | `09hMhn3g1zJd8LBxcmjQp5` |
| 138.5 | 77108 | Mission to Ociya Syndor and Back | ['Drexciya'] | `06p6wrssaqZ3qqJAGL9uqM` |
| 139.4 | 57490 | Red Hills of Lardossa | ['Drexciya'] | `5vh0YQHjuYwAjPuzvgAYFC` |
| 139.5 | 112945 | Intro: Temple of Dos De Agua | ['Drexciya'] | `7cC0oVzz5158mPfTlZBVDo` |
| 142.0 | 63998 | Transcendents from the Outer Sphere | ['Reptant'] | `5gEEWc3VWt4PoNhj0tE8Ek` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/broken-20261116.json` and print nothing else:
```json
{
  "lane": "Broken",
  "playlist_id": "0YdYdYdm6bUtWOIRhplWZu",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```