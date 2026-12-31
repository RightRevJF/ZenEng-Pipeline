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

RESULT (one run, 31 Dec 11:13 ET, at aff124bd6; F1 and F3 held; F2 FAILED and is not re-formed):
  F1 held: forwards 3, backwards 2, 0.58 bits.
  F2 FAILED: the learner I called "anywhere" pays differently on 3,808 of the 3,976 forms
      that are not their own mirror (5.68 bits at most).  I had taken him for a hearer who
      weighs every hearing alike.  He is not one: a line new to him costs him nothing and
      WIDENS HIS BOOK (the m in his rule), and when the new lines come is not the same
      backwards.  Looked at afterwards (a diagnosis, not a forecast): a fair hearer with a
      book of 16 lines fixed beforehand pays the same both ways on every form, to 4e-15, as
      the proof says he must.
  F3 held: "just before" pays differently on 3,848 of the 3,976 (6.00 bits at most).
What it says, for codes:
  - 3 (i) and 3 (ii) are right as written, for a hearer who checks.
  - Under learners, square is no shield.  A square join leans as soon as he carries chances
    (F1), as soon as he learns what follows what (F3), and even as soon as his book of lines
    is one he builds as he goes (F2, which I did not foresee).  The only learner of mine with
    no arrow on a plan of copies is the fair hearer whose book was fixed beforehand.
  - So the page's own caution 7.4 is the whole of it: its arrow is the checking hearer's.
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
