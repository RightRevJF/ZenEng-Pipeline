"""The order of sections under version 3, WITH THE FLOOR OF HEARINGS (formulas window, 18 Dec 2026, 01:45 ET; bare).
Thought of after equations_form5 was read, so this is a new rule with its own expectation, not a rescue of that one:
FORMULAS L7 says a thing must be heard about three times to be held (a floor of 2.5 to 4.5 hearings). Limit H1 as I
wrote it asked only that the last section be one already heard. Put the floor in: THE SONG'S HOME KIND OF SECTION (the
one at the lowest level, which it ends on) IS HEARD AT LEAST THREE TIMES. Everything else as equations_form5.

Seen already in form5's printed top eights for four sections: A A B A 0.964 and A B A A 0.760 (the only two of the
ten printed there that meet the floor besides orders not shown).
WHAT I EXPECT, written before this run:
  Four sections: A A B A is the best order that meets the floor.
  Five: the best that meets it is one with the home kind first, last and once between (A B A B A or A A B A A or A B A A... ), not known which.
  Six: A B A B C B (the refrain lowest, three times) stands in the top half of the orders that meet the floor;
  and the best of them still has only one or two journeys away.
"""
import itertools
import numpy as np
import equations as E
from equations_form import orders, name
from equations_form5 import read

if __name__ == "__main__":
    for n in (4, 5, 6):
        rows = []
        for o in orders(n):
            K = max(o) + 1
            if K > 3 or o[-1] not in o[:-1]:
                continue
            best = None
            for lv in itertools.product((0, 1, 2), repeat=K):
                home = o[-1]
                if lv[home] != min(lv) or sum(1 for k in o if k == home) < 3 or any(lv[k] == lv[home] for k in set(o) if k != home):
                    continue                                       # ends on its lowest kind, alone lowest, heard three times
                r = read(o, lv)
                if best is None or r > best[0]:
                    best = (r, lv)
            if best:
                rows.append((best[0], o, best[1]))
        rows.sort(key=lambda r: -r[0])
        print(f"\n{n} sections: {len(rows)} orders meet the floor. All of them, best first (up to twelve):")
        for r, o, lv in rows[:12]:
            print(f"   {r:.3f}   {name(o):12s} " + " ".join(f"{'ABC'[i]}={v}" for i, v in enumerate(lv)))
        rank = {name(o): (i + 1, r) for i, (r, o, lv) in enumerate(rows)}
        for nm in ("A A B A", "A B A B A", "A A B A A", "A B A B C B", "A A B A B A", "A B A C A B"):
            if nm in rank:
                print(f"   ... {nm:12s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f}")
