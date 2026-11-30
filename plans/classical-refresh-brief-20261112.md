# Design brief — Classical (refresh, 2026-11-12)

You are authoring the next cycle of a 12-track classical work-hours playlist. You write ONE file:
`/home/thatssoheil/.hermes/spotify/plans/classical-refresh-20261112.json`. Touch nothing else.

## Who this is for

Soheil, 30s, frontend engineer. The playlist is his **work-hours** lane: it plays while he codes.
He started it on 2026-11-11 and has already played it top-to-bottom four times in two days (40 plays
across 12 works). He listens front to back — the opening is heard most, the tail is heard every
session too, because he does full runs.

## The taste brief (his own words, applied)

> "premium feeling, quiet luxury taste, something that smells like money and has some sorrow
> seasoning, something that makes you rock hard and in full confidence but has also kills your ego
> a little to move forward toward higher levels."

For classical this means: **restraint over display, space over density, sorrow as seasoning not as
subject, hypnosis over hooks**. Reject: virtuoso showpieces, radiant major-key triumphalism,
operatic/soaring soprano delivery, film-score bombast, "greatest hits" compilation filler, anything
that announces its own cleverness. Voices are welcome here — but only sacred or mourning voices.

## Measured — his actual plays of the current lane (last 48h, from taste.db)

```
 9x  Cantus in memoriam Benjamin Britten           Pärt        (Kremer/Staatsorchester Stuttgart)
 7x  Gymnopédie No. 1                              Satie       (Philippe Entremont)
 5x  Pavane pour une infante défunte               Ravel       (Karajan, BPO)
 4x  Symphony No. 3, Op. 36: II. Lento e Largo     Górecki     (Upshaw, London Sinfonietta)
 3x  Suite bergamasque: Clair de lune              Debussy     (Kissin, live)
 3x  Goldberg Variations, BWV 988: Aria            Bach        (Gould, 1981)
 3x  Spiegel im Spiegel                            Pärt        (Spivakov, Bezrodny)
 2x  String Quartet No. 8, Op. 110: II. Allegro    Shostakovich(Emerson Quartet)
 1x  Mourned by the Wind: I. Molto largo           Kancheli    (Bashmet)
 1x  The Fruit of Silence                          Vasks       (Latvian Radio Choir)
 1x  All-Night Vigil, Op. 37: V. Nunc dimittis     Rachmaninoff (piano transcription)
 1x  Symphony No. 5: IV. Adagietto                 Mahler      (Barenboim, Chicago)
```

Session shape: openers are played every run, and the 11th of November he reached the last track
(Adagietto at 11:34), so the lane is heard whole. Treat the counts as replay weight, but note the
**position bias**: the first three slots are played by default.

## The lane's charter (this is the one place "refresh" does not mean "12 brand-new works")

`tools/classical.json` defines this lane as **curated by work**: *"half survives each cycle
(recordings rotate, works stay)"*. So the cycle contract is:

- **12 tracks, 85–100 minutes total.**
- **Roughly half the works survive** — chosen by the replay evidence above, not by fame.
- **Every surviving work must change its recording if a genuinely comparable rival reading exists**
  (`status: "re_recording"`). Keeping the exact same recording of a survivor is allowed only when no
  rival reading holds up — and then say why in `why` (`status: "survive"`).
- **The other half is new works** in the same register (`status: "new"`). Nothing comes back that
  this lane has never held, except from the candidate table below — do not invent ids.
- A work that leaves this cycle is not banned forever; the cycle rotates again in a few weeks.

## Order matters — it is played front to back

Design the **last third first**. The close is a landing, not a build: after an hour of work he
should end in silence, not in a crescendo. State the last two picks first in your notes, then place
the rest. Do not put a short, bright miniature in the final three slots.

## Constraints

- Ids must come from the candidate table or from the current lane (survivors). Every id below was
  returned by the account's own Spotify search, so it is in his market.
- Performers must be real commercial recordings, not compilations with catalogue-number titles.
- At most **two works by one composer**.
- No two tracks may be the same work twice (a second recording of the *same* work is allowed at most
  once in the whole cycle — see `next_cycle_adds` in the lane file).
- Choral material: at most three tracks with voices.

## Candidate table (verified ids, durations from Spotify)

