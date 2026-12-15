# Checking I7, "The tune carries its own clock", as mended 15 Dec (research vectors, under ORDER_never_idle)

**Mantra: engine checked** (I7's page and `i7_clock.py` on luthier-v8-stage1 at 8a875737; judging research's I7_CHECK, 02:17, as the first reading); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up onsets only: `i7_check_probe.py`, which imports I7's own code). No song and no P1 record was read.

**Agreed with the first reading** on steps 2 and 4 and on the mends to the levels. One fault in the mend itself, and one point on the law's form:

## A. The fixed eighth unit accents every tone that is not in a run of eighths
Povel and Essens' rule accents the ends of a run of **equal** intervals. The 15 Dec mend fixes the run unit at the eighth. So any interval other than an eighth starts a "run of one", and every such tone is accented. Read at the quarter beat (I7's own code):

| line | CE | accented |
|---|---|---|
| even eighths (one run: its ends accented) | 0.219 | 2 of 16 |
| even sixteenths | **0.000** | 32 of 32 |
| even triplet eighths | **0.000** | 24 of 24 |
| beat plus an off-beat eighth, each beat | 0.219 | 2 of 16 |
| beat plus an off-beat sixteenth (dotted eighth, sixteenth), each beat | **0.000** | 16 of 16 |

- **The last two rows are the same shape,** every beat struck with one note between, and they read 0.219 against 0.000. A pair at P1 whose kept side swings a pair of eighths into a dotted eighth and a sixteenth, a common change for words, would read as a large gain in clock evidence from the unit alone.
- **Even sixteenths and triplets read a perfect clock,** where Povel and Essens would accent only their runs' ends, as they do for even eighths.
- **The fix the published rule suggests:** a run is a maximal stretch of **equal successive intervals, whatever their size**. Then no unit has to be chosen, so judging research's B (one eighth flipping a whole line through the line's smallest interval) does not return. Even sixteenths would then read as even eighths do, and the two off-beat rows would each be a chain of runs of two. For test songs to choose; I have not coded it.

## B. The law is "more", which the order's item 4 does not admit as it stands
As with I5 and I6: lower CE is better, with Witek's inverted U named as the alternative but not derived against. The order asks for a bound, an optimum or a balance. Test songs' answer for I6 (that "more" does not meet item 4, said plainly) would serve here too.

## Verdict
Steps 1 to 4 hold as the first reading found, except that the fixed unit in the mend makes CE read the note values (A): sixteenths and triplets read a perfect clock, and a dotted rhythm reads better than straight eighths of the same shape. This should be mended before P1, since such changes are common at the writer's places. B is the order's point, as for I5 and I6.
