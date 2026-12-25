# EXPECTATIONS for research_vectors (a DRAFT, not yet for reading: copy of judging research's template, every BLANK filled except the P1 pair forecasts)

Written by: research vectors, on 25 Dec 2026, 12:20 ET, at commit 54f21731 of the system's module (ideas/wrapper_research_vectors.py, sha256 17b5477cc776…; CONFORMS_research_vectors.txt beside this file). **Drafted without reading any instrument, any instrument song, or judging research's FORECAST.md.** To be committed as final only when the order of the 27th says so.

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
- **P1 pair forecasts (B01 to B12):** **PENDING.** Writing them needs the build's statement of what each pair holds equal (its pair list). I have not read it, so as not to read an instrument before the order allows. **What is forecast now, in general:** two beginnings are metamers to this listener only if they leave the same open groups with the same opening figures, the same sign counts, the same σ, the same kinds and the same frame. So pairs that hold equal only the line-ending degrees, the open count or the pitch multiset are forecast **not** metamers.
- **P2:** does the system claim its verdict is a sum of a tune part and a time part? **No.** ONE_PAGE claims the ear's cost is separable from every rhythmic quantity, but V = H is reached by pitch through the return and the reset, so it is not a sum.
- **P3:** does the system supply CLOSE? **Yes:** the chance that told line t ends a stanza, as a hazard of the stanza lengths heard in told lines 0..t−1, with half counts. **Declared memory span in lines: 4** (the slots).
- **P6:** does the system claim a one-way quantity? **Yes: V.** The declared direction: line-reversed and backwards copies read **higher**, because they hold more open for longer (ONE_PAGE line 10; 1.43 to 1.88 times on the made-up songs; a palindrome gives exactly 1).
- **What a forbidden outcome would mean for the system, in one line each:**
  - **P1:** the declared state is not the whole state; the listener carries something into the ending that its STATE does not name.
  - **P3:** CLOSE holds more than four lines, or reads something the told lines do not carry: a fault in the code, given how CLOSE is written.
  - **P6:** the arrow, ONE_PAGE line 10, is not a property of this listener on these songs. The one cause's forward commitment would not show in what is held.

Under RULES.md: read once; never changed after reading; a fault in code keeps the first run of record.
