# Lane identity — the world a set belongs to, and whether the pool can supply it

Two gates, always in this order. The second one has no script.

1. **Mechanical** — tempo band, step cap, energy register, loudness, reach, valence.
   `scripts/strict_check.py <plan>` and `tools/plan_sweep.py`, zero API calls, whole refusal list at once.
2. **World** — read every record by name and ask whether it belongs to this lane's music.
   A plan can clear gate 1 completely and still be another lane's playlist: a set measured 10/10 inside
   the register, median energy 0.60, steps ≤1.97 and a tail at 106% of the head, and four of its ten
   records came from neighbouring worlds. The referee printed `OK`, because it has no opinion on genre.

## Worlds, one owner each

| lane | its world |
|---|---|
| Deep | organic / melodic house as **quiet luxury** — restraint with weight: deep low end, patient unfolding, minor, a groove that does not perform, voices as texture. **The self-inquiry instrument (2026-12-13):** music that helps him get deep into himself and his surroundings — grounded, unhurried, slightly sorrowful, with a body; nothing that performs, hooks, or grins its way to the ear. Register (0.45–0.72 energy, median ≤0.68, ≤−8 dB, ≤8 min) — **SCORED MODE since 2026-12-15** (listening trial, plans/trial-charter-20261215.md): these numbers are REPORTED by apply_plan.py/strict_check.py, never a veto; reach is a log prior with config floor 70,000 and a set-median target ≥150,000 (the ≥120k per-track prose floor is superseded — never BLOCK a plan for sub-120k reach). Discovery mode stays OFF: the critic still judges the world and the arc. Satori, Henry Saiz, Nils Hoffmann, Hraach, Super Flu, Monkey Safari, Recondite, Eulberg. Cleverness is not the register: indie-dance-adjacent, piano-led and ironic records read to him as "fancy" |
| Broken | electro and Detroit machine funk as **sad adrenaline** — Drexciya, Dopplereffekt, Model 500, Polar Inertia, Jeroen Search, Fadi Mohem, Robert Hood, Primal Code. **The push (Soheil, 2026-12-13):** music for when he is broken, lost, angry and needs a push of adrenaline to take it hard on himself — "make me go hard and give me a boost but in a sad way, not in a happy way". High energy, low valence: relentless drums and pressure, minor/cold/hollow colour, never a grin or a lift. **Register (SCORED MODE since 2026-12-15, plans/trial-charter-20261215.md):** band 0.55–0.97 energy, median ≤0.90, at most 2 above 0.92, ≤−8 dB, ≤0.50 valence with set median ≤0.35, ≥30k reach, ≤8 min — reported by the referees as scores, never a veto. Discovery mode stays OFF: the critic still judges the world. The 2026-11-16 quiet register (0.35–0.68, ≤−10 dB) is superseded: it capped the lane's own canon (Drexciya/Dopplereffekt measure 0.90–0.99) and built whisper sets at median 0.49–0.58; the world gate carries that complaint now. Designed path in the deck; the mechanical span sorter is a pool inspector only |
| Haze | dub techno and austere techno — Monolake, Rrose, Vril, Conforce, Dozzy, Batu, Basic Channel, Deepchord |
| Gilt | glossy Afterlife / Diynamic melodic techno — Bodzin, Monolink, Tale Of Us, Mind Against, Colyn, Konstantin Sibold. **Register (2026-12-13, Soheil: "the same rules are applied to the broken and gilt playlists"; SCORED MODE since 2026-12-15, plans/trial-charter-20261215.md):** band 0.60–0.90 energy, median ≤0.85, at most 2 records above 0.85, ≤−8 dB, ≤0.80 valence (the Peggy Gou anchor), reach floor 110,000 (d3 of measured canon; was 120,000), ≤9 min — reported by the referees as scores, never a veto. Discovery mode stays OFF: the critic still judges the world. Gilt had no register band and no loudness ceiling before today; delivered sets measured median 0.73–0.79 cresting to 0.95. The band is scoped to glossy melodic techno (high energy by design), not Deep's quiet-luxury numbers |
| Trip | night-drive dark pop, intimate and a little sinister, sung, with a beat — DA TI, Yellow House, Oscar and the Wolf, HÆLOS, Say Lou Lou, Sofia and the Antoinettes |

