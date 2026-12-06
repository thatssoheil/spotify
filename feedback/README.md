# feedback/

`removals.jsonl` — one JSON object per record Soheil took out of a playlist he was given.

The line is written by `tools/removal_scan.py`, which runs before every rotation (`bin/rotate.sh`),
diffs each lane's live playlist against the set the last rotation delivered, and records the
missing ids there while also making them permanent in `lanes/_served.json → never_again` and
`taste.db → verdicts`. Each object carries the whole measured context of the cut, so a pattern can
be read across weeks after the set it came from has been replaced:

```json
{"at": "...", "lane": "Deep", "reason": "...",
 "track": {"id": "...", "name": "...", "artists": "...", "pos": 10, "n": 10, "bpm": 127.0,
           "E": 0.97, "V": 0.43, "pop": 210000, "min": 2.6, "plays_since": 0,
           "is_remix": false, "where": "closer", "E_vs_set": 0.26, "bpm_vs_set": 1.0}}
```

Protocol and refusals: `skill/references/feedback-language.md`.
