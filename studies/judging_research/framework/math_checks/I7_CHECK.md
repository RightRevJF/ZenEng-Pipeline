# Checking I7: "The tune carries its own clock", as mended (judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I7's page, `i7_clock.py` and the I7 rows of `FALSIFYING_PAIRS.md` on main at dc96f0be; selftest 6 of 6 reproduces); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines only: `i7_check.py`, output in `i7_check_output.txt`). No song, no P1 record and no rated record was read.

| step | holds? | why |
|---|---|---|
| 1. the accents (Povel and Essens) | **holds as published; outside the model's domain on sung lines** | B: the run unit is each line's smallest gap |
| 2. the counter-evidence | **the formula holds; two things besides the clock move it** | C (where the line breaks), E (held notes) |
| mend of 20:22: least CE over the metre's levels | **lets a line escape its felt beat; metres get unequal chances** | A, F |
| 3. the law, lower CE better | **assumed (axiom 4); CE does not order syncopation** | G; D |
| 4. invariance (tempo, key) | **holds** | the selftest's scaled copy |
| 5. the alternative named (Witek) | **holds as wording; I7-c cannot decide it under the present code** | B, G |

## A. Reading the half-note level lets syncopation between beats 1 and 3 vanish
- A 4/4 line with every onset on beat 1 or 3 and every other onset off the quarter grid (0, 0.75, 1.25, 2, ...) reads **CE 0.000 at the half level**; at the quarter beat it reads 0.500.
- So it reads better than straight quarters (0.188). The listener's felt beat in 4/4 is the quarter; the half level was added to save half notes, but it also forgives anything between the half-note ticks.

## B. The run unit is the line's own smallest gap, so one eighth note flips a whole line
- Povel and Essens' patterns all contained their unit interval. A sung line of even quarters has no shorter gap, so the whole line is one run and only its ends are accented.
- **Straight quarters 0.188; the same with one eighth added anywhere (3.5 or 6.5), or one dotted rhythm: 0.000.** One syllable, at P1's scale, moves CE by its whole straight-line value.
- **G, the direction:** straight 0.188, one anticipation **0.156**, two 0.312, three 0.469, four 0.562. One anticipation reads better than none, because its eighth breaks the run. So under the present code CE is not monotone in syncopation, and I7-c's "straight against tresillo" is decided by whether either side holds an eighth.

## C. Where the line breaks moves CE with the rhythm unchanged
- Sixteen even quarters: one line **0.219**, two lines of eight **0.188**, four lines of four **0.125**. Each line's ends are accented, so shorter lines read better.

## D. What CE mostly reads
- 1,986 random made-up 4/4 lines (two bars, eighth grid): **r(CE, share of quarter beats where no note begins) = 0.845**; r(CE, share of onsets off the beat) = 0.423; r(CE, number of notes) = −0.571.
- So CE's level is mostly how many beats begin a note: held notes, rests and density, more than syncopation.

## E. Held notes (the page's stated limit, measured)
- A note held over three beats: 0.312 against straight 0.188. **Split by one extra syllable: 0.219.** A ballad line (half, half, whole held): 0.250; the whole restruck: 0.150.
- At P1 a word choice often adds or drops a syllable on a held note. That changes CE without any change to the clock the line implies.

## F. One idea in three metres reads differently (bears on falsifier 2, B4)
- One note a bar: 4/4 **0.500**, 3/4 **0.650**, 6/8 **0.500**. Long-short: 4/4 half+half **0.167**, 3/4 half+quarter **0.375**, 6/8 quarter+eighth **0.000**.
- 4/4 gets two levels and the least is taken; 3/4 and 6/8 get one. Across songs (B4), the rank partly reads the metre.

## H. A probe of the first mend (not I7's code)
With the run unit fixed at the eighth for every line and the quarter level only: straight 0.000, one eighth added 0.000, one anticipation 0.156, two 0.312, tresillo 0.500, the off-grid line of A 0.500, the held note 0.250. CE then rises with syncopation, A's escape closes, and I7-c becomes the clean test against Witek that the page wants. Held notes (E) and line breaks (C) remain.

## Verdict on I7's steps (as mended)
- **Steps 4 and 5 hold. Step 1 holds as Povel and Essens published it**, but a sung line need not contain the unit their patterns always held (B).
- **The 20:22 mend overreaches (A, F).** **Step 2's quantity reads line breaks and held notes besides the clock (C, E), and mostly reads how many beats begin a note (D).** Step 3 is assumed, as the page says.
- **Back to test songs. No reading on P1 until:**
  1. **Run unit:** one fixed unit (the metre's subdivision, the eighth in 4/4, 3/4 and 6/8), the same for both sides of a pair.
  2. **Level:** read at the declared beat (4/4 quarter, 3/4 quarter, 6/8 dotted quarter). If half notes need saving, say how a listener's beat would move, and hold it fixed for both sides of a pair.
  3. **Lines and syllables:** at P1, take only pairs whose line breaks are the same. Report apart the pairs whose sides differ in syllable count on a held note (as in I4's check D).
  4. **B4:** hold the metre fixed or control for it, and state that CE's level reads beat coverage (D).
