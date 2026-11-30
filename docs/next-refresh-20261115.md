# Tomorrow's refresh — 2026-11-15

Standing note from 2026-11-14. Read `taste-profile-20261114.md` first; it carries the evidence behind
each item. Nothing here has been applied — today's instruction was explicitly *no change today*.

## 1 · Pre-flight (before designing anything)

```bash
cd ~/.hermes/spotify
python3 tools/poll_plays.py            # a stale poll reads as abandonment — always poll first
python3 tools/quota_probe.py           # 3 consecutive successes required
python3 tools/pool_audit.py            # per-lane scored/usable counts at each lane's own floor
```

Judge the new lanes on **dwell ÷ length**, not play counts: below ~0.5 means he cut it, above 1.0 means
repeated or looped, and an opener's single play means nothing.

## 2 · Broken — re-cut, but the roster has to widen first

This is the day's real work item. Broken passed every gate with a set he cut in half twice
(Installation, Session 1), and its pool holds 25 scored tracks at the 110k floor — about one honest
candidate per tempo window. A two-track swap would be cosmetic.

1. Widen the roster in `tools/lanes.json` with electro that actually measures in-band: Client_03,
   The Hacker, Dopplereffekt, Infiniti, DJ Stingray 313, Silicon Scally, Morphology, Plant43, ERP,
   Versalife, Animistic Beliefs, Cignol, James Shinra, Radioactive Man (note: his catalogue measures
   90–106k, so he only appears if the floor allows it).
2. Harvest → `tf_fetch.py` → `popularity.py --ids-file`, then re-audit. Do not design off an
   unenriched harvest; 838 ids looked rich and behaved starved on Haze.
3. Design 12 tracks with the new ceilings live: `max_valence` 0.50, `max_energy_jump` 0.30.
4. **Open question for Soheil:** should the energy-jump gate apply from track 2 (i.e. exempt the
   opener) or from track 3? Default if unanswered: exempt track 2 only.

## 3 · Deep — keep the register, front-load it

Three consecutive sessions have stopped around two-thirds (today: seven tracks, 08:38–09:07, then he
left). Slots 0–8 are the lane; the last four are architecture. No gate change yet — but if the next
session drops before track 6, add `max_valence` 0.55 for Deep, since the two brightest records in
today's set (O'Neal, Dark Water, both 0.63) sit exactly where he stops.

## 4 · Haze and Drift — first verdict, one day old

Both went live mid-afternoon and have zero plays. Tomorrow's question is not "does track 1 play" but
**did a full session happen**.

- Haze (dub techno, 114 min): if he cuts inside the first three tracks, the diagnosis is right and the
  register is too foggy — move to **dub house** (more pulse, less fog: Levon Vincent, DJ Sprinkles,
  Rick Wade, Fred P, Lawrence) rather than reverting to the old roster.
- Drift (noir, 102 min): no data will be meaningful unless he plays it at night. If it stays at zero for
  another week, that is the season, not the lane — do not retire it on autumn silence.

## 5 · Classical — next rotation, and the device to reuse

Six keep / six rotate. Rotated out last time: Gymnopédie, Pavane, Silvestrov Bagatelle, *Salvation Is
Created*, the Lechner Sarabande, *Palais de Mari*. Candidates for the new six, by register: a Baroque
work (Bach cello suite movement other than the Prélude), Mompou *Música callada* I (Volodos) to pair
with the Henck already in, a late Feldman, a Russian sacred piece, a second Górecki or Vasks, and a
**second recording of something already in the lane** — the Goldberg 1981/1955 pairing is the device
worth repeating wherever the performer is the point.

Check first whether he has edited the playlist himself again: read the live playlist, not the plan file.
He added Tavener, Mompou IV, Chesnokov *Salvation*, Lechner and Feldman between cycles, and those
additions are the best guide to what he actually wants in there.

## 6 · Trip — first verdict is due

Its 12 tracks have been live since before today and nobody has measured the response. Read dwell per
track before designing the next cycle; if the dub hole at *Lyot* (Basic Channel) is where he leaves,
that is the trough doing its job, not a fault.

## 7 · Covers — the two new identities have none

Haze and Drift are still wearing Spotify gradients. `tools/cover_art.py` renders in the same register as
Classical's twelve hairlines; Deep would take ink-and-copper, Trip something darker and more liquid,
Drift near-black with a single warm hairline. Off until asked.

## 8 · Housekeeping

- `tools/lanes.json` now carries per-lane `min_pop` (Trip 80k, Haze 40k, Broken 110k), `max_valence` and
  `max_energy_jump` (Broken), `allow_untempoed` (Drift), and raised time caps (Haze 120, Drift 105).
- `design_brief.py`'s `LANE_NOTE` for Haze, Drift and Deep was rewritten today. Any future identity
  change must edit that note in the same session, or the brief will argue for the retired identity.

## Batch 2026-11-15 (evening) — what landed

| lane | result | live | verified |
|---|---|---|---|
| Trip | 12 Colombian works, 47.1 min, 12 distinct artists, full refresh | 15:03 | read back position by position |
| Drift | 12 tracks, 71.1 → 81.6 BPM (feel-sequenced), tail median 335k vs head 231k | 15:08 | 12/12 playable |
| Classical | 12 works, 85 min, 5 survivors + 1 re-recording + 6 new; Mahler Adagietto heard twice (Abbado / Boulez) as the device | 15:12 | 12 tracks in order |
| Haze | 10 tracks, 116.0 → 126.6 BPM, 7 artists, 88.8 min (floor re-derived to 25k first) | 15:41 | order matched position by position |

**Haze is open on one decision.** Its harvest grew to 951 ids, but trackify verifies tempo for
only 29 of them, so the 116–134 band holds three legal 2-BPM windows and the window rule caps the
lane at ~6 tracks (124.3 → 126.6, 4 artists, 60.7 min). Applying it would replace twelve working
records with six **and** retire the twelve forever (the refresh bans whatever it removes) — on a
canon whose legal pool is 29. Held for Soheil's call: enrich tempo (web snippets, ~40 candidates,
~50% hit rate) and ship 10–12 later, or accept six.

Tooling changed today: `pool_windows.py` (new), `classical_brief.py` (new), `design_brief.py`
(end-first section, token roster match, floor-filtered pool, honest-maximum = two picks per legal
window), `apply_plan.py` (window + tail-reach rules), `classical_apply.py` (brief glob instead of
one dated file), `check_batch.py` (per-lane floors, no false artist cap on Classical).

### Haze, 15:41 — applied at ten, and the wall was the floor, not the tempo

The killed tempo pass had actually verified 50 of 398 ids (12.5%) and the pool now carries 130
tempoed ids out of 951 — but the legal count did not move, because the binding constraint is the
reach floor, not measurement. Measured over the 38 roster-matched, in-band, tempoed records: reach
deciles run 22k / 30k / 37k / 47k / 54k / 88k / 108k / 155k / 209k, so a 40k floor discards a third
of the canon (Moomin, Federsen, Convextion remixes).

`min_pop` for Haze is now **25,000** (`_floor_note` records the derivation, backup at
`tools/lanes.json.bak-20261115b`). Effect: 29 legal candidates / 3 usable windows → **36 legal /
5 usable windows (116-117, 118-119, 120-121, 124-125, 126-127), honest maximum ~10 tracks**.
A 10-track Haze is being designed; the 6-track cut stays on disk as
`plans/haze-refresh-20261115.json` and was never applied.
