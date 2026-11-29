# Research vector 59 (maintainer's H2 ask, 15:55): figures matched on the scale's ladder

29 November 2026. The maintainer's ask, verbatim: "can H2's figure matching read contour on the scale's ladder (moves in scale steps) beside exact semitones, so a figure restated at another degree counts as the same figure?" Yes. The script in vector 55 (`reports/research_vectors/code/idiom_gap.py`, research code, not engine code) now does both. Items are numbered RV59.k.

## What changed in the recipe

- With `--record <song.json>`, each note also gets a **ladder move**: the difference in scale-degree index between it and the previous note, on its section's own scale. The scales are read from the record's `spec.scale` and `spec.scale_by` (for song 32's seventh reading: F's scale, and D's for Verse 4, Refrain 3, the Coda and The Name line 3). A note off the scale is placed on the nearest degree below.
- **Figures** are now n-grams of 3 to 5 events matched either way: exact (semitones and duration class, as before) or on the ladder (scale steps and duration class). A figure restated a degree higher, whose semitones change (F A G A against D F E F), counts as one ladder figure.
- **Unchanged:** IC_short and IC_long and the gap, as in vector 55. A ladder figure's gap is read over the same notes.
- **The threshold** T is still the pool's 90th percentile of all figure gaps, now over both kinds together.

## The seventh reading, run (information only)

`seventh_reading.pool.json.gz`, pick 4e256590a865, 6.9 s for 1,000 builds.

| Matching | T (bits) | The pick's large-gap figures | Its best figures |
|---|---|---|---|
| Exact only (vector 55) | 0.76 | 0 | none above T |
| Exact and ladder | 0.43 | 4 (above 69% of builds) | the ladder figures (+2, −1, +2) gap 1.08 and (+1, +2, −1) gap 0.79, each stated 4 times |

So the reading now sees a figure the build states four times at different degrees, which exact matching missed.

## Notes for use

- **RV59.1** With both kinds pooled, T falls (0.76 to 0.43) and the pool's count of large-gap figures rises. 173 builds have 6 or more. If "a few" should mean 2 or 3 of one kind, set T separately for exact and ladder figures. That is a one-line change in the script.
- **RV59.2** A ladder figure ignores the size of each step in semitones (a whole step and a half step are both one degree), as the ask intended. A figure that leaves the scale is placed on the degree below, so a chromatic figure may match a diatonic one.
- **RV59.3** As before, copy the recipe under your own number and rule file. The script's header states it.
