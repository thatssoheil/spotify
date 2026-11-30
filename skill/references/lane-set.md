# The lane set, and how lanes are born and retired

The lane set is edited, not eternal. This file is the authority on **what exists now**, what each lane
is for, and how a lane is added or removed. Check it before every cycle: SKILL.md used to carry a
nine-lane table that was still describing four retired lanes weeks later.

## Current set

| Lane | Band (BPM) | Length | Occasion / brief |
|---|---|---|---|
| **Deep** | 118–131 | 10–12 | daily; warm rolling house. The flagship — the one he actually lives in, and the lane deliberately moving toward quiet luxury (drop the brightest, loudest third across a cycle; keep the sorrow; longer arrangements) |
| **Haze** | 100–132 | 12 | daily; woozy leftfield at headphone volume |
| **Broken** | 128–150 (per `lanes.json`) | 12 | electro — cold, expensive, precise; the lane where the money/quiet-luxury reading of the brief lands hardest |
| **Trip** | none (not beat-matched, `allow_untempoed`) · **no reach floor** | 12 | **Colombian, in Spanish, quiet luxury** (re-identified 2026-11-14): bolero, vallenato, bullerengue, gaita and the dub end of modern Bogotá — a room, not a genre survey. Sorrow as seasoning, no club remixes, no party anthems. `08045rJHF7CwPDhNm6AoKe` |
| **Drift** | 50–105 | 12 | ambient / downtempo, no drums to follow; unwinding in low light |
| **Classical** | none | 10–12 works | curated by work + recording; see below |
| **Gilt** | 120–130 declared; legal material lives 121–127 | 8 (test cut), extend to 12–14 on his word | born 2026-11-21: **high-confidence tech house and melodic techno that smells like money.** Poles are Peggy Gou and Adriatique; the body is the Afterlife / Diynamic / Innervisions orbit `Deep` deliberately excludes (Tale Of Us, Innellea, Colyn, Fideles, Agents Of Time, Undercatt, Mind Against, Konstantin Sibold, Stephan Bodzin, Trikk, Dixon). Afternoon into evening — measured 12:00–22:00 with peaks 14–15h and 20h. Reach floor 120k (median 393k, the highest in the set), valence ceiling 0.80 with at most one record above 0.72, energy path +0.25/−0.15, no radio edits. `338FfSywmKSb1FBov53ali` |

**Gilt was born 2026-11-21 from one sentence** — *"a new lane ... populated with luxury and high confidence
artists like peggy gou and adriatique, a playlist that presents techno house and smells like money"*. Three
things about its birth are worth keeping, because each cost a decision:

1. **Peggy Gou's canon has no verifiable tempo.** Trackify answers nothing for *Starry Night*, *It Makes You
   Forget (Itgehane)* and *I Go*, so the zero-data rule keeps all three out of a beat-matched lane; *Han Jan*
   (0.92) and *Find The Way* (0.96) are euphoric outliers above the ceiling. Her one legal in-band record is
   the *Where Do We Go* remix (126 BPM, valence 0.762, 595k) — which is why the ceiling is 0.80 and not the
   0.72 default, with a rule that permits exactly one record above 0.72 and never in the first two or last two
   slots. Widening the harvest for her labelmates (Gudu: Hiver, Mogwaa) is the honest way to give the lane
   more of her, not lowering the gate.
2. **The declared band was fiction at the top.** The first histogram put 32 and 34 candidates in the 122–123
   and 124–125 windows, 11 in 126–127, five in 128–129, and two and one above 130 — so 134 was a ceiling no
   designer could reach without elimination picks. The band is 120–130 and the close lands 126–128.
3. **The first plan failed the referee and the blind critic disagreed with the second one.** The rejection was
   an energy sawtooth (0.87 → 0.65 at slot 5, then a 0.18 fall into the closer); the repair closed on the peak
   instead of descending from it. The blind critic (haiku, different model family) then wanted Peggy's slot cut
   for being the only bright record in a dark set and called the lane "a well-ranked playlist, not money" —
   his own words for what makes it money are the ruling, and the anchor he named stays. Report such a verdict
   verbatim; do not quietly execute it and do not quietly bury it.

