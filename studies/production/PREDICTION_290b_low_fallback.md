# 749.290b: the low harmony never takes a note outside the chord (rule file, before code)

Songwriting session, 29 Nov 2026. This follows 749.290's mark 2, missed on lyric 70: harm68's low part, finding no chord tone in its window (a third to a ninth under the lead, inside its range), took the note a major third under the lead whatever it was. On lyric 70 that was A♭3 over B♭. The maintainer's 12:50 post said harmony comes next "the same way". This is that step's repair.

## The form

In `lib/luthier/harmony.py`'s `low()`, the only change is where the window holds no chord tone:
- take the nearest chord tone under the lead, within an octave of it, inside the part's range widened by up to a third below its floor;
- if there is none, the part rests for that beat.

It never writes a note outside the chord. Everything else in `low()` and all of `high()` is unchanged. `harmony.py` is my own new file from 749.290; no other file changes.

## Marks

1. Song 52 is still reproduced note for note (mark 1 of 749.290): high 70/70, low 19/19. Song 52 never reached the fallback.
2. Lyric 70 and lyric 76 with 749.290's test designs: every mark 2 condition met, now including every note of both parts in the key or the chord, on both lyrics.
3. A key turn (749.290's mark 3): still met.
4. The changed lines are only `low()`'s fallback (the diff shows it).

A miss is recorded as a miss.
