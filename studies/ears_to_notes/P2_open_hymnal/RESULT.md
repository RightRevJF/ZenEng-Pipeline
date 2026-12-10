# P2 (small, first) result: tunes that hold the line's last stressed syllable were printed more (maintainer, 10 Dec 2026, 16:05 ET)

Rule and predictions: `PREDICTION.md`, committed before any reading; `run_p2.py` committed before any reading (one path fault of mine mended before any number came out). 199 tune names asked of Hymnary's CSV export at six seconds a request; 167 answered with rows; **119 tunes** have a year, printings under exactly that title, and a readable stanza 1. Raw files outside the repository.

| reading | tunes | rho with printings (year and bar length held) | p | by the rule |
|---|---|---|---|---|
| **KEY_HELD_HIGH** | 119 | **+0.297** | 0.001 | **PASS** (predicted about +0.1) |
| KEY_HELD (its half: held) | 119 | **+0.376** | 0.00003 | pass (predicted near zero: **wrong**) |
| KEY_HIGH (its half: near the line's top) | 119 | −0.002 | 0.98 | out |
| RUN_GOES | 55 | +0.205 | 0.13 | unsettled |
| RUN_MOVES_UNDER | 54 | −0.279 | 0.04 | out (predicted positive: **wrong**) |

**Read after the rule (not in it, so weaker):** KEY_HELD holds its sign in every part: tunes before 1700 +0.35 (38), 1700 to 1839 +0.46 (36), 1840 on +0.32 (45); 4/4 +0.37 (86), other metres +0.39 (33). Median printings by quarter of KEY_HELD, lowest to highest: 116, 125, 302, 546.

**What it shows.** The whole of it is the hold. Among whole hymn tunes with their words, those in which the last stressed syllable of a line is held half again the line's median note or more were printed in more hymnals, age held. Height adds nothing here. This is the first reading drawn from the writer's own choices (P1's hand edits: the last stressed syllable held longer in 6 of 6 lines) that also follows another ear, and it agrees with LINE_END_HOLD passing the damage tests on Hooktheory and CoCoPops.
**What could be fooling it (to be removed before anyone calls it found).**
1. **Fermatas.** German chorales mark a line's end with a fermata over a quarter note; the hold is sung but not written, so they read 0.0 (EIN FESTE BURG, VOM HIMMEL HOCH). They are also less printed in Hymnary's mostly American hymnals. The era split still holds inside the pre-1700 tunes, but this must be read with fermatas counted as holds.
2. **Title matching.** The printings are the largest count under exactly the tune's name; EIN FESTE BURG reads 11, which is surely a variant spelling's entry. Noise of this kind should weaken a result, not make one, unless it falls on one style.
3. **Style.** American gospel hymns hold their line ends and fill American hymnals. Year is held; style is not.
4. **119 tunes, one corpus.**
**Test 3 at home, said plainly:** LINE_END_HOLD on our rated songs: 55 (a nine) 0.61, 70 (6.6) 0.54, 54 (a nine) 0.48, 52 (a nine) 0.42, the Gardener original 0.39, V3 (5.5) 0.21, 76 (6.4) 0.02. It puts the two weakest lowest and the original above V3; it does not put song 70 below the nines. A floor with a slope, not a ranking.
