# Taste profile — fresh read, 2026-11-11

Measured from `taste.db` (410 play events, 248 distinct tracks), `features_cache.json`
(3,386 tracks with tempo/energy/valence/reach), `lanes/_served.json` (609 lane ids + 830 archive)
and the seven `verdicts` rows. Everything below is a measurement unless it says "reading".

## The brief — what he is actually chasing

Everything measured below is a proxy for this. His words, verbatim:

> *"lemme restate what give me the chills usually, the music that gives me a premium feeling, a quiet
> luxury taste something that smells like money and has some sorrow seasoning, something that makes
> you rock hard and in full confidence but has also kills your ego a little to move forward toward
> higher levels, that is my way of life."*

Four things at once, and a track needs most of them to land:

| his phrase | what it means sonically | how curation uses it |
|---|---|---|
| **quiet luxury / smells like money** | restraint and expense in the production: space between elements, a low end that costs something, nothing cheap, no crowd-pleasing tricks, the confidence of not trying | prefer sparse arrangements, long intros and outros, dry precise drums, one idea carried with patience. Reject maximalism, risers, drop-telegraphs, novelty edits |
| **sorrow seasoning** | minor tonality, low valence, melodic lines that resolve downward or not at all, vocal *fragments* rather than toplines | valence low; melancholy as flavour not as subject — sad without being maudlin |
| **rock hard, full confidence** | a firm, unbothered low-end pulse; drive without aggression; 118–133 BPM is where this lives for him | steady propulsion, bass-forward, no wobble, no frantic hats, no screaming leads |
| **kills your ego a little** | hypnosis over hooks: repetition, slow unfolding, long-form structure — music that puts you in your place and lifts you at the same time | reject anything that flatters the listener with a hook. The best picks are the ones he has to submit to |

**What this brief rejects, explicitly:** bright pop toplines and diva vocals (his only two recorded
verdicts are both "strip-club vocal" — this brief is why), cheap build-and-drop EDM, maximalist
production, novelty/ironic edits, and anything that announces its own cleverness.

