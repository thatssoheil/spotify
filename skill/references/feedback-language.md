# Feedback language — a removal is a verdict

Soheil, 2026-12-06:

> *"Every time I don't find a track fit in the curated playlist, I remove it from the playlist and you
> should check and compare the version you are about to rotate with the one you delivered the previous
> day and try to understand why I don't find that track fit to that playlist. This way we can work
> toward a more unified experience … sometimes some tracks are really off."*

A removal is the strongest signal in this system. A play is ambiguous — he runs sets from the top, so
positions 1–2 collect plays whether he likes them or not. A **removal is explicit, unprompted, and
about one specific record.** Nothing else he does is that unambiguous, so nothing else deserves to be
read that literally.

## The rule

1. **A record that vanishes from a lane is a permanent cut, not a gap.** It goes into
   `lanes/_served.json → never_again` (which `build_lane.py` and `trip_colombia_apply.py` both refuse)
   and into `taste.db → verdicts` as `reject`, which `design_brief.py` prints under *"Tracks he
   rejected (never design near these)"*. It never returns, and the next set never gets designed as if
   it might.
2. **The evidence is measured, never guessed.** For each cut the digest carries: position in the
   delivered set, BPM, energy against the set median, valence against the lane ceiling, length against
   the rest, reach against the lane floor, whether the title is a remix/rework/edit, and how many
   times he played it after it went live. A reason that is not in that list is an assumption and gets
   labelled as one.
3. **A pattern needs at least two cuts.** One cut is a record; two cuts that share a property the kept
   records do not have are a direction. `removal_scan.py` prints only the shared properties it can
   measure (all cuts harder than every kept record, all cuts remixes, all in the back third, none
   played). Naming the *reason* is the agent's job, and it must name the measurement it rests on.
4. **Compare, then say what changed.** The daily report states what the new set does differently
   because of the feedback (median energy, span, remix share, length distribution), or says plainly
   that nothing changed. "Noted" is not an answer.

## The other channels (2026-12-08)

A removal was the only channel the scan read until 2026-12-08. `tools/lane_verdicts.py` now reads
four more from the same diff and writes one row per lane per day to `feedback/lane-verdicts.jsonl`:

