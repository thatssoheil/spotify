# Design brief — Classical

Lane file: `plans/classical-grow-20261118.json`
Playlist id: `0xt6DztfBP9lqyOOGgR4IB`
Target length: **24 tracks**
Working BPM window: 0–300

## What this lane is
Baroque keyboard, sacred choral, French impressionism and minimalism - the recital as an object of class: Bach (Goldberg, Partitas, Well-Tempered), Rameau and Couperin, Scarlatti, Satie (Gymnopedies, Gnossiennes), Debussy, Ravel, Mompou, Faure, Durufle, Poulenc, Messiaen, Part (Cantus, Fratres, Tabula Rasa, Nunc Dimittis), Tavener, Gorecki, Bryars, Glass, Reich, Feldman,late Schubert and Schumann. Performed, not compiled: name performers whose reading is the reason (Gould, Olafsson, Entremont, Jarvi, Hilliard, Kronos, Pires, Uchida, Sokolov, Schiff, Hewitt, Perahia, von Otter, Tharaud, Buniatishvili). He wants masterpieces and room for them, not a survey: prefer the canonical recording of a piece over a filler reading, and never two readings of the same work in one recital.

## What is in it right now (measured tempo, reach)
-      ? BPM · pop       ? — Goldberg Variations, BWV 988: Aria — Johann Sebastian Bach, Glenn Gould  `5bu9A6uphPWg39RC3ZKeku`
-      ? BPM · pop       ? — Gymnopédie No. 1 — Erik Satie, Philippe Entremont  `5OPT7l9b5SMwfTQgLPoNl7`
-      ? BPM · pop       ? — Pärt: Cantus in memoriam Benjamin Britten — Arvo Pärt, Paavo Järvi, Estonian National Symphony Orchestra  `6a48CvQ2ZktRhAmLUdJW70`
-      ? BPM · pop       ? — Les tendres plaintes — Jean-Philippe Rameau, Víkingur Ólafsson  `5ri67RAEZagRuHyRORNzlV`
-      ? BPM · pop       ? — Les Tendres Plaintes — Jean-Philippe Rameau, Jiwon Choi  `1Gc0X6VzNSzqieQFwmcjPa`
-      ? BPM · pop       ? — Nunc Dimittis — Arvo Pärt, Estonian Philharmonic Chamber Choir, Paul Hillier  `4yYRXposEvz7XSKLxBZipk`
-      ? BPM · pop       ? — Byrd: Pavana Lachrymae (After Dowland's "Flow My Tears") — William Byrd, Shani Diluka  `17o3qG8pOJA5PMFPzKFjN4`
-      ? BPM · pop       ? — Beethoven: Piano Sonata No. 32 in C Minor, Op. 111: II. Arietta. Adagio molto semplice e cantabile — Ludwig van Beethoven, Stephen Kovacevich  `3IRRIXe5IA3HX6wpxbvYTp`
-      ? BPM · pop       ? — Symphony No. 3, Op. 36: II. Lento e Largo - Tranquillissimo — Henryk Górecki, Dawn Upshaw, London Sinfonietta, David Zinman  `4iCn374fZg5UbGD1xFNo1m`
-      ? BPM · pop       ? — Pavane pour une infante défunte, M. 19a — Maurice Ravel, Berliner Philharmoniker, Herbert von Karajan  `1Iu2YNd9cPyEFhMVMUUEXz`
-      ? BPM · pop       ? — Lonely Angel — Pēteris Vasks, Margaret Batjer, Los Angeles Chamber Orchestra, Jeffrey Kahane  `2wBh7YJa3BmeAGe4Vokzkw`
-      ? BPM · pop       ? — Louange à l'Éternité de Jésus (From "Quartet for the End of Time") — Olivier Messiaen, Yo-Yo Ma, Kathryn Stott  `1HMUl1cfGMbIdMUOCT42D6`

## Your block
Whole-lane design.

## Quality floor — read this before you pick
- **Hard reach floor for this lane: every track that is NOT already in the lane must have pop ≥ 0.** The referee enforces it and refuses the whole plan, so a pick under it costs you a draft. This lane runs BELOW the usual 120,000 on purpose: its canon lives at 50-110k reach, and a higher floor would filter out exactly the records that define it. The floor is still a floor — nothing under it. A track already in the lane is exempt (a hold is a structural allowance, not a quality claim), which is why a held record may sit near the floor to keep a seam legal.
- The pool below holds 648 candidates. Headroom needed: 2.5x the slots.
- **Never fill a slot with the best of what is left.** Every pick must be able to sit next to the lane opener without embarrassing itself. If you would not defend it, leave the slot out and shorten the plan.
- If the pool cannot support this block at that standard, **design a shorter block** and say why in `notes`. A short, strong lane beats a long, thin one.

## Design the end first — approved 2026-11-15

He enjoys the head of a set and not all the way along, and the reason is structural: a lane climbs in tempo, the pool is thinnest at the top of the band, and a designer who starts at track 1 spends the good material on the open and pads the close. So:

1. **Choose the close before anything else** — the last three tracks, from the strongest and most certain material in the pool. Then the body backwards, then the open. The head is easy; the end is what the previous cycles got wrong.
2. **The strongest records go at positions 8-10, not 1-2.** He leaves a set at a median of half its length; if the best material is in the first three tracks, the session that dies at track 8 never reached it. Put a real peak in the back half.
3. **The tail may not be a discount.** Median reach over the last 40% must be at least 80% of the first 60%. If the pool cannot supply that, the answer is a shorter set — not cheaper records — and `tail_exemption` with the measured reason if it truly cannot.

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

- 2026-11-18T11:27 — **Far Behind** — Nils Hoffmann, Panama  [Deep #6] — deep play, strong signal
- 2026-11-18T11:23 — **The Melody - Henrik Schwarz Remix** — Carl Craig, Francesco Tristano, Les Siècles, François-Xavier Roth, Henrik Schwarz  [Deep #5]
- 2026-11-18T11:17 — **Birdsong - Super Flu Remix** — Claptone, Zola Blood, Super Flu  [Deep #4]
- 2026-11-18T11:11 — **Deep Strings** — Hraach  [Deep #3]
- 2026-11-18T10:58 — **Moments - Ben Böhmer & Nils Hoffmann Remix** — Kidnap, Leo Stannard, Ben Böhmer, Nils Hoffmann  [Deep #2]
- 2026-11-18T10:54 — **Of Muses and Slaves** — Henry Saiz  [Deep #1] — top of set, routine
- 2026-11-18T10:51 — **Mori Shej** — Satori, Peia  [Deep #0] — top of set, routine
- 2026-11-18T09:58 — **Concave 1** — Juan Atkins, Moritz Von Oswald, Borderland  [Broken #1] — top of set, routine
- 2026-11-18T09:53 — **At Les - Christian Smith's Hypnotica Remix** — Carl Craig, Christian Smith  [Broken #0] — top of set, routine
- 2026-11-18T09:38 — **Levo - (Club Edit)** — ['Recondite', 'Recondite']  
- 2026-11-18T09:33 — **Sansula - Max Cooper's "Lost in Sound" Mix** — ['Dominik Eulberg', 'Dominik Eulberg']  
- 2026-11-18T09:26 — **9 Days** — ['Julia Church', 'Nils Hoffmann']  
- 2026-11-18T09:22 — **Distant Shores** — ['Petar Dundov']  
- 2026-11-18T09:12 — **Hologram** — ['Bedouin']  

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
- ['Nico Morano', 'Mewhy'] (16 plays)
- ['YokoO', 'Retza'] (13 plays)
- ['Miss Kittin', 'The Hacker'] (13 plays)
- ['Drexciya'] (13 plays)
- Erik Satie, Philippe Entremont (11 plays)
- ['RÜFÜS DU SOL'] (9 plays)

## The candidate pool (never served, measured tempo)

| bpm | pop | track | artist | id |
|---|---|---|---|---|
| ? | ? | French Suite No. 5 in G Major, BWV 816: IV. Gavotte | Johann Sebastian Bach, Bruce Liu | `22Ki4Ww04y4kmd1tHWQ5ji` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude No. 1 in C Major, BWV 846/1 | ['Johann Sebastian Bach', 'Maurizio Pollini'] | `2w2FzZKSwudBZjOsCei9Qz` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude No. 15 in G Major, BWV 860/1 | ['Johann Sebastian Bach', 'Maurizio Pollini'] | `5M1mEP6iqwZBnKD9SL1m3O` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude No. 15 in G Major, BWV 860/1 | ['Johann Sebastian Bach', 'Maurizio Pollini'] | `6x5kILRzBW5JqdF6X7VE1P` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude No. 15 in G Major, BWV 860/1 | ['Johann Sebastian Bach', 'Maurizio Pollini'] | `24GKz7Us3UcS1scpai1eCR` |
| ? | ? | Goldberg Variations, BWV 988: Aria | ['Johann Sebastian Bach', 'Glenn Gould'] | `5bu9A6uphPWg39RC3ZKeku` |
| ? | ? | Piano Concerto No. 5 in E-Flat Major, Op. 73 "Emperor": II. Adagio un poco mosso | ['Ludwig van Beethoven', 'Glenn Gould', 'Leopold Stokowski', 'American Symphony Orchestra'] | `75w6tkmyGfzuhK5caXRXdK` |
| ? | ? | Redlight | ['Glenn Gould'] | `1YA6bogJCDGrBFTFQZP4ml` |
| ? | ? | Gettin' That (feat. Chief Awuah) | ['Glenn Gould', 'Chief Awuah'] | `7tXQ7GaDQKvg6q8HEaLSHl` |
| ? | ? | Goodnight (feat. Gabriel Pick & Your Hunni) | ['Glenn Gould', 'Gabriel Pick', 'Your Hunni'] | `0yc6Vf4NlwEwuQKLeZfMh0` |
| ? | ? | Sonata in A minor "Württembergische Sonate" No. 1, Wq. 49 No. 1 (H. 30): III. Allegro assai | ['Glenn Gould'] | `087EgYpTedieeLTkeSMFys` |
| ? | ? | Piano (feat. Glenn Gould) | ['Nick Ward', 'Glenn Gould'] | `2RP10Jwt6qUGcqIizirlwi` |
| ? | ? | Piano (feat. Glenn Gould) | ['Nick Ward', 'Glenn Gould'] | `0aICRZ9KAedtt5js3lQqMq` |
| ? | ? | Erbarm dich mein, o Herre Gott, BWV 721 (Performed on Piano) | ['Johann Sebastian Bach', 'Víkingur Ólafsson'] | `3VA5Ba50BV9teYFJdgrPGG` |
| ? | ? | Goldberg Variations, BWV 988: Var. 1 | ['Johann Sebastian Bach', 'Víkingur Ólafsson'] | `13173EKGxehGnPX91mrocp` |
| ? | ? | Goldberg Variations, BWV 988: Var. 5 | ['Johann Sebastian Bach', 'Víkingur Ólafsson'] | `5em9fuLQ43vlXxyTzQ61u8` |
| ? | ? | Keyboard Concerto No. 1 in D Major, BWV 972 (After Vivaldi, RV 230): II. Larghetto | ['Johann Sebastian Bach', 'Víkingur Ólafsson'] | `7eB8nL7Xv5Ggh7P2FQsWj7` |
| ? | ? | Air on the G String (Arr. Ólafsson for Piano from Orchestral Suite No. 3, BWV 1068) | ['Johann Sebastian Bach', 'Víkingur Ólafsson'] | `3fY7vzcur8GfuonC0dDqtQ` |
| ? | ? | Gymnopédie No. 1 | ['Erik Satie', 'Philippe Entremont'] | `5OPT7l9b5SMwfTQgLPoNl7` |
| ? | ? | Gymnopédie No. 1 | ['Erik Satie', 'Philippe Entremont'] | `5NGtFXVpXSvwunEIGeviY3` |
| ? | ? | Gymnopédie No. 3 | ['Erik Satie', 'Philippe Entremont'] | `0hZBK2IS2uKdWVwEWXX1vB` |
| ? | ? | Gymnopédie No. 3 | ['Erik Satie', 'Philippe Entremont'] | `0ZJuKm8yuRqPMR3U9BkjQf` |
| ? | ? | Carnival of the Animals, R. 125: Aquarium | ['Camille Saint-Saëns', 'Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse'] | `0Ey7pzfnHQG3frp7dSOnLO` |
| ? | ? | Carnival of the Animals, R. 125: The Swan | ['Camille Saint-Saëns', 'Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse'] | `0DxTEuqiERU7W4Cfy6IeLa` |
| ? | ? | Gymnopédie No. 2 | ['Erik Satie', 'Philippe Entremont'] | `5SBERonheeqbIhNqPTctU6` |
| ? | ? | Gnossienne No. 1 | ['Erik Satie', 'Philippe Entremont'] | `7jt8UEQAatUROLZPbKdI1k` |
| ? | ? | 3 Gymnopédies: No. 1, Lent et douloureux | ['Erik Satie', 'Philippe Entremont'] | `0mQOXdCy45Vk7eZZY9jK02` |
| ? | ? | Gymnopédie No. 2 | ['Erik Satie', 'Philippe Entremont'] | `42ZMEPVpGgd7AATzt8Fan6` |
| ? | ? | Carnival of the Animals, R. 125: The Swan | ['Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse', 'Alain Marion'] | `0ZOswkpnhzqIMfHOEiaGXv` |
| ? | ? | Rêverie, L. 68 | ['Philippe Entremont'] | `28E0YxC1cMoyjhfpVze8gh` |
| ? | ? | Piano Concerto in A Minor, Op. 16: II. Adagio | ['Edvard Grieg', 'Philippe Entremont', 'Eugene Ormandy', 'The Philadelphia Orchestra'] | `6y0pzvoCUqsJQSGaf8p2rP` |
| ? | ? | Gymnopédie No. 1 | ['Erik Satie', 'Philippe Entremont'] | `4Q6biP5MNBTxPLEH2LSWJ6` |
| ? | ? | Serenade in C Major, Op. 48, TH 48: II. Walzer | ['Pyotr Ilyich Tchaikovsky', 'Wiener KammerOrchester', 'Philippe Entremont'] | `2Rk6X1qrR23Rr7HzOzlkez` |
| ? | ? | Souvenir de Florence in D Minor, Op. 70 TH 118: IV. Allegro vivace | ['Pyotr Ilyich Tchaikovsky', 'Wiener KammerOrchester', 'Philippe Entremont'] | `2Q3fcBoUk3PuYn2T2Cdrsv` |
| ? | ? | Carnival of the Animals, R. 125: The Swan | ['Camille Saint-Saëns', 'Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse'] | `1855kbhzrELhGpVQuPpHML` |
| ? | ? | 3 Gymnopédies, No. 3: Lent et grave | ['Erik Satie', 'Philippe Entremont'] | `0yEux1OZFzjsKHONtNV6l8` |
| ? | ? | Carnival of the Animals, R. 125: The Cuckoo in the Heart of the Woods | ['Camille Saint-Saëns', 'Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse'] | `2OMoww3EQtZVNtcjhZOg3F` |
| ? | ? | Carnival of the Animals, R. 125: The Elephant | ['Camille Saint-Saëns', 'Philippe Entremont', 'Gaby Casadesus', 'Yo-Yo Ma', 'Michel Cerruti', 'Michel Cals', 'Régis Pasquier', 'Yan Pascal Tortelier', 'Gabin Lauridon', 'Gerard Causse'] | `1ATcoUg4ASnchK1oYd9KBv` |
| ? | ? | Pärt: Cantus in memoriam Benjamin Britten | ['Arvo Pärt', 'Paavo Järvi', 'Estonian National Symphony Orchestra'] | `6a48CvQ2ZktRhAmLUdJW70` |
| ? | ? | Pärt: Pro et contra: II. Largo | ['Arvo Pärt', 'Paavo Järvi', 'Truls Mørk', 'Estonian National Symphony Orchestra'] | `045L5loTlr1wsalgwBDERf` |
| ? | ? | Pärt: Silouans Song | ['Arvo Pärt', 'Paavo Järvi', 'Estonian National Symphony Orchestra'] | `2kvBgJ3J2B3PMhsmcJgasc` |
| ? | ? | Grieg: Peer Gynt, Op. 23, Act 4: No. 13, Prelude. Morning Mood | ['Edvard Grieg', 'Paavo Järvi', 'Estonian National Symphony Orchestra'] | `5CN54x0i1bZfRo29zWDE8Z` |
| ? | ? | Piano Concerto No. 2 in C Minor, Op. 18: I. Moderato | ['Sergei Rachmaninoff', 'Khatia Buniatishvili', 'Paavo Järvi', 'Czech Philharmonic'] | `7fcDQg8prLdJwim6Ey7neB` |
| ? | ? | Prince Igor, Act II: Polovtsian Dances, Dance II | ['Alexander Borodin', 'Choir of Mariinsky Theatre, Saint Petersburg', 'Paavo Järvi', 'Orchestre Philharmonique de Radio France'] | `3qDpMgJ28GwGu2P3UePSvW` |
| ? | ? | Fauré: Requiem, Op. 48: VII. In Paradisum | ['Gabriel Fauré', 'Paavo Järvi', "Choeur de l'Orchestre de Paris", 'Orchestre de Paris'] | `5j9FvY8pDRzFtXYIPYRyTG` |
| ? | ? | Fauré: Pavane, Op. 50 (Version with Chorus) | ['Gabriel Fauré', 'Paavo Järvi', "Choeur de l'Orchestre de Paris", 'Orchestre de Paris'] | `1NlERAAQeQOT0H9nNTJ0sE` |
| ? | ? | Piano Concerto No. 2 in C Minor, Op. 18: II. Adagio sostenuto | ['Sergei Rachmaninoff', 'Khatia Buniatishvili', 'Paavo Järvi', 'Czech Philharmonic'] | `09rSXt91Fe1b6ZBjKrbzhL` |
| ? | ? | Grieg: Peer Gynt, Op. 23, Act 4: No. 13, Prelude. Morning Mood | ['Edvard Grieg', 'Paavo Järvi', 'Estonian National Symphony Orchestra'] | `0EODY3NCmI2gKEeYhMZJ6O` |
| ? | ? | Grieg: Peer Gynt, Op. 23, Act 2: No. 3a, Halling | ['Edvard Grieg', 'Paavo Järvi'] | `7fCCzMlYvNpK9wRYItVJ8N` |
| ? | ? | Spiegel im spiegel | ['Arvo Pärt', 'Angèle Dubeau', 'La Pietà'] | `7zHd9LxIZB8WKosSWN9Umj` |
| ? | ? | Für Alina | ['Arvo Pärt', 'Alexander Malter'] | `2Lio4KTzsA8BPLhXmyo4CQ` |
| ? | ? | Fratres | ['Arvo Pärt', 'Gidon Kremer', 'Keith Jarrett'] | `7HghA8IIzsVsoF16SNSmbn` |
| ? | ? | Spiegel im Spiegel - Arr. for Violin and Piano | ['Arvo Pärt', 'Luke Faulkner', 'Nadia Vasileva'] | `4z42LRWTqKvAOmzlgdNwHo` |
| ? | ? | 7 Magnificat-Antiphons: No. 6, O König aller Völker | ['Arvo Pärt', 'Vox Clamantis', 'Jaan-Eik Tulve'] | `13zjRHMBjLn7yFwMqUy1Xj` |
| ? | ? | Cantus in memoriam Benjamin Britten | ['Arvo Pärt', 'Staatsorchester Stuttgart', 'Dennis Russell Davies'] | `00tv89P61hSbzt5MpL4pBG` |
| ? | ? | Pärt: Tabula Rasa: I. Ludus | ['Arvo Pärt', 'Renaud Capuçon', 'François Sochard', 'Guillaume Bellom', 'Orchestre de Chambre de Lausanne'] | `77UUZAfa3zQwPzVWeIyesQ` |
| ? | ? | Pärt: Spiegel im Spiegel | ['Arvo Pärt', 'Renaud Capuçon', 'Guillaume Bellom'] | `0Oqu3THqxi4dL1LfowsFog` |
| ? | ? | Cello Suite No. 1 in G Major, BWV 1007: I. Prélude | ['Johann Sebastian Bach', 'Yo-Yo Ma'] | `17i5jLpzndlQhbS4SrTd0B` |
| ? | ? | Orchestral Suite No. 3 in D Major, BWV 1068: II. Air "on the G String" | ['Johann Sebastian Bach', 'David Bell', 'Berliner Philharmoniker', 'Herbert von Karajan'] | `6pt8oGfiwgidz03nGw1zTb` |
| ? | ? | Bach, JS: Orchestral Suite No. 3 in D Major, BWV 1068: II. Air (Transcr. Capuçon & Bellom for Violin and Piano) | ['Johann Sebastian Bach', 'Renaud Capuçon', 'Guillaume Bellom'] | `7sMcWwwkl6enMrPnwTXCa5` |
| ? | ? | English Suite No. 2 in A Minor, BWV 807: II. Allemande | ['Johann Sebastian Bach', 'Angela Hewitt'] | `2zbB4fTuhAzn3EeT4V386g` |
| ? | ? | Goldberg Variations, BWV 988: Var. 25. a 2 Clav. Adagio | ['Johann Sebastian Bach', 'Tatiana Nikolayeva'] | `2FkNKcRRYONBxSa3dSlU3O` |
| ? | ? | Satie: Gymnopédie No. 1 (Orch. Ducros) | ['Erik Satie', 'Gautier Capuçon', 'Jérôme Ducros', 'Adrien Perruchon', 'Orchestre de chambre de Paris'] | `3C9fwLZ8prPQUYia31IQcq` |
| ? | ? | Satie / Orch. Ducros: Gymnopédie No. 1 | ['Erik Satie', 'Gautier Capuçon', 'Jerome Ducros', 'Adrien Perruchon', 'Orchestre de chambre de Paris'] | `0Seumg0NAq7KS1r0Yso52H` |
| ? | ? | Douze petits chorals: Choral No. 9 | ['Erik Satie', 'Jean-Yves Thibaudet'] | `4VWclqM6uiv4Ouf6OMeK3d` |
| ? | ? | Satie: Enfantillages pittoresques: No. 2, Berceuse | ['Erik Satie', 'Aldo Ciccolini'] | `6B7p54FJarIYK69wKlDDhw` |
| ? | ? | Parade (Version for Piano 4 Hands): VI. Suite au "Prélude du rideau rouge" | ['Erik Satie', 'Pascal Rogé', 'Jean-Philippe Collard'] | `4Rfmby7Gz90pIFyQ8797Q0` |
| ? | ? | Ravel: Berceuse sur le nom de Fauré, M. 74 | ['Maurice Ravel', 'Jean-Jacques Kantorow', 'Jacques Rouvier'] | `2GpulNpFtHON13ChKwQD6h` |
| ? | ? | Ravel: Ma mère l'Oye, M. 60: I. Pavane de la Belle au bois dormant | ['Maurice Ravel', 'Yannick Nézet-Séguin', 'Rotterdam Philharmonic Orchestra'] | `7KyrMBoXxY8B3G2m2swKvF` |
| ? | ? | Ravel: Pavane pour une infante défunte, M. 19 (Arr. Lenaerts for Harp) | ['Maurice Ravel', 'Anneleen Lenaerts'] | `35QmLSkrvg7nXWvOC8ggAq` |
| ? | ? | Menuet in C-Sharp Minor, M. 42 | ['Maurice Ravel', 'Steven Osborne'] | `0kZEU0AeyhyVLoe1V6Gauj` |
| ? | ? | Valses nobles et sentimentales, M. 61: VI. Vif | ['Maurice Ravel', 'Steven Osborne'] | `4XQ2Ho0HLKQOGY1ZYhB0L5` |
| ? | ? | Suite bergamasque, L. 75: III. Clair de lune | ['Claude Debussy', 'Alice Sara Ott'] | `1cmigB9I6IRpFqjIbzvSQB` |
| ? | ? | Clair de Lune, L. 32 | ['Claude Debussy', 'Martin Jones'] | `5u5aVJKjSMJr4zesMPz7bL` |
| ? | ? | Debussy: Suite bergamasque, CD 82, L. 75: III. Clair de lune | ['Claude Debussy', 'Alexandre Tharaud'] | `6MXEzWjTR9vO6IFSCKvjeL` |
| ? | ? | Suite bergamasque, L. 75 (Arr. for Orchestra): III. Clair de lune | ['Claude Debussy', 'フランス国立リヨン管弦楽団', '準・メルクル'] | `1CLOalrJ6MHBd4DserdJC6` |
| ? | ? | Morceau de concours, CD 117 | ['Claude Debussy', 'Steven Osborne'] | `4pfpbzfsH9JzMsHH2xkXB7` |
| ? | ? | Debussy: Rêverie, CD 76, L. 68 | ['Claude Debussy', 'Shani Diluka'] | `32FOR8COACgMbAg8M5G5AY` |
| ? | ? | Debussy: Préludes, Livre I, CD 125, L. 117: No. 8, La fille aux cheveux de lin (Transc. Cáceres for Two Guitars) | ['Claude Debussy', 'Turibio Santos', 'Oscar Caceres'] | `3iL8CAqNobV1Bp0NFR86Zi` |
| ? | ? | Mompou: Combat del somni: No. 1, Damunt de tu només les flors (Arr. Allhoff for Trumpet and Piano) | ['Federico Mompou', 'Lucienne Renaudin Vary', 'Tim Allhoff'] | `64KCwFySziL8WAD5gvvSq9` |
| ? | ? | Música callada I: No. 8, Semplice | ['Federico Mompou', 'Stephen Hough'] | `6e2pwVmuj9bkzbxtrvuTSX` |
| ? | ? | Au clair de la lune: Glossa sobre | ['Federico Mompou', 'Bruce Liu'] | `7ixEtip4qy1uAOIXUrRbvh` |
| ? | ? | Cantar del Alma (arr. Saxophone by Carlos Gimenez) | ['Federico Mompou', 'Carlos Giménez', 'José Alberto del Cerro'] | `2AzwsmfZzsey25wWQ2BuS9` |
| ? | ? | Musica callada I Angelico | ['Federico Mompou', 'Arcadi Volodos'] | `659hxuqutVn4k51rgTJPxb` |
| ? | ? | Música callada I: No. 1, Angelico | ['Federico Mompou', 'Stephen Hough'] | `6O1k2LpVCOT2SDxL0EMKAu` |
| ? | ? | Suite compostelana: II. Coral | ['Federico Mompou', 'Krzysztof Meisinger'] | `5o1YvihFCxdHWlW9yWtEjB` |
| ? | ? | Variations sur un thème de Chopin: VI. Recitativo. Lento | ['Federico Mompou', 'Martín García García'] | `7BPLAmaeKsAFlBOHC769HA` |
| ? | ? | Variations sur un thème de Chopin: X. Évocation | ['Federico Mompou', 'Martín García García'] | `45rTCNjSTtOpLrSij9pzOm` |
| ? | ? | Variations sur un thème de Chopin: Ill. Lento, pour la main gauche | ['Federico Mompou', 'Martín García García'] | `7L3l9VW59HjPaviWawXRDf` |
| ? | ? | Ave verum corpus | ['Francis Poulenc', "Sofia Chamber Choir 'Lyubomir Pipkov'"] | `66QRzzefs9WxKEEaZ8Oiq5` |
| ? | ? | Poulenc: Cello Sonata, FP 143: II. Cavatine | ['Francis Poulenc', 'Daniel Müller-Schott', 'Robert Kulek'] | `6tmzIxHREnZzKSDMm6CNNS` |
| ? | ? | Poulenc: Cello Sonata, FP 143: II. Cavatine | ['Francis Poulenc', 'Daniel Müller-Schott', 'Robert Kulek'] | `3y4NyHSzdet4jIryJwOhv8` |
| ? | ? | Les chemins de l'amour, FP. 106 | ['Francis Poulenc', 'Tomoharu Ushida'] | `0tP5zFnTaXEAvsEvSdLbsz` |
| ? | ? | 8 Nocturnes, FP 56: No. 4 in C Minor. Bal fantôme | ['Francis Poulenc', 'Stephen Hough'] | `4w1cIoPF3rc9tJrE0pQ0qe` |
| ? | ? | Sonata for Cello and Piano, FP 143: II. Cavatine | ['Francis Poulenc', 'Basile Ausländer', 'Jansen Ryser'] | `02hsCewOQNNo9hSxtW2b50` |
| ? | ? | Sinfonietta, FP 141: III. Andante cantabile | ['Francis Poulenc', 'ORF Radio-Symphonieorchester Wien', 'Simone Menezes'] | `6gzOZHkt1UCiqXwu0ZiSXx` |
| ? | ? | 3 Novelettes, FP 47/173: III. Andantino tranquillo (Sur un thème de Manuel de Falla) | ['Francis Poulenc', 'Steven Osborne'] | `6uLDs1gQpuYxzoOjzV6hp6` |
| ? | ? | Trois Mélodies: Pourquoi | ['Olivier Messiaen', 'Sylvia McNair', 'Roger Vignoles'] | `2Tttid4pGDl0JIasTddVw2` |
| ? | ? | Préludes: La colombe (the Dove) | ['Olivier Messiaen', 'Håkon Austbø'] | `3OGmpnuV08yyQTBP9YX66q` |
| ? | ? | Quatuor pour la fin du Temps: V. Louange à l'éternité de Jésus | ['Olivier Messiaen', 'Lucas Debargue', 'Torleif Thedéen'] | `5UZPZncpN1909irGyeo6Kh` |
| ? | ? | Louange à l'Éternité de Jésus (From "Quartet for the End of Time") | ['Olivier Messiaen', 'Yo-Yo Ma', 'Kathryn Stott'] | `1HMUl1cfGMbIdMUOCT42D6` |
| ? | ? | Turangalîla-Symphonie: VI. Jardin du sommeil d'amour | ['Olivier Messiaen', 'Yuja Wang', 'Cécile Lartigau', 'Boston Symphony Orchestra', 'Andris Nelsons'] | `0cPf8VU3Rt2VZw64MOXp7I` |
| ? | ? | Quatuor pour la fin du temps: V. Louange à l'Éternité de Jésus | ['Olivier Messiaen', 'Caroline Shaw', 'Andrew Yee'] | `1FlPBV0KZRkZ08FozaFIXI` |
| ? | ? | Turangalîla-Symphonie: I. Introduction | ['Olivier Messiaen', 'Yuja Wang', 'Cécile Lartigau', 'Boston Symphony Orchestra', 'Andris Nelsons'] | `5K23vcy0wVvVJBClMyKDSg` |
| ? | ? | Turangalîla-Symphonie: III. Turangalîla 1 | ['Olivier Messiaen', 'Yuja Wang', 'Cécile Lartigau', 'Boston Symphony Orchestra', 'Andris Nelsons'] | `6zEwtHReba9nseXUfU2hoL` |
| ? | ? | Quatuor pour la fin du Temps: I. Liturgie de cristal | ['Olivier Messiaen', 'Louise Bessette', 'Cameron Crozman', 'Dominic Desautels', 'Mark Lee'] | `4QbZ1OLyFlhE66y9VKch8j` |
| ? | ? | Funeral Canticle | ['John Tavener', 'Academy of Ancient Music', 'Paul Goodwin', 'George Mosley', 'The Academy Of Ancient Music Chorus', 'Andrew Manze'] | `6Uxz5rekO7T6ByhQekIZO9` |
| ? | ? | The Lamb | ['John Tavener', 'The Temple Church Choir', 'Stephen Layton'] | `1iUNUV6RiPrwKTKJjNQb5B` |
| ? | ? | Eternity's Sunrise | ['John Tavener', 'Academy of Ancient Music', 'Paul Goodwin', 'Patricia Rozario', 'Andrew Manze'] | `5C95EMfTBSQFbM07lXQo29` |
| ? | ? | Hymn To The Mother Of God | ['John Tavener', 'Gabrieli', 'Paul McCreesh'] | `0cVZ8uxj8aBvSaAODQ9mQt` |
| ? | ? | Mother Of God, Here I Stand | ['John Tavener', 'VOCES8'] | `6MC5NV7ihoyyauUukya1mr` |
| ? | ? | The Lamb | ['John Tavener', '12 Ensemble'] | `7wvy3ROg2vEJyWgjDvMD8m` |
| ? | ? | The Mother of God | ['John Tavener', 'Libera', 'Robert Prizeman'] | `4PokJ4qbqYn76TCNK2Xuau` |
| ? | ? | The Lamb (Arr. Sir Stephen Cleobury for Vocal Ensemble) | ['John Tavener', 'Sir Stephen Cleobury', "Choir of King's College, Cambridge"] | `5VApty5M0o8ZXBWiJefp4r` |
| ? | ? | Mother of God Here I Stand | ['Ensemble la Sportelle', 'Owain Park', 'John Tavener'] | `2Q23IzMk6loNo4XkaYlt7q` |
| ? | ? | Tavener: Song for Athene | ['John Tavener', "Choir of King's College, Cambridge", 'Stephen Cleobury'] | `3NiHQcmsLIFUefovmgIw8g` |
| ? | ? | The Protecting Veil | ['John Tavener', 'Maria Kliegel', 'Ulster Orchestra', 'Takuo Yuasa'] | `2cSozesbAXsil8c76gcSDS` |
| ? | ? | The Lamb | ['John Tavener', 'Edward Higginbottom', 'Choir of New College, Oxford'] | `22EfaQLsOBQizY51CgZ8PA` |
| ? | ? | Tavener: The Lamb | ['John Tavener', "Choir of King's College, Cambridge", 'Stephen Cleobury'] | `3h0kQCJJmjj529v55LsW0f` |
| ? | ? | The Lamb | ['John Tavener', 'The Choir Of Trinity College, Cambridge', 'Richard Marlow'] | `5AMFjr64FGHIaxYfDQCPpP` |
| ? | ? | Song for Athene | ['John Tavener', 'La Tempête', 'Simon-Pierre Bestion'] | `2U6Vg3VwADQFxZbVvY0Hln` |
| ? | ? | Mother of God, Here I Stand | ['John Tavener', 'Mikhail Yuryevich Lermontov', 'Tenebrae', 'Nigel Short'] | `5Sv3uu6kAcyzEDkAd7tjnW` |
| ? | ? | Funeral Ikos | ['John Tavener', 'Owain Park', 'The Gesualdo Six'] | `2gTrrcvyY6Juc2T4MgOIf2` |
| ? | ? | Symphony No. 3, Op. 36: II. Lento e Largo - Tranquillissimo | ['Henryk Górecki', 'Dawn Upshaw', 'London Sinfonietta', 'David Zinman'] | `4iCn374fZg5UbGD1xFNo1m` |
| ? | ? | Symphony No. 3, Op. 36: III. Lento - Cantabile Semplice | ['Henryk Górecki', 'Dawn Upshaw', 'London Sinfonietta', 'David Zinman'] | `5x7d8o3KPOBwZmwZvLIWQm` |
| ? | ? | Symphony No. 3 "Symphony of Sorrowful Songs": 2. Lento e largo | ['Henryk Górecki', 'Joanna Kozlowska', 'Warsaw Philharmonic Orchestra', 'Kazimierz Kord'] | `0UQ8gHACQG3LyPTAG3xKa4` |
| ? | ? | Symphony No. 3, Op. 36: I. Lento - Sostenuto Tranquillo Ma Cantabile | ['Henryk Górecki', 'Dawn Upshaw', 'London Sinfonietta', 'David Zinman'] | `7Mx00Ye1ypcK1hToeKyrVl` |
| ? | ? | Symphony No. 3 "Symphony of Sorrowful Songs": 3. Lento (Cantabile semplice) | ['Henryk Górecki', 'Joanna Kozlowska', 'Warsaw Philharmonic Orchestra', 'Kazimierz Kord'] | `3eAoGF8zreeSDbA4ojcssO` |
| ? | ? | Symphony No. 3 "Symphony of Sorrowful Songs": 2. Lento e largo | ['Henryk Górecki', 'Joanna Kozlowska', 'Warsaw Philharmonic Orchestra', 'Kazimierz Kord'] | `6y5zxryzxmyxYGYz1sqSjD` |
| ? | ? | Symphony No. 3, Op. 36, "Symphony of Sorrowful Songs": II. Lento e largo - Tranquillissimo | ['Henryk Górecki', 'Zofia Kilanowicz', 'Polish National Radio Symphony Orchestra', 'Antoni Wit'] | `540vNtsFvTIfyuScuuet3W` |
| ? | ? | Symphony No. 3, Op. 36, "Symphony of Sorrowful Songs": II. Lento e largo - Tranquillissimo | ['Henryk Górecki', 'Zofia Kilanowicz', 'Polish National Radio Symphony Orchestra', 'Antoni Wit'] | `6B9KkBYsIPnGiHmeNVdEdd` |
| ? | ? | Symphony No. 3, Op. 36 "Symphony of Sorrowful Songs": III. Lento. Cantabile semplice | ['Henryk Górecki', 'Zofia Kilanowicz', 'Polish National Radio Symphony Orchestra', 'Antoni Wit'] | `1qivoFGF1P6HCotZx92XMa` |
| ? | ? | 3 Utwory w dawnym stylu (3 Pieces in Old Style): I. — | ['Henryk Górecki', 'Polish National Radio Symphony Orchestra', 'Antoni Wit'] | `22jO6bIuhE6CkiPADTYOJV` |
| ? | ? | Górecki: Symphony No. 3, Op. 36 "Symphony of Sorrowful Songs": II. Lento e largo (Excerpt) | ['Henryk Górecki', 'Ernest Bour', 'Stefania Woytowicz', 'Symphonieorchester des Südwestfunks-Baden-Baden'] | `7nlmNFZFtMoC8nnA2shVRX` |
| ? | ? | Symphony No. 3 "Symphony of Sorrowful Songs": IIb. Lento e Largo – Tranquillissimo "Mamo, Mamo, Mamo, Niebios Przeczysta Królowo" | ['Henryk Górecki', 'Hera Hyesang Park', 'Orchestra del Teatro Carlo Felice', 'Jochen Rieder'] | `1hiJiRC5ANYvaFC3heq0TK` |
| ? | ? | Symphony No. 3 "Symphony of Sorrowful Songs": IIa. Lento e Largo – Tranquillissimo "Mamo, nie płacz, nie" | ['Henryk Górecki', 'Hera Hyesang Park', 'Orchestra del Teatro Carlo Felice', 'Jochen Rieder'] | `2CCd1mIWvb4vALsz4SZRAu` |
| ? | ? | Symphony No. 3, Op. 36 "Symphony of Sorrowful Songs": I. Lento - Sostenuto tranquillo ma cantabile | ['Henryk Górecki', 'Krzysztof Urbański', 'Michał Sławecki', 'Warsaw Philharmonic Orchestra'] | `1j428B0tVjfQiWHaygdcDD` |
| ? | ? | O Virgo Maria | ['Henryk Górecki', 'Jan Łukaszewski', 'Polish Chamber Choir'] | `3QRzYbXMjDIWrEd1dx6Vnr` |
| ? | ? | Sanctus, sanctus, sanctus | ['Henryk Górecki', 'Jan Łukaszewski', 'Polish Chamber Choir'] | `0cawdWUydfd9UyLt21WTJ3` |
| ? | ? | Jesus Christus resurrexit | ['Henryk Górecki', 'Jan Łukaszewski', 'Polish Chamber Choir'] | `02WwsQ8XSGX404QQyP5VZb` |
| ? | ? | Veni, o mater terrae | ['Henryk Górecki', 'Jan Łukaszewski', 'Polish Chamber Choir'] | `6sbMtVy2pxACLJFPoiFBdD` |
| ? | ? | Miserere, Op.44: 11. Miserere Nobis | ['Henryk Górecki', 'The Mancunium Consort'] | `2NnLsg9ljgFo8FMgRWfA6R` |
| ? | ? | Jesus' Blood Never Failed Me Yet | ['Gavin Bryars'] | `5TZZ1FqSZhWpLjUapdpG35` |
| ? | ? | The Sinking of the Titanic | ['Gavin Bryars'] | `46ZQNYMl3w3B6XJcpsuQl7` |
| ? | ? | Tre Laude Dolce: I | ['Gavin Bryars', 'Matthew Barley'] | `48Xjdp3UAOwjTqD6WP9usA` |
| ? | ? | Jesus' Blood Never Failed Me Yet: I. Tramp with Orchestra (String Quartet) | ['Gavin Bryars', 'The Hampton String Quartet', 'Michael Riesman'] | `3l9fxSVLZHPLnqC3PuaFhH` |
| ? | ? | The Sinking of the Titanic: 3. Hymn II | ['Gavin Bryars', 'Gavin Bryars Ensemble'] | `5PkuphYMFd0MOrkzzS01CO` |
| ? | ? | Lauda 3 | ['Gavin Bryars', 'Roger Heaton'] | `7Ibjxz4jgdhCgC6eWA22W6` |
| ? | ? | Harpsichord Concerto "Busoni's Chickering": Meno mosso | ['Gavin Bryars', 'Mahan Esfahani', 'Royal Liverpool Philharmonic Orchestra', 'Andrew Manze'] | `6KWYLvThchkpFy1HLvUddj` |
| ? | ? | The Sinking of the Titanic: 2. Titanic Hymn (Autumn) All strings | ['Gavin Bryars', 'Gavin Bryars Ensemble'] | `2PsRVsyFpdRW2rwBisqqSI` |
| ? | ? | The Sinking of the Titanic: 10. Last Hymn | ['Gavin Bryars', 'Gavin Bryars Ensemble'] | `4pUIqloojhqmKlbjN8aSWi` |
| ? | ? | Jesus' Blood Never Failed Me Yet - Live | ['Gavin Bryars', 'Art Of Time Ensemble'] | `64xrVIvSPXVftwLCyE5wk0` |
| ? | ? | Harpsichord Concerto "Busoni's Chickering": Poco più mosso | ['Gavin Bryars', 'Mahan Esfahani', 'Royal Liverpool Philharmonic Orchestra', 'Andrew Manze'] | `34cl7OIfVSQIGqCm6mWyoS` |
| ? | ? | Scene 1: Everybody Here? Ready? | ['Gavin Bryars', 'Anne Grimm', 'Richard Morris', 'Aventa Ensemble', 'Bill Linwood'] | `2zkA8FHBFHHJXMmviPeN6X` |
| ? | ? | Harpsichord Concerto "Busoni's Chickering": Adagio | ['Gavin Bryars', 'Mahan Esfahani', 'Royal Liverpool Philharmonic Orchestra', 'Andrew Manze'] | `0igyyaZNPt4Icg0oI8Nhi5` |
| ? | ? | Ah, Belinda | ['Gavin Bryars', 'Ida Toninato', 'Jennifer Thiessen', 'Jean-Christophe Lizotte', 'Njo Kong Kie'] | `3r3lyu5mBwypVoZBVnrkRm` |
| ? | ? | Harpsichord Concerto "Busoni's Chickering": Molto adagio | ['Gavin Bryars', 'Mahan Esfahani', 'Royal Liverpool Philharmonic Orchestra', 'Andrew Manze'] | `40s3il6zBDlu42w5JOyWoo` |
| ? | ? | Scene 6: We're on This Highway... | ['Gavin Bryars', 'Anne Grimm', 'Richard Morris', 'Aventa Ensemble', 'Bill Linwood'] | `19HkJDeG9gVIjPpq7LdEQP` |
| ? | ? | Moving Around the World on Horses | ['Gavin Bryars', 'Percussions Claviers de Lyon'] | `7D5e5d6l6uEvpUKXBNCBzq` |
| ? | ? | Koyaanisqatsi | ['Philip Glass'] | `7kz5wYuP7kULlvZ9xfsI59` |
| ? | ? | Prophecies | ['Philip Glass'] | `1QGQ7wB1KZfpbbWNFCaVGm` |
| ? | ? | Glassworks: Opening | ['Philip Glass', 'Víkingur Ólafsson'] | `2XYEu7Deyz20WeL6Py3XLc` |
| ? | ? | Walk to School | ['Philip Glass', 'Paul Leonard-Morgan'] | `3ODtGy133cqCHLufjWu14L` |
| ? | ? | String Quartet No. 3 "Mishima": VI. Mishima / Closing | ['Philip Glass', 'Carducci String Quartet'] | `7y0Pvk8uSYFD1mKFsdanJq` |
| ? | ? | Tesra for Piano | ['Philip Glass', 'Maki Namekawa'] | `3NG22KKplOm5AjObTLluIW` |
| ? | ? | Truman Sleeps (Arr. for Cello and Piano by O. Jockel) | ['Philip Glass', 'Camille Thomas', 'Oscar Jockel'] | `5obEeNyooBUwxOxd4aaAr7` |
| ? | ? | Mad Rush: Part D (Bar 232 - Bar 273) | ['Philip Glass', 'Vestard Shimkus'] | `2ox3cbtovW3Bt6QdlCwCDp` |
| ? | ? | Truman Sleeps (Arr. for Harp by Reyer Zwart) | ['Philip Glass', 'Lavinia Meijer'] | `74hjiZoQINrtmJkElf6qdx` |
| ? | ? | The Poet Acts - From "The Hours" | ['Philip Glass', 'Camille Thomas', 'Brussels Philharmonic', 'Oscar Jockel'] | `4xVHxfDRDUpVpxlUs2tgXe` |
| ? | ? | Electric Counterpoint: III. Fast | ['Steve Reich', 'Pat Metheny'] | `27WA4tdC9OuzjaDSaU9LQC` |
| ? | ? | Music for 18 Musicians: Pulses | ['Steve Reich'] | `3qeXCVaC4tO4gS2aPdlRmc` |
| ? | ? | Music for 18 Musicians: Section I | ['Steve Reich'] | `1LWabh9wqLITaRpYe82PoD` |
| ? | ? | Music for 18 Musicians: Section I | ['Steve Reich', 'Steve Reich Ensemble'] | `5tGWs87zoullFLKqnZTO0q` |
| ? | ? | Music for 18 Musicians: Section IIIA | ['Steve Reich'] | `33ow51yGQZ5xUTM6kGwHmE` |
| ? | ? | Different Trains: America—Before the war | ['Steve Reich', 'Kronos Quartet'] | `1YiBEdXvyWL9rupB3Cg4IQ` |
| ? | ? | Music for 18 Musicians: Section II | ['Steve Reich'] | `5rJMDZsYMWhOFCbZRr0wNm` |
| ? | ? | Music for 18 Musicians: Section IIIA | ['Steve Reich', 'Steve Reich Ensemble'] | `2lhxbL8qirjSQZdSPc60lb` |
| ? | ? | Jacob's Ladder: V. V'hinei, malachei Elokim olim v’yordim bo (And behold, messengers of G-d ascending and descending on it) | ['Steve Reich', 'New York Philharmonic', 'Jaap Van Zweden', 'Synergy Vocals'] | `5LTMDTHCEWd7kXggasazeD` |
| ? | ? | Electric Counterpoint: I. Fast | ['Steve Reich', 'Alvaro Herrán'] | `29Z9CbMsCx4dzxpe30qSTt` |
| ? | ? | Music for 18 Musicians: Pulses | ['Steve Reich'] | `5GrEItJZwpBy0miUzefYWJ` |
| ? | ? | Jacob's Ladder: II. Vayachalom (And he dreamed) | ['Steve Reich', 'New York Philharmonic', 'Jaap Van Zweden', 'Synergy Vocals'] | `3rH1TDM109w38tbnXAUZcL` |
| ? | ? | WTC 9/11: II. 2010 - Pt. 3 | ['Steve Reich', 'Mivos Quartet'] | `0SsOxG0vCKTli4esYWuSvF` |
| ? | ? | Runner: III. Quarters | ['Steve Reich', 'Los Angeles Philharmonic', 'Susanna Mälkki'] | `4Yyr8sbNuvax3Df7EeH7lX` |
| ? | ? | Music for Ensemble and Orchestra: V. Sixteenths | ['Steve Reich', 'Los Angeles Philharmonic', 'Susanna Mälkki'] | `21iRsiUY3caRsEpaDKsNGV` |
| ? | ? | WTC 9/11: II. 2010 - Pt. 2 | ['Steve Reich', 'Mivos Quartet'] | `6VMAqvQR8hBdYlW0rGB1Y8` |
| ? | ? | Different Trains: I. America - Before the War - Pt. 2 | ['Steve Reich', 'Mivos Quartet'] | `6bBuVXffN4wHooMTCiVICf` |
| ? | ? | Electric Counterpoint: I. Fast | ['Steve Reich', 'Francesco Rista'] | `1qKcKDd4OooTUmXEON9QtO` |
| ? | ? | Rothko Chapel 5 | ['Morton Feldman'] | `3ci95cJaK7fYZN3o9YBTXf` |
| ? | ? | Rothko Chapel 2 | ['Morton Feldman'] | `6z2GbGljpqzhfrXLkpHJPZ` |
| ? | ? | Rohtko Chapel 1 | ['Morton Feldman'] | `4DkW4or9lWD1psWQvfE0WO` |
| ? | ? | For Philip Guston (1984): Part 1 | ['Morton Feldman', 'Eberhard Blum', 'Nils Vigeland', 'Jan Williams'] | `35SvMDwJvsi2Lds6qIXfil` |
| ? | ? | Intermission 6 | ['Morton Feldman', 'Olivér Joakim Pajor'] | `5spthK02Rcx15XtkxPFsFx` |
| ? | ? | Something Wild in the City: Mary Ann's Theme (1960) for horn, celesta, and string Quartet | ['Morton Feldman', 'Ensemble Recherche'] | `1p7PMNcrcRC8AZ5aQRHB8u` |
| ? | ? | Rothko Chapel 3 | ['Morton Feldman'] | `3jhX2r7JyBbWrijjMApAeZ` |
| ? | ? | Why Patterns? | ['Morton Feldman'] | `0a7kqJ5P1utfJigUvyyIQ5` |
| ? | ? | For Philip Guston (1984): Part 2 | ['Morton Feldman', 'Eberhard Blum', 'Nils Vigeland', 'Jan Williams'] | `5MgqXj7wmBHXmkXWy0RZSn` |
| ? | ? | Two pieces for clarinet and string quartet (1961): N°1 | ['Morton Feldman', 'Ib Hausmann', 'Pellegrini Quartet'] | `1nUT9hkdvPcWXKOM9O91Mz` |
| ? | ? | Nature Piece 5 | ['Morton Feldman', 'Thomas Kotcheff', 'Bryan Curt Kostors'] | `44ulObXPhzLTYKuDxeWsUj` |
| ? | ? | Nature Piece 1 | ['Morton Feldman', 'Thomas Kotcheff', 'Bryan Curt Kostors'] | `3jvbeqa9YSTnMx6cCX3jBP` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: I. Part 1 (P. 1) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `4tydnc9F1axyirk6yR9ST7` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: II. Part 2 (P. 10) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `0fUoG4ZsiMAR1pfFBRK8ih` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: III. Part 3 (P. 18) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `7cNIfgnIEG3UZRLP0A3i5x` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: XIV. Part 14 (P. 98) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `6BIT7rE8EQobBfbBidOx4u` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: IV. Part 4 (P. 24) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `1kikgAzTIZmhLlQeWWHtxZ` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: V. Part 5 (P. 30) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `2uujcWhJPdkTUEIKL20TrH` |
| ? | ? | For Philip Guston (1984) for flute, percussion and Piano: VI. Part 6 (P. 33) | ['Morton Feldman', 'Sasha Ishov', 'Steven Schick', 'Liam Wooding'] | `7fjm0sb8u6N1nKmLeNOqxt` |
| ? | ? | Scarlatti, D: Keyboard Sonata in F Minor, Kk. 466 | ['Domenico Scarlatti', 'Fazıl Say'] | `234LwPuKv0RLwbiWYUEeJT` |
| ? | ? | Scarlatti, D: Keyboard Sonata in D Minor, Kk. 1 | ['Domenico Scarlatti', 'David Fray'] | `432wVZnpi6ZWQI4ak714On` |
| ? | ? | Keyboard Sonata in D Minor, Kk. 1 | ['Domenico Scarlatti', 'Ivo Pogorelich'] | `4mpaInegoMxjXIME5XirLd` |
| ? | ? | Keyboard Sonata in D Minor, Kk. 9 | ['Domenico Scarlatti', 'Ivo Pogorelich'] | `3N7GpFlh7BkEftNaEmJjnU` |
| ? | ? | Keyboard Sonata in F Minor, Kk. 466 - Upright Version | ['Domenico Scarlatti', 'Julius Asal'] | `67N2IvstYvCgJub1SrixLd` |
| ? | ? | Keyboard Sonata in D Minor, Kk. 1 | ['Domenico Scarlatti', 'Angela Hewitt'] | `3m7WRqZ6DwSuFlv0dZ61vo` |
| ? | ? | Keyboard Sonata in F Minor, Kk. 466 - Upright Version | ['Domenico Scarlatti', 'Julius Asal'] | `3A9BoNue3zeJxacCtZSxF3` |
| ? | ? | Couperin: Quatrième livre de pièces de clavecin, Vingt-et-unième ordre: V. La petite pince-sans-rire | ['François Couperin', 'Fazıl Say'] | `3iRdHzqddEUBqCcFhlIaik` |
| ? | ? | Les Barricades Mystérieuses | ['François Couperin', 'Khatia Buniatishvili'] | `6ZoQJiiTFB7ZoVgrxtAHNs` |
| ? | ? | L'art de toucher le clavecin: Prélude No. 8 in E Minor | ['François Couperin', 'Mishka Rushdie Momen'] | `1URKZCF0l4pzwj61q0MukM` |
| ? | ? | Les baricades mystérieuses - Arranged By Göran Söllscher | ['François Couperin', 'Göran Söllscher'] | `6sLr7HzQe2xQVhBmhrT3vU` |
| ? | ? | Pièces de clavecin, Livre IV Ordre 25: V. Les ombres errantes | ['François Couperin', 'Mishka Rushdie Momen'] | `5m1QVDrXOH3mfM2SrvHBFE` |
| ? | ? | Couperin, F: Second livre de pièces de clavecin, Sixième ordre: V. Les barricades mystérieuses | ['François Couperin', 'Alexandre Tharaud'] | `5HLKvvCD3lB3s9aWrDCQ5E` |
| ? | ? | The Arts and the Hours | ['Jean-Philippe Rameau', 'Víkingur Ólafsson'] | `1G3QPQkoXvpChjNUhd6Tfs` |
| ? | ? | Les cyclopes | ['Jean-Philippe Rameau', 'Víkingur Ólafsson'] | `1Kr99BUzr7Iu4p8jSQf66E` |
| ? | ? | Les indes galantes / Act 9: IV.14 Danse des Sauvages - Live | ['Jean-Philippe Rameau', 'Les Musiciens du Louvre', 'Marc Minkowski'] | `4ia12bEZiu5Z8yjFLeJJSK` |
| ? | ? | Suite in G Major, RCT 6: No. 14, Les sauvages - Arr. for Solo Cello - Nouvelles suites de pièces de clavecin | ['Jean-Philippe Rameau', 'Christian-Pierre La Marca'] | `3OSBkT1q8dSQR7q5xJlR2p` |
| ? | ? | The Arts and the Hours | ['Víkingur Ólafsson', 'Jean-Philippe Rameau'] | `318jLr9oY0UrxYqyUHCfBA` |
| ? | ? | Rameau: Deuxième livre de pièces de clavecin, Suite en mi: V. Le rappel des oiseaux | ['Jean-Philippe Rameau', 'David Fray'] | `52A0NxdyvaARyppXbos6XA` |
| ? | ? | Hymne à la nuit (Live) [Arr. for Choir by Joseph Noyon] | ['Jean-Philippe Rameau', 'La Petite Bande De Montréal', 'Martin Dagenais'] | `3sYxdBHuVJKPabo75YxgNX` |
| ? | ? | Rameau: Nouvelles suites de pièces de clavecin, Suite en sol: XIV. Les sauvages | ['Jean-Philippe Rameau', 'Alexandre Tharaud'] | `5i5f1wplbzlFJctvWUsoC2` |
| ? | ? | Les tendres plaintes—Rondeau, RCT 3/1 - Recording 2021 | ['Jean-Philippe Rameau', 'Bruce Liu'] | `2MtA39EOxz5Cv2ub9HPatZ` |
| ? | ? | Les cyclopes—Rondeau, RCT 3/8 | ['Jean-Philippe Rameau', 'Bruce Liu'] | `3ORKAF697t1FCAcoECatjq` |
| ? | ? | Ave Maria (Schubert) | ['Franz Schubert', 'Robert Kochis'] | `4fS7fHOXkQrTZH79Azwgmz` |
| ? | ? | 12 Ländler, D. 790: No. 8 in A-Flat Minor | ['Franz Schubert', 'Mitsuko Uchida'] | `1cne64Ssb458iakbXLOmS9` |
| ? | ? | 12 Ländler, D. 790: No. 9 in B Major | ['Franz Schubert', 'Mitsuko Uchida'] | `59nyMe9woKvWVPK0svKQlQ` |
| ? | ? | 34 Valses sentimentales, D. 779: No. 2 in C Major | ['Franz Schubert', 'Piers Lane'] | `01VZloA39KtWQwPYyc3s84` |
| ? | ? | Schubert: Minuet and Trio in A Major, D. 334 / German Dance in C-Sharp Major, D. 139 | ['Franz Schubert', 'Christian Zacharias'] | `6sJPMZhy5JdyT18lsWE6l8` |
| ? | ? | Schubert: 4 Impromptus, Op. 90, D. 899: No. 3 in G-Flat Major | ['Franz Schubert', 'Alexandre Tharaud'] | `4rYEz24HCr8xhIKxDrZgxU` |
| ? | ? | Schumann: Myrthen, Op. 25: No. 24, Du bist wie eine Blume | ['Robert Schumann', 'Kiri Te Kanawa', 'Roger Vignoles'] | `152KGlWI6CphcTY57o4NGY` |
| ? | ? | Schumann: 3 Romances, Op. 94: No. 2, Einfach, innig (Version for Flute and Piano) | ['Robert Schumann', 'Emmanuel Pahud', 'Eric Le Sage'] | `7j3yWJ4l2qhDA3O4CM29he` |
| ? | ? | Schumann: 6 Studien in kanonischer Form, Op. 56: No. 1, Nicht schnell | ['Robert Schumann', 'Piotr Anderszewski'] | `5xn9O2C3C9f1fYKfaE74so` |
| ? | ? | Schumann: Davidsbündlertänze, Op. 6, Heft II: No. 14, Zart und singend | ['Robert Schumann', 'Catherine Collard'] | `3JNIFJ0WLJKE0iNE6m6mRL` |
| ? | ? | Myrthen, Op. 25: No. 24, Du bist wie eine Blume (Arr. Godowsky) | ['Robert Schumann', 'Angela Hewitt'] | `3PXrRe9VzYykjQcGVps1gI` |
| ? | ? | Fauré: Pavane, Op. 50 | ['Gabriel Fauré', 'San Francisco Symphony', 'Michael Tilson Thomas'] | `4CZq7M6hBTg77Qhp3TJHdN` |
| ? | ? | Fauré: Pavane, Op. 50 (Instrumental Version) | ['Gabriel Fauré', 'Sir Neville Marriner', 'Academy of St. Martin in the Fields'] | `3sg7nnmspc5BJZRumucr7i` |
| ? | ? | Pavane, Op. 50 (Version for Piano) | ['Gabriel Fauré', 'Jorge Federico Osorio'] | `23yfOUjfuRQczO99leagRe` |
| ? | ? | Fauré: Pavane, Op. 50 (Instrumental Version) | ['Gabriel Fauré', 'Sir David Willcocks', 'New Philharmonia Orchestra'] | `6HAJfDl9iY4mlTiM2PEbUb` |
| ? | ? | Fauré: 3 Mélodies, Op. 7: No. 1, Après un rêve (Orch. Hazell & Büsser) | ['Gabriel Fauré', 'Han-Na Chang', 'Leonard Slatkin', 'Philharmonia Orchestra'] | `47LQdgE7ILX4dZDvM8BGZc` |
| ? | ? | Sicilienne, Op. 78 | ['Gabriel Fauré', 'Harriet Krijgh', 'Kamilla Isanbaeva'] | `3SEELECyGF6MnYFvxA20sj` |
| ? | ? | Pelléas et Mélisande Suite, Op. 80: III. Sicilienne. Allegretto molto moderato | ['Gabriel Fauré', 'Berliner Philharmoniker', 'Daniel Barenboim'] | `3ynbqSi0Z7e3FdcZrhOnQC` |
| ? | ? | Ubi caritas | ['Maurice Duruflé', 'Choir of Jesus College, Cambridge', 'Mark Williams'] | `4zXsxw9BJqLfLdL4iekEcI` |
| ? | ? | Ubi caritas et amor | ['Maurice Duruflé', "Choir of King's College, Cambridge", 'Daniel Hyde'] | `4qNRtxLBYhsUFO0Oym7co1` |
| ? | ? | Requiem, Op. 9: II. Kyrie eléison | ['Maurice Duruflé', 'Maîtrise de Saint-Christophe de Javel', 'Yves Castagnet', 'Henri Chalet'] | `1L92p8oHyj9MQApgyqgWbC` |
| ? | ? | Requiem, Op. 9: I. Introït | ['Maurice Duruflé', 'Maîtrise de Saint-Christophe de Javel', 'Yves Castagnet', 'Henri Chalet'] | `045Mq5k8qngqSxgvYzBlCu` |
| ? | ? | Ubi caritas | ['Maurice Duruflé', 'Schola Cantorum', 'Tone Bianca Sparre Dahl'] | `4ElYebHcD2POGK8S4AJ5MR` |
| ? | ? | 4 Motets on Gregorian Themes, for Chorus, Op. 10: No. 1, Ubi caritas et amor | ['Maurice Duruflé', 'Chœur de chambre Les Eléments', 'Joël Suhubiette', 'Olivier Vernet'] | `5AC06ZbD3BWi8gYdIijDXp` |
| ? | ? | Requiem, Op. 9: III. Domine Jesu Christe | ['Maurice Duruflé', 'Maîtrise de Saint-Christophe de Javel', 'Yves Castagnet', 'Christophe Gautier', 'Henri Chalet'] | `09YEeBLIpUIHOIC30meyZh` |
| ? | ? | Quatre Motets: Ubi Caritas | ['Maurice Duruflé', 'The Choir Of Trinity College, Cambridge', 'Richard Marlow'] | `28xmjHuIJYhZxa5NDyjnI4` |
| ? | ? | Requiem, Op. 9: III. Domine Jesu Christe | ['Maurice Duruflé', 'Florian Störtz', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `1c7MoagrSxHYMPY466NIYS` |
| ? | ? | Requiem, Op. 9: IV. Sanctus | ['Maurice Duruflé', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `4OvyKnROk8z0hKSgSCXJjy` |
| ? | ? | Ubi Caritas | ['Maurice Duruflé', 'The Bevan Family Consort', 'Graham Ross'] | `67Rw4Uje306lSBdsgSefjK` |
| ? | ? | Requiem, Op. 9: I. Introït | ['Maurice Duruflé', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `2HPOLi3FwSVfM87jQ6ARtv` |
| ? | ? | Requiem, Op. 9: IV. Sanctus | ['Maurice Duruflé', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `2NWbkr4azBO8VnMatWTgxU` |
| ? | ? | Requiem, Op. 9: IX. In paradisum | ['Maurice Duruflé', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `5wyD3kD0vbKklqmBmg2qbZ` |
| ? | ? | Requiem, Op. 9: VIII. Libera me | ['Maurice Duruflé', 'Florian Störtz', 'The Choir Of Trinity College, Cambridge', 'Stephen Layton', 'Harrison Cole'] | `6vzODeMHiXz7OHNjkarsSP` |
| ? | ? | Ubi Caritas | ['Maurice Duruflé', 'The Teshin Company'] | `7B7pSkis5Ja3jgUcid9krQ` |
| ? | ? | Prélude, adagio et choral varié sur le thème du "Veni Creator", Op. 4: II. Adagio | ['Maurice Duruflé', 'Charles Maxtone-Smith'] | `7COaFCwb8T6RVQ1u77fFIp` |
| ? | ? | An den Wassern zu Babel | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier', 'Christopher Bowers-Broadbent'] | `6xgVaSbbOXwoiiCvbLz8dw` |
| ? | ? | Da pacem Domine | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier'] | `1MpCGpXC1IXBRUsJBRcA1Q` |
| ? | ? | Magnificat | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier'] | `7wM8qOvfxqkLVusNfpO2Dc` |
| ? | ? | Da Pacem Domine | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Tallinn Chamber Orchestra', 'Tõnu Kaljuste'] | `4fahbTGB4AG0G2aoAnSFbe` |
| ? | ? | In Paradisum | ['Galina Grigorjeva', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier'] | `3SRMuR57RvZ4AkRHSJWnHm` |
| ? | ? | Vater unser | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Tallinn Chamber Orchestra', 'Tõnu Kaljuste'] | `1ydSSd3qrfhef9cmoB5j7p` |
| ? | ? | Let My Prayer Arise, No. 2 | ['Dmitry Bortniansky', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier'] | `22XB8jM0lr2Hj1affMFbNa` |
| ? | ? | Nunc Dimittis | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Paul Hillier'] | `4yYRXposEvz7XSKLxBZipk` |
| ? | ? | A Plague Tale Requiem | ['Olivier Deriviere', 'Estonian Philharmonic Chamber Choir', 'Eric Maria Couturier'] | `7gsabNOGAMEaJyusi5pUt3` |
| ? | ? | Ô ma belle lune | ['Olivier Deriviere', 'Estonian Philharmonic Chamber Choir'] | `5fHbgzInNTuNn7t6FEMrgv` |
| ? | ? | Vater unser | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Tallinn Chamber Orchestra', 'Tõnu Kaljuste'] | `0swdzmWdCbgKlxUI3CyBli` |
| ? | ? | Kauge kaja | ['Jonas Tarm', 'Estonian Philharmonic Chamber Choir', 'Karolina Aavik'] | `4nxsScbMWYupwgXkobWF0t` |
| ? | ? | Littlemore Tractus | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Tallinn Chamber Orchestra', 'Tõnu Kaljuste'] | `5O2hS75kNiRorTT6o6PrmP` |
| ? | ? | Veni creator | ['Arvo Pärt', 'Estonian Philharmonic Chamber Choir', 'Tallinn Chamber Orchestra', 'Tõnu Kaljuste'] | `1IbO6gnssVeQ6wKTpGCw7j` |
| ? | ? | Berliner Messe (Version for Mixed Choir and String Orchestra): Kyrie | ['Arvo Pärt', 'Concerto Copenhagen', 'Tõnu Kaljuste', 'Estonian Philharmonic Chamber Choir'] | `4htiBdHQ3RMUbCiFiL0N6S` |
| ? | ? | Up There | ['Olivier Deriviere', 'Estonian Philharmonic Chamber Choir'] | `37am42OACt00BGGhagY8LK` |
| ? | ? | The Dream | ['Olivier Deriviere', 'Estonian Philharmonic Chamber Choir', 'Eric Maria Couturier'] | `5beHgzBry5VPNxObKceu7U` |
| ? | ? | Parce Mihi Domine | ['Jan Garbarek', 'Cristobal de Morales', 'The Hilliard Ensemble'] | `46tPGzCXCI2oKsemztDA9u` |
| ? | ? | Miserere | ['Arvo Pärt', 'The Hilliard Ensemble', 'Paul Hillier'] | `1uvIWaY4LkHGta6MGqwr7D` |
| ? | ? | Matthäus-Passion, BWV 244, Pt. 2: No. 44, Chorale. Befiel du deine Wege | ['Johann Sebastian Bach', 'The Hilliard Ensemble'] | `6Vkr7xs2qo9rr2YSP22dmV` |
| ? | ? | Beata viscera | ['Pérotin', 'The Hilliard Ensemble'] | `3rZK9LQ3YxLgGOfc35D3Xn` |
| ? | ? | Beata viscera | ['Jan Garbarek', 'Pérotin', 'The Hilliard Ensemble'] | `4trqkzXtqHdI2aJzhqRrWc` |
| ? | ? | Primo tempore | ['Jan Garbarek', 'Anonymous', 'The Hilliard Ensemble'] | `0ClMTTWNQrE1xXvuPuGJTc` |
| ? | ? | Regnantem sempiterna | ['Jan Garbarek', 'Anonymous', 'The Hilliard Ensemble'] | `411arAWnCRhqjKMXoQzIhs` |
| ? | ? | O salutaris hostia | ['Jan Garbarek', 'Pierre de la Rue', 'The Hilliard Ensemble'] | `52CBFQR6IYgddVLAaj0eDs` |
| ? | ? | Ockeghem: Missa pro defunctis: I. Requiem aeternam | ['Johannes Ockeghem', 'The Hilliard Ensemble', 'Paul Hillier'] | `4oGx9In9x67C8cFvL96WO6` |
| ? | ? | Ockeghem: Missa pro defunctis: I. Requiem aeternam | ['Johannes Ockeghem', 'The Hilliard Ensemble', 'Paul Hillier'] | `3zlS9Y1jztEKcTId4OESOd` |
| ? | ? | Da Pacem Domine | ['Arvo Pärt', 'The Hilliard Ensemble'] | `3W99vn5OghK37CaQAFAcx6` |
| ? | ? | Garbarek, Morales: Parce Mihi Domine | ['Jan Garbarek', 'The Hilliard Ensemble'] | `66lEq3l67bqMY7Y1uUmSFe` |
| ? | ? | Garbarek, Morales: Parce Mihi Domine | ['Jan Garbarek', 'The Hilliard Ensemble'] | `4gEXVYatVrVCtTIgtEEob4` |
| ? | ? | Christ lag in Todesbanden, BWV 4: III. Den Tod niemand zwingen kunnt | ['Johann Sebastian Bach', 'The Hilliard Ensemble', 'Munich Chamber Orchestra', 'Christoph Poppen'] | `4wrr8LVXJr3NXpbOVZA9D5` |
| ? | ? | Summa | ['Arvo Pärt', 'The Hilliard Ensemble'] | `6wBtOYP6IpTKstJuIBwrJV` |
| ? | ? | Pulcherrima rosa | ['Jan Garbarek', 'The Hilliard Ensemble'] | `0XhieOxm3gEqmp7HJEb2PR` |
| ? | ? | Garbarek, Pérotin: Beata viscera | ['Jan Garbarek', 'The Hilliard Ensemble'] | `6774By98OzdnM6NDxCq0Cm` |
| ? | ? | Messe de Notre Dame: I. Kyrie | ['Guillaume de Machaut', 'The Hilliard Ensemble'] | `0sEJlAH2xPfPt5KWIsx2k8` |
| ? | ? | Most Holy Mother of God | ['Arvo Pärt', 'Jan Garbarek', 'The Hilliard Ensemble'] | `4Napz68rNFSuAovM68yddA` |
| ? | ? | Anonymous, Garbarek: Regnantem sempiterna | ['Jan Garbarek', 'The Hilliard Ensemble'] | `5nK1HdstMvgywufNQ3dZah` |
| ? | ? | Lux Aeterna | ['Clint Mansell', 'Kronos Quartet'] | `62Da3JOu9H9EIgmqV7DoLG` |
| ? | ? | When Our Wings Are Cut, Can We Still Fly? | ['Kronos Quartet'] | `64RytVxzDMJaEfpChovS7V` |
| ? | ? | Summer Overture | ['Clint Mansell', 'Kronos Quartet'] | `47aMbtetHwI7tLR9Z7iec7` |
| ? | ? | Marion Barfs | ['Clint Mansell', 'Kronos Quartet'] | `10mmcFmtOuTLf6DGRUOY0m` |
| ? | ? | Coney Island Dreaming | ['Clint Mansell', 'Kronos Quartet'] | `0csfb2CwIirLvt3t9QEQ39` |
| ? | ? | Lux Aeterna | ['Clint Mansell', 'Kronos Quartet'] | `4pm0f5nyrclUt3JkpgciJ2` |
| ? | ? | Eh Ya Ye | ['Trio Da Kali', 'Kronos Quartet'] | `1HPGPCS2p8gooN9D5m9qo0` |
| ? | ? | Death Is the Road to Awe (feat. Kronos Quartet) | ['Clint Mansell', 'Kronos Quartet'] | `3RoQX4ou3qYEASsuC7YAWD` |
| ? | ? | MISHIMA/Closing | ['Philip Glass', 'Kronos Quartet', 'Michael Riesman'] | `1saCKTst3kjchoiNkwt3el` |
| ? | ? | Daddy's Gonna Tell You No Lie | ['Red Hot Org', 'Laraaji', 'Kronos Quartet', 'Sun Ra'] | `25w1nwtRPI5ozR13AH7E5O` |
| ? | ? | Hard Rain (Drone) | ['Kronos Quartet', 'Red Hot Org', 'Laurie Anderson', 'Iggy Pop', 'Sampa the Great'] | `5Trcjz9vmV7prC8lb2h4ZJ` |
| ? | ? | Strawberry Hill Ascent | ['Ellen Reid', 'Kronos Quartet'] | `7dcAGnZgECMRTDKRM9pmqg` |
| ? | ? | Groung [Crane] | ['Mary Kouyoumdjian', 'Kronos Quartet'] | `35cYGcRuAZ15WinBCFhKhS` |
| ? | ? | Glorious Mahalia: IV. Sometime I feel like a motherless child | ['Stacy Garrop', 'Kronos Quartet', 'Mahalia Jackson'] | `0uEqHaLatsP5IVNdaFosrh` |
| ? | ? | West Coast Sky Forever | ['Ellen Reid', 'Kronos Quartet'] | `77JIDUGjGJKtP0MGZsfKgg` |
| ? | ? | I'm This, I'm That | ['Moondog', 'Ghost Train Orchestra', 'Kronos Quartet', 'Jarvis Cocker'] | `7nowcxpZvN7FU3Vncm1utK` |
| ? | ? | Maji | ['Jlin', 'Kronos Quartet'] | `4xGbukMiDpESBSUoug0q0U` |
| ? | ? | Be a Hobo | ['Moondog', 'Ghost Train Orchestra', 'Kronos Quartet'] | `21wLvUkb7PNOxe0IjuvjYf` |
| ? | ? | Colonizer - Joel Tarman Remix | ['Tanya Tagaq', 'Kronos Quartet', 'Joel Tarman'] | `74nQzkpmCjXMXrJeYx0mMO` |
| ? | ? | Nocturne No. 20 in C-Sharp Minor, KK IVa/16 | ['Frédéric Chopin', 'Maria João Pires'] | `7IObwnOcCkqDIHbe2WJRP9` |
| ? | ? | Sonata No. 16 in B Flat Major, II. Adagio | ['Maria João Pires'] | `29G6mkQzXucIgRbpwnsH0b` |
| ? | ? | Nocturne No. 1 in B-Flat Minor, Op. 9 No. 1 | ['Frédéric Chopin', 'Maria João Pires'] | `32JpzAxaRAnhyEqJ0l3HTY` |
| ? | ? | Piano Sonata No. 12 in F Major, K. 332: II. Adagio | ['Wolfgang Amadeus Mozart', 'Maria João Pires'] | `0ftAOThcYwpSDapJhDOy7o` |
| ? | ? | Nocturne No. 2 in E-Flat Major, Op. 9 No. 2 | ['Frédéric Chopin', 'Maria João Pires'] | `4hzZqcPMRCvAUcbRG1puX8` |
| ? | ? | Nocturne No. 19 in E Minor, Op. 72 No. 1 | ['Frédéric Chopin', 'Maria João Pires'] | `16gPkzO59TtYNAfqnyIyaP` |
| ? | ? | Schumann: Kinderszenen, Op. 15: No. 1, Von fremden Ländern und Menschen | ['Robert Schumann', 'Maria João Pires'] | `3KLfMMx6Db6C9VKgagHaZV` |
| ? | ? | Bach, JS: Piano Concerto No. 5 in F Minor, BWV 1056: II. Largo | ['Johann Sebastian Bach', 'Maria João Pires', 'Michel Corboz', 'Orquestra Gulbenkian'] | `6PTZMHbhH3OUPX4dJBBqmR` |
| ? | ? | Piano Sonata No. 12 in F Major, K. 332: II. Adagio | ['Wolfgang Amadeus Mozart', 'Maria João Pires'] | `06fND1V7KxTw4WNVBjxBLX` |
| ? | ? | Piano Sonata No. 16 in C Major, K. 545 "Sonata facile": II. Andante | ['Wolfgang Amadeus Mozart', 'Maria João Pires'] | `4QeEYSBIWiOM7MjNfPaPF0` |
| ? | ? | Piano Sonata No. 15 in C-Major, K. 545 "Facile": I. Allegro | ['Maria João Pires'] | `5pVfJLmWDpbOj1iT50d7bw` |
| ? | ? | Piano Concerto No. 1 in E Minor, Op. 11: II. Romance. Larghetto | ['Frédéric Chopin', 'Maria João Pires', 'Royal Philharmonic Orchestra', 'André Previn'] | `04VhhjGNRTnZKMHlFqty7F` |
| ? | ? | Schumann: Kinderszenen, Op. 15: No. 1, Von fremden Ländern und Menschen | ['Robert Schumann', 'Maria João Pires'] | `3Odn1jPcJ0CZqsbA3JOTGv` |
| ? | ? | Piano Concerto No. 1 in E Minor, Op. 11: I. Allegro maestoso | ['Frédéric Chopin', 'Maria João Pires', 'Royal Philharmonic Orchestra', 'André Previn'] | `4W4lddOQdXBSSHaw9DdvJ4` |
| ? | ? | Schubert: Fantasia for Piano Four-Hands in F Minor, Op. Posth. 103, D. 940: I. Allegro molto moderato | ['Franz Schubert', 'Maria João Pires', 'Hüseyin Sermet'] | `28CB8s2KEgaKRExMVDUq5S` |
| ? | ? | Beethoven: Piano Sonata No. 14 in C-Sharp Minor, Op. 27 No. 2 "Moonlight": I. Adagio sostenuto | ['Ludwig van Beethoven', 'Maria João Pires'] | `2HF9EJPZe2oYlinyJgH1eU` |
| ? | ? | Nocturne No. 21 in C Minor, Op. Posth. | ['Frédéric Chopin', 'Maria João Pires'] | `6OfoClXtwp8U4tvHh9nQXU` |
| ? | ? | Beethoven: Piano Sonata No. 14 in C-Sharp Minor, Op. 27 No. 2 "Moonlight": I. Adagio sostenuto | ['Ludwig van Beethoven', 'Maria João Pires'] | `0YQJplOJuN0ZAJB3lPCkAy` |
| ? | ? | Bach, JS: Piano Concerto No. 5 in F Minor, BWV 1056: III. Presto | ['Johann Sebastian Bach', 'Maria João Pires', 'Michel Corboz', 'Orquestra Gulbenkian'] | `2dBXXw2r5dwoGm6NEAXj2H` |
| ? | ? | 12 Ländler, D. 790: No. 10 in B Major | ['Franz Schubert', 'Mitsuko Uchida'] | `0Qy2fXL1KtziUTJf2BkXTG` |
| ? | ? | Waldszenen, Op. 82: 3. Einsame Blumen | ['Robert Schumann', 'Mitsuko Uchida'] | `0aUtp8tTfNMwSJlFdaL2HB` |
| ? | ? | 12 Ländler, D. 790: No. 11 in A-Flat Major | ['Franz Schubert', 'Mitsuko Uchida'] | `0smjft64PZXgDoI91SysQb` |
| ? | ? | 12 Ländler, D. 790: No. 6 in G-Sharp Minor | ['Franz Schubert', 'Mitsuko Uchida'] | `3aDX6fiRZdz8Obx5e4m7Bo` |
| ? | ? | Piano Concerto No. 20 in D Minor, K. 466: II. Romance - Live at Severance Hall, Cleveland, 2010 | ['Wolfgang Amadeus Mozart', 'Mitsuko Uchida', 'The Cleveland Orchestra'] | `5iNbFdlGQ7d1y2HfIfvdNP` |
| ? | ? | Piano Concerto No. 20 in D Minor, K. 466: I. Allegro - Live at Severance Hall, Cleveland, 2010 | ['Wolfgang Amadeus Mozart', 'Mitsuko Uchida', 'The Cleveland Orchestra'] | `26Sy5Q3KlhTap2zVcAAVFc` |
| ? | ? | Piano Concerto No. 27 in B-Flat Major, K. 595: II. Larghetto - Live at Severance Hall, Cleveland, 2010 | ['Wolfgang Amadeus Mozart', 'Mitsuko Uchida', 'The Cleveland Orchestra'] | `2TDYhUsCuLEK0mkPZCYKPV` |
| ? | ? | Piano Sonata No. 31 in A-Flat Major, Op. 110: IIIa. Adagio ma non troppo - Live at Suntory Hall, Tokyo, 2025 | ['Ludwig van Beethoven', 'Mitsuko Uchida'] | `5ScUpHFUBdzP0QFNpaGSrM` |
| ? | ? | Diabelli Variations, Op. 120: Theme. Vivace – Var. 1. Alla marcia maestoso | ['Ludwig van Beethoven', 'Mitsuko Uchida'] | `4Ll5vchWmGSA7TKiXY1olz` |
| ? | ? | Piano Sonata No. 30 in E Major, Op. 109: I. Vivace ma non troppo – Adagio espressivo – - Live at Suntory Hall, Tokyo, 2025 | ['Ludwig van Beethoven', 'Mitsuko Uchida'] | `7m1CVEvmoIG2FABkQzUszg` |
| ? | ? | Piano Sonata No. 31 in A-Flat Major, Op. 110: I. Moderato cantabile molto espressivo - Live at Suntory Hall, Tokyo, 2025 | ['Ludwig van Beethoven', 'Mitsuko Uchida'] | `6QCvbFdLmpdWIcTe2XlIs2` |
| ? | ? | Preludes, Op. 28: No. 4 in E Minor, Largo | ['Frédéric Chopin', 'Grigory Sokolov'] | `6fbVEr7GDlQJybegYNivik` |
| ? | ? | Suite in D Minor-Major, RCT 1: XVIII. Les cyclopes - Live at Großes Festspielhaus, Salzburg Festival, 2016 | ['Jean-Philippe Rameau', 'Grigory Sokolov'] | `4v0weuF468xAeMvPcambCX` |
| ? | ? | Die Kunst der Fuge, BWV 1080: No. 1, Contrapunctus | ['Johann Sebastian Bach', 'Grigory Sokolov'] | `15OystiejYMft94Og9qEcC` |
| ? | ? | 3 Klavierstücke, D. 946: No. 2 in E-Flat Major (Allegretto) - Live | ['Franz Schubert', 'Grigory Sokolov'] | `6CJ4hBy0vlcW3vS7msEUUK` |
| ? | ? | 6 Piano Pieces, Op. 118: II. Intermezzo. Andante teneramente - Live at Church of San Bernardo, Rabbi / 2019 | ['Johannes Brahms', 'Grigory Sokolov'] | `6dWn6JNLa3CtKleAy5d15u` |
| ? | ? | Piano Concerto No. 23 in A Major, K. 488: II. Adagio | ['Wolfgang Amadeus Mozart', 'Grigory Sokolov', 'Mahler Chamber Orchestra', 'Trevor Pinnock'] | `0rEyz9doyOXGB1yyZv48jf` |
| ? | ? | Piano Concerto No. 3 in D Minor, Op. 30: II. Intermezzo (Adagio) | ['Sergei Rachmaninoff', 'Grigory Sokolov', 'BBC Philharmonic', 'Yan Pascal Tortelier'] | `0IbGxwQGBWS167QMsL5lR5` |
| ? | ? | Piano Concerto No. 23 in A Major, K. 488: I. Allegro (Cadenza: Sokolov) | ['Wolfgang Amadeus Mozart', 'Grigory Sokolov', 'Mahler Chamber Orchestra', 'Trevor Pinnock'] | `6pDvarVZzlvg9JGABYHAmX` |
| ? | ? | Round O, ZT 684 - Live | ['Henry Purcell', 'Grigory Sokolov'] | `6LlRSV2uUiNEHhyPAnMeah` |
| ? | ? | Rondo a capriccio in G Major, Op. 129 | ['Ludwig van Beethoven', 'Grigory Sokolov'] | `4SfkWSjfj7N4WrzNwDJuMU` |
| ? | ? | 4 Impromptus, Op. 142, D. 935: No. 3 in B Flat Major. Theme and 5 Variations - Live | ['Franz Schubert', 'Grigory Sokolov'] | `2PnI4mgm4OeEMMvQSZPlI1` |
| ? | ? | 4 Impromptus, Op. 142, D. 935: No. 2 in A Flat Major. Allegretto - Live | ['Franz Schubert', 'Grigory Sokolov'] | `5Vj0EXGmRUN2zbEkKX3eu2` |
| ? | ? | 2 Waltzes: No. 2 in E Minor - Live | ['Alexander Griboyedov', 'Grigory Sokolov'] | `696IJSVgR5jHf2hHCwcrF8` |
| ? | ? | Suite No. 2 in G Minor, Z. 661: II. Allemande - Live | ['Henry Purcell', 'Grigory Sokolov'] | `5kOsuc4JgtYomC3KuPibZD` |
| ? | ? | Chaconne in G Minor, ZT 680 - Live | ['Henry Purcell', 'Grigory Sokolov'] | `6pav0iCuiavJDmWS76Jxin` |
| ? | ? | Suite No. 4 in A Minor, Z. 663: II. Allemande - Live | ['Henry Purcell', 'Grigory Sokolov'] | `73whZHlBZLvX5mRUVgSLgR` |
| ? | ? | Suite No. 2 in G Minor, Z. 661: III. Courante - Live | ['Henry Purcell', 'Grigory Sokolov'] | `0S4abHbL17dVvb2OKixgbW` |
| ? | ? | Keyboard Sonata No. 47 in B Minor, Hob. XVI:32: III. Finale. Presto - Live | ['Joseph Haydn', 'Grigory Sokolov'] | `0UbARqv3coDbBfs13UVtCk` |
| ? | ? | 11 Bagatelles, Op. 119: XI. Andante, ma non troppo - Live at Historische Stadthalle Wuppertal / 2019 | ['Ludwig van Beethoven', 'Grigory Sokolov'] | `5eKudbVa0H8TLRv2merHma` |
| ? | ? | Albumblatt in A Minor | ['Johannes Brahms', 'András Schiff'] | `6OgOoLsLBlSah6bPetDaOu` |
| ? | ? | Albumblatt in A Minor | ['Johannes Brahms', 'András Schiff'] | `353nsyrxsiU1eqEvHGe369` |
| ? | ? | 4 Klavierstücke, Op. 119: No. 1, Intermezzo in B Minor | ['Johannes Brahms', 'András Schiff'] | `1OaQjzWeSvEswHJ5JkP9S3` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude & Fugue No. 2 in C Minor, BWV 847 | ['Johann Sebastian Bach', 'András Schiff'] | `1FcWbPjfy4pg7OTbXqaa4V` |
| ? | ? | Goldberg Variations, BWV 988: Var. 25. a 2 Clav. Adagio - Live | ['Johann Sebastian Bach', 'András Schiff'] | `4o1fTL4pU2reKrseRrPhd0` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude & Fugue No. 1 in C Major, BWV 846 | ['Johann Sebastian Bach', 'András Schiff'] | `2XxC430QMotGdympDP1aBo` |
| ? | ? | 8 Klavierstücke, Op. 76: No. 1, Capriccio in F-Sharp Minor | ['Johannes Brahms', 'András Schiff'] | `5TFpbv8Xl1z5bOKvWaRJGT` |
| ? | ? | Piano Sonata No. 11 in A Major, K. 331: III. Rondo alla Turca. Allegretto | ['Wolfgang Amadeus Mozart', 'András Schiff'] | `1iR34ZbPs3eFniMpnrHI6s` |
| ? | ? | Capriccio in B-Flat Major, BWV 992 "On the Departure of His Beloved Brother": I. Arioso. Adagio | ['Johann Sebastian Bach', 'András Schiff'] | `46U57fWPnOfTUmxwiL3WoI` |
| ? | ? | Piano Sonata No. 16 in C Major, K. 545 "Sonata facile": I. Allegro | ['Wolfgang Amadeus Mozart', 'András Schiff'] | `6DpNJBEIlTzqVtbQ9S81kF` |
| ? | ? | Lieder ohne Worte, Op. 85: 6. Allegretto con moto | ['Felix Mendelssohn', 'András Schiff'] | `2uQmCKsDAOH9d5O5id7gXI` |
| ? | ? | 8 Klavierstücke, Op. 76: No. 2, Capriccio in B Minor | ['Johannes Brahms', 'András Schiff'] | `4oxyRPfOZ0kSSPW6UzA9UT` |
| ? | ? | Goldberg Variations, BWV 988: Aria - Live | ['Johann Sebastian Bach', 'András Schiff'] | `6klENG6LMvpbMxxVJzfDVy` |
| ? | ? | Albumblatt in A Minor | ['Johannes Brahms', 'András Schiff'] | `1v5oh7yqvSR02n4eDk3x0R` |
| ? | ? | English Suite No. 1 in A Major, BWV 806: IV. Courante II avec deux doubles | ['Johann Sebastian Bach', 'Angela Hewitt'] | `2ZZRaM27hwgkrZEoKEwG1J` |
| ? | ? | The Well-Tempered Clavier, Book 1: Prelude No. 1 in C Major, BWV 846/1 - Recorded 2008 | ['Johann Sebastian Bach', 'Angela Hewitt'] | `0TNsbNASKxYwkZZ9RlEMA7` |
| ? | ? | 2-Part Invention No. 15 in B Minor, BWV 786 | ['Johann Sebastian Bach', 'Angela Hewitt'] | `70TgmL8FnojcKT7NmJV7at` |
| ? | ? | Valses nobles et sentimentales, M. 61: III. Modéré | ['Maurice Ravel', 'Angela Hewitt'] | `0QjXS6kudDvyAqrm5gfOZb` |
| ? | ? | French Suite No. 2 in C Minor, BWV 813: IV. Air | ['Johann Sebastian Bach', 'Angela Hewitt'] | `0sWx8MfpDDYDNqUEP1qc2s` |
| ? | ? | The Well-Tempered Clavier I, Prelude & Fugue No. 9 in E Major, BWV 854: II. Fugue - Recorded 1997 | ['Johann Sebastian Bach', 'Angela Hewitt'] | `0wQ1xOCHYjdVO7CNd7D0wK` |
| ? | ? | Nocturne No. 2 in E-Flat Major, Op. 9 No. 2 | ['Frédéric Chopin', 'Angela Hewitt'] | `5Ta6yq3E3LlGEi9dHVf9BM` |
| ? | ? | Piano Sonata No. 11 in A Major, K. 331: III. Alla Turca. Allegretto | ['Wolfgang Amadeus Mozart', 'Angela Hewitt'] | `31voVQiLGMDjE1KCY2jeB1` |
| ? | ? | 2-Part Invention No. 1 in C Major, BWV 772 | ['Johann Sebastian Bach', 'Angela Hewitt'] | `1x4aqnTAz35rNSm7DWaPJt` |
| ? | ? | Piano Sonata No. 11 in A Major, K. 331: I. Theme & Variations. Andante grazioso | ['Wolfgang Amadeus Mozart', 'Murray Perahia'] | `7MZYcbKjK8BQafByBYfZCH` |
| ? | ? | Lieder ohne Worte, Op. 19, No. 1 | ['Felix Mendelssohn', 'Murray Perahia'] | `2ZoSiPSkWqz36Qqtl940zr` |
| ? | ? | II. Adagio cantabile from Piano Sonata No. 8 in C minor, Op. 13 "Pathetique" - Instrumental | ['Ludwig van Beethoven', 'Murray Perahia'] | `2zSiV8Ze0yyrFtbVzX2Ytg` |
| ? | ? | Like An Angel | ['Anne Sofie von Otter', 'Benny Andersson', 'Fleshquartet'] | `1ug2hcQ3QKLZtqTpZlq2MJ` |
| ? | ? | Baby Plays Around | ['Anne Sofie von Otter', 'Elvis Costello', 'Bengt Forsberg', 'Paul Whitsun-Jones', 'Mats Schubert', 'Magnus Persson'] | `1FZDEJ6flo3wRFwxiEhurL` |
| ? | ? | For No One | ['Anne Sofie von Otter', 'Fleshquartet'] | `0zZYmoR3fRIUkcCuoHYbyy` |
| ? | ? | Humperdinck: Hänsel und Gretel, Act 2: "Abends, will ich schlafen gehn" (Hänsel, Gretel) | ['Engelbert Humperdinck', 'Jeffrey Tate', 'Anne Sofie von Otter', 'Barbara Bonney', 'Symphonieorchester des Bayerischen Rundfunks'] | `5qcxmoG69khgEZ8f2HCAkX` |
| ? | ? | St. Matthew Passion, BWV 244 / Part Two: "Erbarme dich" | ['Johann Sebastian Bach', 'Anne Sofie von Otter', 'Chicago Symphony Orchestra', 'Sir Georg Solti'] | `58Q96yWnuBqlKEGd2vGyAg` |
| ? | ? | Rückert Lieder: Ich bin der Welt abhanden gekommen | ['Gustav Mahler', 'Anne Sofie von Otter', 'NDR Elbphilharmonie Orchester', 'John Eliot Gardiner'] | `58u2ioRiKOWieJCjix01BE` |
| ? | ? | Handel: Serse, HWV 40, Act 1: Arioso. "Ombra mai fù" (Serse) | ['George Frideric Handel', 'Les Arts Florissants', 'William Christie', 'Anne Sofie von Otter'] | `4fBqGaGJfEqTQDX4d7Hcil` |
| ? | ? | St. Matthew Passion, BWV 244 / Part Two: "Erbarme dich" | ['Johann Sebastian Bach', 'Anne Sofie von Otter', 'Chicago Symphony Orchestra', 'Sir Georg Solti'] | `2n3I1IcA7PQPzsDhAX1Fvm` |
| ? | ? | Così fan tutte ossia La scuola degli amanti, K.588 - (L. da Ponte) - Act 1: "Soave sia il vento" | ['Wolfgang Amadeus Mozart', 'Karita Mattila', 'Anne Sofie von Otter', 'José van Dam', 'Academy of St. Martin in the Fields', 'Sir Neville Marriner'] | `4bUEsFV1VCS28PShYRby4l` |
| ? | ? | Weihnachts-Oratorium, BWV 248, Pt. 1: No. 4, Aria. Bereite dich, Zion, mit zärtlichen Trieben | ['Johann Sebastian Bach', 'Anne Sofie von Otter', 'Anthony Robson', 'English Baroque Soloists', 'John Eliot Gardiner'] | `27sIwPY5m8o9RWHS25iYIP` |
| ? | ? | Rückert Lieder: Ich bin der Welt abhanden gekommen | ['Gustav Mahler', 'Anne Sofie von Otter', 'NDR Elbphilharmonie Orchester', 'John Eliot Gardiner'] | `5i2w1V6l0GLSUfJ0osf98g` |
| ? | ? | Vorbei | ['Rolf Marbot', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `62xvBOCEsjaJxJNHIshmEH` |
| ? | ? | Illusions | ['Friedrich Hollaender', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `3jmm4NPfEu6sC9qBlowR4Y` |
| ? | ? | Merci, mon ami, es war wunderschön | ['Peter Fenyes', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `0QHCe4B81hDZAGdVCCstyO` |
| ? | ? | Ach, wie schön, man singt immer tiefer | ['Günter Neumann', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `0qI8J6um0A3361i42NIBT5` |
| ? | ? | Keiner weiß, wie ich bin, nur Du | ['Friedrich Hollaender', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `58DGbVmsHS3s6UV0Y36jy3` |
| ? | ? | Oratorio de Noël, Op. 12: Quare fremuerunt gentes (Chorus) | ['Camille Saint-Saëns', 'Britt Marie Aruhn', 'Anne Sofie von Otter', 'Ingmari Landin', 'Erland Hagegård', 'Ulf Lundmark', 'Mikaeli Chamber Choir', 'Karin Langebo', 'Bengt Forsberg', 'Royal Opera Orchestra, strings'] | `1VpWkeaKx2Nth79Ty0TMJ7` |
| ? | ? | Musik! Musik! Musik! | ['Peter Kreuder', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `6k46RBU5VdcmRLgrti3Vu2` |
| ? | ? | Heut’ Abend lad’ ich mir die Liebe ein | ['Nico Dostal', 'Anne Sofie von Otter', 'Salon Orchestra of the Komische Oper Berlin', 'Adam Benzwi'] | `6ZcfRI3s3yOzBXDkzfJPrm` |
| ? | ? | Gnossienne: No. 1 | ['Erik Satie', 'Alexandre Tharaud'] | `4820SC1xnUaabzzYQTDkP2` |
| ? | ? | Massenet: 10 Pièces de genre, Op. 10: No. 5, Mélodie "Élégie" | ['Jules Massenet', 'Alexandre Tharaud'] | `4v6tUYejx48ZyOlXO3mOqn` |
| ? | ? | Françaix: 15 Portraits d'enfants d'Auguste Renoir: No. 7, Fillette au chapeau bleu | ['Jean Françaix', 'Juliette', 'Alexandre Tharaud'] | `647rQ0BCWDM72JI5FcFS4D` |
| ? | ? | Bach, JS: Orchestral Suite No. 3 in D Major, BWV 1068: II. Air (Transcr. Tharaud for Piano) | ['Johann Sebastian Bach', 'Alexandre Tharaud'] | `0eLGh9F98olA5QYwuyc4DY` |
| ? | ? | Gluck: Orphée et Eurydice, Wq. 41: Dance of the Blessed Spirits (Arr. Siloti for Piano) | ['Christoph Willibald Gluck', 'Alexandre Tharaud'] | `7I2O5Fi1ogZsXhvdYoUolD` |
| ? | ? | La valse d'Amélie (From "Amélie") | ['Yann Tiersen', 'Alexandre Tharaud'] | `3ZcIxq3EMxEhwjbXZrs7Pb` |
| ? | ? | Gluck: Orphée et Eurydice, Wq. 41: Dance of the Blessed Spirits (Arr. Siloti for Piano) | ['Christoph Willibald Gluck', 'Alexandre Tharaud'] | `5Dh2UIzfkF5T39CbAt01ss` |
| ? | ? | Bach, JS: Piano Concerto No. 5 in F Minor, BWV 1056: II. Largo | ['Johann Sebastian Bach', 'Alexandre Tharaud', 'Les Violons du Roy', 'Bernard Labadie'] | `1IGRug4vWHf8fp9r4fUyfI` |
| ? | ? | Ständchen, S. 560 (Trans. from Schwanengesang No. 4, D. 957) | ['Franz Schubert', 'Franz Liszt', 'Khatia Buniatishvili'] | `4b59u2E74KcDuyHCRBkf5v` |
| ? | ? | 3 Gymnopédies: No. 1, Lent et douloureux | ['Khatia Buniatishvili'] | `7I3zWVqJAg0PnE3nnfhxRF` |
| ? | ? | Fantasy in C Major, Op. 17: III. Langsam getragen. Durchweg leise zu halten | ['Robert Schumann', 'Khatia Buniatishvili'] | `0CnxFbLdjY3RAg0ebtmCDb` |
| ? | ? | Waltz in C-sharp minor, Op. 64 No. 2 | ['Frédéric Chopin', 'Khatia Buniatishvili'] | `1lOVilzLQuYY2fnFrQ76DK` |
| ? | ? | Suite in B-Flat Major, HWV 434: IV. Menuet | ['George Frideric Handel', 'Khatia Buniatishvili'] | `6jZj45D2jdR6fMEb58TlSc` |
| ? | ? | Bach: Prelude in B minor, BWV 855a (Arr. by Alexander Siloti) | ['Johann Sebastian Bach', 'Khatia Buniatishvili'] | `18JxYMTSFKZlxqdNFrOs1r` |
| ? | ? | Bach: Prelude in C Major, BWV 846 | ['Johann Sebastian Bach', 'Khatia Buniatishvili'] | `70sk23BoP9F6UeppZ2IiL5` |
| ? | ? | Suite Bergamasque, L. 75: III. Clair de lune | ['Claude Debussy', 'Khatia Buniatishvili'] | `1p6E7j1YIlrJ82hOoG1OM4` |
| ? | ? | Consolations, S. 172: No. 3, Lento placido | ['Franz Liszt', 'Khatia Buniatishvili'] | `4ExtqIKNZLLmatRTVzlzFu` |
| ? | ? | Mozart: Piano Sonata No. 16 in C Major, K. 545 "Sonata facile": II. Andante | ['Wolfgang Amadeus Mozart', 'Khatia Buniatishvili', 'Academy of St. Martin in the Fields'] | `2DjduzmigRUnQz3py7IL7y` |
| ? | ? | 3 Gymnopédies: No. 1, Lent et douloureux | ['Erik Satie', 'Khatia Buniatishvili'] | `2cDV1HgVdrPqLglIQ3J0vQ` |
| ? | ? | Suite Bergamasque, L. 75: III. Clair de lune | ['Claude Debussy', 'Khatia Buniatishvili'] | `6mIUPWFPci8DWE99dPuALR` |
| ? | ? | Tchaikovsky: Valse Sentimentale | ['Pyotr Ilyich Tchaikovsky', 'Khatia Buniatishvili'] | `6DzqY2uwUuI40hwC8J5QeI` |
| ? | ? | Bach: Prelude in C Major, BWV 846 | ['Johann Sebastian Bach', 'Khatia Buniatishvili'] | `12FInaNK78q6Vge0gMDqle` |
| ? | ? | Mozart: Piano Concerto No. 20 in D Minor, K.466: I. Allegro | ['Wolfgang Amadeus Mozart', 'Khatia Buniatishvili', 'Academy of St. Martin in the Fields'] | `09yjStzXfXsEQJi6r2Pp00` |
| ? | ? | Symphony No. 3, Op. 36: II. Lento e Largo - Tranquillissimo | ['Dawn Upshaw', 'London Sinfonietta', 'David Zinman'] | `0blVLo1THlSXRqpaN57sXr` |
| ? | ? | Lorsque Vous N'Aurez Rien A Faire' - From "Cherubin" | ['Dawn Upshaw'] | `3sLThFty9Iy8TncdAs3shi` |
| ? | ? | Cherubin: Lorsque vous n'aurez rien à faire | ['Jules Massenet', 'Dawn Upshaw', 'Munich Radio Orchestra', 'Pinchas Steinberg'] | `3aY5Nr5qXHwFSsvvHNDSBg` |
| ? | ? | Le nozze di Figaro, K.492 / Act 3: ("Sull'aria...") - "Che soave zeffiretto" | ['Wolfgang Amadeus Mozart', 'Dawn Upshaw', 'Kiri Te Kanawa', 'Metropolitan Opera Orchestra', 'James Levine'] | `0439DZVsZ4wBTrCUmTPIlI` |
| ? | ? | L'elisir d'amore / Act II: "Saria possibile?" | ['Gaetano Donizetti', 'Metropolitan Opera Chorus', 'David Stivender', 'Dawn Upshaw', 'Metropolitan Opera Orchestra', 'James Levine'] | `1JnkACNTyeoLOYWY11m8if` |
| ? | ? | Glitter And Be Gay | ['Leonard Bernstein', 'Richard Wilbur', 'Dawn Upshaw'] | `4ILqZUsY6WsKUMgZwjnOi3` |
| ? | ? | L'elisir d'amore, Act I: Bel conforto | ['Gaetano Donizetti', 'Dawn Upshaw', 'Metropolitan Opera Chorus', 'Metropolitan Opera Orchestra', 'James Levine'] | `6fPhE9XKt59OfqitvMRh6Z` |
| ? | ? | Canteloube: Chants d'Auvergne, Vol. 1: No. 2, Baïlèro | ['Dawn Upshaw'] | `34znZJZIAe7jDjqfU0ORdv` |
| ? | ? | Narrow Sea, Pt. 1 | ['Caroline Shaw', 'Dawn Upshaw', 'Gilbert Kalish', 'Sō Percussion'] | `4flnchHcYfFtZMWuikP7zk` |
| ? | ? | Narrow Sea, Pt. 2 | ['Caroline Shaw', 'Dawn Upshaw', 'Gilbert Kalish', 'Sō Percussion'] | `4du2nRZyKTIsKmVco4kdfS` |
| ? | ? | La damoiselle élue, L. 62 | ['Claude Debussy', 'Esa-Pekka Salonen', 'Los Angeles Philharmonic', 'Paula Rasmussen', 'Dawn Upshaw', 'Paul Salamunovich', 'Women Of The Los Angeles Master Chorale'] | `4IPuAWf9lGjzdthmfqpKJq` |
| ? | ? | Narrow Sea, Pt. 3 | ['Caroline Shaw', 'Dawn Upshaw', 'Gilbert Kalish', 'Sō Percussion'] | `7sYuwev4HCRbJQkjEHqyui` |
| ? | ? | 3 Butterfly Songs: No. 1, Blue Butterfly Day | ['Avner Dorman', 'Dawn Upshaw', 'Bridget Kibbey'] | `5ZnPutXa3y3cz7D4ObSRvc` |
| ? | ? | Ives: Five Songs: Down East | ['Charles Ives', 'John Adams', 'Dawn Upshaw', "Orchestra of St. Luke's"] | `3xdOuqAeh3nwWwJD90MuPs` |
| ? | ? | Narrow Sea, Pt. 5 | ['Caroline Shaw', 'Dawn Upshaw', 'Gilbert Kalish', 'Sō Percussion'] | `4KeWgVMXJtTQHz9FAm7hHZ` |
| ? | ? | Narrow Sea, Pt. 4 | ['Caroline Shaw', 'Dawn Upshaw', 'Gilbert Kalish', 'Sō Percussion'] | `4Tev90p7D2CUNyFMO5oMWr` |
| ? | ? | Canteloube: Chants d'Auvergne, Vol. 1: No. 2, Baïlèro | ['Joseph Canteloube', 'Dawn Upshaw', 'Kent Nagano', "Orchestre De L'Opéra National De Lyon"] | `5Wf9N189GwakmMNpyOqp5G` |
| ? | ? | Sinanon Saran (Chant de griot) | ['Jordi Savall', 'Kassé-Mady Diabaté', 'Mamani Keïta', 'Nana Kouyate', 'Tanti Kouyaté', 'Driss El Maloumi', 'Ballaké Sissoko', 'Rajery'] | `1ASQZ8acmZj1IOFoXggUf9` |
| ? | ? | Manden Mandinkadenou (Chant de griot) | ['Jordi Savall', 'Kassé-Mady Diabaté', 'Mamani Keïta', 'Nana Kouyate', 'Tanti Kouyaté', 'Driss El Maloumi', 'Ballaké Sissoko', 'Rajery'] | `0irBIwMyqnB2MtUww6P6iY` |
| ? | ? | Première Suite: Prélude | ['Jordi Savall', 'Ton Koopman', 'Ariane Maurette'] | `24FADyq2xFPud5AD4fDctm` |
| ? | ? | Mozart : Requiem K. 626 - Lacrimosa | ['Wolfgang Amadeus Mozart', 'Jordi Savall', 'Le Concert Des Nations'] | `3hj6jHDmZfoQdukMi6bWF6` |
| ? | ? | Requiem In D Minor, K 626 - 8. Sequentia - Lacrimosa Dies Illa | ['Wolfgang Amadeus Mozart', 'Jordi Savall'] | `0hrnlqahjDzHAr67zge59q` |
| ? | ? | Prelude | ['Carl Friedrich Abel', 'Jordi Savall'] | `6Yr8XXRxBU0LiFU3AnAP8y` |
| ? | ? | Lamento della ninfa | ['Claudio Monteverdi', 'Jordi Savall', 'Montserrat Figueras', 'Hespèrion XX'] | `6M1pzGOOqnRye8SKe3pn9V` |
| ? | ? | Pie Jesu (Requiem) | ['La Capella Reial De Catalunya', 'Hespèrion XX', 'Jordi Savall'] | `65aTzsEbSxOJPYmE5oPO6M` |
| ? | ? | Sonata "La Follia" Op. 1 n. 12 RV 63 | ['Antonio Vivaldi', 'Jordi Savall', 'Hespèrion XXI'] | `31phRRDd6MwLhE88ZXt8hn` |
| ? | ? | Marche pour la cérémonie des Turcs | ['Jean-Baptiste Lully', 'Jordi Savall', 'Le Concert Des Nations'] | `5UO0mq9xiBiwwfA91u8YQn` |
| ? | ? | Johannes-Passion, BWV 245: Zweiter Teil: 39. Chorus. Ruht wohl, ihr heiligen Gebeine | ['Johann Sebastian Bach', 'Traditional', 'Jordi Savall', 'Le Concert Des Nations'] | `5Cr2GJ4ATZ3L4zp42OpN1S` |
| ? | ? | Das Paradies und die Peri, Op. 50: Dritter Theil: XXIV. O heil’ge Tränen inn’ger Reue | ['Robert Schumann', 'Emil Flechsig', 'Jordi Savall', 'Maria Rosa Falkinger', 'Lara Morger', 'Ferran Mitjans', 'Nicolas Brooymans', 'Le Concert Des Nations'] | `5767CJh4DYe6g6dLneaMIS` |
| ? | ? | Al-bint el shalabiyya - Live | ['Traditional', 'Jordi Savall', 'Waed Bouhassoum', 'Moslem Rahal', 'Hespèrion XXI'] | `6fBgSBz9MlKC8ZLkLguTDe` |
| ? | ? | Johannes-Passion, BWV 245: Erster Teil: 3. Choral. O große Lieb | ['Johann Sebastian Bach', 'Traditional', 'Jordi Savall', 'Le Concert Des Nations'] | `2g8EDJWeuz91ztxKqXvMNq` |
| ? | ? | Die Schöpfung, Hob. XXI:2, Teil I: Präludium: Die Vorstellung des Chaos | ['Joseph Haydn', 'Jordi Savall', 'Le Concert Des Nations'] | `5pB9GBqMJ8fzSTFFC7KoiB` |
| ? | ? | Aria della Battaglia à 8 | ['Annibale Padovano', 'Hespèrion XX', 'Jordi Savall'] | `79C5irK4GkBkfM7xWP4eBF` |
| ? | ? | Canzon in echo à 8 | ['Bastiano Chilese', 'Hespèrion XX', 'Jordi Savall'] | `1XYyqCLQ1bALLdjdMB3NPO` |
| ? | ? | Codex Las Huelgas: II. Audi pontus audi tellus (Conductus CLH 161) | ['Anonymous', 'Jordi Savall', 'Hespèrion XXI'] | `5IrBrpQxUQ4zKGdtkA31hC` |
| ? | ? | Codex Las Huelgas: III. Eterni numinis (Prose VI de Santa María la Real CLH 55) | ['Anonymous', 'Jordi Savall', 'Hespèrion XXI'] | `2trf4Y0PQ4Bw96ppQRLkRy` |
| ? | ? | Cabezón: Obras de música: Diferencias sobre "La dama le demanda" | ['Antonio de Cabezón', 'Jordi Savall', 'Hespèrion XX'] | `1vpgscDGpNb8VQJASXwCHW` |
| ? | ? | Toccata (Prelude) and Fugue in F, BWV 540 | ['Johann Sebastian Bach', 'Ton Koopman'] | `1Ah1NxCgzmPouG7LBZSo7Y` |
| ? | ? | Toccata & Fugue in D Minor, BWV 565 | ['Johann Sebastian Bach', 'Ton Koopman'] | `61JrLdVyiMy8nPg63DlENb` |
| ? | ? | Matthäus-Passion, BWV 244: Erbarme dich mein Gott | ['Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `4JvNt2PROKlPspAQfADzgX` |
| ? | ? | Wachet auf, ruft uns die Stimme, BWV 645 | ['Johann Sebastian Bach', 'Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `5X3KIjROGnuvjoFBBd7vnv` |
| ? | ? | "Wie schön leuchtet der Morgenstern" BWV 1 | ['Johann Sebastian Bach', 'Amsterdam Baroque Orchestra', 'Amsterdam Baroque Choir', 'Ton Koopman'] | `141xweFlFtUSOZSntoSJnH` |
| ? | ? | Bach, JS: Brandenburg Concerto No. 3 in G Major, BWV 1048: III. Allegro | ['Johann Sebastian Bach', 'Amsterdam Baroque Orchestra', 'Ton Koopman'] | `5XgDegtkAsFevqPwql9SE2` |
| ? | ? | Mozart: Divertimento in D Major, K. 136 "Salzburg Symphony No. 1": I. Allegro | ['Wolfgang Amadeus Mozart', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `3NXYeyUUIBz7wACqSosyV0` |
| ? | ? | Wachet auf, ruft uns die Stimme, BWV 645 | ['Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `1IkYB6o0P3bqR7soEgLo8Q` |
| ? | ? | Concerto in G Minor for 2 Cellos, Strings and Basso continuo, RV 531: I. Allegro | ['Antonio Vivaldi', 'Yo-Yo Ma', 'Amsterdam Baroque Orchestra', 'Ton Koopman', 'Jonathan Manson'] | `6sbBnPHG4PgfoX46CPboOX` |
| ? | ? | Cantata, BWV 167: Sei Lob und Preis mit Ehren | ['Johann Sebastian Bach', 'Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `5QdOxMKN1ncTqVzRs6TxTr` |
| ? | ? | Jesu, Jesu, du bist mein BWV 470 | ['Johann Sebastian Bach', 'Klaus Mertens', 'Ton Koopman'] | `11LMo2GwOxOwDy8Oki5TvD` |
| ? | ? | Bach, JS: Brandenburg Concerto No. 3 in G Major, BWV 1048: I. — | ['Johann Sebastian Bach', 'Amsterdam Baroque Orchestra', 'Ton Koopman'] | `55Dpsd9kTxuOpM6NqEzhUY` |
| ? | ? | Bach, JS: Brandenburg Concerto No. 4 in G Major, BWV 1049: I. Allegro | ['Johann Sebastian Bach', 'Amsterdam Baroque Orchestra', 'Ton Koopman', 'Monica Huggett', 'Reine-Marie Verhagen', 'Ricardo Kanji'] | `42XdwfeaTf60makvtF41ru` |
| ? | ? | Bach, JS: Matthäus-Passion, BWV 244, Pt. 1: No. 20, Aria mit Chor. "Ich will bei meinem Jesu wachen" | ['Johann Sebastian Bach', 'Ton Koopman', 'Christoph Prégardien', 'De Nederlandse Bachvereniging', 'Amsterdam Baroque Orchestra'] | `5nRv213iHlZaWPtsvIEtTD` |
| ? | ? | Cantata, BWV 147: Jesus bleibet meine Freude | ['Yo-Yo Ma', 'Amsterdam Baroque Orchestra', 'Ton Koopman'] | `2WCdyn9gD9vHZOsM2ud4Uz` |
| ? | ? | Cantata, BWV 167: Sei Lob und Preis mit Ehren | ['Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `2d6h1h8yU2snasxoNzfTDa` |
| ? | ? | Purcell: The Fairy Queen, Z. 629: Second Music. Air | ['Henry Purcell', 'Amsterdam Baroque Orchestra', 'Ton Koopman'] | `3lOQIqe1n0ALVzn1RjO1kh` |
| ? | ? | Purcell: The Fairy Queen, Z. 629: Second Music. Rondeau | ['Henry Purcell', 'Amsterdam Baroque Orchestra', 'Ton Koopman'] | `6DYcnuzd2I0D1QPY98ohuL` |
| ? | ? | Cantata, BWV 22: Ertöt' und durch dein' Güte | ['Yo-Yo Ma', 'Ton Koopman', 'Amsterdam Baroque Orchestra'] | `1eVwp69L7gUolKzNSjOt8d` |
| ? | ? | Zadok the Priest, Coronation Anthem No. 1, HWV 258 | ['George Frideric Handel', 'Trevor Pinnock', 'The English Concert', 'Simon Preston', 'The Choir Of Westminster Abbey'] | `2JoH4WelznXZHJeWxu8ALt` |
| ? | ? | Concerto grosso in D Minor, Op. 3 No. 5, HWV 316: III. Adagio | ['George Frideric Handel', 'The English Concert', 'Trevor Pinnock'] | `6iMOhn5mV9SVXo8pBhITuW` |
| ? | ? | Zadok the Priest, Coronation Anthem No. 1, HWV 258 | ['George Frideric Handel', 'Trevor Pinnock', 'The English Concert', 'Simon Preston', 'The Choir Of Westminster Abbey'] | `30bQxViotttoZ7x2iUP2L9` |
| ? | ? | La stravaganza, Violin Concerto in D Major, RV 204, Op. 4 No. 11: III. Allegro assai | ['Antonio Vivaldi', 'Simon Standage', 'The English Concert', 'Trevor Pinnock'] | `0n981pLN3oIioTVvacClUO` |
| ? | ? | L'estro armonico, Concerto for 2 Violins in G Minor, RV 578, Op. 3 No. 2: I. Adagio e spiccato | ['Antonio Vivaldi', 'Simon Standage', 'Micaela Comberti', 'Jaap Ter Linden', 'The English Concert', 'Trevor Pinnock'] | `1ZQZqMudJTHKzGDQ5OL7H5` |
| ? | ? | La stravaganza, Violin Concerto in D Minor, RV 249, Op. 4 No. 8: IIb. Presto | ['Antonio Vivaldi', 'Simon Standage', 'The English Concert', 'Trevor Pinnock'] | `36Tiil3AJYbX61nEeWn7ZE` |
| ? | ? | Concerto for Strings in G Minor, RV 156: III. Allegro | ['Antonio Vivaldi', 'The English Concert', 'Trevor Pinnock'] | `4DwDPjzQnkJy0UbPpXj2tF` |
| ? | ? | Concerto for Strings in G Major, RV 151 "Alla rustica": III. Allegro | ['Antonio Vivaldi', 'The English Concert', 'Trevor Pinnock'] | `7qxe5WNkkt2000X7FCB8WL` |
| ? | ? | Concerto for 2 Mandolins in G Major, RV 532: III. Allegro | ['Antonio Vivaldi', 'James Tyler', 'Robin Jeffrey', 'The English Concert', 'Trevor Pinnock'] | `4ZP3UMVksKg07IeeAjHkEy` |
| ? | ? | Concerto for 2 Mandolins in G Major, RV 532: III. Allegro | ['Antonio Vivaldi', 'James Tyler', 'Robin Jeffrey', 'The English Concert', 'Trevor Pinnock'] | `4KNRyYkqFE3uyWoE3t4q6L` |
| ? | ? | Oboe Concerto in D Minor, Op. 9 No. 2: II. Adagio | ['Tomaso Albinoni', 'David Reichenberg', 'The English Concert', 'Trevor Pinnock'] | `5GUAJTEapAw9lhuKUqYISr` |
| ? | ? | Zadok the Priest, Coronation Anthem No. 1, HWV 258 | ['George Frideric Handel', 'Trevor Pinnock', 'The English Concert', 'Simon Preston', 'The Choir Of Westminster Abbey'] | `37ZfVpV5frVFqnqlSVADUQ` |
| ? | ? | Flute Concerto in G Minor, RV 439, Op. 10 No. 2 "La notte": II. Fantasmi. Presto | ['Antonio Vivaldi', 'Lisa Beznosiuk', 'The English Concert', 'Trevor Pinnock'] | `5i0DieHm2VKH5aex6deb2Y` |
| ? | ? | Albinoni: Oboe Concerto in D Minor, Op. 9 No. 2: II. Adagio (Transcr. for Piccolo Trumpet and Baroque Orchestra by Simon Wright) | ['Tomaso Albinoni', 'Alison Balsom', 'Pinnock’s Players', 'Trevor Pinnock'] | `4eWZELYwV6R9laMmzPScA1` |
| ? | ? | Cello Suite No. 1 in G Major, BWV 1007: I. Prélude | ['Johann Sebastian Bach', 'Anner Bylsma'] | `68RysHRPeCb9QCNTiUqArJ` |
| ? | ? | Cello Suite No. 4 in E-Flat Major, BWV 1010: I. Prélude | ['Johann Sebastian Bach', 'Anner Bylsma'] | `7J2WJ8gtz8jP3CyR61vs8q` |
| ? | ? | Cello Suite No. 2 in D Minor, BWV 1008: II. Allemande | ['Johann Sebastian Bach', 'Anner Bylsma'] | `0FkUgUcYhBeoWcnWxkHgq2` |
| ? | ? | Cello Suite No. 6 in D Major, BWV 1012: II. Allemande | ['Johann Sebastian Bach', 'Anner Bylsma'] | `0MwRY3dFYXyvKHdROjCEJI` |
| ? | ? | Cello Suite No. 1 in G Major, BWV 1007: II. Allemande | ['Johann Sebastian Bach', 'Anner Bylsma'] | `5BozMlk20Jfw5fYLVGAiIt` |
| ? | ? | Concerto for 2 Cellos, Strings and Continuo in G minor, RV 531: 1. Allegro | ['Antonio Vivaldi', 'Anner Bylsma', 'Anthony Pleeth', 'Academy of Ancient Music', 'Christopher Hogwood'] | `0KgTaeeRiZ3KNWg0mowcVD` |
| ? | ? | Concerto for 2 Cellos, Strings and Continuo in G minor, RV 531: 2. Largo | ['Antonio Vivaldi', 'Anner Bylsma', 'Anthony Pleeth', 'Academy of Ancient Music', 'Christopher Hogwood'] | `4xYhMMFtT2Buu277hJf628` |
| ? | ? | Cello Concerto No.2 in D Major, L. 10: I. Andantino grazioso | ['Leonardo Ortensio Salvatore di Leo', 'Tafelmusik Baroque Orchestra', 'Anner Bylsma'] | `1Ockv5SgvWJuLxhyTQDeMs` |
| ? | ? | Handel: Recorder Sonata in C Major, Op. 1 No. 7, HWV 365: I. Larghetto | ['George Frideric Handel', 'Frans Brüggen', 'Anner Bylsma', 'Gustav Leonhardt'] | `1tLu5cdXXh7onJ4HecCiQS` |
| ? | ? | Bach, CPE: Cello Concerto No. 3 in A Major, Wq. 172: III. Allegro assai (Cadenza by Bylsma) | ['Carl Philipp Emanuel Bach', 'Anner Bylsma', 'Orchestra of the Age of Enlightenment', 'Gustav Leonhardt'] | `1q8fqbIcKWFSz1KOD2ALvv` |
| ? | ? | Geminiani: Cello Sonata in D Minor, Op. 5 No. 2: III. Adagio | ['Francesco Geminiani', 'Anner Bylsma', 'Gustav Leonhardt', 'Hermann Höbarth'] | `2x7nIF7TJz2KrBj3IK4dLV` |
| ? | ? | Bach, CPE: Cello Concerto No. 3 in A Major, Wq. 172: III. Allegro assai (Cadenza by Bylsma) | ['Anner Bylsma', 'Orchestra of the Age of Enlightenment', 'Gustav Leonhardt'] | `38fi3glBn954miZjISfWJl` |
| ? | ? | Geminiani: Cello Sonata in D Minor, Op. 5 No. 2: III. Adagio | ['Francesco Geminiani', 'Anner Bylsma', 'Gustav Leonhardt', 'Hermann Höbarth'] | `4HdOH1jweRylWjbBOqfjRQ` |
| ? | ? | Gabrielli: Ricercari, canone e sonate: Canon a due violoncelli | ['Domenico Gabrielli', 'Anner Bylsma', 'Dijck Koster'] | `0Pf03NLVqgqT223UEdeWQM` |
| ? | ? | Sonata for Violoncello and Basso continuo No. 3 in A Minor, RV 43: II. Allegro | ['Antonio Vivaldi', 'Anner Bylsma', 'Francesco Galligioni', 'Andrea Marcon'] | `0QAbFl7Y7JEoCQRStMqqeM` |
| ? | ? | Gabrielli: Ricercari, canone e sonate: Canon a due violoncelli | ['Domenico Gabrielli', 'Anner Bylsma', 'Dijck Koster'] | `0VG0igBkccHtQ5m7pNjhVF` |
| ? | ? | Corelli: Recorder Sonata in G Minor, Op. 5 No. 12 "Follia": IX. Allegro | ['Arcangelo Corelli', 'Frans Brüggen', 'Anner Bylsma', 'Gustav Leonhardt'] | `1tCK7sIYW4i7mQhuArc44Q` |
| ? | ? | Bach, CPE: Cello Concerto No. 3 in A Major, Wq. 172: III. Allegro assai (Cadenza by Bylsma) | ['Carl Philipp Emanuel Bach', 'Anner Bylsma', 'Orchestra of the Age of Enlightenment', 'Gustav Leonhardt'] | `42GTYCRrbE93JBVg4zcxtv` |
| ? | ? | Bach, CPE: Cello Concerto No. 3 in A Major, Wq. 172: III. Allegro assai (Cadenza by Bylsma) | ['Carl Philipp Emanuel Bach', 'Anner Bylsma', 'Orchestra of the Age of Enlightenment', 'Gustav Leonhardt'] | `35PI2ODin5wGqiiwGsxRMk` |
| ? | ? | String Quintet in C Major, D. 956: II. Adagio | ['Franz Schubert', 'Mstislav Rostropovich', 'Emerson String Quartet'] | `6gPr7zug8hA0yKWADVSWcg` |
| ? | ? | String Quartet No. 8 in C Minor, Op. 110: II. Allegro molto - Live | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `4cf3rMJRAhxKln3qN5Gb8E` |
| ? | ? | String Quartet No. 19 in C Major, K. 465 "Dissonance": I. Adagio – Allegro | ['Wolfgang Amadeus Mozart', 'Emerson String Quartet'] | `2XUi3WoXtgffxH21mSbrZl` |
| ? | ? | String Quartet No. 8 in C Minor, Op. 110: I. Largo - Live | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `2nMrD03yjmbeXkSr6Z7zg2` |
| ? | ? | String Quartet No. 8 in C Minor, Op. 110: IV. Largo - Live | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `5SeonuFi58RyGdsGUhF2RW` |
| ? | ? | String Quartet No. 1 in C Major, Op. 49: I. Moderato - Live | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `6IEjhSzAXEBbdLU8zmr30m` |
| ? | ? | String Quartet No. 8 in C Minor, Op. 110: III. Allegretto - Live | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `5qTvdnqEN3B1utOw2daVi4` |
| ? | ? | String Quartet No. 19 in C Major, K. 465 "Dissonance": III. Menuetto. Allegretto – Trio | ['Wolfgang Amadeus Mozart', 'Emerson String Quartet'] | `43bXHIc6QZLBEdr2c7VNvo` |
| ? | ? | String Quartet No. 3 in F Major, Op. 73: III. Allegro non troppo - Live at Harris Concert Hall, Aspen, 1999 | ['Dmitri Shostakovich', 'Emerson String Quartet'] | `0UNA7tKhWLTpeNtY2nVQu3` |
| ? | ? | Piano Quintet No. 2 in A Major, Op. 81, B. 155: I. Allegro, ma non tanto | ['Antonín Dvořák', 'Menahem Pressler', 'Emerson String Quartet'] | `0VJF3IfzfKOmjy78k9mckp` |
| ? | ? | String Quartet No. 12 in F Major, Op. 96, B. 179 "American": I. Allegro ma non troppo | ['Antonín Dvořák', 'Emerson String Quartet'] | `0ljUESC0vJiPOijdJNv0py` |
| ? | ? | String Quartet No. 12 in F Major, Op. 96, B. 179 "American": II. Lento | ['Antonín Dvořák', 'Emerson String Quartet'] | `2K7qpI7rrThrlDgICtPRMc` |
| ? | ? | String Quartet No. 12 in F Major, Op. 96, B. 179 "American": IV. Finale. Vivace ma non troppo | ['Antonín Dvořák', 'Emerson String Quartet'] | `41BlBX4UgTXK59AM7nyX2c` |
| ? | ? | String Quintet in C Major, D. 956: II. Adagio | ['Franz Schubert', 'Mstislav Rostropovich', 'Emerson String Quartet'] | `6LfB5Jp4mfPpOo7hjHxyQf` |
| ? | ? | String Quartet No. 12 in F Major, Op. 96, B. 179 "American": III. Molto vivace | ['Antonín Dvořák', 'Emerson String Quartet'] | `15BfdnSFBvxfhGX2zQq8xn` |
| ? | ? | Clarinet Quintet in B Minor, Op. 115: I. Allegro | ['Johannes Brahms', 'David Shifrin', 'Emerson String Quartet'] | `0ba9MOgngmE0FEZFNPLDB3` |
| ? | ? | Clarinet Quintet in B Minor, Op. 115: II. Adagio | ['Johannes Brahms', 'David Shifrin', 'Emerson String Quartet'] | `0NKpih2NWSXE9VNVCB7cGY` |
| ? | ? | Clarinet Quintet in B Minor, Op. 115: IV. Con moto | ['Johannes Brahms', 'David Shifrin', 'Emerson String Quartet'] | `63DBYUs1gH01GBx1D0Nikb` |
| ? | ? | Die Kunst der Fuge, BWV 1080: Contrapunctus I - Performed by String Quartet | ['Johann Sebastian Bach', 'Emerson String Quartet'] | `1FRJcdXNEoRiyOgKByd5i6` |
| ? | ? | Die Kunst der Fuge, BWV 1080: Contrapunctus IX a 4 alla duodecima - Performed by String Quartet | ['Johann Sebastian Bach', 'Emerson String Quartet'] | `38oMgSBQoRSCuqUSeMSw9X` |
| ? | ? | String Quartet No.12 in E Flat, Op.127: I. Maestoso - Allegro | ['Alban Berg Quartett'] | `70hlYfZ0psLaCqAIOrT89m` |
| ? | ? | Schubert: String Quartet No. 14 in D Minor, D. 810 "Death and the Maiden": I. Allegro | ['Franz Schubert', 'Alban Berg Quartett'] | `265rpjvebE7BBaugkgftTC` |
| ? | ? | String Quartet No. 1 in F Major, Op. 18 No. 1: II. Adagio affettuoso ed appassionato | ['Ludwig van Beethoven', 'Alban Berg Quartett'] | `2apiMuncN4AfAN8UAmyy68` |
| ? | ? | Schubert: Piano Quintet in A Major, Op. Posth. 114, D. 667 "The Trout": IV. Tema con variazione. Andantino | ['Franz Schubert', 'Alban Berg Quartett', 'Elisabeth Leonskaja', 'Georg Hortnagel'] | `0GgcbUE1uRxnmdhS6A5zsy` |
| ? | ? | Haydn: String Quartet in C Major, Op. 76 No. 3, Hob. III:77 "Emperor": II. (a) Poco adagio, cantabile | ['Joseph Haydn', 'Alban Berg Quartett'] | `6Bzm7y5jZmHhAPaV7w3NZU` |
| ? | ? | String Quartet No. 7 in F Major, Op. 59 No. 1 "Rasumovsky": I. Allegro - Live, 4/28/1978 | ['Ludwig van Beethoven', 'Alban Berg Quartett'] | `2hJkJ2kLvCQvnHpjPnRrb0` |
| ? | ? | Haydn: String Quartet in D Minor, Op. 76 No. 2, Hob. III:76 "Fifths": I. Allegro | ['Joseph Haydn', 'Alban Berg Quartett'] | `7wI2NSrIE0fE1YZdFkA5Km` |
| ? | ? | Haydn: String Quartet in C Major, Op. 76 No. 3, Hob. III:77 "Emperor": I. Allegro | ['Joseph Haydn', 'Alban Berg Quartett'] | `47DAIw0cnLLHEXcuUHHC6a` |
| ? | ? | Haydn: String Quartet in F Major, Op. 77 No. 2, Hob. III:82: II. Menuetto - Trio | ['Joseph Haydn', 'Alban Berg Quartett'] | `5xRQeofjgCvVWLh7r57pFN` |
| ? | ? | Haydn: String Quartet in F Major, Op. 77 No. 2, Hob. III:82: II. Menuetto - Trio | ['Joseph Haydn', 'Alban Berg Quartett'] | `1UAqF9zo9cIg1I6NMwHHrV` |
| ? | ? | Schubert: String Quartet No. 14 in D Minor, D. 810 "Death and the Maiden": II. Andante con moto | ['Franz Schubert', 'Alban Berg Quartett'] | `6s4kHtpihBWOvLyGSmxiHl` |
| ? | ? | Schubert: String Quartet No. 14 in D Minor, D. 810 "Death and the Maiden": I. Allegro | ['Franz Schubert', 'Alban Berg Quartett'] | `488nYYFO3ywNUgh382WZjH` |
| ? | ? | Beethoven: String Quartet No. 1 in F Major, Op. 18 No. 1: II. Adagio affettuoso ed appassionato | ['Ludwig van Beethoven', 'Alban Berg Quartett'] | `0ND9ieVpOzQ7JJ1sXoOyhN` |
| ? | ? | Schubert: Piano Quintet in A Major, Op. Posth. 114, D. 667 "The Trout": IV. Tema con variazione. Andantino | ['Franz Schubert', 'Alban Berg Quartett', 'Elisabeth Leonskaja', 'Georg Hortnagel'] | `4nSmZh1zvYEMQvHkzrEFys` |
| ? | ? | Schubert: Piano Quintet in A Major, Op. Posth. 114, D. 667 "The Trout": IV. Tema con variazione. Andantino | ['Franz Schubert', 'Alban Berg Quartett', 'Elisabeth Leonskaja', 'Georg Hortnagel'] | `03YkwdhYwlGWcQvnzsgfXz` |
| ? | ? | Mozart: String Quartet No. 17 in B-Flat Major, Op. 10 No. 3, K. 458 "Hunt": I. Allegro vivace assai | ['Wolfgang Amadeus Mozart', 'Alban Berg Quartett'] | `0R0gGiMYSyKIopzomt3aQC` |
| ? | ? | Mozart: String Quartet No. 19 in C Major, Op. 10 No. 6, K. 465 "Dissonance": I. Adagio - Allegro | ['Wolfgang Amadeus Mozart', 'Alban Berg Quartett'] | `2xncdAp318BfElN0qXRNAC` |
| ? | ? | Mozart: String Quartet No. 19 in C Major, Op. 10 No. 6, K. 465 "Dissonance": II. Andante cantabile | ['Wolfgang Amadeus Mozart', 'Alban Berg Quartett'] | `0T4WucSjECHrQKzsuaXCUd` |
| ? | ? | Piazzolla: Concierto para quinteto (Arr. Runge & Ammon for Piano Quintet) | ['Artemis Quartet', 'Jacques Ammon'] | `7rIBtthbKFiHJX4zpC47Dj` |
| ? | ? | Piazzolla: Estaciones porteñas: No. 1, Verano porteño (Arr. Runge & Ammon for Piano Trio) | ['Artemis Quartet', 'Eckart Runge', 'Heime Müller'] | `4BzNGhQYwG2qUC0Ib9jqxh` |
| ? | ? | Schubert: String Quartet No. 14 in D Minor, D. 810 "Death and the Maiden": II. Andante con moto | ['Franz Schubert', 'Artemis Quartet'] | `4BxEgjl0m57V6jjmBwrKRQ` |
| ? | ? | Schubert: String Quartet No. 14 in D Minor, D. 810 "Death and the Maiden": I. Allegro | ['Franz Schubert', 'Artemis Quartet'] | `5w2TxTvAKgWZNC61x2UnyO` |
| ? | ? | Dvořák: String Quartet No. 12 in F Major, Op. 96, B. 179 "American": III. Molto vivace | ['Antonín Dvořák', 'Artemis Quartet'] | `2IXcfnSvuMJSiBTDu1P5db` |
| ? | ? | Schubert: String Quartet No. 13 in A Minor, Op. 29, D. 804 "Rosamunde": I. Allegro ma non troppo | ['Franz Schubert', 'Artemis Quartet'] | `2NfchtmU7SJ8XBpoAV9mGp` |
| ? | ? | Beethoven: String Quartet No. 1 in F Major, Op. 18 No. 1: II. Adagio affettuoso ed appassionato | ['Ludwig van Beethoven', 'Artemis Quartet'] | `5d4dQWSohHzGr6hPPUmHLN` |
| ? | ? | Beethoven: String Quartet No. 12 in E-Flat Major, Op. 127: I. Maestoso - Allegro | ['Ludwig van Beethoven', 'Artemis Quartet'] | `6MVYp7bs0KdBZf8qwCt9Yy` |
| ? | ? | Mendelssohn: String Quartet No. 6 in F Minor, Op. 80, MWV R37: I. Allegro vivace assai | ['Felix Mendelssohn', 'Artemis Quartet'] | `6fT2PIY1R2WJE26BJujBsL` |
| ? | ? | Mendelssohn: String Quartet No. 6 in F Minor, Op. 80, MWV R37: II. Allegro assai | ['Felix Mendelssohn', 'Artemis Quartet'] | `7Mj9SYllBqEsg612yiGSxV` |
| ? | ? | Beethoven: String Quartet No. 3 in D Major, Op. 18 No. 3: II. Andante con moto | ['Artemis Quartet'] | `5gnq7TbpfpK7AmyYqEGsrB` |
| ? | ? | Dvořák: String Quartet No. 12 in F Major, Op. 96, B. 179 "American": II. Lento | ['Antonín Dvořák', 'Artemis Quartet'] | `53Dn6TbQGY2i7nHZrzbpe7` |
| ? | ? | Ligeti: String Quartet No. 2: III. Come un meccanismo di precisione | ['Artemis Quartet'] | `3EgaFlvX0QfTKA5afBiIcQ` |
| ? | ? | Ligeti: String Quartet No. 1 "Métamorphoses nocturnes": XII. Lento | ['Artemis Quartet'] | `6cLoq5VTjkI1w4ll1G6KKm` |
| ? | ? | Ligeti: String Quartet No. 2: II. Sostenuto, molto calmo | ['Artemis Quartet'] | `7Krh09TsrtAJDoOGRStMYV` |
| ? | ? | Ligeti: String Quartet No. 1 "Métamorphoses nocturnes": VII. Tempo di valse, moderato con eleganza, un poco capriccioso | ['Artemis Quartet'] | `7I2dVndgI06Fqhz3xw9SxD` |
| ? | ? | Dvořák: String Quartet No. 12 in F Major, Op. 96, B. 179 "American": I. Allegro ma non troppo | ['Antonín Dvořák', 'Artemis Quartet'] | `5IFhWvF6LtCGih8QZnyYpF` |
| ? | ? | Dvořák: String Quartet No. 12 in F Major, Op. 96, B. 179 "American": IV. Finale. Vivace ma non troppo | ['Antonín Dvořák', 'Artemis Quartet'] | `7JNHeB6MSlMgI0FFOwK5zh` |
| ? | ? | Dvořák: String Quartet No. 12 in F Major, Op. 96, B. 179 "American": IV. Finale. Vivace ma non troppo | ['Antonín Dvořák', 'Artemis Quartet'] | `6IJtIX6zvFVEk5NNZkqy9G` |
| ? | ? | Oblivion | ['Gidon Kremer'] | `7snWeoRWoHlYYDf5Ncjy6Q` |
| ? | ? | Flowering Jasmine | ['Gidon Kremer'] | `66hmFhdoI5YyDtNQYF2LoW` |
| ? | ? | Fratres | ['Arvo Pärt', 'Gidon Kremer', 'Keith Jarrett'] | `1gRJOkMPSNUddnnfb0g2fF` |
| ? | ? | Kujawiak | ['Mieczysław Weinberg', 'Gidon Kremer', 'Andrei Pushkarev', 'Kremerata Baltica'] | `5WPwciNgPCdbJ7TgJokx0S` |
| ? | ? | Yumeji's Theme - From "In The Mood For Love" | ['Shigeru Umebayashi', 'Gidon Kremer', 'Kremerata Baltica'] | `0F6tFFddD6sbigokdw665f` |
| ? | ? | Martynov: "Come in!", Movement II | ['Vladimir Martynov', 'Gidon Kremer'] | `5uoXz5g0LPDfLbzPQ3SMiK` |
| ? | ? | Preghiera (Arr. by Fritz Kreisler from Piano Concerto No. 2 in C Minor, Op. 18, 2nd Movement) | ['Sergei Rachmaninoff', 'Gidon Kremer', 'Daniil Trifonov'] | `2buQqAGeQDkkUySsKyoDQJ` |
| ? | ? | Passacaglia | ['Arvo Pärt', 'Gidon Kremer', 'Geneva Lewis', 'Andrei Pushkarev', 'Kremerata Baltica'] | `4xLZnZ2uewP67g0cOvu1iZ` |
| ? | ? | Passacaglia | ['Arvo Pärt', 'Gidon Kremer', 'Geneva Lewis', 'Andrei Pushkarev', 'Kremerata Baltica'] | `3GYNPTUMUR1apD6zKrZMGg` |
| ? | ? | Tabula rasa: II. Silentium. Senza moto - Live | ['Arvo Pärt', 'Gidon Kremer', 'Tatiana Grindenko', 'Alfred Schnittke', 'Lithuanian Chamber Orchestra', 'Saulus Sondeckis'] | `3vt4ZyhcQn4M9SIoVPogJL` |
| ? | ? | Kaleidoscope of Lost Time: III. Dissonance | ['Andrius Zlabys', 'Gidon Kremer', 'Kremerata Baltica'] | `4cc4eepV6XfSBcM64O1Yvk` |
| ? | ? | Pages of a Biography | ['Georgs Pelēcis', 'Gidon Kremer', 'Andrei Pushkarev', 'Kremerata Baltica'] | `59lzWfd0QK1yOYlVJDKzGG` |
| ? | ? | The Four Seasons, Summer, Violin Concerto in G Minor, RV 315, Op. 8 No. 2: III. Presto | ['Antonio Vivaldi', 'Gidon Kremer', 'Leslie Pearson', 'London Symphony Orchestra', 'Claudio Abbado'] | `1FnXHHNLXnSUcU8CF0Hvvx` |
| ? | ? | Kaleidoscope of Lost Time: IV. Quarter=87 | ['Andrius Zlabys', 'Gidon Kremer', 'Kremerata Baltica'] | `7eeeS6tpkEfBrRwSVH6lUe` |
| ? | ? | The Four Seasons: Summer, Violin Concerto in G Minor, RV 315, Op. 8 No. 2: III. Presto | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `0Go4cVHryJLcpY2pZVkV3A` |
| ? | ? | Violin Concerto No. 1 in A Minor, BWV 1041: I. [Allegro moderato] | ['Johann Sebastian Bach', 'Janine Jansen', 'Boris Brovtsyn', 'Cindy Albracht', 'Frederik Paulsson', 'Julia-Maria Kretz', 'Tijmen Huisingh', 'Monika Urbonaite', 'Nimrod Guez', 'Pauline Sachse'] | `4pkptBGSuyehZsFsIEY8hu` |
| ? | ? | The Four Seasons: Winter, Violin Concerto in F Minor, RV 297, Op. 8 No. 4: I. Allegro non molto | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `0AMX4PZEVffwEnSvwWm7mC` |
| ? | ? | Water Drops, JS 216 | ['Jean Sibelius', 'Janine Jansen', 'Klaus Mäkelä'] | `0Lmnw6Rc0lCMup7rQ2nRMY` |
| ? | ? | Five Pieces For Two Violins and Piano: I. Prelude | ['Dmitri Shostakovich', 'Julian Rachlin', 'Janine Jansen', 'Yuri Bashmet', 'Mischa Maisky', 'Itamar Golan'] | `6k8ZBUnNQ57x8GF6N3yQGr` |
| ? | ? | Schindler's List: Main Theme | ['John Williams', 'Janine Jansen', 'Royal Philharmonic Orchestra', 'Barry Wordsworth'] | `33DWEcHqtj1w5rnghLE77x` |
| ? | ? | The Four Seasons: Autumn, Violin Concerto in F Major, RV 293, Op. 8 No. 3: I. Allegro | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `1qpKMLztFXlRFSlGhjj1dZ` |
| ? | ? | The Four Seasons: Spring, Violin Concerto in E Major, RV 269, Op. 8 No. 1: I. Allegro | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `5XG44N2hyQns8V7XZHL9Ym` |
| ? | ? | Souvenir d'un lieu cher, Op. 42 (Arr. Lascae for Violin & String Orchestra): III. Mélodie | ['Pyotr Ilyich Tchaikovsky', 'Janine Jansen', 'Mahler Chamber Orchestra', 'Daniel Harding'] | `1fWeZQfdmAoi3HWpHcn4tM` |
| ? | ? | The Four Seasons: Winter, Violin Concerto in F Minor, RV 297, Op. 8 No. 4: II. Largo | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `7weSbRxuFBK4RrMM8DwerY` |
| ? | ? | 6 Piano Pieces, Op. 7: I. Love Song (Arr. Kocián for Violin & Piano) | ['Josef Suk', 'Janine Jansen', 'Antonio Pappano'] | `0eBNODCqeUwNGx2a5nXEUG` |
| ? | ? | Sospiri, Op. 70 (Arr. for Violin & Piano) | ['Edward Elgar', 'Janine Jansen', 'Antonio Pappano'] | `5uHpGAaIgwHrqsi7iHvnbp` |
| ? | ? | Invention No. 7 in E Minor, BWV 778 | ['Johann Sebastian Bach', 'Janine Jansen', 'Maxim Rysanov'] | `3WgcM1Z0A30FIvoWhd9S6E` |
| ? | ? | 3 Romances, Op. 22: I. Andante molto | ['Clara Schumann', 'Janine Jansen', 'Antonio Pappano'] | `2wYFYm4fxT4367bc4XYTMc` |
| ? | ? | Souvenir d'un lieu cher, Op. 42: III. Mélodie | ['Pyotr Ilyich Tchaikovsky', 'Janine Jansen', 'Antonio Pappano'] | `47frekkbJY76l2f16TvVO3` |
| ? | ? | Eugene Onegin, Op. 24: Lensky's Aria (Arr. Auer for Violin & Piano) | ['Pyotr Ilyich Tchaikovsky', 'Janine Jansen', 'Antonio Pappano'] | `4VSwlWkPZmxb1A8AJaEEZB` |
| ? | ? | Cello Sonata, Op. 19: III. Andante (Arr. for Violin & Piano) | ['Sergei Rachmaninoff', 'Janine Jansen', 'Antonio Pappano'] | `5e52tBtFNXugwcRo18Gd92` |
| ? | ? | La vida breve, Act II: Danse espagnole No. 1 (Arr. Kreisler for Violin & Piano) | ['Manuel de Falla', 'Janine Jansen', 'Antonio Pappano'] | `0iAfMzLotuvYGx7nqlp05l` |
| ? | ? | The Four Seasons: Spring, Violin Concerto in E Major, RV 269, Op. 8 No. 1: I. Allegro | ['Antonio Vivaldi', 'Janine Jansen', 'Candida Thompson', 'Henk Rubingh', 'Julian Rachlin', 'Maarten Jansen', 'Stacey Watton', 'Liz Kenny', 'Jan Jansen'] | `0zfHDF4dXPe0kNucepJz8b` |
| ? | ? | Gnossienne No. 1 - Nitin Sawhney Version | ['Hélène Grimaud', 'Nitin Sawhney'] | `59ym7R7UFzykwU2QBPsDWi` |
| ? | ? | Gymnopédie No. 1 | ['Schiller', 'Hélène Grimaud'] | `6i3k4HjBO9NJ4e5EONw0n5` |
| ? | ? | 6 Encores: No. 3, Wasserklavier | ['Luciano Berio', 'Hélène Grimaud'] | `2rqXHaTS4Em23cfPCLBYyo` |
| ? | ? | Melodie from "Orfeo ed Euridice", Wq. 30 (Arr. Sgambati for Piano) | ['Christoph Willibald Gluck', 'Hélène Grimaud'] | `71S0ksOIsXEqvUNNTb1RJd` |
| ? | ? | Kreisleriana, Op. 16: No. 4, Sehr langsam | ['Robert Schumann', 'Hélène Grimaud'] | `3j7U2y33ImH6JTpenn2sXt` |
| ? | ? | Berceuse in D Flat Major, Op. 57 | ['Frédéric Chopin', 'Hélène Grimaud'] | `21fKxwvy0G2pXaZvGww9oO` |
| ? | ? | Silent Songs / 5 Songs: No. 3, La belle dame sans merci | ['Valentin Silvestrov', 'Hélène Grimaud', 'Konstantin Krimmel'] | `7r66jfBTlNgVikKQrX1Ari` |
| ? | ? | 6 Piano Pieces, Op. 118: No. 2 in A Major. Intermezzo | ['Johannes Brahms', 'Hélène Grimaud'] | `4neOAoU5m6utkn78C6uLcC` |
| ? | ? | 3 Intermezzi, Op. 117: No. 1, Andante moderato | ['Johannes Brahms', 'Hélène Grimaud'] | `3c58ZVEbMUjWsmy4N84kPv` |
| ? | ? | Silent Songs / 5 Songs: No. 1, Song Can Heal the Ailing Spirit | ['Valentin Silvestrov', 'Hélène Grimaud', 'Konstantin Krimmel'] | `7foxlOFxYo9H8LrDlr4J3r` |
| ? | ? | 7 Fantasies, Op. 116: No. 2 in A Minor. Intermezzo | ['Johannes Brahms', 'Hélène Grimaud'] | `1uq5jmAgIf5dE9P70J2n9K` |
| ? | ? | Variations on a Theme of Corelli, Op. 42 | ['Sergei Rachmaninoff', 'Hélène Grimaud'] | `3LfkWBRBCeFVcWacmq3DHl` |
| ? | ? | Ravel: Piano Concerto in G Major, M. 83: II. Adagio assai | ['Maurice Ravel', 'Hélène Grimaud', 'David Zinman', 'Baltimore Symphony Orchestra'] | `1LQH4gr8HpQpSbSLoiGRkD` |
| ? | ? | Two Dialogues with Postscript: I. Wedding Waltz | ['Valentin Silvestrov', 'Hélène Grimaud', 'Camerata Salzburg'] | `1zLg0RtzhXJV7aWSb1wC4A` |
| ? | ? | Nocturne No. 1 in B flat minor, Op. 9 No. 1 | ['Frédéric Chopin', 'Nelson Freire'] | `1EGFCxKCQ3isMnlPzEW8G1` |
| ? | ? | 16 Waltzes, Op. 39: 15. Waltz in A Flat | ['Johannes Brahms', 'Nelson Freire'] | `0M9UaFnUZD6xPlCfywwOHK` |
| ? | ? | Nocturne No. 2 in E flat, Op. 9 No. 2 | ['Frédéric Chopin', 'Nelson Freire'] | `4BAYzn2EaYNO2jq4jMDLK3` |
| ? | ? | 6 Piano Pieces, Op. 118: 2. Intermezzo in A | ['Johannes Brahms', 'Nelson Freire'] | `3SXEoJOq4ew89VdcwPUxmQ` |
| ? | ? | Piano Concerto No. 2 in B flat, Op. 83: 4. Allegretto grazioso - Un poco più presto | ['Johannes Brahms', 'Nelson Freire', 'Gewandhausorchester', 'Riccardo Chailly'] | `7xMnRCU5CMp2aIIUoqgIwm` |
| ? | ? | Nocturne No. 20 in C sharp minor, Op. posth. | ['Frédéric Chopin', 'Nelson Freire'] | `2rzihpP3mBqeavp6Eh9HUL` |
| ? | ? | Piano Concerto No. 2 in B flat, Op. 83: 1. Allegro non troppo | ['Johannes Brahms', 'Nelson Freire', 'Gewandhausorchester', 'Riccardo Chailly'] | `7zUl26hPO0fALffaeCZJhe` |
| ? | ? | Années de pèlerinage: 1e année: Suisse, S.160: 2. Au lac de Wallenstadt | ['Franz Liszt', 'Nelson Freire'] | `1mIiXgLdPNp0d9wccO485S` |
| ? | ? | 6 Consolations, S. 172: No. 3 in D flat major (Lento, placido) | ['Franz Liszt', 'Nelson Freire'] | `2GAgp9h6DGulJCgp4Zdlix` |
| ? | ? | Piano Sonata No. 14 in C-Sharp Minor, Op. 27 No. 2 "Moonlight Sonata": I. Adagio sostenuto | ['Ludwig van Beethoven', 'Nelson Freire'] | `4pS81ATTlNtxrRDKvMYMV8` |
| ? | ? | Nocturne No. 1 in B flat minor, Op. 9 No. 1 | ['Frédéric Chopin', 'Nelson Freire'] | `65bn67MylueIMtwSD85GTA` |
| ? | ? | Estampes, CD 108: I. Pagodes - Live | ['Claude Debussy', 'Nelson Freire'] | `6iMYojFXR1xReBoWHHKbCk` |
| ? | ? | Piano Concerto No. 2 in B-Flat Major, Op. 83: II. Allegro appassionato | ['Johannes Brahms', 'Nelson Freire', 'Frankfurt Radio Symphony Orchestra', 'Horst Stein'] | `17L8jD7jtYGCn3v6b1tlxT` |
| ? | ? | Ma mère l'oye, Suite, M. 60 (Arr. Sadlo for 2 Pianos & Percussion After Choisnel): V. Le jardin féerique | ['Maurice Ravel', 'Martha Argerich', 'Nelson Freire', 'Peter Sadlo', 'Edgar Guggeis'] | `1ONXmK7uXUt5u1YEot9uFy` |
| ? | ? | Fantasie in C Major, Op. 17: III. Langsam getragen. Durchweg leise zu halten | ['Robert Schumann', 'Nelson Freire'] | `3fALZGsvYtm3XEltel2oRD` |
| ? | ? | 6 Consolations, S. 172: No. 3 in D flat major (Lento, placido) | ['Franz Liszt', 'Nelson Freire'] | `6ETuvg08mKN8Dj52C9namL` |
| ? | ? | Orfeo ed Euridice, Wq. 30: Dance of the Blessed Spirits "Melody" (Arr. Sgambati for Piano) | ['Christoph Willibald Gluck', 'Nelson Freire'] | `1XuHUsjHjrIUhclJGxRiwI` |
| ? | ? | Andante favori, WoO 57 | ['Ludwig van Beethoven', 'Nelson Freire'] | `2iebeJc7rPjtqxOOppygDq` |

## Output contract
Write this JSON to `plans/classical-grow-20261118.json` and print nothing else:
```json
{
  "lane": "Classical",
  "playlist_id": "0xt6DztfBP9lqyOOGgR4IB",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```