# EXPECTATIONS for test_songs (FINAL under rule 20, 25 Dec 2026; no instrument read)

This is written from judging research's EXPECTATIONS_TEMPLATE.md, with the input choices of INTERFACE.md §1 added. Under rule 20 it is committed now and will not be changed. The wrapper, its CONSTANTS file and its CONFORMS file sit beside it in this folder. The final copy is pushed only when judging research takes the wrapper. The pair forecasts were added after the maintainer's ruling of 25 Dec 13:04, from the pair labels only.

Written by: test songs, on 25 Dec 2026 (ET), at the commit on main that adds this file (the wrapper's sha256 b563c759b55d…).

- **The system's module and what V(song) is:**
  - The module is studies/math_checks_test_songs/wrapper/test_songs.py, a thin wrapper over the learner in ../ideas.
  - V is **taught S₁**: the bits the song costs as heard (the exact log₂ code with the likeness rule), less what the same lines cost once all is known.
  - **Sign:** higher teaches more. No claim is made that higher is better.
- **Input choices (INTERFACE.md §1):**
  - **Line ends:** told (adapters.sound) for V, R1 to R3, STATE and CLOSE. R6 alone finds its own cuts, on adapters.stream, which has no line ends.
  - **Reference pitch:** the first note of the song. Never the key.
  - **Form:** events are (interval, length class), coded in the wrapper with no key.
    - A line's first note is its pitch from the reference.
    - Pitch is in semitones when within 20 cents of one, else in cents.
    - Lengths are taken as ratios to the first note, among eleven declared classes.
    - Silences are not heard.
- **Counted verdicts (K):** P1 and P3, so K = 2 and α for P3 = .05/2 = .025. P2 and P6 are reported only, as no claim is made for them.
- **P1:**
  - **Does the system declare STATE?** Yes.
  - **What is in it, with units:**
    - the events known (tuples of kind, semitones or cents, and length ratio);
    - the chunks known (tuples of events);
    - the open load of the last line (0 to 4 slots);
    - what the slots hold (at most four events);
    - the place chain's last token (an event or a chunk);
    - the lines held, in the order heard.
  - Nothing is rounded: pitches are integers, and lengths come from a fixed list of classes.
  - **τ:** 0.05, the default.
  - **Plainly:** this learner forgets nothing it has held, so its state is all it has held. Two beginnings will share a state only if they are the same notes. So P1 can catch this wrapper only on the identical control, and only if it is not deterministic. It is counted, but it is a weak test of this system, and that is said before reading.
  - **Pair forecasts B01 to B12** (written 25 Dec after the maintainer's ruling of 13:04). They are written from the pair labels only, as build_instruments.py's comments and its pair list give them. No song's notes were read, nor instruments.json, nor any reading.
    - **B01/B04 (identical, the control): metamer.** The same notes give the same state and the same row.
    - **B01/B02 (same endings, other interiors): not a metamer.** Other notes are other events and chunks. I hear no scale degree, so equal endings by degree mean nothing to this learner.
    - **B03/B04 (lines 2 and 3 swapped): not a metamer.** The lines held are in another order, and learn() reads them in order. The row gap may be small, since the same lines are held either way.
    - **B04/B05 (the last note of line 4, 1 or 5): not a metamer.** One event differs. The row gap is forecast to be small.
    - **B04/B06 (same pitches, other rhythm): not a metamer.** Length classes are part of every event, so nearly every event differs. The row gap is forecast to be among the largest.
    - **B07/B08 (both closed at line 4, other history): not a metamer.** This learner has no idea of closing on degree 1.
    - **B09/B10 (both three open at line 4, other history): not a metamer,** for the same reason.
    - **B11/B12 (same degrees, line 3 an octave up): not a metamer, but the nearest of the built pairs.** A line's first note is taken from the reference pitch and the rest as steps within the line. So the octave changes only line 3's first event (+12 from the reference). The leaps into and out of line 3 are not events in this code. The row gap is forecast to be the smallest of the seven built pairs.
  - **General forecast:** no built pair but the control is a metamer for this system. A pair held equal in line-ending degrees, open count, pitch multiset, intervals within lines, or rhythm, alone or a few together, still differs in the events or their order. Only the identical control is.
- **P2:** does the system claim its verdict is a sum of a tune part and a time part? **No.** Its events are (interval, length) pairs, so pitch and time enter together.
- **P3:** does the system supply CLOSE? **Yes.**
  - It is min(1, k/4), where k is the number of lines heard since the last line that was paid whole as a stored line (by chunk or by likeness). It hears lines 0 to t−1 only.
  - **Declared memory span:** 4 lines.
- **P6:** does the system claim a one-way quantity? **No.** In the exact code the made-up song reads slightly cheaper backwards (JOB_B §6: 98.3 against 100.1), and the order gain is about 0. So nothing one-way is claimed.
- **What a forbidden outcome would mean for the system, in one line each:**
  - **P1:** two beginnings of equal declared state whose rows part by more than τ would mean the learner is not deterministic, or keeps something it does not declare. Its code says it keeps nothing else.
  - **P3:** d′ above the ceiling at a memory of four lines would mean CLOSE reads more than four lines back. That is possible. k/4 looks back only four lines, but whether a line is paid whole as a return is judged against everything learned since the song began. So a forbidden P3 outcome would mean the declared span of four is too short, and that the learner's memory, not its slots, sets how far it reads.

Under RULES.md: read once; never changed after reading; a fault in code keeps the first run of record.
