"""Test songs, 29 Dec, early: an independent check of the third decimal of A21's 'best any fixed rule can do'
(the Shtarkov sum over forms against steady habits), now disputed: judging research 2.83, the ledger 2.9, deep
reading (03:21) 'at least 2.870 for eight lines and 1.787 for four'. CLAIM, written before running: a search
that allows a part of the habit spread thin (every draw from it new) besides up to K atoms gives at least
deep reading's figures, 1.787 at four lines and 2.870 at eight, and no more than 0.02 above them; the figure
rises with K and so can only be come at from below.
METHOD: a form's chance under a habit depends only on its counts. For counts (b_1..b_m) and a habit of atoms
p_1..p_K and a thin part q = 1 - sum p, the chance is the sum over ways to give each block its own atom, or,
for a block of one, the thin part (worked by a recursion over atoms). The best habit for each count is searched
from 40 random starts (scipy L-BFGS on softmax weights) at K = 4, 8, 16, 32; the sum over forms is the sum over
counts of (number of forms with those counts) times that best chance."""
from math import log2, factorial
from collections import Counter
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize

def partitions(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for rest in partitions(n - k, k): yield (k,) + rest

def n_forms(b):
    c = Counter(b); d = 1
    for s, r in c.items(): d *= factorial(s) ** r * factorial(r)
    return factorial(sum(b)) // d

def chance(b, w):
    """w: K atom weights plus the thin part last (softmax already applied)."""
    p = w[:-1]; q = w[-1]
    sizes = sorted(set(b)); r0 = tuple(b.count(s) for s in sizes)
    @lru_cache(None)
    def go(i, r):
        if i == len(p):
            if any(r[j] for j, s in enumerate(sizes) if s != 1): return 0.0
            ones = r[sizes.index(1)] if 1 in sizes else 0
            return q ** ones
        tot = go(i + 1, r)
        for j, s in enumerate(sizes):
            if r[j]:
                rr = list(r); rr[j] -= 1
                tot += r[j] * p[i] ** s * go(i + 1, tuple(rr))
        return tot
    return go(0, r0)

def best(b, K, starts=40, seed=1):
    rng = np.random.default_rng(seed); top = 0.0
    def f(x):
        e = np.exp(x - x.max()); w = e / e.sum()
        return -np.log(max(chance(b, w), 1e-300))
    for _ in range(starts):
        x0 = rng.normal(size=K + 1) * 2
        res = minimize(f, x0, method="L-BFGS-B", options={"maxiter": 400})
        top = max(top, np.exp(-res.fun))
    return top

for n in (4, 8):
    for K in (4, 8, 16, 32):
        if n == 8 and K == 32: continue
        S = sum(n_forms(b) * best(b, K) for b in partitions(n))
        print(f"{n} lines, K = {K}: log2 of the sum = {log2(S):.3f}", flush=True)
