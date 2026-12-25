# EXPECTATIONS for test_songs (DRAFT, 25 Dec 2026; no instrument read)

This is drafted from judging research's EXPECTATIONS_TEMPLATE.md, with the input choices of INTERFACE.md §1 added. The final copy is pushed only when judging research takes the wrapper. One part is pending: the forecasts for the built pairs (see P1).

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
  - **Pair forecasts B01 to B12:** PENDING. I have not read the build's pair list, and will not until judging research or the maintainer answers research vectors' ask of 12:06.
  - **General forecast,** from §1 and RULES.md alone: no built pair is a metamer for this system. A pair held equal in line-ending degrees, open count, pitch multiset, intervals within lines, or rhythm, alone or a few together, still differs in the events or their order. Only the identical control is.
- **P2:** does the system claim its verdict is a sum of a tune part and a time part? **No.** Its events are (interval, length) pairs, so pitch and time enter together.
- **P3:** does the system supply CLOSE? **Yes.**
  - It is min(1, k/4), where k is the number of lines heard since the last line that was paid whole as a stored line (by chunk or by likeness). It hears lines 0 to t−1 only.
  - **Declared memory span:** 4 lines.
- **P6:** does the system claim a one-way quantity? **No.** In the exact code the made-up song reads slightly cheaper backwards (JOB_B §6: 98.3 against 100.1), and the order gain is about 0. So nothing one-way is claimed.
- **What a forbidden outcome would mean for the system, in one line each:**
  - **P1:** two beginnings of equal declared state whose rows part by more than τ would mean the learner is not deterministic, or keeps something it does not declare. Its code says it keeps nothing else.
  - **P3:** d′ above the ceiling at a memory of four lines would mean CLOSE reads more than four lines back. That is possible. k/4 looks back only four lines, but whether a line is paid whole as a return is judged against everything learned since the song began. So a forbidden P3 outcome would mean the declared span of four is too short, and that the learner's memory, not its slots, sets how far it reads.

Under RULES.md: read once; never changed after reading; a fault in code keeps the first run of record.
