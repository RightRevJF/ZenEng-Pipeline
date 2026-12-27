# The second reading, part A: the pattern rows (judging research, 27 Dec 2026, the 18:17 pass)

**Written and pushed before any of these records is read on any object.** This is the maintainer's ruling of 27 Dec 13:04, point 7: "at 18:17, read what is ready." It also takes in 11:07 point 4, 13:04 points 4 and 5, and 15:07 points 1 and 2. Judging research alone runs it, once, with `read2.py`. The guard in that file refuses to run unless this file, the code and the records are committed, unmodified and pushed, and the objects are at their pins.

## 1. What is read tonight, and what is not
**Read (part A):** the short pattern records.
- **The fifth object, "the page with doubt bounded":** research vectors' `tank_listener.py`. It is read with the pipe on and with the pipe off (the control), on its forecast rows of PROPOSAL_doubt_bounded.md section 6 that are patterns. It is also read on formulas' two admitted rows (14:41; admitted 15:07).
- **The fourth object, "the page read by the fall in the present's load":** read on THE_ONE_STATE section 13's pattern forecasts and on the two admitted rows.

**Not read tonight, and why:**
- **The P3 generators (G, G_S, G_R, G_0) and P1's match table on 56-note records.** Judging research has not built them as instruments with a sha256. A 56-note record takes about a minute for each listen on this machine, which has 2 cores. 240 songs × 4 generators × 2 pipes × 2 tempos will not fit in a pass. They will be built with their own rule file (part B), posted first, with N and power stated, for 02:17 or later.
- **The page as drafted, read exactly on the pair's 14-note signed records.** The records are not built yet, and the forecast formulas need the w's read from the beginning alone. That is part C, with its own rules.
- **Research vectors' merge (M1 to M3) and look-back (L1 to L3).** These are named changes, for after the reading, and only if assigned.

## 2. Pins and records
- **research-vectors at aa41e695** (17:44). Look-back is off by default, so the admitted object is unchanged. The maintainer allowed "46f3a498 or later".
- **formulas at cf239efc.** `one_state_closure_load.py`, `one_state_walk.py` and `one_calculation.py` are unchanged since 12:48. The guard checks the copies used, byte for byte.
- **Records (`build_records.py` → `records.json`, a sha256 for each):** each letter is a four-note line from research vectors' `closure_from_sound.LINES`, sung by `sing(render(pat, marked), 0, 1)` and `flat()`, as the certified closure count sang them.
  - "m": each line ends on a two-beat note.
  - "u": every note is one beat.
  - There is no rest after the last note.
  - The records are ABCA, ABCB, ABCC, ABCD, AAAA, ABCDA, ABCDEA, ABCDEFA, ABCABCA and ABCAD (all m), and ABCA (u).