| channel | weight | scope | what it is |
|---|---|---|---|
| cut | −1.0, permanent | the lane | he does not want it here |
| add | +1.0 | the lane | an id we never delivered — the clearest "the lane missed this" |
| like | +1.0 | his taste | a delivered id liked after delivery |
| reorder | ±0.5 / ±0.25 | the lane | rank inside the kept subset; earlier is positive |
| play | −0.6 … +0.75 | the lane | dwell band × position (an opener's play counts less) |

- **A like is not lane proof.** He keeps likes "onboard overall" and says they "doesn't necessarily
  all align together": a like says the record worked for him, not that the lane's register was
  right. It scores at taste scope, and a designer may use it as a lead — never as licence to copy
  the register.
- **A like outside every set is a lead too** (his words: "a track out of your rotation work is also
  a lead and should be considered"). The row lists it under `leads` with its date.
- **A reorder is measured by rank inside the kept subset.** Absolute positions also shift when he
  cuts a track above, and reading that as "moved earlier" would invent a verdict for every record
  below a cut.
- **A reorder that breaks a seam gets one weight.** The energy/tempo break is our design fault; it
  is recorded as `seam_break` evidence and fixed next set. Two weights would double-count one act.
- **A like on a record he cut is a `rescue` flag, not an un-ban.** `never_again` stays until he
  confirms; the report and the brief say so.

## What he saved (2026-12-12)

> *"another thing you should analyze everyday before the rotation is my liked songs; now my liked
> songs are a batch of songs from various genres and vibes, you need to find the newly added tracks,
> track their vibe and feel and if they match the playlist you are rotating, it should help you
> better understand my taste."*

His liked songs are his taste, not a verdict on a delivered set: he keeps likes "onboard overall"
and they "doesn't necessarily all align together". So the channel is **sorted, never scored into a
lane**. Two files carry it, both before the build:

| file | written by | what it is |
|---|---|---|
| `feedback/like-deltas.jsonl` | `refresh_likes.py` | the day's diff: what he saved, what he unliked |
| `feedback/like-leads.jsonl` | `tools/like_leads.py` | each new like measured against every rotation lane |

Before 2026-12-12 the diff was printed and thrown away in the same run that overwrote the snapshot,
so a run that died at the model call (as 2026-12-12's did) lost the only record of what he saved.

**How a new like is read.** Against each lane's *own delivered profile* — not a genre guess:
`strong` (in the lane's tempo band, within 0.10 energy of its median, under its declared valence
ceiling, over its reach floor, **and** the artist is on the roster or has played in the lane),
`near` (in band, energy within 0.15, valence under the ceiling), `weak` (in band, off on one of
those), `off-band` (outside the band with no provenance), `flagged` (his reject reason names the
artist — evidence, not a ban), `unmeasured` (no audio features: never guessed).

Three rules the numbers respect:

- **Provenance sharpens a lead; it never overrides a lane's gate.** Measured: Shed at 170 BPM on
  Broken's roster first read "strong" purely because the name was familiar.
- **An ungated lane needs provenance to read `near`.** A no-tempo lane (`allow_untempoed`, no
  declared ceiling) has no band to prove fit, so energy proximity alone is a coincidence — measured:
  Client_03 sat "near" Trip at +0.12 energy because both are on the quiet side.
- **A missing feature is fetched, not assumed.** `like_leads.py` fills up to 8 unknown ids a run
  from trackify.am (free, through the standing local proxy). That is not a Spotify call: 12 of the
  19 likes in the 2026-12-09 window had no features, and every one of them read as
  `unmeasured` until they were fetched.

**An unlike is a taste withdrawal, recorded with no weight.** It is weaker than a lane cut, which
stays the only permanent verdict, and it never reads as "this would have been wrong for the lane".

**Scope.** A lead that reads like a lane is direction for discovery — where his ear is going. It is
not proof the lane's register was right, and it does not authorise copying a register. That is why
`design_brief.py` prints it as *"Direction for discovery"* and `lane_verdicts.py` still carries the
like channel at taste scope only.

## Why it runs before the build

A full rotation replaces every track. After the build, a record he removed and a record the builder
replaced look identical — both are simply absent. `bin/rotate.sh` therefore refreshes the likes
snapshot (approved 2026-12-08; **not** 1 call — saved tracks page at 50, so 363 likes cost 8 calls,
measured 2026-12-12) and runs `tools/lane_verdicts.py --rotation` **first**, reads
each lane's live playlist (1 metered call per lane), diffs it against the delivered set, and writes
the verdicts before anything is rebuilt.

## Before designing a manual lane

The daily scan covers `tools/rotation.json` only. A lane he edits by hand (Gilt, Classical, Haze …)
gets the same treatment on demand, one call, before anyone designs against it:

```bash
python3 tools/removal_scan.py --lane Gilt     # record his cuts, print the evidence
python3 tools/removal_scan.py --lane Gilt --dry   # look without writing
```

## What is not a removal

The scan refuses to record a verdict when the evidence cannot carry one:

| case | what the scan does | why |
|---|---|---|
| the playlist reads empty | ignores the lane | an emptied lane is a write in progress, not a taste decision |
| more than 60% of the delivered ids are gone | reports, writes nothing | that is a replaced set (another tool, a rollback, a sync), not curation |
| the read fails or the budget is spent | says `not measured` | an unread lane is unknown, never "no cuts" |
| a track is unavailable on the account | appears as a cut | known edge — check the player before trusting a surprising cut |

## The record it leaves

- `lanes/_served.json → never_again[id]` — `"<artist> — <name> (removed from <Lane> by Soheil <date>;
  pos n/N, <bpm>, E=…)"`.
- `taste.db → verdicts` — `(id, lane, 'reject', <full evidence line>, <timestamp>)`.
- `feedback/removals.jsonl` — one JSON object per cut: the whole evidence dict plus the reason. This
  is the file to read when asking "is there a pattern across weeks", because it survives the set it
  came from.
- `feedback/lane-verdicts.jsonl` — one row per lane per scan: the delivered and live ids, every
  verdict with its weight, scope and measured evidence, the taste leads, the flags and the summary.
  `design_brief.py` prints its newest row under *"What he did to the last set"*. This is the ledger
  the next designer reads.

## What the agent may not do

- Invent a reason the digest does not support ("he probably found it too commercial") and write it
  into `verdicts` — the reason field is evidence, and a guess there poisons every later design.
- Re-serve a cut record, or design a lane as though a cut record were merely resting.
- Spend a second model on the feedback. This is a one-agent pass: read the digest, name the pattern,
  state the change. It is the job the daily rotation already runs on `deepseek-v4.1-flash` (opencode-go), all three seats.
- Skip the scan because the build already succeeded. The scan is the only thing that makes the next
  build better than this one.
