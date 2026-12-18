"""The order of sections under version 3 (the return known), levels only, bare (formulas window, 18 Dec 2026).
As equations_form4 (each kind of section at one level of 0, 1 or 2 steps; at most three kinds; the last section one
already heard; a section is 64 beats, H is 8), with what version 3 adds: a section is held by how often and how
lately its kind has been heard, phi = the sum over its earlier hearings of k(g), g sections back, not above 1.

WHAT I EXPECT, written before the run:
  A A B A stands in the top three of its ten orders (version 2: 7th), because its one return is to matter twice heard.
  A B C A is no longer more than 1.2 times A A B A (version 2: 2.7 times).
  A B A B C B stands in the top quarter of its 106 (version 2: 84th). A B A B stands above the middle.
  The best orders still end on their lowest kind.
"""
import itertools
import numpy as np
import equations as E
from equations_form import orders, name

H = E.span()


def read(order, lv, unit=64.0):
    X = np.array([lv[k] for k in order], float)
    Z = np.clip(X - X.mean(), 0, None)
    phi = np.array([min(1.0, sum((i - j + 1.0) ** -0.5 for j in range(i) if order[j] == order[i])) for i in range(len(order))])
    w, c = E.account(Z, None, None, real=np.full(len(Z), unit), H=H, phi=phi)
    n = len(Z)
    return (w / n) / (c / n) ** (E.P_WORTH / 2) if c > 0 else 0.0


if __name__ == "__main__":
    for n in (4, 5, 6):
        rows = []
        for o in orders(n):
            K = max(o) + 1
            if K > 3 or o[-1] not in o[:-1]:
                continue
            b = max(((read(o, lv), lv) for lv in itertools.product((0, 1, 2), repeat=K)), key=lambda t: t[0])
            rows.append((b[0], o, b[1]))
        rows.sort(key=lambda r: -r[0])
        print(f"\n{n} sections: {len(rows)} orders inside the limits. Best eight (reading; order; levels):")
        for r, o, lv in rows[:8]:
            print(f"   {r:.3f}   {name(o):12s} " + " ".join(f"{'ABC'[i]}={v}" for i, v in enumerate(lv)) + f"   ends on its lowest kind: {lv[o[-1]] == min(lv)}")
        rank = {name(o): (i + 1, r, lv) for i, (r, o, lv) in enumerate(rows)}
        for nm in {4: ["A A B A", "A B A B", "A B C A", "A B B A"], 5: ["A B A B A", "A A B A A", "A B A C A"], 6: ["A B A B C B", "A A B A B A", "A B A B A B", "A A B A A B"]}[n]:
            if nm in rank:
                print(f"   ... {nm:12s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f}, levels {rank[nm][2]}")
