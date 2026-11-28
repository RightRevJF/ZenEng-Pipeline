# 749.271, the seen 6/8 lyrics with the derived judge: the result

28 November 2026, 17:50 ET. Rule: PREDICTION_271.md (efb8184); the check on real tunes first (4f24046). Code 7a97e0d, mended at ecb1d56. Figures from `SEEN_271.json`, by `read_271_seen.py`. Song 69's package with and without LUTHIER_JUDGE_DERIVED=1.

**A fault of mine, mended before this read:** 7a97e0d wrote a "derived_judge" key (null) into every record, switch or no switch, and so broke the unset byte check (all four differed). ecb1d56 writes the key only where the switch is set. After the mend: songs 54, 55, 52 and song 53's Essen arm unset, byte for byte; the five 6/8 lyrics under the package without the switch give the same notes as before (records equal but for 749.265's flags on three); room files this engine's. The runs with the switch were made on 7a97e0d; the judge's own code is the same in both commits.

| Song's words | Pool without | Pool with | Pick | 6/8 marks the pick misses with the switch | Onsets on the beat, with (without) | On the first beat | Range | Old distance, watched | Bar rhythms in 16 bars, by section | Rhythm again, figure again, by section | Living builds inside J2, J3, J4, J5, in 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 52 | 195 | 234 | another | onsets on the beat, onsets on the first beat | 0.367 (0.453) | 0.187 (0.236) | 11 (10) | 4.168 (3.307) | [] | 0.462, 0.115 | 65.5, 88.0, 99.9, 93.3 |
| 61 | 370 | 168 | the same | none | 0.456 (0.456) | 0.253 (0.253) | 12 (12) | 2.738 (2.738) | [11, 12] | 0.391, 0.165 | 46.7, 98.9, 99.3, 92.0 |
| 50 | 299 | 77 | the same | none | 0.437 (0.437) | 0.235 (0.235) | 12 (12) | 3.333 (3.333) | [12, 7, 12, 12] | 0.425, 0.056 | 22.5, 96.1, 99.0, 83.9 |
| 49 | 310 | 122 | another | onsets on the first beat | 0.401 (0.438) | 0.203 (0.236) | 11 (12) | 3.828 (3.024) | [6, 7, 6, 7, 7] | 0.562, 0.241 | 39.0, 96.5, 97.7, 90.8 |
| 58 | 168 | 263 | the same | none | 0.425 (0.425) | 0.218 (0.218) | 18 (18) | 2.897 (2.897) | [9, 9, 8] | 0.471, 0.133 | 100.0, 75.6, 100.0, 89.1 |

- **Pools: met.** 77 to 263 with the switch (10 needed). The switch is in each record and the judge ran.
- **"No 6/8 mark worse": NOT met at two of five.** With the switch the pick changes on songs 52 and 49, and the new pick misses the package's marks on onsets on the beat (song 52: 0.367 against 0.453 without) and on the bar's first beat (0.187 and 0.203). On songs 61, 50 and 58 the pick is the same build as before and nothing moves.
- **What those two marks are:** figures counted on the folk table. The derived judge asks only that the first eighth holds at least as many onsets as the fourth and the fourth as the rest (J3), and those picks meet that; it cannot say how many, because no derivation fixes a size. So the old joint gate was, among other things, keeping the metre firm, and the thin judge does not.
- **Which quantity does the work:** J2, the range. 22.5 to 100 in 100 of living builds are inside it; J3, J4 and J5 pass 76 to 100.
- **Watched, as asked:** the old distance of the new picks is 4.168 and 3.828 (outside the old gate, 3.574); bar rhythms in a section's first 16 bars run 6 to 12; rhythm again by section 0.391 to 0.562, figure again 0.056 to 0.241.

**By the rule this mark is missed and I record it so.** Whether the two package marks stay as gates beside the derived judge (they are counts of songs), or a size for the beats is attempted by derivation, is for the songwriting session and the writer.
