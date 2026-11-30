# Tempo coverage, harvest metadata, and per-lane referees

Measured on 2026-11-15 while rebuilding Haze, Trip, Drift and Classical. Read this before
diagnosing a "starved" pool: three of the four causes below look like a thin canon and are not.

## A harvest writes ids; metadata is a separate merge

`harvest.py` writes `lanes/<lane>_harvest.txt` and `lanes/<lane>_meta.json` (name, artists,
duration_ms straight from the search results). Nothing merges that metadata into
`features_cache.json`, and `tf_fetch.py` only fills ids trackify knows. With thin trackify
coverage, most of a fresh pool therefore reads as **nameless** to every audit and gate.

Haze 2026-11-15: 951 pool ids, 835 with no name, gate saw 10 legal records instead of 37.

Merge before auditing — metadata only, never invent tempo or reach:

```python
FEAT = json.load(open('features_cache.json'))
for tid, m in json.load(open('lanes/<lane>_meta.json')).items():
    if tid not in FEAT or not FEAT[tid].get('name'):
        FEAT[tid] = {'name': m.get('name'), 'artists': m.get('artists'),
                     'duration_ms': m.get('duration_ms'), 'source': 'harvest-meta'}
json.dump(FEAT, open('features_cache.json', 'w'))
```

## Trackify says "no" with a 200

For an id outside its DB, trackify returns HTTP 200, ~19.8 KB, a full `__NEXT_DATA__` block and
`pageProps.data: null`. No Cloudflare challenge, no error, no distinguishing body — so a fetch
pass looks like it is running when it is verifying nothing.

Measured: 0 verified out of 20 fresh lookups on a dub-techno/deep-house slice; the entire
116–134 BPM band held 29 tempo'd candidates for a 12-track lane. `pool_windows.py` computed an
honest maximum of ~6 tracks — which is the answer, not a bug.

Fallbacks that do **not** work: Beatport through `r.jina.ai` — `/search?q=` renders client-side,
so the markdown has no BPM rows. Web-snippet harvest is the only remaining route and costs one
search per track at a ~50% hit rate.

**What to do:** ship the honest length, state the coverage number, and offer enrichment as a
separate task. Never fill the missing slots from thin 2-BPM windows or from unmeasured records —
that is the failure mode the window rule exists to prevent.

## But check the floor before blaming coverage

A measured enrichment pass looks like the fix and usually is not. On Haze, 50 of 398 fresh ids came
back with a tempo (12.5%) and the legal count did not move by one: the records that were missing a
tempo were not the ones blocking the set. The reach floor was.

Measured over Haze's 38 roster-matched, in-band, tempoed records — reach deciles 22k / 30k / 37k /
47k / 54k / 88k / 108k / 155k / 209k. A 40k floor discards a third of that canon (Moomin, Federsen,
Convextion remixes), leaving 3 usable 2-BPM windows and a 6-track ceiling; at 25k the same pool
gives 5 windows and ~10 tracks. Run the counterfactual before commissioning more fetching:

```python
for lo, hi, floor in [(band_lo, band_hi, 40000), (band_lo, band_hi, 25000), (band_lo, band_hi, 0)]:
    ...  # legal count, usable windows, two-picks-per-window honest max
```

If lowering the floor opens windows, that is the fix and `_floor_note` in `lanes.json` should carry
the derivation. If it does not, the canon really is thin and the honest length stands. Band widening
is the third lever and the weakest: on Haze, 112-128 and 110-130 both left the legal count within
one record of the original band.

## Two lanes have their own referees

| lane | pool of record | referee | why |
|---|---|---|---|
| Trip | `lanes/trip_colombia_curated.json` (52 vetted works; `family` carries only `roots` / `contemporary`, not the six genre tags prose about this lane implies) | `tools/trip_colombia_apply.py` | one-per-artist, runtime cap, availability check, served-registry check, backup→empty→re-add |
| Classical | `tools/classical.json` (works + designated survivors) | `tools/classical_apply.py` | curated by work and recording: 12 works, 85–100 min, ≤2 per composer, ≤3 with voices, 4–8 carried over |

`apply_plan.py` will pass a plan those two referees then refuse. Any auto-generated brief must
carry the correct pool and applier in the brief itself, not only in the dispatch message — a
child reads the brief, not the chat.

`trip_colombia_apply.py` checks the served registry (`lanes/_served.json`: archive, never_again,
every lane's list) and refuses any id that has already been served, allowing only ids currently
live in the lane — a hold is not a repeat. It did not always: the first version checked the curated
pool alone, so a "refresh" could hand back a record the lane had already banned. Prove such a check
fires by injecting one pool id into `archive`, running `--dry`, and restoring the file.

`classical_apply.py` resolves legal ids by globbing `plans/classical-refresh-brief-*.md`, so every
brief ever written stays legal repertoire. Do not hard-code one dated filename; that silently
refuses the next cycle.

## Pools must be pickable, not merely plausible

`design_brief.py` built its table by substring roster match and never applied the lane's reach
floor, so it listed 45 Haze rows where the referee accepted 27, and computed the honest maximum
over the wrong set. Fixes, both now in place: match roster per artist token (the same rule the
from-pool builders need), filter scored picks by the lane's `min_pop`, and count two picks per
legal 2-BPM window when stating the honest maximum.

## Prove feasibility before drafting a strictly gated rotation

Filter the brief's IDs against the live IDs, served registry, unrounded cached metrics and `pool_windows.legal()` densities. Count the in-register survivors before sequencing. For a stronger bound, find the longest path in BPM order with edges that satisfy both tempo and energy seams, tracking the out-of-register allowance per path. If even this genre-blind upper bound misses the slot count, report the blocker rather than writing an apply-ready draft: discovery-mode `OK` is not proof that stricter rules in the request passed.

## Operational trap

`pkill -f <pattern>` matches the shell whose own argv contains the pattern. A background
`tf_fetch.py` was killed that way and the shell took SIGTERM with it. Kill by pid from the
background launch result and verify the pid is gone.

## The batch referee must find the plan you actually mean

`check_batch.py` resolves plans by filename. Two versions of that bit broken in one session:

- A glob that demanded the name **end** at the date silently dropped a re-designed
  `...-20261115b.json` and refereed the superseded plan sitting beside it — the batch passed a
  six-track Haze while a ten-track one was on disk. It now groups candidates by the plan's own
  `lane` field, takes the newest mtime per lane, and prints which files it ignored.
- The claim-file writer used a second, looser glob and rewrote `plans/_claimed_ids.json` from the
  old plan, so four applied ids looked unclaimed and the next designer was free to take them. It
  now claims from the same `routes` the run refereed.

Rule: one glob, one resolution, reused by every step of the same run — and always print which
file each lane resolved to whenever more than one could match.
