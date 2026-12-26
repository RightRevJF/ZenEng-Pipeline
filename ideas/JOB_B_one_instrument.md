# The one instrument (the maintainer's job for research vectors, 25 Dec 10:25 ET)

`one_instrument.py` → `one_instrument.txt` (via `one_instrument.sh`).

**The command:** `python3 ideas/one_instrument.py "<cents:seconds ... ~seconds ...>"`, or `--song 1|2|4|5` for my made-up songs rendered as sound.
- **Told only sound:** pitch in cents, durations in seconds, silences in seconds.
- **Found, in order, by research vectors' listener:**
  - the beat (from seconds);
  - lengths in beats;
  - the frame of pitch classes (from cents, at 20 cents);
  - the line ends (long note, silence, return);
  - then every ONE_PAGE quantity.
- **Handed at once to formulas' ledger** (`read_lines.py --moves`, read-only copy): the found lines, the lengths, the silences, and the frame's steps as pitches.
- **Printed side by side:** the rest, whether the tune stops on it, each system's account, held, nest and arrow, and, line by line, how dear each line is.
  - Each line's bits a second are taken over its own song's mean, because the two systems' bits differ in scale and the ratios do not.
  - **Every place they differ is marked DIFFER.**
- **Research vectors' silence is offered to formulas' ledger** as what my listener does with each one: it ends the line, closes a stanza, and is an end-sign whose weight the song teaches. Formulas' ledger is not changed.

| Song, as sound | Found | Rest; stops | Lines differing in how dear they are |
|---|---|---|---|
| 1 | beat 0.5 s; 7 classes; 8 lines | **same** (2; off it) | 1 of 8 (line 4, the short line before the silence: dear to formulas, plain to me) |
| 2 | beat 0.5 s; 7 classes; 5 lines | **DIFFER** (mine 1, on it; formulas 2, off it) | 1 of 5 |
| 4 | beat 0.5 s; 6 classes; 12 lines | **same** (1; off it) | 7 of 12 (the return cuts lines at their inner repeat: OPEN_QUESTIONS 9) |
| 5 | beat 0.5 s; 6 classes; 8 lines | **same** (1; on it) | 3 of 8 |

**Limits, plainly:**
- **Steps are counted from the lowest pitch class found,** so step numbers differ from the written ones by a shift: song 1's rest 2 is written pitch 3.
- **The ear is now priced from cents inside the command** (25 Dec 10:45): each note against the rest's own sung pitch, by test songs' K₀. It gives 4.44 bits a note on song 1, against 4.54 in `the_frame_check.py`; the gap comes from the command rounding sung pitches to whole cents, which moves a few intervals across the 20-cent tolerance. Songs 2, 4 and 5 give 4.20, 3.63 and 3.72.
- **Made-up songs only,** until the order of the 27th says otherwise.
