"""The order of sections under version 2 (the return foreseen), levels only, bare (formulas window, 17 Dec 2026).
As equations_form3's one-scale reading (each kind of section at one level of 0, 1 or 2 steps; at most three kinds; the
last section one already heard), but read with version 2's account: a section is 64 beats, H is 8.

WHAT I EXPECT, written before the run:
  The best orders end "far, a step of release, home" on three different levels (… B C A with B above C above A),
  because a return at this scale is worth most when one unit of fall lets it be seen coming.
  Orders of two kinds (A B A B, A A B A) stand low: two levels cannot make a step of release.
  A B A B C B stands in the lower half.
  In the best orders the home kind is the lowest and the song ends on it.
"""
import itertools
import numpy as np
import equations as E
from equations_form import orders, name

H = E.span()


def read(levels_seq, unit=64.0):
    X = np.asarray(levels_seq, float)
    Z = np.clip(X - X.mean(), 0, None)
    w, c = E.account(Z, None, None, real=np.full(len(Z), unit), H=H)
    n = len(Z)
    return (w / n) / (c / n) ** (E.P_WORTH / 2) if c > 0 else 0.0


if __name__ == "__main__":
    for n in (4, 5, 6):
        rows = []
        for o in orders(n):
            K = max(o) + 1
            if K > 3 or o[-1] not in o[:-1]:
                continue
            b = max(((read([lv[k] for k in o]), lv) for lv in itertools.product((0, 1, 2), repeat=K)), key=lambda t: t[0])
            rows.append((b[0], o, b[1]))
        rows.sort(key=lambda r: -r[0])
        print(f"\n{n} sections: {len(rows)} orders inside the limits. Best eight (reading; order; levels):")
        for r, o, lv in rows[:8]:
            print(f"   {r:.3f}   {name(o):12s} " + " ".join(f"{'ABC'[i]}={v}" for i, v in enumerate(lv)) + f"   ends on its lowest kind: {lv[o[-1]] == min(lv)}")
        rank = {name(o): (i + 1, r, lv) for i, (r, o, lv) in enumerate(rows)}
        for nm in {4: ["A A B A", "A B A B", "A B C A", "A B B A"], 5: ["A B A B A", "A A B A A", "A B A C A"], 6: ["A B A B C B", "A A B A B A", "A B A B A B", "A A B A A B"]}[n]:
            if nm in rank:
                print(f"   ... {nm:12s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f}, levels {rank[nm][2]}")
