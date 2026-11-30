# Lanes without a tempo grid — repertoire lanes

Some lanes are defined by **repertoire**, not by a band: Classical (works and recordings) and Trip since
it was re-identified to Colombian songbook are the two live cases. The whole beat-matched procedure in
`lane-engineering.md` assumes a measurable tempo per track and a mixable step between neighbours; for
these lanes tempo is an accident of the recording, so the pipeline changes shape at four points: no tempo
pass, no reach floor, a hand-written brief, and a lane-specific applier.

The occasion is still the thing being designed. What replaces tempo as the ordering constraint is the
**arc**: the close is chosen first, the middle walks, one lift at most, and the last track leaves the room
quieter than it found it.

## Config shape

- `allow_untempoed: true` — tells the beat-matched referee this lane keeps the plan's own order.
- Keep a `bpm` band anyway, wide and honest (`[60, 130]` for songbook material) with a `_tempo_note`
saying it exists only so `design_brief.py`, `pool_audit.py` and `apply_plan.py` can read `cfg['bpm']
without` a `KeyError`. A band is not a gate here, and the note has to say so or a later designer treats it
as one.
- **`min_pop: 0` with a `_floor_note`.** A pre-streaming canon (bolero, vallenato, bullerengue, gaita)
measures near-zero Deezer rank, so any floor selects against the repertoire and keeps only the handful of
records that survived into playlists. No floor is the correct setting, and the note records why, because
the next session will otherwise "fix" it.
- `max_per_artist: 1` for a themed set of twelve: twelve voices is the point, and the per-artist cap that
suits an electronic lane (2) reads as a five-artist EP here.

## Build order

1. **Write the roster from knowledge, then verify it by search.** There is no existing pool to widen, so
   the roster is the design work: roots acts, the regional schools, and the modern end of the same
   register. Harvest with one paced search per name through the connector
   (`execute('SPOTIFY_SEARCH_FOR_ITEM', {'q': f'artist:"{name}"', 'type': ['track'], 'limit': 10})` at
   ≥2 s spacing), keeping only results whose artist string matches the seed — the same token match
   `harvest.py` uses. Accents break naive comparison, so normalise before comparing
   (`Diomedes Díaz` → `diomedesdiaz`) rather than skipping the artist; a name that returns 10 hits and
   0 matches is a comparison bug, not a dead artist.
2. **Score reach, but only as context.** Deezer `rank` per candidate gives a sense of which *recording*
   people return to when the same song exists on five compilations; it is not a quality gate and several
   canon names return no rank at all. Pick the version people actually play, and say the number is
   context in the brief so a designer does not optimise for it.
3. **Curate a candidate table by hand, bigger than the design needs.** Four times the slots is the
   workable ratio (52 tracks for 12 slots). Dedupe on `(normalised title, lead artist)` so the same song
   on three compilations collapses to one row, and keep `name — artists · year · duration · reach · id`
   columns: era and duration are the ordering evidence a designer actually uses here.
4. **Write the brief by hand.** `design_brief.py` computes region boundaries from measured tempo, so it
   cannot brief this lane. The brief carries: the identity in his own words for the feel, the hard rejects
   with the reason each is banned, the arc rule with **the close designed first**, the ratio of old to new
   repertoire, exactly one track per lead artist, the candidate table, and the JSON contract. State the
   count and the runtime window (48–62 min for twelve songs) so the plan has a shape.
5. **Design with Opus when the identity is new**, Sonnet when it is an established lane being refreshed —
   the same rule as everywhere else. Ask for the `notes` field to name what was rejected and why; a good
   designer will correct the parent's pool (see the credit-verification pitfall below) and that correction
   is the most valuable sentence in the plan.
6. **Apply with a lane applier, not `apply_plan.py`.** The applier validates what this lane actually
   promises: count, ids inside the curated table, one track per lead artist, no repeated song, runtime
   under `max_minutes`, every id resolving on the account — then backs the old contents up, empties,
   verifies zero, adds in order, compares the live sequence to the plan **position by position**, appends
   to `_served.json`, and runs `store.py sync`. `tools/trip_colombia_apply.py` is the working template;
   copy it for the next repertoire lane rather than teaching `apply_plan.py` a second mode.

