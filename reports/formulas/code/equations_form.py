"""What order of sections do the equations write? (formulas window, 17 Dec 2026; no songs, no corpus: every order is tried.)
At the scale of sections a section stands away from home by  HEARD x (1 if its matter has not been heard, else 0)
plus its own level on the other ladders (0, 1 or 2 steps: how far its chords and tune sit from home, the solver's to choose).
Every order of 3 to 6 sections over every naming of kinds and every level is read with the same account as every other
scale (equations.account), relative to the song's mean, and the best are printed.

WHAT I EXPECT, written before the first run:
  the best orders end on matter already heard (a return), with the unheard matter before it;
  for four sections something like A B C A or A A B A; for six, two or three journeys, each ending on the same heard
  section (a refrain), the newest matter last before the final return (a bridge);
  verse-chorus-verse-chorus-bridge-chorus (A B A B C B) near the top but perhaps not at it;
  an order with no repeat at all (A B C D) reads nothing on the heard ladder and should be low; so should A A A A.
"""
import itertools
import numpy as np
import equations as E


def orders(n):
    def rec(prefix, k):
        if len(prefix) == n:
            yield tuple(prefix); return
        for c in range(k + 1):
            yield from rec(prefix + [c], max(k, c + 1))
    yield from rec([0], 1)


def reading(order, levels, p=None):
    seen, X = set(), []
    for k in order:
        X.append(E.HEARD * (k not in seen) + levels[k]); seen.add(k)
    X = np.array(X, float)
    Z = np.clip(X - X.mean(), 0, None)
    w, c = E.account(Z, None, p)
    n = len(Z)
    return (w / n) / (c / n) ** ((p or E.P_WORTH) / 2) if c > 0 else 0.0


def name(order):
    return " ".join("ABCDEF"[k] for k in order)


if __name__ == "__main__":
    for n in (3, 4, 5, 6):
        rows = []
        for o in orders(n):
            kinds = max(o) + 1
            best = max(((reading(o, lv), lv) for lv in itertools.product((0, 1, 2), repeat=kinds)), key=lambda t: t[0])
            rows.append((best[0], o, best[1]))
        rows.sort(reverse=True)
        print(f"\n{n} sections: {len(rows)} orders. The best ten (reading; order; each kind's own level):")
        for r, o, lv in rows[:10]:
            print(f"   {r:.3f}   {name(o):14s} levels " + " ".join(f"{'ABCDEF'[i]}={v}" for i, v in enumerate(lv)))
        look = {4: ["A A B A", "A B A B", "A B C D", "A A A A", "A B C A"], 5: ["A B A B A", "A A B A A", "A B A C A"],
                6: ["A B A B C B", "A A B A B A", "A B A C A D", "A B C D E F", "A B A B A B", "A A B A A B"]}.get(n, [])
        rank = {name(o): (i + 1, r, lv) for i, (r, o, lv) in enumerate(rows)}
        for nm in look:
            if nm in rank:
                print(f"   ... {nm:14s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f} (levels {rank[nm][2]})")
