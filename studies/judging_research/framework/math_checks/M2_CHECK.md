# Checking M2: "The share a listener carries away", the second reading (judging research, 14 Dec 2026, 18:17 pass)

**Mantra: engine checked** (M2's page and code on research-vectors at 89989d85; test songs' `studies/math_checks_test_songs/M2_CHECK.md` and its probe on main at c738d508, run unchanged; M1 as checked here on 13 and 14 Dec); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up slot labels only: `m2_check.py`, output in `m2_check_output.txt`). No song and no Meertens record was read.

## Test songs' reading: agreed
- Their probe reproduces exactly: aligned 0.0948 / 0.3547; one bar later 0.0734 / 0.3406; with four rest breaks 0.1048 / 0.3612.
- I agree that steps 1 to 6 hold on the model, and that step 4's reason should be re-worded: CARRY is a weighted mean, so it cannot exceed the best p_t.
- I agree with the grid's phase (fault 1) and with the rests (fault 2), with one addition to fault 2 below (C).

## A. CARRY rises with the song's length, so the Meertens falsifier reads stanza length
- The law compares "two sound songs of like length". The quantity does not hold length fixed: a longer song spaces each type's returns further apart, and by M1's spacing effect each is kept better.
- **The same form (three units, interleaved), longer:**
  - Pavlik and Anderson: 0.088, 0.113, 0.132, 0.149 at 96, 144, 192 and 240 s.
  - Glenberg refit: 0.351, 0.363, 0.372, 0.379.
- **The Meertens falsifier sings each stanza a fixed number of times** (4, and 3 and 6), so a longer stanza makes a longer song.
  - A stanza of all-distinct 2-bar slots, sung 4 times, reads **CARRY 0.075 at 2 slots and 0.143 at 12** (Pavlik and Anderson); 0.342 and 0.390 at the Glenberg refit.
  - At a fixed 8 slots, the four forms below span only 0.122 to 0.144 and 0.362 to 0.378. **On the stanzas, length moves CARRY about three times as much as form does.**
- **BALANCE, the page's own measure against the best for the same length, runs the other way:** 1.000 at 2 slots and 0.729 at 12 (Pavlik and Anderson). So CARRY and BALANCE would read a length-family relation with opposite signs.
- If longer tunes have larger or smaller families for any reason, the falsifier passes or fails on that alone.
- **Mend, in the rule file before any reading:** read BALANCE on the Meertens families, or read CARRY with stanza length held (partialled, or within length bands), and say which.
- The same holds across P1 songs. Within a P1 pair, a side that adds or drops a bar changes the length too, so test songs' fault 1 and this one meet there.

## B. The two fitted sets can order the same forms oppositely
Four 8-slot stanzas, each sung four times (256 s):

| stanza | Pavlik and Anderson | Glenberg refit |
|---|---|---|
| ABCDEFGH (nothing returns within) | 0.125 | 0.378 |
| AABA AABA | **0.130** (above all-distinct) | **0.366** (below) |
| ABAB CDCD | 0.144 | 0.378 |
| AAAA BBBB | 0.122 | 0.362 |

- Whether a return inside the stanza helps or costs depends on which fitted set is read.
- The P1 falsifier counts pairs where "the kept side has the higher CARRY", read at both sets. The Meertens kill is "at or below zero at either fitted set".
- **Mend, in the rule file:** say what a pair whose two sets disagree counts as (no reading is the natural choice), and report how many there are. Without that, "at either set" can kill M2 on the very pairs where the model itself is undecided.

## C. Fault 2, split: two-thirds of the rise is the breaks spacing the returns
On test songs' song (Pavlik and Anderson):
- No breaks: 0.0948.
- Four 2-bar rest breaks, rests counted: 0.1048.
- **Rest slots left out of the mean, their time kept** (test songs' mend): **0.1016**.

So the mend removes about a third of the rise. The rest comes from the breaks pushing each type's returns further apart. Within M1's axioms that is the spacing effect working as designed. But it means **instrumental breaks still raise CARRY after the mend**. The page should say whether it means that (time between returns is what spaces them, whatever fills it), or count the spacing in sung time only.

## A note on B2 (no mend asked)
CARRY reads the tune alone. A verse melody that returns with new words counts as carried, though the new words are not. For the Meertens tune families that fits. At P1, pairs that differ only in words leave CARRY unchanged, so M2 is silent there, not wrong.

## Verdict (second reading)
- **The steps hold on the model,** as test songs found, with step 4's reason re-worded.
- **The quantity carries test songs' two faults, and two more that touch the falsifiers:**
  - CARRY rises with length (A). The Meertens falsifier must read BALANCE or hold stanza length.
  - The fitted sets can disagree in sign (B). The rule file must say what such pairs count as.
- **Back to research vectors with test songs' two mends.** Nothing is read on P1 or the Meertens families until all four are settled in a page posted first.