A record from another lane's world is wrong however well it scores, and borrowing one lane's spine into
another (Drexciya opening Deep) weakens both. Inside a lane, prefer its centre over its edge: an
off-centre bridge is legal in an electro lane only when the alternative is a broken arc, and the notes
say so when it happens.

## Design from the setup, not the genre (Soheil's frame)

His own statement of what the whole system is for: *"my ultimate way of life is to find and express myself
to myself through the ease music gives me and also develop a taste that perfectly analyzes the environment
and finds the proper music for that setup."* That reframes curation:

1. **A lane is a room, not a genre.** The spec is hour, light, activity and state. A genre label is a
   hypothesis about how to fill that room, never the goal — the same room can be filled by soul, dub or
   library cues, and the setup decides which one holds.
2. **Every brief carries the setup before the pool** — the hour it is played at, the light, what he is doing,
   what state he is in, plus one line naming what the room must *not* be ("not a drone; texture without
   pulse"). A designer that does not know the setup writes a genre survey.
3. **The play log is the environment sensor.** `tools/environment_profile.py` prints plays by local hour with
   dwell ratio (gap BEFORE the stamp ÷ length: ≤0.6 cut, 0.77–0.95 played through, >1.15 looped) and median
   lane position. Read the hour bucket, not the playlist name. Measured over 625 plays: only 73 were inside a
   lane — 88% of his listening comes from radio/autoplay — so free-form plays are the primary environment
   evidence, and a lane that cannot beat autoplay in its own hour is not earning its slot.
4. **A concept dies in an hour, not in a genre.** Before rewriting an identity, ask which setup it failed in
   and read that hour; the same concept can be right at 14:00 and wrong at 23:00. A lane rejected after two
   tracks in one hour is evidence about the hour, not about the music.
5. **Long dwell is not love.** Most out-of-lane listening is looped background while working, so a track he
   never skipped may simply never have been *heard*. Pair dwell with position and hour before calling a
   record proven.

## Make the designer unable to cross worlds

- **Pre-filter the pool to the world, and hand it as a TSV** — `bpm / energy / valence / loudness_db /
  pop / minutes / name / artists / id`. A designer given the whole mechanically legal pool and a
  paragraph of prose picks across worlds and passes every gate doing it; the same designer given the
  in-world shortlist produced a set that needed no repair. Filtering is a judgement, so make it yourself
  and say which worlds you excluded.
- **The lane note carries the exclusion list permanently** (`LANE_NOTE` in `tools/design_brief.py`).
  A mechanism gate cannot encode genre, so the brief is the only place the boundary can live.
- **Every brief says the same three things:** the pool file is the only legal source; the gates are
  binding, not advisory, even where the referee treats them as advisory; prove `OK` offline with
  `referee_local.py` and `plan_sweep.py` and never touch Spotify — the parent spends the metered calls.
- **Name the failure in the re-brief.** A designer told only "try again" repeats it; one told which picks
  were wrong and why does not.

## Feasibility arithmetic — do it before briefing

- Histogram the legal pool per 2-BPM window. A window holding fewer than `min_window_candidates` legal
  records is a wall: with a 2.5 BPM step cap nothing crosses it without an off-world bridge.
- Therefore a narrow band splits into **corridors**. Choose one by character, not by count — the dense
  end of a band can be another lane's world while the in-world material sits ten BPM higher. State the
  corridor in the brief and forbid the crossing.
- Headroom ≥2.5× slots. Below it, shorten the set and **lower `min_len` with a dated reason** in
  `tools/lanes.json` (copy it to `lanes.json.bak-<date>-<why>` first). Eight records where each earns its
  place beat ten with two fillers, and the knob change is what makes the short set legal for
  `plan_sweep.py` and the gate.
- **When the in-world material is exhausted, the answer is a harvest, not another design round.** Two
  rounds over the same pool return the same records in a different order.

## His own edits are the programme of record

- When he replaces a lane's contents himself, those records **are** the lane: hold them, and suspend full
  rotation for them alone — rotate everything else.
- Measure the anchors first (`tools/tf_fetch.py`, free) and read the play session around the edit:
  `plays` joins `tracks` on `plays.track_id = tracks.id`, last ~14 hours, lane membership read from the
  `lanes` table (`lane, track_id, position`). The few tracks he played in the minutes before the edit are
  the target vibe, and they outrank any genre word stored in the lane note.
- **Re-cut the lane's register to that measured sample**, keeping the superseded reading under a
  `_prior_reading_<date>` key so a one-word correction restores it. A register inherited from a previous
  identity excludes his own seeds' neighbours — one sample that redefined a lane ran 0.30–0.78 energy and
  −14.7 to −4.3 dB while the stored band stopped at 0.55 and −8 dB.
- Say the identity change in the reply, in one line, with the numbers. It is a decision he may reverse,
  not something to bury inside a plan.

## When he rejects a set the numbers liked

A re-cut can come back with every track played through, several looped and not one cut, and still be wrong —
dwell measures attention, not approval. A set played end to end is *entered*, never approved: his sentence
outranks the play log, and a lane is never reported as working on dwell alone.

- **Read the failure in the names, not the fields.** A rejected set can measure quieter, darker and
  longer-dwelled than the set he praised. When the numbers do not separate a rejection from an approval, say
  so plainly and change nothing numeric — a gate that did not discriminate before will not discriminate now;
  it only shrinks the pool and produces elimination picks.
- **The identity note is on trial, not just the records.** A register paragraph written by an agent from an
  earlier rejection ("with character", "more class") becomes the mandate the next designer follows, so a
  fresh rejection for character indicts that paragraph. Rewrite the identity text, the floor and the `avoid`
  list in the same pass; a designer handed the old note rebuilds the same failure with fresh ids.
- **Name the offending family in `avoid` by title**, not by artist: he often plays those records through
  once, so the verdict is on the register rather than the name — and the rejection has to live in the config
  or a later designer re-picks it.
- **Quality is his first priority, stated as such.** Between two records that fit the band, take the deeper
  groove and the plainer arrangement, never the cleverer idea; never pad a slot to reach the declared count.
- **Where the note lives:** `design_brief.py` reads `cfg.get('_brief')` from `tools/lanes.json` first and it
  wins outright over the hardcoded `LANE_NOTE`; a plain `brief` key is ignored. Keep both in step, mark the
  retired reading `SUPERSEDED <date>` with the reason instead of deleting it, and re-run `design_brief.py`
  afterwards — a brief generated before the edit still carries the old identity.
- **`design_brief.py` has no `--help`** (it raises `KeyError: '--help'` on `argv[1]`). Flags are `--to N`,
  `--lo`/`--hi`, `--label`, `--keep N`, `--blend` (the only way back to holds; a brief is a full rotation by
  default), `--out`, `--exclude a,b`, `--join-lo`/`--join-hi`; the file it writes is always
  `plans/<lane>-<label>-brief.md`, so read the path it prints rather than assuming `--out` took effect.

## The parent is the gate — discovery mode blocks nothing

- `plan_sweep.py` and `apply_plan.py --dry` print `WARN (discovery)` for a sub-floor pick, an over-cap
  length, a register shortfall, a loud master and an unmeasured record, then finish `OK … none blocking`.
  Only structural faults block (full-rotation live ids, duplicates, tempo steps, artist caps). So a plan can
  be applied with five unvetted records in it while every line the referee wrote reads like a failure: the
  referee is advisory by design, and the counts are the parent's job before the write.
- **Three counts and one maximum:** sub-floor picks ≤2, each backed by a like, a play or a name from a loved
  reference set in `taste.db` (a "worth the lower reach" clause is a taste claim, not evidence); records
  over the 8-minute cap ≤2; and the set's highest `energy` read against the sets he praised, because a peak
  record inside a quiet lane is exactly what a re-cut exists to remove. Print the plan's energy and valence
  medians beside the loved sets' in the delivery — a re-cut away from "too fancy" lands on "too soft"
  unless that comparison is made out loud.
- **A floor change is a `lanes.json` edit, not a brief sentence.** Back it up first
  (`lanes.json.bak-<date>-<why>`), raise `min_pop`, add the offending titles to `avoid`, then re-run
  `pool_audit.py` to confirm the pool still has headroom — the obscure end of a pool is where the clever
  records live, so a low floor manufactures the failure the identity note is trying to prevent.
- **One revision round, on the same child.** Send the rejection with `delegate_task action='continue'` to
  the finished designer, carrying the measured list and the named legal alternatives it did not use
  (`Artist — Title bpm / reach` from the pool). A fresh spawn pays a whole design round again and forgets
  why it picked what it picked; with a numeric list the second pass fixes all of it in one shot.
- **A third round means the pool, not the designer.** Two rejections for the same reason is the signal to
  harvest or widen the roster, never to ask a third time.
- Quote `apply_plan.py`'s `VERIFY -> N tracks, N/N playable` line in the reply; the `snapshot_id` alone does
  not show that the order landed.

## Where a vibe lane's material comes from

- `artist:"X"` search, **one call per artist**, ~5–10 usable candidates each — `tools/vibe_harvest.py
  --out lanes/<lane>_candidates.txt --limits 10 --keep-out <live ids> "Artist" ...`. A stranger's public
  playlist is not a usable discovery surface on this token (the items read answers 403), so budget the
  artist list, not the playlist list, and pick the artists from the anchors' own world.
- Then `tools/tf_fetch.py <ids.txt>` (free) for measured features, and drop the rows that come back empty
  rather than guessing at them.
- Trackify covers catalogue but not a brand-new single. For those, the 30-second Deezer preview is
  measurable locally: `ffmpeg -af ebur128=peak=true` for integrated loudness, and an onset-envelope
  autocorrelation over the decoded wav for a rough tempo. Enough to separate "slow and dark" from "loud
  pop"; not enough to sequence by, so sequence by feel and say so.
- Keep the exclusions in one place per lane: served registry, live ids of every lane, his avoids, and the
  world list above. A candidate that survives all four is the only kind worth a slot.
- When a brief explicitly bans **all previous lane service**, union the lane IDs from current and backed-up served registries and any matching playlist snapshots. A rest-window pool can include older tracks whose lane provenance was moved into `archive`; the current lane list alone can miss them. Check for alternate IDs of the same recording, and do not treat an unapplied draft as proof of service.
- Before keeping two anchors whose energy drop exceeds the cap, test for an eligible bridge at or between their **raw** tempos. Rounded BPM can hide an illegal reorder. If there is no path without a served edit or a bad fit, state which anchor you cut and the measured conflict.
- When the owner allows a reach exception for proven material, cite the exact liked or played title or the loved reference in the pick’s reason. Distinguish artist-level evidence from evidence for the selected recording; a subjective quality claim is not evidence.

## The referee has to agree with the lane (2026-11-29, Trip)

- `referee_local.py` gated the BPM band, the 2.5 BPM step and the window density on a lane that declares
  `allow_untempoed` — it rejected a legal feel-sequenced set with ten tempo breaches and one phantom band
  (60–130) the lane never declared. Fixed: `no_tempo = allow_untempoed or min_window_candidates == 0`
  silences exactly those three checks; count, dedupe, artist and register still bind. `plan_sweep.py` got
  the same guard and a `None`-tempo crash fix (a seed with no Trackify row used to kill the whole sweep).
- **`allowed_unmeasured`** (lanes.json): seed ids with no Trackify row — his own records, carried
  unmeasured, with loudness taken from the preview. A plan may include them and claim nothing else.
- **`rotation_exceptions`** (lanes.json): ids the owner put on the playlist himself between cycles. Full
  rotation still retires everything else; these pass the guard because his hand, not a designer's
  judgement, put them there.
- A full-rotation lane refuses any live id, so a seed-based re-cut needs the exception list before
  `apply_plan.py` will run at all — the failure reads `full rotation: N track(s) ... are live in the lane
  right now`.

## Evidence from the play log is not always his

- The account is shared sometimes. A genre that appears in one afternoon with no likes and no lane behind
  it is a guest until proven otherwise; the tell is a contiguous block inside an otherwise-familiar hour.
  Check `~/Music/spotify/guest_plays.json` before naming a thread, and add a window there the moment he
  says a session was not him — `environment_profile.py` drops those plays and nulls the dwell of the play
  that follows one.
- **A correction settles interpretation; it does not delete evidence.** Remove the claim, keep the records
  it rested on (likes, plays, dates outside the disputed window) and mark the old line contested: his word
  decides what it means, the evidence decides what to ask next. Deleting it outright leaves the next pass
  free to rediscover the same thread and report it back as news.
