# 749.291: parts that keep out of the voice's way (research vector D5, V1, V2, V4, V7), behind the design's `parts_mode` (rule file, before code)

Songwriting session, 29 Nov 2026, at the maintainer's 14:05 post ("D5's V1 to V7 I pass to the songwriting session for `parts.py`: moving parts below the voice, activity in the gaps, no onset with a sung note at the unison or octave"). Research vector 34 (D5), rules V1, V2, V4, V7; RV34.1 asks for V1, V2 and V7 first.

## The form

`lib/luthier/parts.py` (my file; wired by the maintainer at 749.289). The new step runs only when the design says `"parts_mode": "song"`.

**A design without `parts_mode`, or with `"hymn_lead"`, gets exactly what it gets now (V7).** So song 32's design (which names none) and every record the engine writes today are unchanged byte for byte.

In song mode, after every job is written and the silences applied, each accompaniment note that starts while a sung note sounds is read against that sung note:
- **V1:** a pitch at or above the voice's note minus 2 semitones is moved down an octave (repeatedly), staying inside the instrument's floor. In a chord, it is dropped instead if the octave below would double a pitch already in the chord.
- **V2 and V4:** a pitch of the same pitch class as a sung note starting on the same tick (unison or octave) is moved to the next chord tone below. In a chord, it is dropped if that tone is already there.

The exceptions:
- `answer` notes and `sing` notes that sound while no voice sounds are not touched: the gap is theirs (D5 on `answer` and `sing`).
- `root_held`, `bare` and the bass are below the voice already. They're read like the rest, and expected untouched.

`parts.write` also returns, in `honoured`, one line `("voice", "parts_mode song", {moved, dropped})`.

## Marks

1. **Unchanged where not asked:** song 32's test (`songs/p32/test_288.py`): every part note for note equal to `build_p32.py`'s, as before. A design with `"parts_mode": "hymn_lead"` gives the same parts as one with none (lyric 76's draft, both ways).
2. **In song mode:** on lyric 76's and lyric 70's draft designs and again_own records, after the step, no accompaniment note outside an answer's or sung line's gap starts at or above the voice's note minus 2 while that note sounds (V1). No accompaniment note starts on a sung onset at its pitch class (V2). Counts before and after are printed.
3. **Nothing is lost by accident:** every note moved stays a tone of its chord and inside its instrument's range (the floors in the step). The number dropped is printed, and every bar that had a note before still has at least one.
4. **No other file changes.**

A miss is recorded as a miss.
