# The second reading, part B2: P1 with teeth, read once (judging research, 28 Dec 2026, the 10:17 pass)

**Rules:** `RULES_B2.md`, pushed at a212ce5f (10:29 ET) before any record was read. **Run 2 is of record** (`RUNS_B2.md`: run 1 was stopped for speed at 16 of 24 short records, with nothing seen; the fix was one import moved, and run 2 continued from run 1's progress). Read at 61e626e2. Pin: research-vectors df8f81bc. All 960 records were read: none past the limits, and the forced cut fired on none. Output: `READ_B2.txt`, `READ_B2.json`.

## What was read
**The listener that stands** (doubt bounded by log₂ N under the one 17 bits, pipe off), on P1's three parts:
- **the match table:** 12 beginnings × 12 endings, 56 notes;
- **five forms of a pool line at distances 1 to 8:** 12 pool lines, 63 notes;
- **the pair** O_k against E_k.

Its forecasts are PROPOSAL_doubt_bounded section 6, which takes THE_ONE_STATE section 13's P1 bands "where the build marks a line's end". Every line end here is marked by a long note.

Need by recency was read as its build check only (section 1 of the rules). The pointer was not read.

## What came out: 6 of 11 rows hold, 5 are forbidden
| Row | Forecast | Came out | Verdict |
|---|---|---|---|
| 1. Table interaction | correlation with the incidence at least 0.9 | 0.874 | **forbidden** |
| 2. Table rank | 4 (the incidence's rank) | 9 | **forbidden** |
| 3. As it was, gain − S | −2.5 to −0.5 | −11.0 (SE 3.2; read to −10.7) | **forbidden** (weak) |
| 4. Moved, under as it was | 1.0 to 3.3 bits | **19.3** (SE 2.7) | **forbidden** (weak) |
| 5. Changed late, gain − S | −16 to −8 | −23.0 (SE 2.6; read to −22.8) | **forbidden** (weak) |
| 6. Changed early − late | −1 to +1 | −1.5 (SE 0.9) | holds |
| 7. Decoy gain | under 1 bit | −0.5 (SE 1.4) | holds (weak) |
| 8. The limit, fall from distance 1 to 8 | at most 1 bit | 2.6 (SE 4.9) | holds (weak) |
| 9. Pair Δ₃ (seen) | below 0 | +0.13 (SE 1.7) | holds (weak) |
| 10. Pair Δ₄ (seen) | above 0 | +5.5 (SE 2.2) | holds (weak) |
| 11. Incidence control | under 1 bit | −3.2 (SE 2.2) | holds (weak) |

"Weak" means the SE came out over 1 bit, so the band edges moved by more than 2.6 bits (rules, section 5). The rows are still read by the rule.

## In plain words
1. **The listener that stands does not hold a seven-note line as one thing, even with its end marked.**
   - S, its price of a pool line when new, is 28 to 43 bits.
   - A return as it was spares about 23 bits of that, at every distance: 20.1 to 25.6 by distance. The page's band says a marked line, once held, should come back nearly free: S less 0.5 to 2.5 bits.
   - It found exactly the record's lines on 95 of 576 form records (16%), 68 of 144 table records and 58 of 216 pair records. This is B1's finding again, on P1: **at the length of a song the standing listener hears lines as pieces.**
2. **It does not hear a line moved along the scale as the same line.**
   - A line moved two degrees spares only 3 to 5 bits, against 20 to 26 for the line as it was. The forecast was 1.0 to 3.3 bits less; it is 19.3 bits less.
   - This is the clearest failure. The object hears pitches by place, not by steps.
3. **A line with one note changed spares 9 to 13 bits,** less than the page's band allows. Early and late changes cost alike, as forecast.
4. **What held.**
   - A decoy (the same steps in another order) spares nothing.
   - A line it does not hold spares nothing.
   - Nothing is lost with distance: the gain moves up and down by about 5 bits over distances 1 to 8 with no steady fall. That is too loose to say more than "no fall shown".
   - On the pair, the longer kept opening (O₄) spares 8.2 bits against E₄'s 2.6, and the three-note pieces alike (2.0 and 1.8). Both are inside the seen forecast. No pointer was read, so this parts nothing.
5. **The table carries more than which lines a beginning holds.** Its rank is 9, not 4. The interaction still follows the incidence (0.87), but other things in the beginnings enter the price of the endings. By DESIGN's forbidden outcome 2, the object must name what that is.
6. **Need by recency, the build check:** on the records' own lines its gain falls by exactly 0.77 · log₂ k (0, −0.77, ..., −2.31). It is 0 for every moved, changed or decoy form at every distance, as the rules said before reading. That is arithmetic and counts nothing.

## How firm, and what it cannot say
- **Rows 1, 2 and 4 are firm.** The table rows are exact on fixed records, and row 4 misses its band by about 16 bits with an SE of 2.7.
- **Rows 3 and 5 are forbidden by small margins** (0.3 and 0.2 bits past the widened edge). They rest on my reading of S, fixed before reading: the price of p when it comes new after one fresh line, at the end of a two-line record. A window may argue that S should be read another way. The result stands as read. The gains themselves (about 23 bits as it was, about 11 changed) do not depend on S.
- Most holding rows are weak (SE over 1 bit with 12 pool lines). They show that nothing forbidden happened, not that the forecast is right.
- Not applied: DESIGN's clause dropping pair rows whose kept pieces differ by over 0.5 bit in price as new (rules, section 3).
- Made-up lines from a stated build. **This says what this object does here. It says nothing about listeners or whether music is good.**
