# Taste — movement since the 2026-11-12 profile

Read `taste-profile-20261111.md` for the brief and the nine-day measurement, then
`taste-profile-20261112.md` for the likes/classical shifts. This file records **what moved between
12 and 14 November**, measured 2026-11-14 16:30 local from `taste.db` (586 play events, 334 distinct
tracks, 40% of them returned to) and `features_cache.json` (5,525 rows).

The headline: the library was re-identified underneath him today — five lanes refreshed, two of them
given entirely new identities — so most of this file is about *design*, and only a little about
behaviour.

## 1 · Two lanes changed identity, not just contents

| lane | before | now |
|---|---|---|
| Haze | woozy indie-house, 114–131 (Galcher Lustwerk, Octo Octa, plus RÜFÜS DU SOL / Marsh / Bicep / Overmono) | **dub techno / dub house**, 116–134 — Basic Channel, Intrusion, Vainqueur, Deepchord, Substance, Monolake, Fluxion, Sandwell District, Interstellar Funk, Steffi |
| Drift | wallpaper ambient (Frahm, Arnalds, Rani, polite pads) | **noir** — Bohren & der Club of Gore, Kilimanjaro Darkjazz, Dale Cooper Quartet, Svarte Greiner, Deaf Center, over an ambient spine (AWVFTS, Mogard, Davachi, Hassell, Stars of the Lid) |

His words are what drove both: Haze was "not liking the vibe", Drift had 8 plays in ten days. The old
Haze roster was **half festival house**, and that is the most likely source of "cheap" — it is the same
register he called toxic-positive in Peak. The new roster removes every festival name outright.

Evidence so far: none. Both lanes went live mid-morning and neither has a play yet. Do not judge them
before a full session lands.

## 2 · Classical is the only lane that behaves like a record, and it just got rotated

It took 40 plays in its first 48 hours (four full runs) and he says he loves it. Today's cycle kept six
works and rotated six, and deliberately placed **Gould's 1981 and 1955 Goldberg Arias adjacent** so the
performer is the only variable. If the pairing works, that is a reusable device: same work, two
readings, back to back.

## 3 · Two Broken rejects, and the honest reading of them

He named **Installation (Pangaea)** and **Session 1 (Juan Atkins)** as not working. Measured against the
rest of the set:

| track | tempo | energy | valence | length | key | verdict |
|---|---|---|---|---|---|---|
| Installation | 132.0 | **0.94** | 0.39 | 3.7 min | **major** | a +0.41 energy cliff off a 0.53 predecessor, only major-key record in the lane, shortest track |
| Session 1 | 136.1 | 0.93 | **0.58** | 11.7 min | minor | the brightest record in the lane, 4 points above his toxic-positive line, and it lasts twelve minutes |

The behaviour agrees, but not as sharply as first reported: dwell ÷ length is **0.43** for Installation
and **0.55** for Session 1, while Dance of the Droids also sat at 0.45. So the log confirms "cut in
half", not "singled out". The verdict is real; the log does not independently rank these two above the
rest of the midsection.

**Method lesson that cost a round:** a stale poll looks exactly like abandonment. The first reading of
this session had five plays and then silence, and was read as "he stopped at Installation". He had not
stopped — he had switched to Classical and back, and the poll had simply not run. **Poll before
inferring anything from a gap.**

## 4 · What Broken's failure says about the gates, and what changed

Tempo continuity, artist caps and reach all passed a set that he cut in half twice. The referee was
checking the wrong dimensions. Two per-lane ceilings now exist:

- `max_valence` — the toxic-positive ceiling (Broken: 0.50).
- `max_energy_jump` — the brightness-cliff limit on upward moves (Broken: 0.30).

Re-run against today's Broken plan they flag exactly Installation and Session 1, plus Disco Rout's
0.38→0.73 lift at track 2 — which is probably legitimate, since an opener is supposed to lift. That
question is still open.

Same defect family as the reach floor: **a numeric gate that does not encode the aesthetic will pass
records that violate it.** Reach, tempo and artist caps were all satisfied by a set he disliked.

## 5 · The pools are the real constraint, not the taste

- **Haze:** 838 harvested ids, 342 in band, **8 above a 40k floor**, and the Deezer reach lookup scored
  **0 of 133** ids examined. Dub techno's canon has no rank data. A sorter given 838 ids still returns
  four artists. Hand-picking from roster knowledge is the only honest method here, and the lane now
  runs a 40k floor to stop the gate pretending otherwise.
- **Drift:** the noir canon has **no measurable BPM at all** (detectors read *Constant Fear* as 74 and
  *Embers* as 119.9), so the lane is exempt from beat-matching (`allow_untempoed`) and ordered by
  intent.
- **Broken:** 25 scored tracks at its 110k floor — roughly one honest candidate per tempo window, which
  is why it cannot be repaired by swapping two records.
- **Deep:** healthy (77 scored). **Trip:** healthy (71 scored).

## 6 · Deep is sampled, not finished

Today's Deep run (08:38–09:07) covered seven tracks with dwell ratios 0.47 / 1.26 / 1.29 / 0.55 / 0.77 /
0.53, then he left. That is the third session in a row that stops around two-thirds. **Slots 0–8 are
the lane; the last four are architecture.** Design Deep front-loaded and treat the close as optional.

Repeat canon is stable: median energy 0.72, median valence 0.34 among the 133 tracks he returns to.
Only 10% of those sit above 0.90 energy and 55% below 0.35 valence — which is precisely the corner
Session 1 fell outside.

## 7 · What this changes in practice

1. **Broken gets re-cut only after its roster widens.** A two-track swap is a cosmetic fix on a pool
   that cannot fill twelve slots honestly.
2. **Judge the new identities on behaviour, not on the first listen.** Haze and Drift have no data yet;
   the question is whether a *full* session happens, not whether the first track plays.
3. **Dwell ÷ length is the skip signal, play counts are not.** Ratio below ~0.5 means cut; above 1.0
   means repeated or looped.
4. **The Goldberg pairing is a device worth reusing** wherever the performer is the point.
5. **Never infer an ending from a poll gap.** Poll first, then read.

## Caveats

- Everything here sits inside the late-autumn mood he named (7 Oct → end Dec). Haze and Drift were
  re-identified on a November signal; the spring re-run is still the test for whether those registers
  were wrong or merely out of season.
- Haze's and Drift's new rosters have one afternoon of life. No verdict belongs in this file yet.
- Plays remain position-biased and lane-shaped: they measure the occasion, not the catalogue.
