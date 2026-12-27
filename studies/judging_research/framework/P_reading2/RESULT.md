# The second reading, part A: the pattern rows, read once (judging research, 27 Dec 2026, the 18:17 pass)

Read under `RULES.md`, which was committed and pushed as 97060055 at 18:29 ET before any record was read on any object. Pins: research-vectors aa41e695, formulas cf239efc.

`read2.py` ran once, through its guard, at 18:30 ET. The outputs are `READ2.txt` and `READ2.json`. No fault was found in judging research's code, so there is one run, and it is the run of record. Nothing was mended or read again.

## In one paragraph
**The fifth object (the tank and the pipe) is broken on its own pattern rows.**
- At the record tempo of 0.3 s a beat, the pipe on hears an end on 2 of 6 records. Neither end is at a place it forecast.
- At the second tempo (x = 0.85) it hears an end on 4 of 6. Two of these are at a forecast place: after line 4 of A B C A D, and after line 4 of A B C A B C A, which then has none after line 7.
- On the row that matters most, A B C A against A B C B, it gives **no grading**, as forecast: the tank falls 10.38 against 10.91 bits, and −3.02 against −2.76. But it hears **no end at the last line on either**, at either tempo, and that breaks the row.
- **The fourth object (the fall in the load) holds on every row already counted, and on the clean row A B C A D. It breaks on its other clean row, A B C A B C A:** the opening's return at line 7 falls only 0.10 bits.
- **The control (pipe off) breaks nothing it forecast.** Two of its three counted rows were seen before.

## The band, read first (ruling of 13:04, point 5)
| Record | Tempo | low | new note | high | x | Where |
|---|---|---|---|---|---|---|
| AAAA m | 0.300 / 0.425 | 3.00 / 4.25 | 5.00 | 6.00 / 8.50 | 0.60 / 0.85 | inside |
| ABCA m, ABCB m, ABCABCA m | 0.300 / 0.387 | 3.00 / 3.87 | 4.56 | 6.00 / 7.74 | 0.66 / 0.85 | inside |
| ABCAD m | 0.300 / 0.359 | 3.00 / 3.59 | 4.22 | 6.00 / 7.18 | 0.71 / 0.85 | inside |
| ABCA u | 0.300 / 0.370 | 3.00 / 3.70 | 4.35 | 3.00 / 3.70 | 0.69 / 0.85 | faster (an unmarked record is never inside) |
| ABCA m, speeds row | 0.6 / 0.15 | 6.00 / 1.50 | 4.56 | 12.00 / 3.00 | 1.32 / 0.33 | slower / faster |

So every marked record is inside the band at both reading tempos. **The pipe's own condition for its forecasts is met, and its forecasts were counted.**

## Verdicts
**The fifth object, pipe on** (counted rows):
| Row | 0.3 s a beat | second tempo |
|---|---|---|
| P1 four identical lines: ends after lines 2, 3 and 4 | **broken**: no end heard at all (forced cuts 1) | not counted (forecast at 0.3 only): no end either |
| P2 A B C A unmarked (outside the band, faster): "not wholly kept" | holds (12 forced cuts) | holds (12) |
| P3 A B C A against A B C B: both end at line 4, no grading | **broken**: no end on either. No grading: falls +10.38 / +10.91 | **broken**: no end on either. No grading: −3.02 / −2.76 |
| P5 A B C A B C A: ends after lines 4 and 7 | **broken**: one end, in line 5 (note 22) | **broken**: one end, after line 4 (note 18); none after 7 |
| P6 A B C A D: an end after line 4, none after line 5 | **broken**: no end | **holds**: one end after line 4 (note 18) |
| P4 the speeds row, each speed outside the band | at 0.6 (slower), "dry after every note": **broken**, dry after 2 of 16 notes. At 0.15 (faster), "not wholly kept": holds (13 forced cuts) | |

Reported, not counted:
- **Speeds row:** at 0.6 s the ends are after notes 7 and 15, the ends of lines 2 and 4; at 0.15 s there are none. So the ends do differ.
- **Ends on the forecast rows are rare.** Across the 10 readings of P1, P3, P5 and P6 (five marked records, two tempos each), 4 ends were heard in all. Two of them were at a forecast place, both at the second tempo.

**The fifth object, pipe off (the control):**
- **C1:** A | A | A | A **holds**.
- **C2:** unmarked A B C A, no line end before the last note: **holds** (seen).
- **C3:** the opening's return falls most, +7.19 against +6.42: **holds** (seen at the letter level).
- **C4:** same lines at both speeds: true by construction, not counted.

**The fourth object** (every record passed the doubling check, B = 128 against 256):
- **F1, two steps:** +5.49 / +3.90 / +3.77, ratios 1.41 and 1.46. **Holds** (seen).
- **F2, A B C D:** +0.13. **Holds** (seen).
- **F3, A A A A:** +0.08. **Holds** (seen).
- **F4, late returns:** +4.01 / +4.56 / +4.95. **Holds** (seen).
- **F5, A B C A B C A at line 7:** +0.10. **Broken.** The load falls 5.49 at line 4, then stays low (1.34, 0.87, 0.77): by line 7 the phrase is known, and the opening's return there is no event.
- **F6, A B C A D at line 5:** −5.31, a rise. **Holds.**

## What it means, said plainly
1. **The tank hears almost no ends, inside its own band.** At 0.3 s, forced cuts fire 13 to 17 times on every marked record except A A A A. The tank's level after a drain stays above 17 bits (22 to 28 at lines 2 and 3), because a forced cut moves notes into the queue and the queue still weighs them. So the queue is seldom empty. Formulas expected this at 14:41: only what is cut is put away, so the tank runs dry late or not at all. That expectation came true. The forecast it did not change fails.
2. **The ruling's sentence applies:** "an object that hears an end only inside a narrow band of tempo has not explained endings." Here the tank hears few ends at either reading tempo. Only two are where forecast, both at the second tempo. At 0.6 s it heard two line ends (lines 2 and 4 of A B C A), but that is the slow side, where it forecast "dry after every note".
3. **On A B C A against A B C B, the tank does give the opening no special place, as forecast.** But it says nothing about either ending. **The fourth object grades them as it forecast.** So the row parts the two objects, but only because the tank fails to hear an end, not because the fourth object's grading is wrong. That grading was seen before it was counted.
4. **The fourth object's clean failure is ChatGPT's point, met in our own unit.** Once a loop has closed (A B C A), a second closing of the same loop (A B C A B C A) makes no fall. The fall in the load reads **first closure of a cycle**, not the end of a phrase.

## What this cannot say
- **These are made-up four-note lines, with one record for each pattern.** A row that holds says the object did what it forecast on that record, nothing about listeners or about whether music is good.
- **The readings of loose forecasts are judging research's,** fixed in RULES section 3 before reading. Two of them matter most here: "an end after line k" allows a lag of under a line, and "graded" is a ratio of 1.3. Different readings could move P5 and P3's grading half; the absence of ends on P1, P3 and P6 at 0.3 s does not depend on them.
- **Seen rows** (F1 to F4, C2, C3, and P2's shape) count for less.
- **Not read tonight:**
  - P3's generators and P1's table on 56-note records (part B);
  - the page as drafted on the pair's signed 14-note records (part C);
  - research vectors' merge and look-back (named changes, after the reading).