**What it explains:** why electro (Rother, The Hacker, Dopplereffekt) is his spine — cold, expensive,
precise, unimpressed — and why the melodic material that works is the tragic kind (RÜFÜS "On My
Knees", Rodriguez Jr., Colyn, Volen Sentir), not the joyful kind. It also explains the season: his
aesthetic already contains sorrow, and autumn turns that dial up.

**The honest limit:** none of the four axes are measurable from the data the toolkit holds. Tempo,
reach, energy and valence only *correlate* with them. So this is applied as rules and examples at
design time — every pick in a plan should be defensible against the four rows above — and never as a
score. When a pick and this brief disagree, the brief wins.

## 1 · Reach does not decide what he tries, but it decides what he returns to

| set | n | median reach |
|---|---|---|
| tracks served into lanes | 615 | 188,690 |
| tracks he actually played | 172 | 207,911 |
| tracks played **twice or more** | 97 | **262,036** |
| tracks played exactly once | 151 | **153,040** |

The band distribution of what he plays is nearly identical to what he is served (22% of plays are
under the 120k floor, 25% of the served material is). So reach is not a filter he applies when
trying something. It *is* a strong predictor of whether he comes back: repeats sit at 262k, one-offs
at 153k — a 1.7× gap.

Reading: the 120k floor is doing the right job (keeping the pool from filling with records nobody
returns to) but it is not a statement about his taste, and a sub-floor track is not automatically a
wrong pick. Nothing here justifies lowering it, and nothing here justifies raising it either.

## 2 · The mood he plays: dark and energetic

| quadrant (valence × energy) | plays |
|---|---|
| dark / energetic | 79 |
| bright / energetic | 53 |
| dark / calm | 33 |
| bright / calm | 14 |

Median energy 0.72, median valence 0.30 on played tracks — low valence, high energy, i.e. **tense
rather than sunny**. Melodic material qualifies when it is dark (Rodriguez Jr., Colyn, RÜFÜS's
"On My Knees"), not when it is sweet.

His own wider library measures very differently: **energy 0.41, valence 0.10** across 830 tracks,
against 0.73 / 0.32 for lane material. Whatever he saved before the lanes existed is markedly
calmer and darker than what he actually plays. Reading: the archive is a mood collection, the lanes
are a working set, and they should not be judged by the same standard.

## 3 · Where he actually lives: 118–133 BPM

| tempo band | distinct played tracks |
|---|---|
| 60s–70s | 6 |
| 100s | 1 |
| 110s | 22 |
| **120s** | **97** |
| 130s | 47 |
| 140s | 6 |

97 of 179 tempo-matched plays sit in the 120s, 47 in the 130s. The 140s are almost untouched (6) and
the 60–70s group is a rounding error (6). Room (139–140 BPM) drew 1 play in 4.4 days and Drift
(74 BPM) drew 2. The lanes designed at the extremes of his own taste graph are the ones that go
unplayed — either they are wrong lanes or they are right lanes on a rare occasion, and only more
data separates those two.

## 4 · Lane engagement, per day live (current contents, 4.4 days)

| lane | plays | per day | reads as |
|---|---|---|---|
| Broken | 15 | 3.40 | his most-used lane |
| Forge | 15 | 3.39 | equal, training works |
| Deep | 13 | 2.94 | core |
| Haze | 8 | 1.81 | core, lighter use |
| Sun | 6 | 1.36 | occasional |
| Drift | 2 | 0.45 | near-dead |
| Room | 1 | 0.23 | near-dead |
| Peak | 0 | 0.00 | situational, expected |

Caveat that matters: this counts plays of the *current* contents. A lane rebuilt yesterday has had
no chance to be played; Drift and Room were rebuilt at 15:00 on the 10th.

## 5 · The spine of his taste: electro and dark melodic house

Artists by plays / served:

- Anthony Rother **8 / 9**, The Hacker **6 / 10**, Miss Kittin **5 / 7**, Dopplereffekt 4 / —
- Rodriguez Jr. **5 / 5**, Nico Morano **5 / 5**, Mewhy **5 / 4**, WhoMadeWho **5 / 8**
- RÜFÜS DU SOL 4 / 7, Josh Wink 4 / —

A ratio near 1.0 means every track of theirs that was served got played. Electro (Rother, Hacker,
Kittin) and dark melodic/prog house (Rodriguez Jr., Nico Morano, WhoMadeWho) both behave like
canon. Two artists carry the lane on their own: Rother and the Hacker are the reason Broken and
Forge read as "his" lanes.

Most-played tracks (the real shortlist): Ascension — Marsh, Volen Sentir (7×), Never Let Go —
Baltra (6×), Lost In Mind (Volen Sentir Vision) 5×, Back Home — Anthony Rother 5×, 100 Miles —
Nico Morano 5×, On My Knees — RÜFÜS 5×, Destination Lost — Jan Blomqvist, Rodriguez Jr. 5×.

**39% of played tracks get a second play** (97 of 248). That repeat set, not the play set, is the
honest definition of what he likes.

## 6 · Dead weight on the rosters

Artists with 3+ tracks served into a lane and **zero plays**:

- **Room**: Rene Wise (6), Answer Code Request (4), Amotik (4), Dasha Rush (3), Karenn (3), Setaoc Mass (3)
- **Drift**: Bibio (5), Khotin (5), Susumu Yokota (3), Kali Malone (3), Alva Noto (3), Hiroshi Yoshimura (3)
- **Peak**: Kevin de Vries (5), Kollektiv Turmstrasse (5), Anfisa Letyago (4), GENESI (3)
- **Sun**: Red Axes (6), Peggy Gou (5), Curses (4), Zombies In Miami (3), Autarkic (3)
- **Haze**: Galcher Lustwerk (4), Loidis (4), Eris Drew (3), Tom VR (3), Octo Octa (3)
- **Broken**: Peverelist (5)

Read this against lane engagement before acting: in Room and Drift nothing gets played, so the list
is about the lane, not the artists. In Haze, Sun and Peak the lane is used, so a name with 4–6
served tracks and no plays is a real candidate for the roster to lose.

## 7 · His seven recorded verdicts

Five removals on 2026-11-02 with no reason recorded; two with reasons, both the same: **"strip-club
vocal"** (Cinthie — Just Us; Luuk Van Dijk, Kolter — Good 4 U). That is the only explicit dislike on
file, and it is about vocal delivery, not genre. It matches §2: sweet/bright vocals are the one
thing the model should treat as a hard negative.

## Seasonality — read this before acting on anything above

Soheil, verbatim: *"note that its this way cause of the way im feeling these days and also cause of
the season, every year around this time between october which is my birthday on 7th till the end of
fall which is december i usually feel like this."*

So this profile is a **late-autumn window, not a baseline**. It was measured 2–11 November, inside a
pattern he says repeats annually from his birthday (7 October) to the end of December.

What that invalidates:

- **Never prune a roster or retire a lane on this data.** Room (1 play in 4.4 days), Drift (2) and
  Peak (0) are the three lowest-energy-or-highest-energy lanes; a seasonal dip explains that as
  well as a design fault does. Trimming now would bake a mood into the system permanently.
- **Do not treat "dark/energetic, valence 0.30" as his fixed centre.** It is his autumn centre.
  The bright/calm quadrant (14 plays) is not evidence he dislikes brightness — it is a quadrant
  that autumn does not visit.
- **Do not conclude the archive (energy 0.41 / valence 0.10) is "old taste".** Some of it may be
  what he reaches for at another point in the year.

What it does not invalidate:

- The **repeat set** (97 tracks played 2×+) is real behaviour, gathered inside one window — still
  the best positive examples the toolkit has, as long as the comparison is within-season.
- The **electro spine** (Rother, The Hacker, Kittin) survives mood shifts better than the house
  material does: it was already his canon before this window began.
- The **position bias** and the **reach-predicts-return** finding are measurement properties, not
  moods.

The test: re-run this analysis in spring (April–May) and diff it against this file. Lanes that were
"dead" in November and alive in April were seasonal; lanes dead in both are design faults.

## What this changes in practice

1. **Do not use reach as a taste proxy** — use it as a return predictor. A sub-floor pick with a
   right-mood profile is not a mistake; a high-reach pick with bright vocals is.
2. **Weight the 120–133 BPM window** in every daily lane; treat 140+ and sub-80 as occasional
   registers, not fixed lanes, until the data says otherwise.
3. **Promote the repeat set** — the 97 tracks played twice are the best positive examples the
   toolkit has, and new candidates should be compared against them, not against the classics.
4. **Trim the rosters the engaged lanes never play** (Haze, Sun, Peak lists above).

## Caveats, stated plainly

- Plays exist only from 2026-11-02 onward: 410 events over 9 days, 248 distinct tracks. Small.
- Position bias is real and measured: the opener takes 2.7× its share of plays, and reconstructed
  sessions stopped at position 5 of 12.
- Release dates are missing for almost everything: only 7 of 248 played tracks have a
  `tracks.release` row, so the "old vs new" split stays unmeasured — it cannot be read from this data.
- "Dead weight" means "never played while in a lane", not "disliked".