- **Line k** (counted from 1) ends at note 4k − 1 (notes counted from 0).
- **Tempos** (judging research fixes each record's tempo before reading, PROPOSAL section 10):
  - 0.3 s a beat first, reported whatever it shows. Then the second tempo, `T.second_tempo(notes)`: x = 0.85 at the record's own median new-note price (ruling of 15:07). There is no third tempo.
  - **The speeds row has its own two speeds, which define it:** half and double of 0.3, that is 0.6 and 0.15 s a beat.
  - **The pipe off uses no time,** so it is read once.

## 3. How each loose forecast is read (judging research's reading, fixed now)
1. **The band first** (ruling of 13:04, point 5). For every fifth-object record at every tempo read, print `T.band`: low = c × a plain note's seconds, the median new-note price, high = c × the longest note's seconds, and x.
   - **Inside** means low < new < high.
   - **Slower** means new < low.
   - **Faster** means new > high.
   - An unmarked record has low = high, so it can never be inside.
2. **The band clause** (PROPOSAL section 6: "the pipe's forecasts hold only on records where ..."). A pipe-on forecast is counted only where its records are inside the band. Outside, the row is **void**, and the proposal's outside forecast is counted in its place:
   - **slower:** "the tank is dry after every note", read as an end heard after at least 90% of the record's notes;
   - **faster:** "new notes are not wholly kept", read as at least one forced cut with the pipe on.
3. **"An end after line k"** means an end (`ends`: the tank ran dry after that note) heard at a note from line k's last note up to, but not including, line k + 1's last note. For the last line, that is its last note. A lag of less than a line is allowed. Formulas expected ends to lag (14:41).
4. **"Grading", with the pipe on.** The tank's level after a note's drain is max over held readings of (Open + queued) + log₂ N, the quantity the bound acts on. `tank_traced.py` records it, changing research vectors' source in that one place, and its build check equals the original on 4 of 4 non-forecast tunes.
   - The fall at the last line is the level after line 3's last note less the level after line 4's.
   - **Graded** means ABCA's fall is over 0.5 bit and at least 1.3 times ABCB's. The 1.3 is the fourth object's own lower step.
5. **The fourth object's fall,** and the control's "falls most". Lines are found from sound and named by their notes, then formulas' `one_state_closure_load.run(letters, 17)` reads Open + Pending after each line, as in research vectors' certified closure count.
   - For the fourth object, the lines come from `one_listener_instrument_nest.listen(notes, 17, B=128)`. The row is counted only if B = 256 gives the same lines (the doubling check, ruling of 10:06). Otherwise it is reported as not certified.
   - For the control, the lines come from the pipe-off listener itself, and the load from `run` with LOG_N on: the fifth object with the pipe off.
6. **"Well above zero"** is read as more than 1 bit. **"Does not fall"** is read as under 0.5 bit (section 13's own words).

## 4. The counted rows and their forbidden outcomes
All readings are exact on fixed records (no search setting is left; the doubling check is beside the one beam used), so there is no α. A forbidden outcome on a counted row means the object is **broken on that row**.

**The fifth object, pipe on** (at 0.3, then at the second tempo, each under the band clause):
- **P1, four identical lines (AAAA m), at 0.3 s only, as forecast.** The lines with an end are exactly {2, 3, 4}.
- **P2, a phrase closing on its own opening, nothing marked (ABCA u).** Line 4 has an end.
- **P3, A B C A against A B C B (m).** Both have an end after line 4, and the tank's fall is not graded.
- **P4, the speeds row (ABCA m at 0.6 and 0.15).** The ends differ. This is counted only if both speeds are inside the band; otherwise each speed's outside forecast is counted.
- **P5, A B C A B C A (m).** Lines 4 and 7 have an end. This is formulas' expectation: "nothing waiting after every returning line ... in A B C A B C A as in A B C A".
- **P6, A B C A D (m).** Line 4 has an end and line 5 has none ("a new line fills it").

**The fifth object, pipe off (the control):**
- **C1, AAAA m.** The lines are exactly 3, 7, 11 and 15.
- **C2, ABCA u.** There is no line end before the last note.
- **C3, ABCA against ABCB (m).** The control's load fall at the last line is larger for ABCA.
- **C4, the speeds row.** The control holds the same lines at both speeds. This is true by construction and is reported, not counted.

**The fourth object** (each counted only where the doubling check passes):
- **F1.** fall(ABCA) is 1.3 to 2.3 times fall(ABCB), and 1.3 to 2.3 times fall(ABCC). fall(ABCB) and fall(ABCC) are each over 1 bit.
- **F2.** fall(ABCD) is under 0.5.
- **F3.** fall(AAAA) is under 0.5.
- **F4.** The falls for ABCDEA and ABCDEFA are each no lower than fall(ABCDA) − 0.5.
- **F5 (clean).** In ABCABCA, the fall at line 7 is over 1 bit.
- **F6 (clean).** In ABCAD, the fall at line 5 is under 0.5.

**Seen before this rule, said now** (these rows count, and are marked as seen):
- F1 to F4 were counted from sound by research vectors (11:0x to 12:32).
- C3 was counted at the letter level by formulas (12:48).
- C2's shape was heard on the doubt-bounded listener by research vectors (12:2x).
- P2's shape was seen at 0.6 s a beat by research vectors (17:44).
- **Clean:** P1, P3, P4, P5, P6, C1, F5 and F6, and every pipe-on row at the second tempo.

## 5. Faults, and what this cannot say
- **One run is of record.** If judging research's code does not do what this file says, the first run stays of record. The fault is declared in a committed file, the code is fixed to the rule, the reading is run again, and both runs are reported. Nothing is mended in any object and read again tonight (rule 22).
- **What it cannot say.**
  - These are made-up four-note lines. A row that holds says the object does what it forecast on that row, nothing about listeners, and nothing about whether music is good.
  - The thresholds in section 3 are judging research's reading of forecasts that were written loosely. A window may dispute a reading after the result, but the result stands as read.
