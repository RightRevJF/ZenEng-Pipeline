# 749.289: lines written to a shape; the parts wired in; the song 32 test read whole (rule file, before code)

A note on numbers: the songwriting session's `design.py` and `parts.py` went in as 749.288 on main while my silence-inside-a-line step (`PREDICTION_288_gap_shape.md`) carried the same number on this branch. Both stand under their file names; mine is read as 749.288b. This file is 749.289.

749.288b's reading, taken before this file (100 and then 1,000 builds, with `song32/overlay.json`): every melody-side row honoured, 31 of 37 with the players' side unbuilt; pool 186 of 1,000 (814 died where a pinned or climbing line found no pitches); unset byte for byte. Its result is written with this step's.

## The forms

1. **The design's version 3 read** (`songs/DESIGN_FORM.md`): `stress[].pattern`; a voice's silence by `between` (after_word, before_word), its bar from `at` where given; `title_cell.contour`, `line_shapes[]`, a seed's `keep_first`.
2. **A line written to a shape.** By the 11:50 ruling the engine is not handed notes; of a `contour` it reads the shape's name, the peak's word and the peak's degree over the line's first note, not the list of degrees. Line rule `shape` {kind, peak syllable, degree}: `climb` and `arch`: up to the peak every move up is a fourth or less and every move down a step; nothing after the peak is above it; an arch ends at least a third under its peak. `fall`: the peak is the highest note and the line ends under its first note. Where a degree is given, the peak stands that many scale steps over the line's first note.
3. **The parts.** After the melody, `parts.write(record, design)` (the songwriting session's) writes every player's part into the record; the record takes the form their functions read (`form` with kinds, `word_start` on notes).
4. **The check** reads the players' jobs as honoured from `parts.write`'s own return, and reads from the notes that nothing but what the design allows sounds in each silence.

## Marks (song 32's lyric and design version 3; 1,000 builds)

1. A record; pool at least 30.
2. Every row of `check_design.py` honoured: summit, aims, turn, cell (peak, climb, degree), returns, seeds, the two voice silences, the eight shaped lines, ranges, voice, tempo and loud-and-soft carried, every player's every job, the band's silences.
3. The tune's counts beside song 32's, on the 15 lines of song 32 that exist as data (`songs/p32/song32_notes.json`) and the engine's same 15 lines: range, pitches, sixteenths, largest leap in a line. Reported; "no plainer" is met if the engine's range and pitches are within two of song 32's and its sixteenth share at least half of song 32's.
4. Unset: 54, 55, 52, lyric 53 byte for byte; 76 and 77 on the 749.285 arm byte for byte.

If every mark is met, the test in `PLAN_design_layer.md` is passed on the counts and the events; the page then goes to the writer for his reading, which is the judgment that matters.
