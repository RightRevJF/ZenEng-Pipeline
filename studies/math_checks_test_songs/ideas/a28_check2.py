"""Test songs, 29 Dec, after midnight: A28 re-checked with the rule deep reading named at 00:19. THE RULE, committed
before this file is run:
- Inside a habit: B1's counting rule (a new line with chance theta/(lines so far in the stretch + theta), an old
  line of the stretch with its count over the same), with v = theta/(1 + theta), the chance the second line is
  new, held even on [0, 1]. The integral over v is taken numerically (Gauss-Legendre, 400 points, on v).
- Steady: one stretch, the whole song.
- May change: as in a28_check.py, changes placed with s held even; a line first met after a change is any unused
  old line or new, all alike. Two readings, both printed, since deep reading's words do not say which:
  (a) a fresh v for each stretch; (b) one v for the whole song, shared by every stretch.
FORECASTS, written first: steady prices 11.80 (the four forms with counts 4,1,1,1,1), 10.77 (A A A A B B B B,
A B A B A B A B) and 15.76 (A A B B C C D D, A B C D A B C D), each to 0.01. One of (a) or (b) gives 9.42,
10.68, 11.81 and 13.10 to 0.01; I do not forecast which. Chances sum to 1 over every form of 3 to 6 lines."""
from math import comb, log2
from itertools import combinations
import numpy as np

xs, ws = np.polynomial.legendre.leggauss(400)
V = (xs + 1) / 2; W = ws / 2
TH = V / (1 - V)

def canon(seg):
    d = {}; return tuple(d.setdefault(x, len(d)) for x in seg)

def crp_vec(seg):
    """chance of a stretch's own form under B1's rule, for every theta on the grid"""
    p = np.ones_like(TH); c = {}
    for i, x in enumerate(seg):
        if i == 0: c[x] = 1; continue
        if x in c: p = p * (c[x] / (i + TH)); c[x] += 1
        else: p = p * (TH / (i + TH)); c[x] = 1
    return p

def forms(n):
    out = []
    def rec(f, m):
        if len(f) == n: out.append(tuple(f)); return
        for k in range(m + 1): rec(f + [k], m + 1 if k == m else m)
    rec([0], 1); return out

def song(f, shared):
    n = len(f); tot = 0.0
    for k in range(n):
        for cuts in combinations(range(1, n), k):
            pl = 1.0 / (n * comb(n - 1, k))
            b = (0,) + cuts + (n,)
            lab = 1.0; earlier = set(); vecs = []
            for j in range(len(b) - 1):
                seg = f[b[j]:b[j + 1]]
                vecs.append(crp_vec(canon(seg)))
                if j > 0:
                    used = set()
                    for x in seg:
                        if x not in used:
                            lab /= len(earlier - used) + 1; used.add(x)
                earlier |= set(seg)
            if shared:
                inside = float(np.sum(W * np.prod(vecs, axis=0)))
            else:
                inside = float(np.prod([np.sum(W * v) for v in vecs]))
            tot += pl * lab * inside
    return tot

for n in range(3, 7):
    print(f"{n} lines: sum (a) {sum(song(f, False) for f in forms(n)):.9f}, (b) {sum(song(f, True) for f in forms(n)):.9f}")
for s in ["AAAABCDE", "ABCDEEEE", "ABCDEAAA", "ABACADAE", "AAAABBBB", "ABABABAB", "AABBCCDD", "ABCDABCD"]:
    f = canon(s)
    st = -log2(float(np.sum(W * crp_vec(f))))
    print(f"{s}: steady {st:.2f}   may change (a) {-log2(song(f, False)):.2f}   (b) {-log2(song(f, True)):.2f}")
