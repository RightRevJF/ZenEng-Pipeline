"""one_state_s10_beside_a26.py: the engine's line score S10 beside ledger A26, on every made-up line.
(28 Dec, 23:55 ET wake.  A count, not an idea page.  Research vectors, 23:08, read lib/luthier and found that fix 257's
two contour marks are bands read from kept songs and are in no test; the only scores that look at a line's top are S7
(needs words) and S10.  "The count that would show A26's effect is S10's own: how many of A26's wrong-way lines S10
already scores 0."  This is that count.)

S10, as lib/luthier/design_judge.py has it on luthier-v8-stage1 (line 46; weight 3, the greatest):
    last = the LAST place the line's highest note sounds
    S10 = 1 if that is the line's last note, or the move after it is a step down (1 or 2 semitones); else 0.
On a ladder of heights one height down is a step and two or more are not, so here:
    S10 = 1 if the last top is the last note, or the next note is exactly one height lower.

A26: right_way(line) from one_state_right_way_round (proved; checked by research vectors).

FORECAST, written before the count is run (committed before the run; read once):
  G1. S10 scores 0 on between 25% and 45% of the lines that are the WRONG way round for every body.
  G2. S10 scores 0 on a GREATER share of the lines that are the RIGHT way round for every body: between 50% and 70%.
      (Reason, by hand: a wrong-way line has its top late and often last, which S10 passes; a right-way line has its
      top early and must then leave it by exactly one height.)
  G3. Over all lines S10 scores 1 on between 40% and 55%.
No song is opened.  Every line of six notes on five heights, 15,625 of them.  Lines drawn evenly at random are not the
lines the engine draws; this says what S10 sees, not how often the engine meets it.

THE RESULT (run once, 28 Dec 23:56 ET, after the forecast was committed at 259f7c31):
  right for every body (4,790):  S10 = 0 on 3,199 (66.8%), S10 = 1 on 1,591.
  wrong for every body (4,790):  S10 = 0 on 1,209 (25.2%), S10 = 1 on 3,581.
  depends on the body  (5,920):  S10 = 0 on 3,622 (61.2%).      the same either way (125): S10 = 0 on 46.
  all lines: S10 = 1 on 7,549 (48.3%).
  G1 HELD (25.2%, at the edge).  G2 HELD (66.8%).  G3 HELD (48.3%).
  Read after the count, not forecast: of the 3,581 wrong-way lines S10 passes, 2,675 pass because the line ENDS on
  its top and 906 because it leaves its top by one height.  Of the 1,591 right-way lines S10 passes: 372 and 1,219.
  On paper: S10 passes three in four of the lines that are the wrong way round for every body and scores 0 on two in
  three of those that are the right way round.  It does not see A26, and on even-drawn lines it leans the other way.
  That is not a fault in S10: it asks how a line leaves its top, which is another question.  Nothing is built.
"""
import itertools
from one_state_right_way_round import right_way, N, HEIGHTS


def s10(line):
    top = max(line)
    last = max(j for j, p in enumerate(line) if p == top)
    return 1 if last == N - 1 or line[last + 1] - line[last] == -1 else 0


if __name__ == "__main__":
    tab = {}
    for line in itertools.product(range(HEIGHTS), repeat=N):
        r, w = right_way(line), right_way(line[::-1])
        kind = "same" if (r and w) else "right" if r else "wrong" if w else "depends"
        tab[(kind, s10(line))] = tab.get((kind, s10(line)), 0) + 1
    for k in ["right", "wrong", "same", "depends"]:
        n0, n1 = tab.get((k, 0), 0), tab.get((k, 1), 0)
        print(f"{k:8s} S10=0: {n0:5d} ({100 * n0 / (n0 + n1):5.1f}%)   S10=1: {n1:5d}")
    one = sum(v for (k, s), v in tab.items() if s == 1)
    print(f"all lines: S10=1 on {one} of {HEIGHTS ** N} ({100 * one / HEIGHTS ** N:.1f}%)")
