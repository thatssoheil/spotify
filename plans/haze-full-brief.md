# Design brief — Haze

Lane file: `plans/haze-refresh-20261115b.json`
Playlist id: `5Da14GhMSe8MEtyzEUM9ul`
Target length: **10 tracks**
Working BPM window: 116.0–134.0

## What this lane is
dub techno / dub house, 112-126. Rewired 2026-11-14: the old woozy indie-house register (RUFUS DU SOL, Marsh, WhoMadeWho, Bicep, Overmono, Bonobo) is exactly what he called a bad vibe — festival house reads cheap to him. What he wants in this slot is the dub canon: Basic Channel, Rhythm & Sound, Maurizio, Deepchord, Pole, Deadbeat, Yagya, Shinichi Atobe, Monolake, Levon Vincent, Joey Anderson, DJ Sprinkles. Space and delay instead of hooks. This canon measures 40-110k reach, so the lane runs an 80k floor on purpose. No toplines, no bright chords, no drops.

## What is in it right now (measured tempo, reach)
-  124.0 BPM · pop  160921 — Quadrant Dub I — Basic Channel  `0dC0x8MaaASf0zenCVA4zc`
-  125.0 BPM · pop       ? — Tswana Dub — Intrusion  `4OQWPJlhGP0IL8BdkM58f6`
-  126.0 BPM · pop   68417 — Hypnotica Scale — Sandwell District, CH-Signal Laboratories (8003 Lucerne)  `0eugKJixMtu4RxjfQawAzw`
-  126.6 BPM · pop  107124 — Reverberate — Substance, Vainqueur  `0u5nuOLkr327RzPSdiN1j8`
-  127.0 BPM · pop       ? — Electromagnetic Dowsing - The Lost D Side — Deepchord  `39F069Cs96smeQwgNkTnry`
-  127.4 BPM · pop       ? — Relish — Substance  `3R9USrMiWMYQR7MVsoULQO`
-  128.0 BPM · pop   91938 — Thru Stalactites — Monolake  `7vogd7HTeDyfR0cHxapn89`
-  130.0 BPM · pop  185174 — Reminiscence — Monolake  `3iBrW5gWNcNhK2A8fNrWKy`
-  130.0 BPM · pop       ? — Bipolar Defect — Fluxion  `4sQKEvSv8rKcllXQ6lBMRj`
-  132.1 BPM · pop   76568 — Inversion — Basic Channel  `70xnrE1s4n9MiOAil1432q`
-  133.0 BPM · pop  101138 — Caves of Steel - Convextion Remix — Interstellar Funk, Convextion  `7cKC6px09Iq0Im8XcvV2jV`
-  133.0 BPM · pop   62642 — Irreversible Cessation — Steffi, Convextion  `4zBUHciGgQHJXWb9qJAFKM`

## Your block
Whole-lane design.

## This cycle is a FULL REFRESH — no holds, every track changes

Every track in this plan comes from the pool below. **None of the tracks currently in the lane may be kept** — not the good ones, not a track he played twice, not the opener he sang along to. Rule 1a is suspended for this cycle: his instruction is that a refresh replaces every track.

- A track you drop is retired forever, so choose as if the lane had no history at all.
- "New" means new to this lane, never recently released. The pool is not sorted by date, and a record from 2015 that fits beats last month's record that fits less well.
- The current lane is listed above only so you know what the lane sounded like — not as a source of picks and not as a floor to match.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 25,000.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 37 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.
4. **No slot may come out of a window that holds fewer than 4 legal candidates.** A plan that does is rejected by the referee. Windows too thin to use: 114, 122, 128, 130, 132. **Honest maximum for this lane at the window rule: ~10 tracks** — the target above is a ceiling, not a quota. Ship 10 or 11 if that is what is honest.

| 2-BPM window | legal candidates |
|---|---|
| 114-115 | 2 ⛔ |
| 116-117 | 4 |
| 118-119 | 4 |
| 120-121 | 5 |
| 122-123 | 3 ⛔ |
| 124-125 | 9 |
| 126-127 | 4 |
| 128-129 | 1 ⛔ |
| 130-131 | 2 ⛔ |
| 132-133 | 2 ⛔ |


## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. **Pool ids only.** No track currently in the lane is legal — a refresh changes every track, and anything you drop is retired forever.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist — count them before you finish, in the block and across the whole playlist. Three is a rejection.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.
6a. **Popularity is a quality signal, and he asked for it explicitly.** `pop` is Deezer's rank (0-1,000,000 streams-weighted, roughly comparable across tracks). Inside a tempo window, the most listened track that still fits the lane is usually the one worth his ears: sorted descending, aim for the top half of the window and never fill a slot from the bottom quartile. `?` means unscored — treat it as unproven, not as bad. A held track with plays always outranks a popular stranger.

