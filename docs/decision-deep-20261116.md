# Deep — refresh path ruling, 2026-11-16

Opus ruling. This decision is final for this cycle. I edited only this file. lanes.json, plans, tools
and playlists are unchanged.

## Ruling: (c) Hold Deep this cycle. Widen the roster in register first.

**The sentence for Soheil:**
> Deep was refreshed yesterday and it's your best-performing lane (31 full plays, sessions reaching #9).
> The pool left over can only replace it with a louder peak-time set or an 8-track, 44-minute stub
> that ends before your sessions do, and either swap would permanently ban the 11 records that work.
> So I'm keeping today's Deep and widening its roster, and the next Deep refresh is a real upgrade.

Broken ships today as planned. Deep's only change this cycle is to its pool, not its playlist.

## Why not (a): the honest 8 tracks / ~44 min

- The live set runs 77 min, and his longest Deep session ran 61 min. A 44-minute lane runs out mid-session.
  That leaves his library worse on the one measure Deep already passes.
- Shipping it bans all 11 working records permanently (they are in `_served`). It also spends the 8 best
  mid-energy records left in the pool. The next cycle would then start with only peak-time material.
- My ladder in `decisions-20261116.md` §C.3 allows shipping a set of ≥ 8. **I am overriding it here, on
  purpose.** That rule assumes the set being replaced is due for replacement. Deep's set is one day old and
  plays in full (dwell 0.77–0.90). §C.4's logic applies instead: do not trade working banned records for
  a shorter set.

## Why not (b): lower the floor and design 10

I measured it today. Method: an exhaustive chain search over scored, gate-passing candidates in 118–127,
under these rules:
- window rule (≥ 4 per window, ≤ 2 picks per window)
- energy rise ≤ 0.28, fall ≤ 0.10, at most one record at 0.85+
- the §B valence rules
- ≤ 2 picks per artist, and no artist twice in a row
- no "Mixed" compilations, no feat./vocal-led records

| floor | usable | longest in-register chain | minutes |
|---|---|---|---|
| 80,000 | 18 | 5 | 30 |
| 60,000 | 26 | 7 | 35 |
| 40,000 | 29 | 7 | 38 |
| 25,000 | 33 | 7 | 38 |

- Lowering the floor adds only 2 tracks, and it stops helping below 60k.
- The records it opens all land at 122–125: Volen Sentir *Moment of Peace*, Avangart Tabldot *I'll Take
  That Back*, Mat.Joe/Dosem *Nighthawk*, Lauer/Johannes Albert *Giro D'Italia*, Khen & Yotam Avni *Retro*,
  Yotam Avni *Hybrid Sounds*.
- The real shortage is in the opening windows, 118–121. Those hold 5 candidates each at every floor.
  The top of the band is 0.85+ material.
- The floor is the wrong lever this cycle. It moves later, together with the roster (step 4).
- My chains are 1–3 tracks shorter than the parent's 8, because I counted only scored records and used a
  stricter vocal filter. Even granting the 2 unscored bridges, no floor reaches 10.

## What the parent runs now

1. **Do not apply** `plans/deep-20261116.json` or the repair attempt. If either one claimed ids in
   `plans/_claimed_ids.json`, release them.
2. **Encode the register as a gate.** The referee passed a 4 × 0.85+ sawtooth, so the register needs its
   own check. Following the defect loop, add these Deep keys and checks to `apply_plan.py`:
   - `max_high_energy: 1` (count of records at energy ≥ 0.85)
   - `max_energy_fall: 0.10`
   - reject any `Mixed` / compilation-mix title
   - Prove each check fails on the rejected attempt before trusting it.
3. **Widen Deep's roster.** Add these names to `artists`. They cover the gap: organic and deep records at
   118–122, plus melodic progressive at 122–125, all minor-key and none festival-tier.
   - *Openers (118–122, organic and deep):* Bedouin, Viken Arman, YokoO, Hraach, Sainte Vie, Satori,
     Âme, Trikk, Henrik Schwarz
   - *Body (122–125, melodic progressive, the Guy Mantzur / Sudbeat school):* Guy J, Jeremy Olander,
     Nicolas Rada, Kamilo Sanclemente, Petar Dundov, Recondite, Fur Coat, Nils Hoffmann, Henry Saiz
   - *Keep out* (add to `avoid` if they leak in through collaborations): Monolink, Jan Blomqvist, Tale Of
     Us, Agents Of Time, Innellea, Stephan Bodzin, Fideles. They are vocal-led or Afterlife peak-time,
     the register Deep exists to avoid.
   - Then run `harvest.py` for Deep, `tf_fetch.py`, `popularity.py --ids-file` on everything new, and
     `store.py sync`.
4. **Re-derive the floor after the harvest, using the Haze method.**
   - Take the reach deciles of in-band, gate-passing, in-register records.
   - Set `min_pop` at the 3rd decile, rounded down to the nearest 5k.
   - Today's deciles are 20k / 30k / **55k** / 74k / 85k. The 80k floor currently cuts about 45% of
     in-register canon, the same pathology Haze had.
   - Record the result in `_floor_note` and back up lanes.json first.
   - Remove any added name whose gate-passing records come back mostly at ≥ 0.85 energy or ≥ 0.45 valence.

## Gate before any Deep refresh ships

All four must hold, measured with the chain search above (or the parent's equivalent) at the
re-derived floor:

1. **Length:** a chain of ≥ 10 tracks and 60–80 min that obeys every rule in the §(b) search, with
   ≤ 2 unscored picks.
2. **Register:** at most one record at ≥ 0.85 energy, at least 7 of 10 in 0.44–0.79 (the live set's
   range), and median energy ≤ 0.72.
3. **Runway:** after removing that chain, the pool still holds ≥ 10 gate-passing records in 0.44–0.79
   energy, across ≥ 4 legal windows. This keeps the following cycle from hitting the same wall.
4. **Behaviour:** `play_depth` (corrected dwell formula) on the live set, run after `store.py sync`.
   Refresh only once it shows a ready set. A set that is still working is not a reason to refresh it.

## What would change my mind

- **Live Deep stops working.** Sessions drop before #6, or ≥ 2 records read dwell ≤ 0.6 in the
  corrected formula. A shorter honest set then beats a dying one: ship (a), the 8 tracks, and note it.
- **Soheil says Deep feels stale** or he wants new Deep today regardless. That is an owner override:
  ship (a) with its length stated plainly, never the peak-time 10.
- **Unscored bridges close the gap.** If the parent's search, with up to 2 unscored bridges scored via
  `popularity.py`, finds a 10-track, ≥ 60-minute chain that meets gate items 1–2 at a floor ≥ 25k, ship
  it as (b) and record that floor.
