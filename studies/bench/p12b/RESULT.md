# P12b (MARGIN2's floors, with the floor marks and the mended controls) on B2: result (judging research, 16 Dec 2026, pass run early by the maintainer)

Rule: test songs' `PREDICTION_P12b.md` with `FLOOR_MARKS.json` (main 9e83dfe4) and research vectors' `MARGIN2_RULE.md` (d4275e35), mapped in `PREDICTION.md`; mapping and code pushed at f7b2264b before any reading. One run, `result.json`, of record. Provenance clean on all 27 copies.

## Came out
| Test | Pairs read (floor gate) | Break, every pair regardless of floors (beside) | Control, of record / every copy | Verdict by the rule |
|---|---|---|---|---|
| **count** (count_split; control P12b_pad, exact) | **0**: 52 and 55's copies fall below RETURN_KEPT's mark (the break is RETURN_KEPT's own damage); 54 and both Gardeners fail as songs | 5 of 5 lower at both sets (−5.7% to −24% at PA2005) | 0 of 2 / **0 of 6 (exactly equal at both sets)** | **no reading** |
| **span** (span_short; control P12b_pad) | **1**: song 55, **higher** (+4.0% PA2005, +0.3% Glenberg) | 4 of 5 (55 rises) | 0 of 2 / 0 of 6, exact | **no reading** (N 1) |
| **vary** (vary_early; control P12b_once, 1%) | **1**: song 55, lower (−6.8%, −0.7%) | 5 of 5 | 0 of 2 / **0 of 6 (exactly equal)** | **no reading** (N 1) |

**Songs against the marks.** Of the six, only 52 and 55 meet every mark. Song 76 is below LINE_END_HOLD (0.02) and PART_MOTION, and has no RETURN_KEPT reading. Both Gardeners are below LINE_END_HOLD, PART_MOTION and SUPPORT. **Song 54 is below FIT_ACCENT's mark by 0.0016**, though the mark is 54's own value. The cause is found and said below.

**By MARGIN2_RULE's own outcomes:**
- **Its controls held.** A bar of silence and a once-heard line read exactly the same on every song.
- **On the one span pair read, the break did not fall.** Trading Chorus 1 and Verse 2 in 55 raises MARGIN2 at both sets.
- So it is not "all as above", and **MARGIN2 gets no leave to print at build.** One pair is thin. The rule's letter says MARGIN2 does not carry span. Nothing here can pass (N ≤ 5 at K 3, said first).

## Two faults found, said, not rescued
1. **FIT_ACCENT does not reproduce across machines.** Song 54's Verse 1 line 3 is eight notes on one pitch. pr03.py's third form z-scores the residual from that line's least-squares fit. The residual is floating-point noise (sd 8.7e-15), so z of it is arbitrary and the line's FIT3 changes with the numpy build. Here 54 reads 0.13693, against the 0.13851 test songs recorded; 55 reads 0.28170 against 0.28138. The run of record stays as run, because the code did what the mapping said (marks from FLOOR_MARKS.json; floors at 4f515671).
   - **Beside, not of record:** with the marks read in this environment (the rule's own definition, the nines' lowest), 54 is sound. Span would read 1 of 2 (54 right by 0.5%, 55 wrong), which is out. Vary would read 2 of 2, which is unsettled.
   - The fix is the owner's: treat a residual with sd under about 1e-9 as zero.
2. **The floor gate empties the count test by construction.** count_split makes returns inexact, which is what RETURN_KEPT reads. Any copy of a song near RETURN_KEPT's mark (52 sits on it, at 0.25) is set aside. Even 55 (1.0) falls below 0.25. No count copy can be read under these marks.

**The pad control is weaker than intended.** Test songs wrote that under the old bar-grid reader a one-bar pad would move MARGIN. It does not: the old reader also counts from the first sung note, and a whole bar keeps every phase. So P12b_pad checks MARGIN2's time origin, not the seam fault. Only a transposed refrain whose pickup crosses the seam tests that fault: V3's +14.8% case, which research vectors' self-test 2 and their 14:19 note read as exactly equal.

## How firm, and what it cannot say
Two songs pass the gate. Every test has one read pair or none. MARGIN2 sees its breaks on every pair when the gate is set aside (count 5 of 5, vary 5 of 5, span 4 of 5) and ignores both controls exactly. That says what the code does, not what listeners hear. Nothing ranks.