## What he actually played (most recent first — this is the evidence)

**Read the position, not just the play.** He runs a set from the top, so positions 0-1 are heard by default and a play there is routine, not preference. A play past the halfway point, or a repeat anywhere, is the real signal. A tail track with no plays says nothing about taste — he simply did not get that far.

- 2026-11-15T11:28 — **Computer Controlled (this is s.e.x)** — Avangart Tabldot  
- 2026-11-15T11:24 — **Where Is Home - Matthias Meyer remix** — Guy Mantzur, Khen, Matthias Meyer  
- 2026-11-15T11:18 — **Higher** — Yulia Niko, Yotam Avni  
- 2026-11-15T11:14 — **Pronto Arpeggio** — Bawrut  
- 2026-11-15T11:05 — **Near - Far** — Jesse Kendal  
- 2026-11-15T10:59 — **Dreamt of Tomorrow** — Marino Canal  
- 2026-11-15T10:54 — **Epika** — Guy Mantzur, Roy Rosenfeld  
- 2026-11-15T10:49 — **The Artist** — Fahlberg  
- 2026-11-15T10:40 — **Phoenix Rising** — Chaim, NOM4DS  [Deep #6] — deep play, strong signal
- 2026-11-15T08:13 — **Home - Konstantin Sibold Remix** — Adriatique, Marino Canal, Delhia De France, Konstantin Sibold  [Deep #5]
- 2026-11-15T08:08 — **Au Revoir Paris** — Rodriguez Jr., Liset Alea, RJLA  [Deep #4]
- 2026-11-15T08:00 — **Honey** — Roy Rosenfeld  [Deep #3]
- 2026-11-15T07:46 — **Waste Tomorrow** — Rodriguez Jr., Liset Alea, RJLA  [Deep #2]
- 2026-11-15T07:41 — **Utopioid** — Fantastic Man  [Deep #1] — top of set, routine

## Tracks he rejected (never design near these)

- U Gotta Believe — ['CINTHIE'] (any lane): U Gotta Believe (removed by Soheil)
- Das Ende — ['Lauer', 'Fabrizio Mammarella', 'Black Spuma'] (any lane): Das Ende (removed by Soheil)
- A Fine Line — ['Loidis'] (any lane): Loidis — A Fine Line (removed by Soheil, 2026-11-02)
- Towlift — ['Loidis'] (any lane): Loidis — Towlift (removed by Soheil, 2026-11-02)
- Loss Day — ['Khotin', 'Area 3'] (any lane): Area 3, Khotin — Loss Day (removed by Soheil, 2026-11-02)
- Just Us — ['CINTHIE'] (any lane): CINTHIE — Just Us (strip-club vocal, Soheil 2026-11-02)
- Good 4 U — ['Luuk Van Dijk', 'Kolter'] (any lane): Luuk Van Dijk, Kolter — Good 4 U (strip-clubby, Soheil 2026-11-02)

## Artists in his recent rotation

- ['Anthony Rother'] (17 plays)
- ['Nico Morano', 'Mewhy'] (15 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- Rodriguez Jr., Liset Alea, RJLA (12 plays)
- ['RÜFÜS DU SOL'] (9 plays)
- Erik Satie, Philippe Entremont (9 plays)
- Arvo Pärt, Staatsorchester Stuttgart, Dennis Russell Davies (9 plays)
- Drexciya (8 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| 116.0 | 90295 | Sleepygirl 3 | ['Yagya'] | `1J7o2SvvIzrgiuRRT2kRkZ` |
| 117.7 | ? | Memories From Future - Mixed | ['Heavenchord', 'Shebuzzz'] | `0KfSXuiQLhqlVys3VPyAkl` |
| 118.0 | 178613 | Woman To Woman | ['Moomin'] | `0E41PgWXPXj0HAGA5aRjKH` |
| 118.0 | 75747 | Windy Wish Trees - 2023 Remaster | ['Arovane'] | `1RjbAW1uJyTgCD3FhqEHeu` |
| 118.0 | 38355 | Never Forget - Remastered | ['Intrusion'] | `3iMHAIB5c9vZexrGLNpryG` |
| 118.0 | 37955 | With You | ['Maurizio', 'Ansome', 'Hadone'] | `5e9QoQNfparj831uyxhZua` |
| 119.9 | 285785 | Regret | ['Shinichi Atobe'] | `0hhu27TVhfBKjIvKOL83IQ` |
| 119.9 | 53822 | Making It Whistle - Edit | ['Thomas Fehlmann'] | `2DzMeOhjv4T1qcnZbK8T8F` |
| 120.0 | 217726 | Odyssey | ['Juan Atkins', 'Moritz Von Oswald'] | `201h08oGef3J6Mham0Bx2Z` |
| 120.0 | 52517 | Untouchable | ['Bvdub'] | `297tKAC2lxYQjghg9ZUaQd` |
| 120.0 | 31679 | What Tomorrow Brings | ['Fluxion'] | `3bd0Hp4Kqvilylyl2pXj4t` |
| 120.0 | 25194 | Passagen - Convextion Remix | ["Achterbahn D'Amour", 'Convextion'] | `2pqBJIHTSCWLtmz8ufLrZz` |
| 120.1 | 46177 | Make The Pain Go Away | ['Bvdub'] | `5jOEoxcMo5fJyNA0wDJcyf` |
| 122.0 | 227332 | Loop No 1 | ['Moomin'] | `02G42teKnMwPwDFEKUfdct` |
| 122.0 | 26270 | 13 Letland | ['Sraunus'] | `2QTXVkfhH6psy6Gyx6gZXN` |
| 123.5 | 87553 | Detroit Hustle | ['Rick Wade'] | `38DC6h7IkEJBsx3uiINhuo` |
| 123.6 | 99455 | First Plate 2 | ['Shinichi Atobe'] | `151rvi7L8tu8XVooljPGV0` |
| 124.0 | 33304 | Force X | ['Anton Kubikov'] | `1fvHJJ7Ai2obOE36aKPcgQ` |
| 124.3 | 149870 | Quadrant Dub II | ['Basic Channel'] | `3YMuK4hHy4Q7Y3NhKjaCd4` |
| 124.7 | ? | Inspiration - Interpreted by Convextion | ['Delano Smith', 'Convextion'] | `48jETVbYvr7PMw7iGyFDp6` |
| 125.0 | 143906 | Disappear | ['Shinichi Atobe'] | `0wS2lHu920Nm9G5Ee24mjW` |
| 125.0 | 110553 | Angel Version | ['Paul St. Hilaire', 'Intrusion'] | `1y1YpiTiJWWcxtyQVsU0Jp` |
| 125.0 | 41902 | Zero Gravity | ['Monolake'] | `7jrQxiBMFmlnmB6CWuJXIP` |
| 125.0 | 37119 | I Do Believe | ['Rick Wade'] | `3zrQigdSs6pLkXOrXgf6HL` |
| 125.1 | 196986 | Q1.1/I | ['Basic Channel'] | `6YMctIDjfEbm5QsbKSwIW1` |
| 125.8 | 31422 | Blessed Are the Meek - Mixed | ['Amir Alexander'] | `1X9WsjmYiDrNGBqC7BUTNd` |
| 126.0 | 55000 | En Route | ['Fluxion'] | `0BNJ3ih7UfXag9J3O8fzfA` |
| 126.0 | 47060 | Dawn | ['Fluxion'] | `3NN6YXqfnhqrzyTM2idZdo` |
| 126.0 | 37476 | Kaledra | ['Maurizio', 'Ansome', 'Hadone'] | `0bhkoSG87IhXbiPt4hmaUl` |
| 126.0 | ? | Can You See (DJ-Kicks) - mixed | ['Levon Vincent', 'Marcel Dettmann'] | `2LhzUq59oeZI6QQBpCabUu` |
| 126.6 | 174650 | Resonance | ['Vainqueur', 'Substance'] | `0QJbWNtbx7IHfhuY4PNbK8` |
| 126.6 | 89399 | Reverberation | ['Vainqueur', 'Substance'] | `5xHKk5E3IV8QR9pTfaIhFm` |
| 128.0 | 112288 | Wind in Trees | ['Deepchord'] | `2l8DHlAVd5LVYs7fct0PDG` |
| 130.0 | ? | Transport - Carl Craig Remix - DJ Deep & Roman Poncet Rework | ['Carl Craig', 'Juan Atkins', 'Moritz Von Oswald'] | `3Y3wN1aaMm3MXaBjpbRdBu` |
| 131.0 | ? | Libration - Stone Version | ['Vainqueur', 'Substance'] | `0MGyPO3TwIvOlqeZ8rqoI3` |
| 133.0 | 27260 | The Vineyard - Convextion Remix | ['Florence', 'Convextion'] | `06lUNKFTFL1pU63KrZEiKU` |
| 134.0 | 53921 | Red Alphonso | ['Monolake'] | `5gjeZjMfLOVCIoioMZuUZV` |

## Output contract
Write this JSON to `plans/haze-refresh-20261115b.json` and print nothing else:
```json
{
  "lane": "Haze",
  "playlist_id": "5Da14GhMSe8MEtyzEUM9ul",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```