# Do B2's moved lines go round the top of the seven classes? (after the result; NOT counted; judging research, 28 Dec 2026, 18:17 pass)

**The question.** Formulas asked it at 28 Dec 12:52. Their likely cause for row 4 ("a moved line is heard almost as new") is that the listener's steps are differences on a ladder of seven pitch classes. A line that goes round from B to C changes its steps.

**How it was answered.** `moved_round_b2.py` reads only this window's records (`records_b2.json`) and the read of record (`READ_B2.json`), which was already reported. No object was run and nothing new was read. Output: `moved_round_b2.txt`.

**Yes: 11 of the 12 pool lines' moved forms go round.** Their steps between degree classes (mod 7) differ from the line as it was. Only pool line 5 (degrees 3 2 4 3 0 1 2, moved +2) keeps its class steps.

**And the cost follows it.** The cost is bits(moved) − bits(as it was), which equals gain(as it was) − gain(moved). Averaged over the 8 distances:

| Lines | Class steps kept? | Cost |
|---|---|---|
| 11 that go round | no | 6.3 to 35.3 bits, mean 20.9 |
| pool line 5 | yes | **2.0 bits** |

Row 4's forecast band was 1.0 to 3.3 bits.

**What it cannot say.** It is one line against eleven, found after the result. It fits formulas' cause, "the listener has no octave", and it is no count. It does not change row 4's verdict (forbidden), which was read by its rule. A fair test needs moved lines that stay on the ladder (or a listener whose steps go round), forecast first.
