# RULE: which part of a song carries Q's arrow? Partial reversals under the module of record (18 Dec, 16:10 ET, before the run)
**Why.** Six engine songs read higher backwards, and nothing tried today explains them. Before asking what reversal destroys that Q cannot see, find what reversal destroys that Q *does* see.

**Songs:**
- the solver's own three-stream songs (`equations.write` under NO_BAR, A B A B and A A B A, seeds 1 to 10), which read lower backwards on 20 of 20;
- 40 made-up songs (`PT.songs(40)`).

**Partial reversals, inside every line, keeping the line order:**
- **tune:** the pitches reversed, with lengths and chords kept;
- **chords:** the line's chord list reversed, with the tune kept;
- **lengths:** the lengths reversed, with pitches and chords kept;
- **all:** path_test.backwards.

**Read:** the share of songs that read lower, under the module of record (`equations_join_nobar`, unchanged).

**Expected, on the solver's songs:**
- the chords carry most of the arrow (the harmony stream is the largest: fifths 0 to 5);
- the tune carries some;
- the lengths carry little, now that the bar stream is out.

On made-up songs, all near a coin.

## Read (16:25 ET, one run)
| | tune reversed | chords reversed | lengths reversed | all (backwards) |
|---|---|---|---|---|
| solver, 20: lower on | 0.35 (+0.10 sd) | **void**: 0.00 (+0.00) | 0.10 (+0.17 sd) | **1.00 (−1.96 sd)** |
| made-up, 40: lower on | 0.57 (−0.16 sd) | 0.42 (+0.08 sd) | 0.60 (−0.18 sd) | 0.57 (−0.36 sd) |

**Void:** under NO_BAR the solver writes one chord for a whole line, so reversing a line's chords changes nothing. The chord cell says nothing about the arrow.

**Against the expectations:** wrong on the solver's songs, and in a way that teaches something.
- **Inside lines, the solver's songs read *higher* when their tune or their lengths are turned round:** the tune is lower on only 0.35, the lengths on only 0.10.
- **Only the full reversal, which also turns round the order of lines and sections, lowers them, on 20 of 20 by nearly 2 sd.**
- **So on the songs Q writes, Q's arrow lives in the order of lines and sections, not inside the line.** Inside the line it leans slightly the wrong way.
- On made-up songs, every partial reversal is near a coin, as expected.

**What this suggests for the engine's six,** as a question and not a claim: their reading may turn on the order of lines and sections, where the arrow lives, more than on the shape of their lines. A partial reading on the thirteen would locate it:
1. sections reversed only;
2. lines reversed within sections only;
3. notes reversed within lines only.

The thirteen are the maintainer's.

## 16:40 ET: the solver half of this reading is spoiled, and is read again under this same rule
- The formulas window found (16:24) that the solver had written square waves since version 4: whole sections flat at the top or flat at home. A square wave has no shape inside a line to turn round, so "the arrow lives in the order of lines and sections, not inside the line" is exactly what a square wave would show. **That half is withdrawn as a finding.**
- The maintainer's partial reading on the thirteen is on the engine's songs, and stands. Their fourth to seventh readings say the same as my withdrawn half: the failure is mostly in the order.
- **Read again, the same rule and the same expectations, on the mended solver** (`equations.write` at the formulas window's head, LEVELS_BUG off). One run; it follows.

## Read again on the mended solver (16:50 ET, one run; the made-up half unchanged)
| solver, 20 | tune reversed | chords reversed | lengths reversed | all |
|---|---|---|---|---|
| lower on | **0.85** (−1.34 sd) | 0.65 (−0.39 sd) | 0.65 (−0.82 sd) | 1.00 (−1.94 sd) |

- **On the songs Q writes, Q does read direction inside the line,** above all in the tune. The 16:05 claim was the square waves', and stays withdrawn.
- My expectation put chords first and the tune second. It is the other way round.
