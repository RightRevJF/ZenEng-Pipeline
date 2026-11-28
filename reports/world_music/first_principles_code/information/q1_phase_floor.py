"""Q1 side result: the smallest downbeat share q that lets a listener find the
bar's phase from stress positions alone. Phases P (3 beats in 3/4; 2 beats in
6/8 felt in two). Stresses iid: q on beat 1, (1-q)/(P-1) on each other beat.
Listener picks the phase whose beat 1 got the most stresses (MAP for this
model; ties split). Rerun: python3 -I q1_phase_floor.py"""
import numpy as np
from math import comb
def p_correct(q, P, n):
    # exact: enumerate multinomial counts
    r = (1 - q) / (P - 1); tot = 0.0
    def rec(i, left, counts):
        nonlocal tot
        if i == P - 1:
            counts = counts + [left]
            pr = np.math.factorial(n) if hasattr(np, "math") else 1
            from math import factorial, prod
            pr = factorial(n) / prod(factorial(c) for c in counts) * q ** counts[0] * prod(r ** c for c in counts[1:])
            m = max(counts); w = [c == m for c in counts]
            if w[0]: tot += pr / sum(w)
            return
        for c in range(left + 1):
            rec(i + 1, left - c, counts + [c])
    rec(0, n, [])
    return tot
for P, label in ((3, "3/4"), (2, "6/8 in two")):
    for n in (3, 4, 6, 8, 12):
        floors = {}
        for target in (0.75, 0.9):
            qs = np.linspace(1 / P, 0.99, 400)
            ok = [q for q in qs if p_correct(q, P, n) >= target]
            floors[target] = round(ok[0], 3) if ok else None
        print(label, "stresses", n, "q floor for P(correct)>=0.75:", floors[0.75], " >=0.9:", floors[0.9])
