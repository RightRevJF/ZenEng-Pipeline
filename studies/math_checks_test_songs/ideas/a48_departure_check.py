"""Test songs, 30 Dec: a check of deep reading's departure form under A48 (12:54), on made-up six-note twins (dear 7).
Mark m_t = |x_t - middle of the notes before it| (m_1 = 0); tried with the middle as the mean and as the median.
Among twins E is the same, so the order is by sum_t w_t * m_t (higher = better fit). Weak-strong weights 0 1 0 1 0 1;
a heavier word adds 1 at its place. The climb's order is A48's: least sum_t (theta - lambda*w_t) * e_t."""
from itertools import permutations
from statistics import mean, median
from scipy.stats import spearmanr
def e(p): return [sum(1 for i in range(t) if p[i] < p[t]) for t in range(6)]
tw = sorted(p for p in permutations(range(6)) if sum(e(p)) == 7)
base = [0, 1, 0, 1, 0, 1]
s = lambda p: " ".join(map(str, p))
for mid_name, mid in (("mean", mean), ("median", median)):
    def m(p): return [0.0] + [abs(p[t] - mid(p[:t])) for t in range(1, 6)]
    def fit(p, w): return sum(a * b for a, b in zip(w, m(p)))
    vals = [round(fit(p, base), 9) for p in tw]
    top = max(vals); best = [s(p) for p, v in zip(tw, vals) if v == top]
    climb = [-sum((0.5 - wt) * et for wt, et in zip(base, e(p))) for p in tw]
    print(f"middle = {mid_name}: steps among the 101: {len(set(vals))}; best: {best}; rank correlation with the climb's order: {spearmanr(vals, climb)[0]:.2f}")
    b0 = set(p for p, v in zip(tw, vals) if v == top)
    for f in range(1, 7):
        w = base[:]; w[f - 1] += 1
        v2 = [round(fit(p, w), 9) for p in tw]; t2 = max(v2); b = set(p for p, v in zip(tw, v2) if v == t2)
        print(f"   heavier word at place {f}: best {[s(p) for p in sorted(b)]} | moved: {b != b0}")
