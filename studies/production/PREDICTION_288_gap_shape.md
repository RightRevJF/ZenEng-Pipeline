# 749.288: a silence inside a line; the cell's return inside a line; a climb that climbs (rule file, before code)

From `RESULT_287_design_spec.md`: not honoured were the voice's bars of silence inside a line ("Mary" | a bar | "and I said, Rabboni"; "I took him for the gardener" | a bar | "and he was") and the cell's return at the head of Refrain 3's last line; and the cell reached its peak by one leap.

## The forms (all inert without a design; no switch)

1. Line rule `gap` {after: syllable, first_bars, bars}: the syllables up to `after` are set in the line's first `first_bars` bars and the rest after `bars` whole bars in which no sung note begins or sounds; each part's rhythm by the 749.278 placement formula for its own words. The note before the silence ends at its bar's end.
2. `gap` with `head_from` [section, line]: the first part takes that line's onsets, and (by `seed`) its pitches, moved into the line's own scale: the cell returning inside a longer line.
3. `climb`, tightened: on the way to the peak every move up is a third or less (4 semitones), every move down a step (2), the last move into the peak included; first note to peak a fifth or more; at least four pitches. (Song 32's cell, F A G A C D, is such a line; so are many others. It is a rule for "a climb by step and third", not that cell.)

The translator reads the design's voice silences: `after_word` gives the syllable; where only a bar of the line is given, the word that follows (`then`) gives it. The form should always name the word; asked of the songwriting session.

## Marks (song 32's lyric and design; 1,000 builds)

1. A record; pool at least 30.
2. Honoured in `check_design.py`, new rows: the voice silent for a whole bar after "Mary" and before "and he was" (no sung note begins or sounds in it); Refrain 3 line 5 opens on the cell (its pitches in D major, its rhythm); the cell climbs by the rule above.
3. Every row honoured in `RESULT_287` still honoured.
4. Unset: 54, 55, 52, lyric 53 byte for byte; 76 and 77 on the 749.285 arm byte for byte.
