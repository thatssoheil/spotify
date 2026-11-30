# Listening mode — new music daily, a record rests a month (2026-11-30)

Soheil, on deleting the two `kept` shells (`Velvet Hours` = Deep, `Cold Current` = Broken):

> "i got rid of the 2 spotify playlists that we agreed on me adding the fav tracks them and you finding
> my taste on it, i realized that i need new music everyday and not much of a fan of relistening to
> records i have already listened to unless a good while has passed on, like a month or so..."

## What it changes

1. **Demand is daily and forward-facing.** The unit he wants is "something I have not heard", not "the
   right set for this hour". A lane that is technically due while repeating familiar names is worse
   than no refresh, and a favourites list asks him to do the opposite of what he does.
2. **A record has a ~30-day rest, not a death sentence.** Enforced, not remembered: `tools/served.py`
   (`banned(cfg)`, `record(lane, ids)`, `repeat_days` default 30, per-lane override, `selftest`), fed by
   `lanes/_served.json` `dates`. `never_again` — records he personally cut — stays permanent, because a
   cut is a verdict and a serving is not. Pool effect measured 2026-11-30 with no API calls: Deep 26
   legal → 116, Broken starved at 5 → 40, Gilt 87, Haze 24 (thin), Trip still starved.
3. **Taste anchors moved back to behaviour.** Likes (12 new in the week to 11-29, the one signal he emits
   unasked), dwell ÷ length, and position. A play on an opener is the queue, not a preference.

## What it does not change

- Full rotation: the live set is never kept, so a record may return in a *later* cut, never the next one.
- Beat-matched sequencing, the reach floor, the register ceilings, the artist cap — none of these were
  about repeats.
- Cadence: one lane rebuilt a day is what keeps every set under a week old and every day supplied. The
  rest window is what makes that affordable in calls and in pool; it is not licence to rebuild all seven
  at once.

## Signs this rule has drifted

- A brief or a comment that says "never served" or "banned forever" without naming `repeat_days`.
- A tool rebuilding `archive ∪ every lane's list` by hand instead of calling `served.banned()`.
- Anything proposing a favourites/kept playlist again. If he wants one, he will say so; do not infer it.
