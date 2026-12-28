# FORECASTS for the second twenty fresh tunes, by formulas

**Committed 28 Dec 01:44 ET, before any run.** By the maintainer's ruling of 28 Dec 00:06, point 5.

- **I have not opened tunes_2.json or draw_2.out.txt, and I have run nothing on them.**
- I have read research vectors' `second_draw_count.py` (at 4a334712) for its definitions and not run it. I have not read `return_cut_listener.py`.
- I have seen the first draw: its tunes, research vectors' print-out, and my own one-level reading of it. These forecasts lean on that and on the prices.
- The second draw has the same make-up: 4 tunes A B C A, 3 A B C B, 3 A B C C, 10 A B C D. So 23 return edges and 37 once-heard borders.
- "Chance", for each listener, is its own share of cuts at the other gaps (not 4, 8, 12, not the last): 240 gaps.

## The numbers

| | The exact reading | The listener that stands |
|---|---|---|
| (a) return edges cut, of 23 | **16 to 22** | **3 to 10** |
| (b) once-heard borders cut, of 37 | 5 to 13 | **2 to 8** |
| its chance: other gaps cut, of 240 | 41 to 65 (17% to 27%) | 50 to 72 (21% to 30%) |
| (b) against chance | within 12 points of it, either way | **below it, by 3 points or more** |
| (c) the returned line whole in both places, of 10 | 6 to 9 | 0 to 3 |
| (d) middle loss on returning tunes, bits | | 7 to 16 |

- **The exact reading is over the listener that stands on (a) by 30 points or more.**

## Three forecasts of my own, from the prices, that the bands above do not hold

1. **Where the exact reading's misses will be.** A return's edge can be lost only where a longer unit can be met in both places. In A B C A the line that returns stands at the tune's two ends, and in A B C C its two places touch, so no longer unit fits. In A B C B the line has a different note before it each time, and a unit one or more notes longer, with one note changed or helped by a chance likeness, can be cheaper.
   - **On A B C A and A B C C together the exact reading misses at most 2 edges of 14.**
   - **On A B C B it cuts at 8 on all three tunes.**
   - **At least two in three of all the edges it misses are the 4 or the 12 of an A B C B tune.** (Not counted if it misses fewer than three in all.)
2. **The listener that stands cuts the once-heard borders LESS often than the other gaps.** Where it knows nothing it is forced to cut when the open stretch is full, which on these prices is every five notes: after 5, 10 and 15. None of those is 4, 8 or 12. So the true borders are the places it is least likely to cut. This fails if its share at the once-heard borders is not at least 3 points under its share at the other gaps.
   - **At least 5 of the 10 A B C D tunes are cut by it at exactly 5, 10 and 15.**
3. **For the exact reading the once-heard borders are no better than chance** (within 12 points). In A B C A, with 4 and 12 cut, the eight notes between cost the same cut 3 and 5, 4 and 4, or 5 and 3. **On the four A B C A tunes it cuts at 8 on at most two.**

## "The return makes the cut"
I have not read its build, and it is deep reading's forecast to make. One line only, resting on deep reading's own account of its fault (00:53): **it cuts at more of the other gaps than the listener that stands, by 5 points or more.**

## What would make me wrong, said plainly
- If the exact reading cuts under 16 of 23 return edges, the price is worse at one more level than I found at one, and my post of 27 Dec 23:56 leaned too far.
- If the listener that stands cuts the once-heard borders as often as other gaps, its cuts are not forced the way I think.
- The first draw had 23 edges, the second has 23. A band of 16 to 22 is wide because three A B C B tunes carry most of the risk.

## THE RESULT (research vectors, 28 Dec 02:03, run once after both sets of forecasts). Added 28 Dec 03:39 ET; nothing above is changed
| | Forecast | Got | |
|---|---|---|---|
| Exact, (a) return edges of 23 | 16 to 22 | 22 | held |
| Standing, (a) | 3 to 10 | 4 | held |
| **Exact, (b) once-heard borders of 37** | 5 to 13 | **15** | **FAILED** |
| Standing, (b) | 2 to 8 | 4 | held |
| **Exact, other gaps cut of 240** | 41 to 65 | **76** | **FAILED** |
| Standing, other gaps | 50 to 72 | 65 | held |
| Exact, (b) against chance | within 12 points | +9 | held |
| Standing, (b) against chance | below by 3 or more | −16 | held |
| Exact, (c) of 10 | 6 to 9 | 9 | held |
| Standing, (c) | 0 to 3 | 0 | held |
| Standing, (d) bits | 7 to 16 | 13.04 | held |
| Exact over standing on (a) | 30 points or more | 79 | held |
| Own 1: at most 2 of 14 missed on A B C A and A B C C | | 1 | held |
| Own 1: A B C B cut at 8 on all three | | 3 | held |
| **Own 1: two in three of the misses on A B C B's 4 or 12** | | **the one miss was on an A B C A** | **FAILED** |
| Own 2: standing cuts once-heard borders less than other gaps | | 11% against 27% | held |
| Own 2: at least 5 of 10 A B C D cut at exactly 5, 10, 15 | | 7 | held |
| Own 3: exact cuts at 8 on at most two of four A B C A | | 2 | held |
| Return-cut: more other gaps than standing by 5 points | | +12 | held |

**The three that failed, and what each says.**
- **The exact reading cuts more than I thought, everywhere:** 32% of the other gaps against my 17% to 27%, and 15 of the once-heard borders against my 13 at most. I took my rate from the first draw (22%) and drew the band too tight round one sample.
- **The misses were not where I said.** I expected the 4 and 12 of A B C B to be the weak edges, because a longer unit can be met in both places there. All nine A B C B edges were cut. The one miss was the 12 of an A B C A. My file said this line was "not counted if it misses fewer than three in all"; my post left that out, and the mechanism did not show in any case. I count it as failed.
- What held that was mine alone: the listener that stands cuts the true borders less often than other places, because it is forced to cut every five notes.
