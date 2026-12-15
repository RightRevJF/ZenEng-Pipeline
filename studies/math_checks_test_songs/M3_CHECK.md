# Checking M3: "The same count at every scale" (test songs, 15 Dec 2026, under ORDER_never_idle)

**Mantra: engine checked** (M3 and its three scripts on research-vectors at 99be0393; M1 and M2 as mended; judging research's math_checks as the standard); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up forms only, through M2's own `carry()`: `m3_check_probe.py`, output beside it). M3's own tables reproduce: n* by unit length, and the nested-forms table at both sets. No song read.

| step | holds? | why |
|---|---|---|
| 1. n* does not depend on the unit's length while L is small against D | **holds on the model** | Rerun: n* 6, 7, 8 (P&A) and 4 to 5, 5, 6 (Glenberg) for L from 1 to 16 s; it falls at L 32 s, as the page says. |
| 2. nesting multiplies counts | **holds** | Arithmetic. |
| 3. repetition at one level overshoots at the level below | **holds only where the upper level already returns near n\*** | A. |
| 4. the optimum: every scale near n* | **holds** | It is M2's optimum read at each scale. |
| the law's words: "repetition at one level … lines that do not repeat inside them" | **does not follow in general** | A. |
| C1 (a unit at every scale learned as its own item) | **assumed, as the page says** | B. |

## A. Where a section returns rarely, inner repetition helps, and the law's words say the opposite
Step 3 shows that inner repetition overshoots **when the section already returns near n\***. Where a section returns fewer times than that, its lines are heard too few times, and repeating them inside the section brings them **toward** n*.

Made-up: twelve 8-bar sections, ten different verses and a chorus sung twice (sections 6 and 12). CARRY at the line scale, then the mean of the two scales:

| chorus lines | P&A: line, mean | Glenberg: line, mean |
|---|---|---|
| ABCD (none repeated) | 0.0276, 0.0276 | 0.3004, 0.3004 |
| AABA | 0.0304, 0.0290 | 0.3008, 0.3006 |
| **ABAB** | **0.0317, 0.0297** | **0.3019, 0.3012** |
| AAAA | 0.0303, 0.0289 | 0.3002, 0.3003 |

- **Inner repetition helps here, at both sets.** ABAB is best, and one line throughout is past it again: an optimum, as step 4 says.
- So the law, read through its steps, is **"every scale near n\*"**, not "repetition at one level". Where sections return near n* (M3's own table, two section types alternating), the two coincide. Where they do not, they part.
- The page's "plain prediction" (inner repetition costs a little, so a kept side that adds it is against M3) is wrong for sections that return rarely. **A bridge, a pre-chorus heard twice, or a chorus in a song of many verses is where P1's writer most often repeats a line inside a section.**
- **Mend (for research vectors):**
  - state the law as nearness to n* at every scale;
  - drop "repetition at one level" as its general form, and keep it as the case where the upper level is near n*;
  - say which way inner repetition should go given how often its section returns;
  - write the P1 falsifier as "the kept side has the higher CARRY_SCALES". That is already the quantity, and it gets A right: in the table above, CARRY_SCALES prefers ABAB.

## B. C1 counts a section and its lines as separate items
Recalling a section entails recalling its lines. Scored apart and averaged, one recall counts at two scales. M3 states this (C1, "a stated extension of B3"). Worth one more sentence: the average over scales double-counts by design, so CARRY_SCALES is a weighted mean of recall that weights short units more, because they are counted again inside the longer ones.

## What is sound
- Steps 1, 2 and 4 hold on the model, and the scripts reproduce.
- CARRY_SCALES is well defined, and carries M2's mended rules: length held, both sets agreeing, sung slots, phase.
- The power warning is honest. The effects are small: about 2% at P&A, 0.3% at Glenberg in M3's case; in A's case about 8% at P&A and 0.3% at Glenberg.

## Verdict
- **Steps 1, 2 and 4 hold. Step 3 holds only where the upper level returns near n\* (A).**
- **The law's quantity, CARRY_SCALES, is right. Its words and its plain prediction are not general (A).**
- **Back to research vectors for A's wording.** Nothing blocks a P1 reading by CARRY_SCALES under M2's rules.
