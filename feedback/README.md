# feedback/

Two records, both written by `tools/lane_verdicts.py` before a rotation builds.

## `lane-verdicts.jsonl` — one row per lane per scan

The full ledger: the delivered and live ids, then every channel he used, each with its weight, its
scope and the measurement behind it.

| channel | weight | scope | what it says |
|---|---|---|---|
| cut | −1.0, permanent | the lane | does not belong here |
| add | +1.0 | the lane | an id we never delivered — the lane missed this |
| like | +1.0 | his taste | the record worked for him, not necessarily the lane |
| reorder | ±0.5 / ±0.25 | the lane | he changed the arc; earlier is positive |
| play | −0.6 … +0.75 | the lane | dwell band × position |

Plus `leads` (likes outside every set — discovery direction), `flags` (a like on a record he
previously cut is a `rescue`, for his confirmation) and `summary` (counts, kept median energy, lane
score). `design_brief.py` prints the newest row for a lane under *"What he did to the last set"*.

```json
{"at": "2026-12-09T08:00:05", "lane": "Deep",
 "delivered": {"date": "2026-12-08", "n": 10, "ids": ["..."]},
 "live": {"n": 10, "ids": ["..."]},
 "verdicts": [
   {"id": "...", "kind": "cut", "weight": -1.0, "scope": "lane", "why": "...",
    "evidence": {"pos": 1, "n": 10, "bpm": 120.0, "E": 0.49, "dwell_median": 0.31, "dwell_band": "cut"}},
   {"id": "...", "kind": "add", "weight": 1.0, "scope": "lane", "evidence": {"pos": 4, "E": 0.42}},
   {"id": "...", "kind": "like", "weight": 1.0, "scope": "taste", "evidence": {"added": "2026-12-09"}},
   {"id": "...", "kind": "reorder", "weight": 0.5, "scope": "lane",
    "evidence": {"from": 6, "to": 3, "delta": -3, "seam_break": false}}
 ], "leads": [], "flags": [], "summary": {"cuts": 1, "adds": 1, "lane_score": 1.5}}
```

## `removals.jsonl` — the cut record

One JSON object per record Soheil took out of a playlist he was given. The same scan writes it,
diffs each lane's live playlist against the set the last rotation delivered, and records the
missing ids here while also making them permanent in `lanes/_served.json → never_again` and
`taste.db → verdicts`. Each object carries the whole measured context of the cut, so a pattern can
be read across weeks after the set it came from has been replaced:

```json
{"at": "...", "lane": "Deep", "reason": "...",
 "track": {"id": "...", "name": "...", "artists": "...", "pos": 10, "n": 10, "bpm": 127.0,
           "E": 0.97, "V": 0.43, "pop": 210000, "min": 2.6, "plays_since": 0,
           "is_remix": false, "where": "closer", "E_vs_set": 0.26, "bpm_vs_set": 1.0}}
```

Protocol, weights, refusals and the rescue rule: `skill/references/feedback-language.md`.