## Loudness is gateable here, with one honest caveat

A repertoire lane's register is the thing he complains about ("too loud … smooth on the ear"), and
the only objective handle on it is the master's integrated loudness — an energy score is a model
estimate you can argue with, a −5 dB master is simply loud. But trackify cannot measure this
repertoire: on a Colombian songbook lane **119 of 438 legal candidates** carried energy/loudness,
and a **retry of the other 319 returned 0 verified**. Treat the first pass's coverage as a ceiling,
not a transient failure — retrying buys nothing, so measure the missing axis by proxy and state what
fraction of the set rests on the proxy.

**The proxy: `tools/preview_loudness.py`.** Deezer search (no Spotify quota) → 30 s preview → curl
to disk → `ffmpeg -af ebur128` integrated LUFS, cached in `.state/preview_loudness.json`. Two things
make it usable rather than decorative:

- **Calibrate before you gate.** `--calibrate` measures the lane's live records, fits preview LUFS
  against trackify's `loudness`, and prints the correlation and the offset so the dB ceiling can be
translated honestly. Measured on a live set: `r=0.74`, preview − trackify = **−4.3 dB**, so a −10 dB
  ceiling is ≈ **−14.3 LUFS**.
- **Know its one failure mode.** The preview is a random 30-second window, so a record with a quiet
  intro reads quiet whatever its chorus does: a −6.4 dB glam-rock master measured −15.6 LUFS, quieter
  than a genuinely soft track. The screen therefore **fails open** — it can only certify silence, not
  loudness.

How to use it without being fooled: cap preview-only picks at about a third of the set, require real
margin under the translated cut (≥2 dB, more for the ones you care about), and prefer repertoire that
*cannot* be loud — close-miked voice over guitar, unaccompanied choir — over a groove that merely
starts quiet. Say in the delivery how many picks rest on the screen and which one you would replace
first.

Set the gate in the lane config (`max_loudness`, plus `register_band` / `register_median_max` where an
energy number exists) and prove it on the **current live set** before designing: the live set is the
fixture he just called too loud, so a gate that does not reject it is the wrong number.

## Credit-level verification — the parent's pool is not trustworthy

A themed lane's rules are about **people and language**, not genres, and search does not check either.
Two failures this pipeline produces, both of which pass every other gate:

- **A "national" lane collects producers of other nationalities.** Names that live in the scene (a British
  producer who records in Bogotá, a UK-led project with Colombian singers) come back from every search and
  read as local. Check the credited producer, not the city in the biography, and drop the act when the lane
  is defined by nationality.
- **A Spanish title does not mean a Spanish vocal.** Afro-Caribbean and Antillean covers sit inside
  Colombian catalogues with vocals in creole or French, and a title in Spanish plus a foreign label is the
  usual tell. "Near-instrumental" is not a licence either: if the constraint is the language, the track
  either has Spanish words or it has no words. Verify before the design round, and state the residual
  assumption in the delivery — a parent that cannot hear audio cannot certify language from metadata.

Both are cheap to fix at pool level and expensive to fix after applying: one swap in the same slot keeps
the arc legal, a re-brief costs the whole round.

## Sleeve and identity

A re-identification is not done until the sleeve agrees with it. Write a **new** generator
(`tools/make_cover_trip_colombia.py`) instead of editing the old lane's file — the old script is the
history of the old identity — and keep the family frame: one flat gradient, one motif, wordmark bottom-left
inside the 56 px margin, hairline rule, seeded grain. New hue, new motif.

The 150 px thumbnail check fails on the faintest element first: secondary motif elements that look elegant
at 1400 px read as compression noise at library size. Fix by raising **alpha** before width — the line has
to stay fine, it only has to survive being small. Confirm the upload from `images[0].url` downloaded and
looked at, never from the page (full procedure: `playlist-cover-art.md`).
