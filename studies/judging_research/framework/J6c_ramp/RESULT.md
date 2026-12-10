# J6c result: RAMP_SECONDS cannot be tested on CoCoPops; all four tests below power, and the readings are small (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (40bdb0e2) and code `run.py` (04f7a150), both pushed before any ramp was read against a rating; code tested only on
seeded noise. One run, of record: `result.json`, `table.md`.

## What was read

Research vector 69's ramp, word for word: a composite of each bar's highest sung pitch, sung onsets and rms (z within song); going back from the
event bar while each bar holds within 0.25 sd of the one before, to the earliest bar 0.5 sd or more below the event; the seconds between. Two
families: the first bar of every chorus (280 analysable), and every section peak (776). Groups: none, under 4 s, 4 to 10 s, over 10 s.
Outcome: within-song z of arousal at the bar and the next. Controls: the bar's own peak pitch, the tenth of the song, and section kind in PEAK.
K 4, alpha .0125.

## Came out

| test | predicted | came out (sd) | power | verdict |
|---|---|---|---|---|
| CHORUS_START, 4 to 10 s against none | + | +0.21, se .26 (18 against 23 bars, 15 songs) | .04 | reading only |
| CHORUS_START, over 10 s against none | + | −0.16, se .38 (7 against 13, 6 songs) | .03 | reading only |
| PEAK, 4 to 10 s against none | + | +0.03, se .10 (140 against 161, 61 songs) | .16 | reading only |
| PEAK, over 10 s against none | + | +0.05, se .17 (76 against 97, 41 songs) | .10 | reading only |

Readings: under 4 s against none, −0.03 (chorus) and −0.09 (peak). Over 10 s against 4 to 10 s, −0.36 (chorus) and +0.02 (peak). Seconds as a
number on ramped bars, about zero in both. Median ramp 2.6 s before a chorus and 3.9 s before a peak. The family kill (both medium and long at
or below zero) is not met in either family.

## What it means, and how firm

- **Not tested.** Most choruses on these records start without a ramp by this definition (156 of 280), and few ramp 4 s or more (39). A song
  holds both kinds too rarely for the within-song design to reach power. The section peaks have more events, but their readings are near zero.
- Nothing here supports building a 4 to 10 s ramp into a chorus or peak, and nothing kills it. It needs a corpus with many more rated
  choruses: PMEmo's 794 choruses carry ratings but no notes, so the composite could not be built there.

What it cannot say: 100 Billboard hits, four raters, seen songs; the rms term carries the recording as well as the writing. Data: CoCoPops
(CC BY-NC 4.0), read outside the repository.
