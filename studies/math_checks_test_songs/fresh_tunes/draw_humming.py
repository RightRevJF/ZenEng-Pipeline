"""Draw the tunes for RULE_humming.md, by its rule (written first), with A48's form on the page's settings
(theta = 0.5, lambda = 1): cost of a twin = sum_t (theta - lambda*w_t) * e_t, e_t = number of earlier notes below the
t-th. The tune made for a set of weights is the dear-7 twin of least cost (first in order on a tie).
Weights: six syllables, weak-strong; strong places 2, 4, 6 weigh 1, weak 0; the word the line hangs on adds 1.
Refrain tune: for the line's own weights. Four-verse tune: for the average of four verses whose words hang on the line's
own place and on places 2, 4 and 6."""
from itertools import permutations
th, lam = 0.5, 1.0
def e(p): return [sum(1 for i in range(t) if p[i] < p[t]) for t in range(6)]
tw = sorted(p for p in permutations(range(6)) if sum(e(p)) == 7)
def wts(focus): return [0, 1, 0, 1, 0, 1][:focus - 1] + [[0, 1, 0, 1, 0, 1][focus - 1] + 1] + [0, 1, 0, 1, 0, 1][focus:]
def best(w): return min(tw, key=lambda p: sum((th - lam * wt) * et for wt, et in zip(w, e(p))))
s = lambda p: " ".join(map(str, p))
pairs = [(2, 6), (4, 2), (6, 4), (2, 4)]
for k, (fa, fb) in enumerate(pairs, 1):
    wa, wb = wts(fa), wts(fb)
    avg = [sum(c) / 4 for c in zip(wts(fa), wts(2), wts(4), wts(6))]
    ra, rb, va = best(wa), best(wb), best(avg)
    print(f"pair {k}: A hangs on {fa}, B on {fb} | refrain tune for A {s(ra)} | for B {s(rb)} | four-verse tune for A {s(va)}"
          f" | refrain A = B's? {ra == rb} | four-verse = refrain A? {va == ra}")