**Trip was re-identified in place on 2026-11-14** — same shell, same name, new music underneath: the
130–140 BPM psychedelic-techno training trip became Colombian, Spanish-language quiet luxury on his
instruction ("place a well organized set of spanish colombian themed songs that feel quiet luxury into
trip shell and get rid of trip current identity"). Four things had to move together, and the first one is
the one that gets forgotten: the lane in `lanes.json` (new roster, `allow_untempoed`, **no** reach floor —
this canon predates streaming and measures near-zero on Deezer rank, so a floor would select against the
repertoire), `LANE_NOTE['Trip']` in `design_brief.py` (it outranks the pool in any designer's reading),
the old roster archived in `lanes_retired.json` as *"Trip (training trip, 2026-11-12 → 2026-11-14)"* with
his reason quoted, and the sleeve — a warm oxblood field with three slack strings
(`tools/make_cover_trip_colombia.py`) instead of the cold rings. It is the first lane in the set that is
**not beat-matched**: order by feel, key colour and vocal weight, and the plan applier is
`tools/trip_colombia_apply.py` (the beat-matched referee in `apply_plan.py` demands a tempo per track).

**Trip was born broken the first time (2026-11-12).** The first attempt: it was given Forge's own shell id,
that playlist had been deleted, the id 404'd, nothing was ever written into it and `store.py sync` crashed on
the dead lane. He created a fresh shell himself, id `08045rJHF7CwPDhNm6AoKe`, and the lane was filled and
covered the same evening — 130→139 BPM, 80 min, twelve records, first design by Sonnet from the lane's own
pool (84 usable candidates). The lesson stands in the retiring procedure below: prove the shell exists before
pointing a lane at an old id.

**Signal is gone** — he deleted the playlist himself and judged it not worth the hassle. It had no
brief of its own (it was an audition bin), which is why the lane set no longer needs a wildcard row:
material with no home stays in the harvest pool and in `lanes/_served.json`, not in a playlist.

**His two training-day modes** (he states this directly): a low-energy day leans on **Deep**; a
high-energy day needs a record that carries mind and body — that is **Trip**, never a banger lane.

**The config is the truth, this table is a reading aid.** Bands, length and the reach floor are read
from `tools/lanes.json` per lane — `bpm`, `min_len`, `max_minutes`, `max_per_artist`, and `min_pop`
where a lane does not run at the 120,000 default. Check the config before briefing, because this
table has already drifted from it once (Broken was documented at 126–142 while the config said
128–150, which is exactly how a designer ends up with an impossible seam). The only lane below the default is
**Broken at 110,000** (set 2026-11-12): at 120,000 it held 32 in-band candidates — 2.7× its slots — and
banned the entire Radioactive Man catalogue, so the floor was shaved 8% to open the 138–145 stretch.
Haze, Deep and Drift keep 120,000; **Trip runs at 80,000** (live again since 2026-11-12), because its whole canon (Van Hoesen, Rrose,
Dozzy, Nobu, Efdemin, Basic Channel, Wata Igarashi, Etapp Kyle) measures 71k–111k and a higher floor
would select the functional records and exclude the genre.

## Retiring a lane

1. **Back up, then move the entry.** `cp tools/lanes.json backups/lanes.before-<change>.json`, then
   pop the lane out of `tools/lanes.json` and into `lanes_retired.json` with his own reason in a
   `_retired` field. **Never a `retired: true` flag inside `lanes.json`** — every tool iterates that
   file as a dict of lanes and would treat the flag key as a lane called `retired`.
2. **Save the roster, not just the name.** The retired entry carries its artist list so a future
   session can rebuild the lane without re-deriving its world.
3. **Empty the live playlist through the player** (see `web-player-rebuild.md`) and verify `rows == 0`.
   The tracks stay in `lanes/_served.json` — a retired lane's material is never re-served elsewhere.
4. **Reuse the shell — but prove the shell still exists.** A retired playlist becomes the next lane's
   home instead of leaving a graveyard, and that is exactly how Trip was born broken: Forge's shell had
   been deleted from the account, its id 404'd, and nothing said so. Before pointing a lane at an old id,
   read the playlist (`GET_PLAYLIST`) and confirm it is in `/me/playlists`; if it is gone, make a new shell
   in the player. A lane with a dead id takes down every tool that iterates `lanes.json`.

Retired so far, with the reasons that justified it — do not propose these back:

- **Sun** and **Peak** — "cheap and toxic-positive". Joy by construction and force without seasoning;
  both fight the brief rather than serving it.
- **Room** — he could not find a mood for it in a week of listening; functional techno at 139–140 was
  luxury's costume without luxury's restraint. Its intent was folded into Deep.
- **Forge** — given several chances, never sat with his heart or ears. Replaced by Trip.
- **Signal** — deleted from the account by him: "not worth the hassle". A lane he removes himself is
gone at Spotify level, so there is nothing to empty and no shell to reuse; confirm with a playlist
read (404) before trusting a memory of it, then move the entry to `lanes_retired.json`. Its loss costs
the toolkit one thing only: Signal was his own-picks reference, so the repeat set in the play log is
now the sole positive anchor.

**A quiet lane is still not a failed lane.** Zero plays measure the occasion, not the taste, and an
autumn zero is indistinguishable from a seasonal dip — see the seasonality rule in SKILL.md. Only the
lanes he names are retired.

## Onboarding him on a lane he has not heard

A new lane arrives empty and he has no reason to trust it yet. The briefing that works has six parts and
no menu:

1. **What it replaces and why it exists, in his own words.** Quote his sentence back ("a good trip in
mind and body") and name the lane it replaces and the failure that killed that one.
2. **The definition as a mechanism, not a genre label.** "130–140 hypnotic techno" is a label; "no drop
to wait for, no hook to sing, it puts you somewhere and does not let you out" is why the tracks sound
the way they do.
3. **The arc, with the deliberate risk named out loud.** Which track dips, which spikes, where the hole
is and why it is there. A risk he was told about is a design choice; the same risk discovered mid-listen
is a mistake.
4. **The one rule that differs from every other lane** (for Trip: the 80,000 reach floor and what it
buys), and the cost of it stated plainly.
5. **How it behaves from here** — every track changes each cycle, the world of artists does not.
6. **How to judge it, in two options he can answer in three words**: it needed more pressure, or it
needed more strange. Plus what the toolkit will watch (drop-out before track five = arc too patient;
the same track played three times = the trip working).

Then stop and wait for the go. Explaining a lane is not permission to apply it.

## The Classical lane — a different kind of lane

- **It lives outside the pipeline**: `tools/classical.json` (works, performers, ids, cycle rule),
  never in `lanes.json`. The electronic gates are all wrong for it — no tempo band, no reach floor
  (a canonical 1955 recording has a tiny play count), no artist cap (the composer is the constant, the
  performer is the variable), and the harvest/design/referee toolchain would only fight it.
- **Curated by work and recommended recording, never harvested.** Composer↔performer metadata on
  Spotify is unreliable (search returns "Johann Debussy" and guitar transcriptions of the Goldberg
  Aria), so each entry is a specific recording chosen for the brief: restraint, sorrow as seasoning,
  hypnosis over hooks. Read the top rows, not the first row.
- **The recording is the choice.** Gould's 1981 Goldberg over 1955, Dawn Upshaw's Górecki, Emerson's
  Shostakovich — the same notes under a different performer produce the opposite effect. Where a
  second recording of a work already in the lane exists, adding it is the fastest way to teach him
  what a performer does.
- **Churn exception (his decision):** a cycle keeps about half and rotates about half. Classical
  novelty is the recording, not the work, and quiet luxury here means living with a piece.
- **Build it as one programme, ordered to be played end to end.** A descent followed by a release —
  quiet piano, then stillness, then grief, then two minutes of violence, then consolation — not a
  shuffled pile of pretty pieces. State the arc when you deliver it.
- **He is new to this repertoire**: name what a work is doing and why it sits where it does, one line
  each. He asked to be led here, not quizzed.
