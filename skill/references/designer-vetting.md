# Vetting a designer's plan before it ships

The parent designs nothing and approves nothing by glance: a delegated designer returns a plan file and
the parent judges it. This is what the judgement consists of, in the order it is done.

## 1. Read the credit line before the numbers

Every wrong pick this workflow has produced looked fine in the metric columns. The failures live in who
made the record and which rendering of it was offered:

- **A cover dressed as a club record** — an orchestral or "Ibiza classics" re-recording of a track
  scores low valence and plausible energy and is still a compilation advert. If the credit line names
  an orchestra, a heritage ensemble, or a TV-radio presenter, the record is out.
- **A festival-EDM brand in a connoisseur lane** — a remix keeps the metrics of the remixer and the
  branding of the original. A big-room/festival name on the sleeve makes the record a festival pick no
  matter how restrained the remix is, and the lane was built to not be that.
- **A radio edit or a continuous-mix version** — a rendering problem, not a taste call. Source the
  original (or the explicit `- Original Mix`) instead; never accept the edit because it is the version
  the search returned.
- **A credit stack of four or more artists** — a compilation-style single. It reads as a playlist
  filler and belongs to nobody's crate.
- **Another lane's signature artist** — discovery mode opens the pool, not the lane identities. Keep a
  per-lane veto list and honour it even when the artist is the best-looking candidate on the board.

Judge the name, the version, and the credits as one thing. The numbers cannot see any of this.

## 1b. The right record from the wrong world — filter the pool, not the plan

A tempo band, a register window and a loudness ceiling describe a lane's *arithmetic*; they say nothing
about whose world the records come from. Four records from three neighbouring lanes passed every gate in
one round and every one was a refusal at review, because "character" is not a measurable field and no
threshold admits it or refuses it.

- **Hand the designer a whitelist, not a funnel.** Build `plans/<lane>-<date>-legal.tsv` yourself: the
  lane's gates *plus* a name-level pass over the worlds the neighbouring lanes own. State in the brief
  that nothing outside that file is legal. A designer given every gate-legal candidate and "pick ten"
  researches the field and crosses lanes; given only the records that belong to the lane it composes the
  set instead.
- **Name the ownership in `LANE_NOTE`.** Write which world each neighbouring lane owns — dry Detroit
  machine funk, dub techno, glossy Afterlife/Diynamic melodic techno — as a sentence the next brief
  carries, and say what this lane *is* in the same breath (organic/melodic/afro house with a human
  element). A note that says only "more character" invites the designer to supply its own reading.
- **Measure the veto against the last set he praised, not against the gates.** Read the finished plan as
  names in position order beside the set he called good: if the praised set could be mistaken for it,
  the plan is inside the register; if the plan reads like a different lane's crate, the metrics are
  irrelevant. The negative space — techno in a house lane, a festival brand, a cover — is only visible
  with the two lists side by side.
- **A swapped pick beats a re-briefed round.** With a whitelist in hand the parent replaces the two or
  three cross-world picks itself and re-validates; the full re-brief is for when the *frame* is wrong
  (a pool that admits every world), not when two picks are.

## 2. Then the numbers, as a shape rather than a score

The gates are advisory (discovery mode); what still matters is whether the set reads as one arc.

- Walk the tempo and energy columns as a curve. A step is fine anywhere the *feel* justifies it; a
  step that lands on a seam he will hear — a 9 BPM drop into a closer, a hard cut between two moods
  with nothing between them — is a defect even when the sweep warns and ships.
- **Never fill a slot to hit a track count.** If the honest set is nine, ship nine and say why the tenth
  was refused. Padding to the target with a record that breaks the shape is the one thing a reviewer
  reliably catches.
- **A thin pool is a corridor question, not a design request.** When a designer returns "no N-track set
  exists", treat that as a measurement claim and re-count before accepting it: print the fully legal
  candidates per 2-BPM window (or per mood band) and read where the material actually sits. Then take one
  of two honest outcomes — build inside the corridor that exists (a dense 134–140 stretch carried eight
  tracks where the declared 126–142 band carried no connected run, so the set gets narrower, not wider),
  or lower the lane's `min_len` with a dated note naming the count that forced it. Bridging the gap with a
  record from another world is the failure: the set passes every gate and belongs to somebody else's lane.
- Check the parent-level invariants the designer cannot see: artist credits against the cap, one record
  per lane, nothing from the version currently live.

## 3. The slot order belongs to the designer

When you replace a record, re-place the set by the designer's intent — do not re-sort by BPM to
"tidy" it. A deliberate dip (a slower record placed on purpose so a bass line or a spoken phrase has
room) reads as a sorting error to a naive sort and disappears when you re-sort, taking the reason for
its placement with it. Only re-order when the order itself is the fault, and say what you moved.

## 4. Order of verification

0. The child proves it offline first — `referee_local.py <plan>` (and `plan_sweep.py`) judge against
   local caches and `taste.db` with no API call. Only the parent's `apply_plan.py` reads the playlist, so
   a rejected draft costs zero of the day's calls.
1. `plan_sweep.py <plan>` — every fault in one pass, warnings included. It is a referee, not the
   authority: `apply_plan.py` stops at the first failure, which is why the sweep exists.
2. `apply_plan.py <plan> --dry` — the authority on what Spotify will accept. A sweep-clean plan that
   the applier refuses means the sweep is missing a gate: add it to the sweep, never waive it in the
   applier.
3. `apply_plan.py <plan>` — then read the playlist back from the database and compare against the plan
   you wrote, not against the plan you meant to write.

**None of these verdicts is a quality statement.** A discovery-mode `OK` says the ids, counts and
registry are legal; it never says the set is the lane. The parent's name-level read (§1) is what decides
that, and the strict gate is what makes it a refusal list rather than advice.

**Check the check before you check the plan.** A referee can enforce a rule the lane never declared:
`referee_local.py` applied a 60–130 BPM band and the 2.5 BPM step to a lane carrying `allow_untempoed`,
rejected a legal feel-sequenced set with ten phantom breaches, and `plan_sweep.py` then died formatting
the one record with no measured tempo. The lane config is the authority on which gates exist —
`allow_untempoed` / `min_window_candidates: 0` waive band, step and window density, `min_pop: 0` waives
reach — so fix the tool (one `no_tempo` branch, `None`-safe formatting) instead of reshaping the plan to
satisfy a gate the lane waived. Missing gates get added to the sweep; invented gates get removed from it.
The same eye applies at the write: `apply_plan.py` refuses any plan that keeps a live id under full
rotation, so a re-cut built around the owner's own seeds needs those ids named as `rotation_exceptions`
before the write will run at all.

## 5. Fix the brief generator, not the child

When a designer refuses or returns a plan with numbers that contradict the brief — rounded tempo, a
stale duration, a blank reach figure — the tool is at fault. A designer that stops on unmeasurable data
is doing its job; widen the brief (raw two-decimal columns, the missing measurement, the rule restated
in the brief's own words) and re-dispatch. Patching the child's output by hand hides the fault for
next time.

## 6. Check the skill directory after a delegated round

A designer told to "write the plan and verify it" may also write into the skill: a new reference file,
a one-line pointer in `SKILL.md`. Sometimes the note is useful; often it states the *task constraint* it
was given ("do not consult any other dataset, do not run the executor") as if it were the workflow, and
the next session reads that as policy.

After a design round, list what changed in the skill directory, fold the generalisable half into an
existing reference, and delete the rest. A child may extend this skill; it may not decide what the
parent's procedure is.
