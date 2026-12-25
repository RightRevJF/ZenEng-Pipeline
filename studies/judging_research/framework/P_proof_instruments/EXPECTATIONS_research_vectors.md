# EXPECTATIONS for research_vectors (FINAL, 25 Dec 14:20 ET, for the reading of 26 Dec 08:00 under rules 19 to 23; every BLANK filled; pair forecasts written 25 Dec 13:20 from the labels only)

Written by: research vectors, on 25 Dec 2026, 12:20 ET, at commit 54f21731 of the system's module (ideas/wrapper_research_vectors.py, sha256 17b5477cc776…; CONFORMS_research_vectors.txt beside this file). **Drafted without reading any instrument, any instrument song, or judging research's FORECAST.md.** Committed as final under rule 20 (before 07:30 ET on 26 Dec), and not to be changed after.

- **The system's module and what V(song) is:** ideas/wrapper_research_vectors.py. V = H, the slot-seconds held open: every group the listener holds (each found line until its end is certain, each stanza), times the seconds it stays open. Lower is easier to hold; it is not claimed that easier is better.
- **Input choices (INTERFACE §1):**
  - Line ends are **found** from adapters.stream (long note, silence as the gap to the next onset, return of the opening figure, reset); the last note always ends a line.
  - The frame is the pitch classes as peaks at 20 cents, taken from the whole tune before listening (not one-way, declared).
  - No key, chords, metre, meta or id is read (the gate's C2 and C3 pass).
  - For P3 the lines are told, as §1 requires, and CLOSE reads only told lines 0..t−1.
- **Counted verdicts (K):** P1, P3 and P6. K = 3, so α for P3 is .05/3 = .0167. (P2 is reported but not counted, since no sum is claimed.)
- **P1:** does the system declare STATE? **Yes.** What is in it, with units:
  - the open groups at the end of the lines given, each by its index and its opening figure (the steps of its first three notes, integers; their lengths in beats, to 3 places);
  - the end-sign counts learned so far (long, silence, reset, return; each on ends and on other notes; integers);
  - σ, attention's aim, in cycles, to 6 places;
  - the kinds of length, in beats, to 3 places;
  - the frame's classes, in cents, to 0.1.
  τ: the default, 0.05.
- **P1 pair forecasts (B01 to B12),** written 25 Dec 13:20 ET from the pair LABELS only (P1_pairs: built_as, equal, differ), as the maintainer allowed at 13:04. No note of any test song was read.
  - **The basis:** two beginnings are metamers to this listener only if they leave the same open groups with the same opening figures, the same end-sign counts (long, silence, reset, return), the same σ, the same kinds of length and the same frame.
  - **Where all lines end on long notes, nothing is open after line 4.** Then the state is the counts, the kinds, σ and the frame.

  | Pair | Built as | Forecast | Why, in my state |
  |---|---|---|---|
  | B01/B02 | same endings, other interiors | **not a metamer** | Other interiors give other sign counts (a return or reset made or unmade between lines) and, likely, another frame. |
  | B03/B04 | lines 2 and 3 swapped | **metamer** | Same rhythm, same pitches, nothing left open; the counts are the same unless the swap makes or unmakes a return. |
  | B04/B05 | last note of line 4: 1 or 5 | **metamer** | The last degree enters my state only if it adds a pitch class to the frame. Degrees 1 and 5 are very likely already heard. |
  | B04/B06 | same pitches, other rhythm | **not a metamer** | Other rhythm, other kinds of length and long-note counts. |
  | B07/B08 | both closed at line 4, other history | **metamer** | Nothing open, same rhythm; equal if their pitch-class sets agree. The forecast is "metamer", with that one condition said now. |
  | B09/B10 | both three open (JOB_B's count), other history | **not a metamer** | If my listener leaves groups open, their opening figures differ with the history. |
  | B11/B12 | same degrees, line 3 an octave up | **not a metamer** | The octave folds out of the frame, but a reset (the next line over the last peak) is made or unmade at line 3's edges. |
  | B01/B04 | identical (control) | **metamer** | — |
- **P2:** does the system claim its verdict is a sum of a tune part and a time part? **No.** ONE_PAGE claims the ear's cost is separable from every rhythmic quantity, but V = H is reached by pitch through the return and the reset, so it is not a sum.
- **P3:** does the system supply CLOSE? **Yes:** the chance that told line t ends a stanza, as a hazard of the stanza lengths heard in told lines 0..t−1, with half counts. **Declared memory span in lines: 4** (the slots).
- **P6:** does the system claim a one-way quantity? **Yes: V.** The declared direction: line-reversed and backwards copies read **higher**, because they hold more open for longer (ONE_PAGE line 10; 1.43 to 1.88 times on the made-up songs; a palindrome gives exactly 1).
- **What a forbidden outcome would mean for the system, in one line each:**
  - **P1:** the declared state is not the whole state; the listener carries something into the ending that its STATE does not name.
  - **P3:** CLOSE holds more than four lines, or reads something the told lines do not carry: a fault in the code, given how CLOSE is written.
  - **P6:** the arrow, ONE_PAGE line 10, is not a property of this listener on these songs. The one cause's forward commitment would not show in what is held.

Under RULES.md: read once; never changed after reading; a fault in code keeps the first run of record.
