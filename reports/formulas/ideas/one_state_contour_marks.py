"""one_state_contour_marks.py: the engine's two contour marks (27.48, fix 257) against ledger A26, on every made-up line.
(28 Dec, 22:04 ET wake.  A count, not an idea page.  For the rule that a ledger result be shown, on paper, to change
what the engine would write or refuse.  Research vectors, 20:31: "A26's orthant count would let the engine test a drawn
contour, with no share", and its one case 4 0 0 0 3 1.  This counts how many such cases there are.)

THE TWO MARKS, as fix 257 words them, taken here as a test of one line:
  (m1) the highest note falls in the first third of the line (of six notes: the first or second; if the top is sounded
       more than once, its first sounding is the one read);
  (m2) the line ends below its own mean pitch.
In the engine these are shares read from kept songs (m1 in 42% to 74% of lines), not a test.  Here they are a test only
so that they can be laid beside A26, which is a test.

A26 (proved; checked by research vectors): a line costs no more than its reverse for every body with "a high note is
dearer the lower the breath" if and only if the outer-pairs count holds (one_state_right_way_round.right_way).

FORECAST, written before the count is run (committed before the run; read once):
  F1. Of the lines that meet both marks, between 60% and 85% are the right way round for every body.
  F2. Of the lines that meet both marks, at most 1% are the WRONG way round for every body (but not none: 0 4 0 0 4 1
      meets both marks, by hand, and is wrong for every body).
  F3. Of the lines that are the right way round for every body, between 50% and 70% meet both marks.
No song is opened.  Every line of six notes on five heights, 15,625 of them.
"""
import itertools
from one_state_right_way_round import right_way, N, HEIGHTS


def marks(line):
    top = max(line)
    m1 = line.index(top) < N // 3
    m2 = line[-1] < sum(line) / N
    return m1, m2


if __name__ == "__main__":
    tab = {}
    for line in itertools.product(range(HEIGHTS), repeat=N):
        r, w = right_way(line), right_way(line[::-1])
        kind = "same" if (r and w) else "right" if r else "wrong" if w else "depends"
        m1, m2 = marks(line)
        tab[(m1 and m2, kind)] = tab.get((m1 and m2, kind), 0) + 1
        tab[("m1", m1, kind)] = tab.get(("m1", m1, kind), 0) + 1
    kinds = ["right", "wrong", "same", "depends"]
    both = sum(tab.get((True, k), 0) for k in kinds)
    print("lines meeting both marks:", both, "of", HEIGHTS ** N)
    for k in kinds:
        print(f"  {k:8s} {tab.get((True, k), 0):6d}  {100 * tab.get((True, k), 0) / both:5.1f}%")
    rt = tab.get((True, "right"), 0) + tab.get((False, "right"), 0)
    print("lines right for every body:", rt, "; meeting both marks:", tab.get((True, "right"), 0),
          f"({100 * tab.get((True, 'right'), 0) / rt:.1f}%)")
    print("lines failing a mark:", HEIGHTS ** N - both)
    for k in kinds:
        print(f"  {k:8s} {tab.get((False, k), 0):6d}")
    m1n = sum(tab.get(("m1", True, k), 0) for k in kinds)
    print("mark m1 alone:", m1n, {k: tab.get(("m1", True, k), 0) for k in kinds})
