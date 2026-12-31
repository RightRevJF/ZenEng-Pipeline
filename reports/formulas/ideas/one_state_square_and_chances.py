"""For codes' page 2, section 3 (asked 31 Dec 11:02 ET): "is 'square, so equal counts' right as
written, and does anything square have an arrow under your learners?"   Made-up joins and
letter forms only.

BY HAND, before the run:
  (i) is right as written.  At a join, write a table with a row for each beginning and a
  column for each ending, marked where the two make a song.  Forwards he must tell apart the
  DIFFERENT ROWS, backwards the DIFFERENT COLUMNS.  If the join is square the table is a set
  of full blocks, and there are as many different rows as blocks and as many different
  columns.  Not square: rows {a}, {b}, {a, b} are three, and the columns are two.
  (ii) is right: for a linear tie, if u v, u v' and u' v are songs then so is
  u' v' = u' v - u v + u v'.  The same line shows it for moves (a linear tie shifted).

  BUT the proof is for a hearer who CHECKS.  For one who carries CHANCES, forwards he must
  tell apart the rows that differ after each is scaled to sum to one, and backwards the
  columns likewise.  A square join, every beginning with every ending, can then lean.

FORECASTS (written 31 Dec 11:3x ET, before any run):
  F1  one square join, three beginnings equally likely, two endings, with chances of the
      first ending 0.9, 0.5, 0.1: forwards 3, backwards 2, arrow log2(3/2) = 0.58 bits.
  F2  letter forms of eight are plans of copies, so square.  A learner who weighs every
      hearing alike ("anywhere") pays the same for a form and for it backwards on all 4,140.
  F3  my learner who looks one line back ("just before", of one_state_round_or_noise.py)
      does NOT: he pays differently forwards and backwards on more than half of the forms
      that are not their own mirror.
"""
import math
from one_state_round_or_noise import forms

def states(M):
    rows = {tuple(round(x / sum(r), 9) for x in r) for r in M}
    cols = {tuple(round(M[i][j] / sum(M[k][j] for k in range(len(M))), 9) for i in range(len(M))) for j in range(len(M[0]))}
    return len(rows), len(cols)

def cost(f, which):
    tot = 0.0; cnt = {}; foll = {}; pair = {}
    for t, x in enumerate(f):
        if t > 0 and x in cnt:
            m = len(cnt); b = f[t - 1]
            p = (pair.get((b, x), 0) + 0.5) / (foll.get(b, 0) + m / 2) if which == "before" else (cnt[x] + 0.5) / (t + m / 2)
            tot -= math.log2(p)
        if t > 0:
            b = f[t - 1]; foll[b] = foll.get(b, 0) + 1; pair[(b, x)] = pair.get((b, x), 0) + 1
        cnt[x] = cnt.get(x, 0) + 1
    return tot

def main():
    M = [[0.9 / 3, 0.1 / 3], [0.5 / 3, 0.5 / 3], [0.1 / 3, 0.9 / 3]]
    f, b = states(M); print(f"F1 forwards {f}, backwards {b}, arrow {math.log2(f / b):.2f} bits")
    canon = lambda g: tuple({c: i for i, c in enumerate(dict.fromkeys(g))}[c] for c in g)
    fs = list(forms(8)); own = [g for g in fs if canon(g[::-1]) == g]
    for which in ("anywhere", "before"):
        d = [abs(cost(g, which) - cost(canon(g[::-1]), which)) for g in fs if canon(g[::-1]) != g]
        print(f"F{2 if which == 'anywhere' else 3} '{which}': forms not their own mirror {len(d)} (their own mirror: {len(own)});"
              f" pays differently on {sum(x > 1e-9 for x in d)}; greatest difference {max(d):.2f} bits")

if __name__ == "__main__":
    main()