Rotation of works already in the lane:
```
0PeLc12PPocEupy8LS9AUa   6:14  Cantus in Memory of Benjamin Britten — Pärt — Järvi, Estonian Festival Orch.
6a48CvQ2ZktRhAmLUdJW70   6:48  Pärt: Cantus in memoriam Benjamin Britten — Järvi, Estonian National SO
5Qk6P4mxB7QUwZqKscELhz   7:46  Cantus (strings and bells) — Hungarian State Opera Orch.
4dWu6fh3kGWMiW4xdL1i3R   8:47  Cantus — Baltic Sea Youth Philharmonic
```
New works:
```
7nHvS6UUhz2gJhj8TIROLX   9:56  Adagio for Strings, Op. 11 — Barber — Bernstein, NY Phil
0LRltVDgNp1LMO1lx4wTlE   9:54  Adagio for Strings (2017 remaster) — Barber — Bernstein, NY Phil
299l0c2f2WNnyKU5K8aQ6S   8:57  Barber: Adagio for Strings — Rattle, BPO
3RP1hNjiVVanR6PXVHPwc2   4:11  Música callada IV: No. 28, Lento — Mompou — Herbert Henck
4JF6DMecUSSiSwxlW08X2x   2:54  Música callada I: No. 4, Afflitto e penoso — Mompou — Herbert Henck
6O1k2LpVCOT2SDxL0EMKAu   1:48  Música callada I: No. 1, Angelico — Mompou — Stephen Hough
659hxuqutVn4k51rgTJPxb   2:00  Musica callada I Angelico — Mompou — Arcadi Volodos
6vmICru1qkPqeKkGZX52aA  27:20  Palais de Mari — Feldman — Markus Hinterhäuser
0Osn9crrHIba3IBg091xou  26:22  Palais de Mari — Feldman — Sabine Liebner
0tPvoKaFOnVQhdrj3I3396  29:36  Palais de Mari — Feldman — Aki Takahashi
4TNKFQpoacm5hnHvqV1Fvd   4:17  Salvation Is Created, Op. 25 No. 5 — Chesnokov — PaTRAM Institute Male Choir
6Feky89Hw1DjJMiprJS5Tl   3:46  10 Communion Hymns: No. 5 Spaseniye sodelal — Chesnokov — St John's Voices, Cambridge
6S6YXsQdreUE6yAmryhW0F   3:15  Cello Suite No. 1, BWV 1007: IV. Sarabande — Bach — Anja Lechner
2YDrZauzVfc6I19qfD9XSF   2:58  Cello Suite No. 1, BWV 1007: IV. Sarabande — Bach — Maria Kliegel
027tpuxpj1ZfP90POLrlDD   3:20  Bagatelles I-XIII: Bagatelle I — Silvestrov — Hélène Grimaud
4jI44K7iuQPWW2kOV7Du24   3:38  Bagatelles I-XIII: Bagatelle II — Silvestrov — Hélène Grimaud
7jwTDrbtWg8E9Io6xLG5AV   8:47  The Protecting Veil: I — Tavener — Steven Isserlis, LSO
0H3JiNc4CGnFVwMqWvACmO   5:27  Vocalise, Op. 34 No. 14 — Rachmaninoff — BPO (Lortie)
6ZoQJiiTFB7ZoVgrxtAHNs   2:24  Les Barricades Mystérieuses — Couperin — Buniatishvili
7xoLbLdlKMaIXMZy1BTP8U   2:09  Les baricades mistérieuses — Couperin — Kit Armstrong (live)
2AVgjHg2yj8CQtJAnF9aoh   3:54  Dido and Aeneas: When I Am Laid in Earth — Purcell — Christie, Les Arts Florissants
2wBh7YJa3BmeAGe4Vokzkw  13:23  Lonely Angel — Vasks — Margaret Batjer, LA Chamber Orchestra
```

Current lane contents you may keep as a survivor (id · minutes · work · performer):
```
00tv89P61hSbzt5MpL4pBG   5:00  Cantus — Pärt — Kremer, Staatsorchester Stuttgart
5OPT7l9b5SMwfTQgLPoNl7   3:25  Gymnopédie No. 1 — Satie — Entremont
129Hl9oHmCBAq1OYx4I642   6:08  Clair de lune — Debussy — Kissin (live)
1Iu2YNd9cPyEFhMVMUUEXz   7:13  Pavane pour une infante défunte — Ravel — Karajan, BPO
5bu9A6uphPWg39RC3ZKeku   3:04  Goldberg Variations: Aria — Bach — Gould 1981
4wudbbceOZKjRlhTtbHvAs  10:36  Spiegel im Spiegel — Pärt — Spivakov, Bezrodny
4iCn374fZg5UbGD1xFNo1m   9:27  Symphony No. 3 II — Górecki — Upshaw, Zinman/London Sinfonietta
4cf3rMJRAhxKln3qN5Gb8E   2:37  String Quartet No. 8 II — Shostakovich — Emerson Quartet
32f9mdbJywgpx1jv12DBVT  11:04  Mourned by the Wind I — Kancheli — Bashmet
6a0XmguKnXraKpMw0GEjl4   7:27  The Fruit of Silence — Vasks — Latvian Radio Choir
3ODp8MblRxG9Q8hVjfhJ4Z   3:40  Nunc dimittis (piano) — Rachmaninoff
0cqcRqZgkNHanWQ8slYA0v   9:43  Symphony No. 5 IV: Adagietto — Mahler — Barenboim, Chicago
```
(If an id above disagrees with `tools/classical.json`, the JSON wins — read it.)

## Output — exactly this JSON shape, nothing else

```json
{
  "lane": "Classical",
  "mode": "refresh",
  "playlist_id": "0xt6DztfBP9lqyOOGgR4IB",
  "cycle": "2026-11-12",
  "total_minutes": 0,
  "tracks": [
    {"position": 0, "id": "…", "work": "…", "composer": "…", "performer": "…",
     "minutes": "m:ss", "status": "survive|re_recording|new", "why": "one sentence, concrete"},
    …
  ],
  "notes": "the close first (last two picks and why they land), then the shape of the run, then what you deliberately left out and why"
}
```

Rules for the data: exactly 12 tracks, positions 0–11, `total_minutes` the real sum, every id drawn
from the tables above, and `why` must be about the music or the play evidence — never tempo
arithmetic, never "it was the only candidate of that length".

Write the file, then reply with a 6-line summary: survivors kept as-is, survivors re-recorded, new
works, total runtime, and the two closers.
