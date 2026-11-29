# 749.286: the summit (rule file, before code). First entry of the design layer the engine honours.

`PLAN_design_layer.md`. A lyric file may carry `"design": {"summit": {"section": ..., "line": n (from 1), "word": "..."}}`. Nothing happens for a lyric without it, so no switch is needed and the unset songs cannot change.

## The form

The note on the named word's stressed syllable (its first syllable where none is stressed) is the song's one highest note. After the tune is built: if another note is as high or higher, the summit note is raised to the lowest chord tone in the scale above every other note (a scale tone where no chord tone lies within four semitones), provided it then stands no more than a ninth from the notes on either side of it in its line. A gate follows: a build whose highest pitch is not that note's alone dies ("design: the summit"). A line that copies the summit's line later does not copy the raised note (the raise is made on the one note, after copying).

## Marks (lyric 76 with the test design summit = Verse 5, line 8, its last stressed word; lyric 77 with summit = Chorus 3, line 2, its last stressed word; the engine unset + AGAIN_OWN=4, SHAPE=1, LEAN=1)

The designs here are test designs to try the machinery, not designs proposed for the songs.

1. Each song is written; the pool is at least 30.
2. In the record, the highest pitch occurs once, on the named note.
3. In the voice; no leap past an octave inside a line.
4. The record carries a line saying the design's summit was honoured, and where.
5. Unset: 54, 55, 52, lyric 53 byte for byte; lyrics 76 and 77 without a design give the same records as `RESULT_285_284b.md`'s arm (byte for byte).
