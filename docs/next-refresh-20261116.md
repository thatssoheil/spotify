# Refresh log — 2026-11-16

Broken refreshed; Deep held on measurement, with the widening armed to finish itself. The rulings
behind every parameter are in `decisions-20261116.md` (Opus) and `decision-deep-20261116.md` (Opus,
Deep's path).

## What landed

| lane | result | live | verified |
|---|---|---|---|
| Broken | 10 tracks, 61.1 min, 130.0 → 140.8 BPM, 8 artists, 0 unscored, valence ≤ 0.48 | 13:31 | read back position by position, 10/10 playable; the previous 12 are banned |

Broken's close is Drexciya *Aqua Worm Hole* (140.6) into Dopplereffekt *Time Modulation-Graviton
Pulse* (140.8); the peak is Pangaea *Still Flowing Water* at position 8 (118k, the pool's top reach).
The set opens on Radioactive Man rather than the highest-reach record, which is the placement rule
working.

## Deep — held at 15:05, shipped at 15:30

The first plan passed the referee and was rejected on craft: *Reach* (David O'Dowda) and *Mandjou*
(Salif Keita) carried named singers, which this lane's note bans by name whatever the valence, and the
shape was a 0.55–0.73 shelf over 61 minutes against a live set spanning 0.44–0.79 over 77.

The widening is what made a real set possible: the pool went **44 → 114 legal candidates**, and every
2-BPM window from 116 to 127 now holds 10 or more. The repaired plan shipped:

| | |
|---|---|
| tracks | 10, 68.9 min, 120.0 → 126.0 BPM, 8 lead artists |
| arc | 0.40 → 0.52 → 0.54 → 0.48 → 0.63 → 0.66 → 0.76 → **0.83** → 0.76 → 0.73 |
| register | 8 of 10 inside 0.44–0.79, median 0.64, nothing at 0.85+ |
| verified | read back position by position, 10/10 playable, order identical; the previous 11 banned, registry now 128 |

The close (Luna at 0.83, then 0.76, 0.73) is the placement rule doing its job: the peak sits at
position 8, so a session that ends there still reached it.

## Gate before Deep may be refreshed (all four, from the ruling)

1. a chain of ≥10 tracks and 60–80 min passing every rule, ≤2 unscored;
2. register: ≤1 record at 0.85+, ≥7 of 10 in 0.44–0.79, median energy ≤ 0.72;
3. runway: ≥10 more records in 0.44–0.79 across ≥4 windows after the chain is spent;
4. behaviour: `store.py sync` then `play_depth` on the live set — a working set is not a reason to
   refresh it.

## Tooling changed today

- `pool_windows.legal()` is **gate-aware**: `max_valence` is applied, so the window rule, the audit
  and the designer's honest maximum count only records that can ship.
- `design_brief.py` drops valence-failing records from its pool table (same defect).
- `apply_plan.py`: **≤2 unscored picks per plan**; the window rule now checks unscored picks too;
  `opener_lift_cap` (Broken 0.85 — the 1→2 move may lift, not straight to the peak); Deep register
  gates `max_high_energy` 1, `high_energy_above` 0.85, `max_energy_fall` 0.10,
  `no_compilation_mixes`. All three proven to fail on the rejected Deep attempt before being trusted
  (sawtooth caught at track 4, ABGT mix at track 9, four 0.85+ records at tracks 5/7/8/10).
- `environment_profile.py` dwell fixed: `played_at` marks the **end** of a play, so heard = (this
  stamp − previous stamp) ÷ this length. Full plays read 0.85–0.90; charging the gap *after* the
  stamp measures the next record (r=0.05 vs 0.38 over 605 pairs).
- `floor_deciles.py` (new) — the Haze floor method as a tool.
- Deep band **118–127**, Broken band **128–142**, Broken avoid += peverelist, special request,
  tim reaper, overmono; Deep avoid created (luuk van dijk, kolter, cloonee, festival collabs).

## Defects this cycle produced

- **`harvest.py` overwrites its own pool file when it aborts** after 4 consecutive connector
  failures: Deep's pool dropped 610 → 159 ids on the 429. Union from the pre-harvest copy *even when
  the harvest exits non-zero* — the `&&` in a chain will not run the union for you.
- **A stale `taste.db` lanes table makes `play_depth` read the previous set.** The 11-15 plans had
  been applied; `store.py sync` had run before the apply, not after. Sync after every apply.
- **`GET_PLAYLIST` items come back under `item`, not `track`,** in this connector's shape — a
  read-back that looks for `track` silently reports zero tracks.
- **Trackify's verification rate collapses under load** (20/162, then ~50/578 at 9%). Count
  verifications, never exit codes, and check whether the pass is worth finishing.

## Classical — cycled 2026-11-16

Curated by work and recording, not tempo: no band, no reach floor, no artist cap. Half the lane survives each
cycle and recordings rotate around the works.

| | |
|---|---|
| tracks | 12, 89.0 min |
| carried | 6 (Bach Aria, Gymnopédie, Cantus, Górecki II, Pavane, Lonely Angel) |
| rotated out | Couperin (0 plays, slot 3 — a skip, not an unreached tail), both Mahler Adagietto readings (1 and 2 plays, skipped in both), Purcell on cello (1), Morales (2), Spiegel im Spiegel (0, and it would have made a third Pärt) |
| new | Rameau's *Les tendres plaintes* in two readings back to back (Ólafsson, Jiwon Choi), Pärt *Nunc dimittis*, Byrd *Pavana Lachrymae*, Beethoven Op. 111 Arietta (17:10, the cycle's spine), Messiaen *Louange* as the landing |
| verified | read back, 12/12 in order, 12/12 playable; `classical.json` updated to cycle 2026-11-16 with 6 survivors |

The design idea this cycle: last cycle spent 20 minutes on one work twice (the two Adagiettos) and both were
skipped. This one makes the same comparison in 3½ minutes with two Rameau readings and then builds the set on
that idea — a theme, and what different readings do to it — from the Bach Aria to Beethoven's Arietta.

Two things recorded for the next cycle rather than fixed now: Lonely Angel has been unreached twice (rotate it
out if it stays at 0), and 6 of 12 slots are solo piano — deliberate, but next cycle trades one for orchestra
or voice. Both are now in `tools/classical.json` under `next_cycle_adds`, with the eight verified-but-unused
recordings listed by name.

## Trip — rebuilt quiet, 2026-11-16

He said, of the live set: *"i dont like the tracklist, too loud i asked for quiet luxury on all playlists, i
want quality and music smooth on the ear."* Measured, he was right: median energy 0.64, median master
−8.5 dB, four records at 0.70+ and an opening cumbia stomp at 0.98 / −4.8 dB, valence up to 0.96.

| | live set | new set |
|---|---|---|
| median energy | 0.64 | **0.40** |
| median loudness | −8.5 dB | **−11.4 dB** |
| records at 0.70+ energy | 4 | **0** |
| records louder than −10 dB | 6 | **0** |
| tracks / minutes | 12 / 47 | 12 / 44.5 |

```
 1 La Serpiente              La Muchacha          0.29  −11.7
 2 Deja                      Sidestepper          0.36  −10.4
 3 La Pluma                  Peregoyo             0.49  −10.1
 4 Merceditas                Los Visconti         0.36  −11.0
 5 NIÑXS ROTXS               Mabiland             0.44  −11.4
 6 The 5th Exotic            Quantic                 —   −16.3 LUFS (preview)
 7 El Testamento             Rafael Escalona      0.59  −10.2
 8 Los Adioses De Mi Vida    Oñate, Álvarez       0.38  −11.6
 9 No Te Pido Más            Helenita Vargas         —   −19.7 LUFS (preview)
10 El Preso No. 9            Alci Acosta             —   −17.0 LUFS (preview)
11 What if the dead dream    Agoria, Ela Minus    0.54  −12.5
12 Nevar                     El Búho, Didacte     0.40  −13.3
```

9 of 12 carry real trackify numbers and all 9 sit inside 0.15–0.60; 3 are preview-screened because trackify
cannot measure this repertoire at all (119 of 438 legal candidates, and a retry of the other 319 gained
exactly zero). The preview screen is calibrated against his own live set at r=0.74 with a −4.3 dB offset and
it caught its own counter-example — Bolero Falaz reads quiet on a 30 s preview and is a −6.4 dB master — so it
is a screen, never a certificate; the three picks it carries sit 2.0–5.4 dB under the cut.

Two referee defects fell out of this round, both fixed the same session:

- **`max_per_artist` was never read.** The check hardcoded "more than twice" and looked only at the first
  credited artist, so Trip — which declares `max_per_artist: 1` — had no cap at all. It now counts every
  credited name against the lane's own number. Proved with a deliberate second El Búho record:
  `PLAN REJECTED: artist "el búho" appears 2 times — the lane allows 1`.
- **The unscored-bridge rule rejected any lane without a reach floor.** With `min_pop: 0` every record is
  "unscored", so Trip could not be planned at all; the rule now applies only where a floor exists.

Also new: `tools/preview_loudness.py` (Deezer preview → ffmpeg ebur128, 0 Spotify calls, cached in
`.state/preview_loudness.json`), with `--calibrate` fitting the preview number against trackify's loudness so
the ceiling can be translated honestly.

## Deep + Broken, second refresh (same night)

He rejected both sets of 2026-11-16 ("didnt like the morning version"). The play data said something
different for each, and the difference mattered:

- **Deep** — he played slots 1-5 (two of them twice) and stopped dead at slot 6, which was Bedouin at
  −6.2 dB, a 2.6 dB jump, followed by 0.76 / 0.83 / 0.76 energy. The register was right where he listened
  and wrong where he stopped: the set climbed instead of settling. Four of the last five records got zero
  plays.
- **Broken** — every track exactly one play, no repeats, one slot at zero (Dopplereffekt at −4.8 dB). Not a
  sequencing failure: nothing earned a second listen. Five of ten were not electro at all (Vynehall,
  Pangaea ×2, Animistic Beliefs, Sansibar) and those were also the quiet half, so the quiet material was
  off-lane and the electro half closed brickwalled (0.99/−6.3, 0.90/−9.2, 0.91/−4.8).

Opus ruled new gates for both, no exemptions: **loudness ≤ −10 dB, energy 0.35–0.65 (Deep) / 0.35–0.68
(Broken), 8 of 10 in band, median ≤0.55 / 0.58, nothing at 0.70+ / 0.75+, energy fall ≤0.10 / ≤0.15**, and a
lane is only buildable with **twice its track count** inside its gates.

### Deep — live, 10 tracks, 64.7 min

```
 1 118 Walk Away          Bedouin            0.40  −13.1
 2 120 Around One         Petar Dundov       0.40  −12.9
 3 120 Second Sun         Böhmer, Hoffmann   0.41  −10.7
 4 120 Tarantism          YokoO, Retza       0.52  −12.8   (kept, he played it)
 5 120 Rave Flute         Henry Saiz         0.55  −10.6
 6 121 Pachamama          YokoO, Retza       0.48  −10.1   (kept, played twice)
 7 121 Kiczo              Recondite          0.57  −10.4
 8 122 At The End         Viken Arman        0.64  −13.3
 9 124 Lonely Raver       Viken Arman        0.56  −12.8
10 124 In Spite Of Everything  Schwarz, Wesseltoft  0.63  −15.7
```

Median energy 0.53 (was 0.64), median loudness −12.8 (was −9.8), steepest fall 0.08, and the tail *loses*
5.3 dB instead of climbing. It ends on the quietest master in the set. Open risk, recorded rather than
hidden: he stopped at a Bedouin record last time, and the opener is a Bedouin record — quieter (−13.1 dB) and
with no singer in the credit, but its instrumental status was never confirmed because web search was down.

### Broken — first attempt: pool could not carry 10 at this register

After the roster widening (The Other People Place, Shifted Phases, Arpanet, Transllusion, Elecktroids,
Model 500, Stasis, B12, As One, The Black Dog in; Pangaea, Pearson Sound, Joy Orbison, Skee Mask out) and 98
new records measured, the pool holds **26 legal candidates and the ≥4-per-window rule caps an honest set at
8**. `min_len` was lowered 10 → 8 with the reason in the lane file, because the alternative — a −9 dB ceiling
to keep ten slots — gives up the standing instruction. **The lane shrinks before the register loosens.**

### Defects that became checks

- `apply_plan.py`: a record with **no loudness value** used to pass as quiet (two such records were in the
  rejected Broken set). In a lane that declares a ceiling, an unmeasured record now fails outright, unless a
  preview measurement clears the calibrated −14.8 LUFS cut.
- `pool_windows.legal()` and `design_brief.py`: both now apply the loudness ceiling, so the pool count, the
  window rule, the honest maximum and the brief's candidate table all agree with the referee. Before this
  they disagreed by 3.5× (102 vs 28 on Deep).
- `design_brief.py`: **refuses** to emit a brief for a lane with fewer than 2× its track count inside its
  gates, instead of handing a designer a pool that invites scraping.
- `tools/gate_lint.py` (new): every lane must declare the quiet register or carry a signed `_exempt`, and
  must have 2× its track count inside its gates. It indicts **Haze and Drift**, which still have no ceiling —
  the same defect that let Deep and Broken ship rejected sets.
- `tools/widen_when_free.sh` (new, generic): probes the shared search quota and, the moment it is free, runs
  harvest → merge → tempo → popularity → recount in one pass. Built because the widening aborted twice on a
  429 mid-run, leaving the roster longer but the pool unmeasured.

### Broken — live, 10 tracks, 56.8 min, 127.0 → 138.5 BPM

The first 8-track design was **rejected by its own designer** — 6 of 8 electro, two edits of the same
Vynehall composition, and it said so rather than shipping. The fix was not taste, it was discovery:
`harvest.py` reads `artist:"name"` and takes the top ten, which is a catalogue's loud famous head — exactly
what the register gate refuses. `tools/artist_catalogue.py` walks albums and EPs instead and returned
**1,945 ids for 18 artists against the harvest's 98**, taking Broken from 26 to 52 legal candidates and its
honest maximum from 8 to ~14 tracks. `min_len` went back to 10.

```
 1 127.0 Starlight (Moritz Mix)          Model 500, Moritz von Oswald  0.49  −13.5
 2 127.6 Running From Love               The Other People Place        0.49  −13.9
 3 128.7 Mathematische Modelle           Der Zyklus                    0.36  −15.2
 4 130.7 Let Me Be Me                    The Other People Place        0.52  −11.8
 5 132.0 Nosine (2025 Rework)            James Shinra                  0.46  −21.5
 6 134.0 At the End of the World         James Shinra                  0.63  −12.6
 7 135.0 Zwoelf (Arpanet remix)          Arpanet, The Exaltics         0.58  −13.5
 8 136.0 Remote Transmitter              Japanese Telecom              0.44  −10.4
 9 137.7 Under Sea Disturbances          Drexciya                      0.55  −10.1
10 138.5 Mission to Ociya Syndor and Back Drexciya                     0.40  −15.6
```

Energy median 0.49 (live set 0.70), loudness median −13.5 dB (was −10.1), highest energy 0.63, 56.8 min, and
it closes cold at 0.40 instead of on a −4.8 dB brickwall. Nine of the ten are the Gerald Donald / James
Stinson family (Drexciya, Der Zyklus, Arpanet, Japanese Telecom, The Other People Place) — the quiet Detroit
lineage the lane is actually for, not dub techno borrowed from Haze.

**Open risk, stated in the plan rather than hidden:** no track was carried over (none of the live ten passed
the gate), five of the ten have no listening history with him, and Nosine sits ~10 dB below its neighbours.
Only his plays will settle it.
