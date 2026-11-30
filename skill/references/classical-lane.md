# The Classical lane — curated by work and recording

Every other lane is built from tempo, reach and a pool of ids. Classical is not: no BPM band, no
reach floor, no artist cap. It is twelve tracks chosen by **work and recording**, and its charter is
that **half survives each cycle — recordings rotate around works**. He uses this lane to think and to
work, so the set is long-form, quiet and built on single ideas, not on a tempo arc.

Config: `tools/classical.json` (`lane`, `playlist_id`, `works[]` with work/composer/performer/id/
minutes, `survive_next_cycle[]`, `next_cycle_adds`, `cycle`, `last_refresh`). Tooling is its own:
`tools/classical_brief.py`, `tools/classical_apply.py`, and `tools/search_works.py`.

## Procedure for a cycle

1. **Poll plays, then read them per track.** `python3 tools/poll_plays.py`, then count plays for this
   lane's ids straight out of `taste.db` (`plays`, keyed by `track_id`, matched against
   `classical.json`'s `works[].id`). `play_depth.py` gives the session shape; this lane's sessions end
   around two-thirds of the way through an 85–90 minute set, which is what makes slot position mean
   as much as play count.
2. **Search the works the last cycle flagged**, not the whole repertoire. `next_cycle_adds` in
   `classical.json` names them. Run one search per work (title + composer, sometimes a performer) and
   write the results as JSON:

   ```
   {"Barber Adagio": [{"id": ..., "name": ..., "artists": ..., "album": ..., "dur": ms}, ...]}
   ```

   That shape is what `classical_brief.py --search <file>` reads. Eight results per query is enough;
   twelve queries is a cycle's worth of candidates (~96 recordings).
3. **Build the brief**: `python3 tools/classical_brief.py --search .tmp/classical_search_<stamp>.json
   --cycle <YYYY-MM-DD>` → `plans/classical-refresh-brief-<stamp>.md`. It carries the charter, the
   current twelve, the designated survivors, the verified candidate table and the end-first rule.
4. **Design in one round, by `opus`.** Recording choice is connoisseur judgement — which reading of a
   work, whether two readings of the same work belong next to each other — not implementation work.
   Give it: the brief, the previous cycle's plan as the JSON contract, the referee source
   (`classical_apply.py`) so it writes to what is enforced, and the measured play counts per track.
5. **Referee, then apply**: `python3 tools/classical_apply.py plans/classical-refresh-<stamp>.json
   --dry`, then without `--dry`. It validates, replaces the playlist, reads it back and rewrites
   `tools/classical.json` (works, survivors, cycle, last_refresh).
6. **Read back position by position** against the plan — `SPOTIFY_GET_PLAYLIST` nests tracks under
   `items.items[].track` or `.item`; a read that looks for `track` only can report zero tracks on a
   playlist that is fine.
7. **Write the hand-off for the next cycle** into `classical.json`'s `next_cycle_adds`: which works
   leave and why, which verified-but-unused recordings are already checked (by name, so the next
   session does not re-search them), and any structural imbalance to correct. Without this the next
   cycle starts from genre memory instead of measured evidence.

## Plan JSON shape

`lane`, `mode`, `playlist_id`, `cycle`, `total_minutes`, `tracks[]`, `survive_next_cycle[]`, `notes`.
Each track: `position`, `id`, `work`, `composer`, `performer`, `minutes` (`"3:04"`), `status`
(`survive` | `new`), `why`. The `why` earns its place only by saying what *this* recording does that
another reading of the same work does not.

## What the referee enforces

Exact count; unique ids; every id drawn from the brief's verified candidate table or the lane's current
contents; real runtimes (taken from the search data, never invented); at most two works per composer;
at most three choral tracks; total minutes in the lane's window (85–100); and the survivor/rotation
contract — the six in `survive_next_cycle` are the six that stay in the set.

## Reading play evidence without being fooled

He starts a lane at the top and stops when he has had enough, so the two failure modes are opposite
and look identical in a raw count:

- **A zero at the tail is unreached**, not a rejection — slots 11–12 of an 85-minute set rarely play.
  Keep the work (or rotate it for other reasons), but do not read the zero as dislike.
- **A zero or a single play in the middle is a skip**, and it is the strongest negative evidence in
  the file: if slots 3–7 have 0–2 plays while slots 8–10 have 5–6, sessions went *past* those records.
  Those rotate out, and a work with two skipped readings should not be re-scheduled without a third,
  different reading.
- **Compare clock positions, not just slot numbers**, when the set length changes: a record that
  starts at 47:05 in one cycle and 48:38 in the next is at the same reach, so play counts stay
  comparable.

## Pitfalls

- **Two readings of one work is a deliberate device, not an accident** — but it should cost minutes,
  not a fifth of the set. Two readings side by side in 3½ minutes is a comparison; twenty minutes of
  the same Adagietto in two readings is a set spent on one idea, and both readings get skipped.
- **The brief's starred recommendations are advisory.** The designer may and should override one when
  the play log contradicts it (a starred work whose two readings were both skipped) — say so in the
  report instead of silently following the shortlist.
- **Longest-work placement is not automatic.** The end-first rule governs, so a 17-minute movement
  with a loud variation belongs before the final four, not inside them.
- **Choral and voiced tracks have a cap for a reason**: Nunc dimittis, Górecki's soprano movement and
  a lament with a voice are three different sounds, and the lane stops being a thinking lane when
  voices stack.
- **Solo piano is the safe sound here** — it is the one texture he has never skipped — but it is also
  how the lane drifts into a piano recital. Watch the share and trade one slot for orchestra or voice
  when it passes half the set.
