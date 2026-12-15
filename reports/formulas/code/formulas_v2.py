"""FORMULAS v2: the arithmetic added after the two checks of v1 (test songs; research vectors).

No song is read. Made-up walks only. Run:  python3 reports/formulas/code/formulas_v2.py
Output is kept beside this file as formulas_v2_output.txt. v1's arithmetic stays in formulas_v1.py.
"""
import math
from itertools import product

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

rng = np.random.default_rng(20261215)


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


# ---------------------------------------------------------------- L3 from the count
head("L3 (v2). What a level costs: the count from the last mark")
print("A place inside a group is held by counting from the group's mark; each count can slip (L2's drift,")
print("in places instead of pitch). Mean count in a group of g = (g-1)/2. Levels to span N: ln N / ln g.")
print("Slips per beat, all levels, in units of eta ln N / 2:  (g-1)/ln g")
for g in range(2, 10):
    print(f"  g {g}: {(g - 1) / math.log(g):5.3f}")
print("Bits would give log2 g x ln N/ln g = log2 N for every g (test songs): the count is not bits.")
print("A fixed charge a for each level gives a ln N / ln g, which FALLS with g: it favours large groups.")


def mean_count(groups):
    """mean count from the last mark, one level, for a list of group sizes laid end to end"""
    tot = sum(sum(range(g)) for g in groups)
    return tot / sum(groups)


print("\nFlat against nested (mean count a beat, summed over the levels used):")
rows = [("4 flat", [[4]]), ("4 as 2 x 2", [[2, 2], [2]]),
        ("6 flat", [[6]]), ("6 as 3 x 2 (two threes)", [[3, 3], [2]]), ("6 as 2 x 3 (three twos)", [[2, 2, 2], [3]]),
        ("9 flat", [[9]]), ("9 as 3 x 3", [[3, 3, 3], [3]]),
        ("5 flat", [[5]]), ("7 flat", [[7]])]
for name, levels in rows:
    print(f"  {name:28s} {sum(mean_count(l) for l in levels):5.3f}")
# unequal groups: count within the small groups, plus the count of groups
for name, groups in (("5 as 2 + 3", [2, 3]), ("7 as 2 + 2 + 3", [2, 2, 3])):
    n = sum(groups)
    inner = mean_count(groups)
    outer = sum(i * g for i, g in enumerate(groups)) / n
    print(f"  {name:28s} {inner + outer:5.3f}   (but the pulse of groups is uneven: L2's cost, not counted here)")

# ---------------------------------------------------------------- one tolerance
head("A9. One chance of loss a note: z is not free once eps is")
print("If the chance a note is misplaced is the eps of L5, then eps = 2 Q(z), and N_max = 12 / (2 z sigma):")
for eps in (0.03, 0.05, 0.08, 0.12):
    z = norm.isf(eps / 2)
    print(f"  eps {eps:4.2f}: z {z:4.2f}   " + "  ".join(f"sigma {s:4.2f} -> {12 / (2 * z * s):4.1f}" for s in (0.3, 0.45, 0.6, 0.9)))

# ---------------------------------------------------------------- the place of a fault
head("L5 corollary. Where in the line a fault falls")
print("L5 step 1: once the thread is lost, the rest of the line is lost, up to the re-set at its end.")
print("A fault planted at note j of L therefore costs the notes from j to the end. Carried share, eps = 0.05:")


def carried(L, faults, eps=0.05):
    alive, tot = 1.0, 0.0
    for i in range(1, L + 1):
        if i in faults:
            alive = 0.0
        alive *= (1 - eps)
        tot += alive
    return tot / L


for L in (8, 10):
    base = carried(L, ())
    print(f"  L {L}: no fault {base:5.3f}; " + "  ".join(f"j {j} -> {carried(L, (j,)):5.3f}" for j in range(2, L)))
    j1, j2 = 2, L - 1
    print(f"       mirror pair, note {j1} against note {j2}: {carried(L, (j1,)):5.3f} against {carried(L, (j2,)):5.3f}"
          f"   (late keeps {carried(L, (j2,)) / max(carried(L, (j1,)), 1e-9):4.1f} times as much)")
print("\nTwo faults, on one line or on two lines of equal weight (L 8, faults at notes 3 and 6):")
one = carried(8, (3, 6))
two = (carried(8, (3,)) + carried(8, (6,))) / 2
clean = carried(8, ())
print(f"  together: lines carry {one:5.3f} and {clean:5.3f} (mean {(one + clean) / 2:5.3f});  apart: {carried(8, (3,)):5.3f} and {carried(8, (6,)):5.3f} (mean {two:5.3f})")
print("  together is better, as FRAMEWORK's product form says; and here the later fault of the two is free:")
print(f"  faults at 3 and 6: {carried(8, (3, 6)):5.3f};  at 3 and 4: {carried(8, (3, 4)):5.3f};  at 3 alone: {carried(8, (3,)):5.3f}")

# ---------------------------------------------------------------- proportion
head("L9. Time in proportion to surprise: the extremum's first-order condition")
print("Maximise sum_i s_i phi(E_i / s_i) with sum E_i fixed, phi any one rising, flattening curve.")
s = np.array([0.5, 1.0, 1.5, 2.0, 3.0, 4.5])
T = 30.0
for name, phi in (("1 - exp(-x)", lambda x: 1 - np.exp(-x)), ("x / (1 + x)", lambda x: x / (1 + x)),
                  ("sqrt(x) capped", lambda x: np.minimum(np.sqrt(x), 3.0))):
    f = lambda E: -float(np.sum(s * phi(np.abs(E) / s)))
    res = minimize(f, np.full(len(s), T / len(s)), constraints=({"type": "eq", "fun": lambda E: np.sum(np.abs(E)) - T},),
                   method="SLSQP", options={"maxiter": 500, "ftol": 1e-12})
    E = np.abs(res.x)
    print(f"  phi = {name:15s}: E_i / s_i = " + " ".join(f"{v:5.2f}" for v in E / s))
print("  The ratio is the same at every note, whatever the curve, so long as it flattens (is concave).")

# ---------------------------------------------------------------- the floor as a rate
head("L6 as a lemma. How often a plain walk ends on its lowest note")
print("Test songs: the arch is what any walk shows once sorted by where it ends. So the claim with content")
print("is a rate. Null rates for made-up walks (steps: 0 and +-1 equally likely, then thinning by q = 0.4):")


def steps(n, L):
    ks = np.arange(1, 12)
    w = np.concatenate(([0.4], 0.4 ** ks, 0.4 ** ks))
    vals = np.concatenate(([0], ks, -ks))
    return rng.choice(vals, size=(n, L), p=w / w.sum())


for L in (6, 8, 10, 13):
    p = np.cumsum(steps(400_000, L - 1), axis=1)
    p = np.concatenate((np.zeros((p.shape[0], 1), int), p), axis=1)
    last_low = (p[:, -1] == p.min(axis=1)).mean()
    last_high = (p[:, -1] == p.max(axis=1)).mean()
    first_low = (p[:, 0] == p.min(axis=1)).mean()
    print(f"  L {L:2d} notes: last note is the lowest (ties in) {last_low:5.3f};  the highest {last_high:5.3f};  first is the lowest {first_low:5.3f}")
print("  A walk has no favourite end: all three are equal. 'Lines end low' has content only above these rates.")
