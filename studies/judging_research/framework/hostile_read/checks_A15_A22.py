"""Hostile reading of ledger A15 to A22: the arithmetic the proofs lean on.
Judging research, 29 Dec 2026. Made-up numbers only; no song, no corpus.
Run: python3 checks_A15_A22.py
"""
import math, itertools
from functools import lru_cache
from scipy.optimize import minimize
import numpy as np

print("== A15: the table, and 'one chance in three of never dying out'")
def ell(j, pieces=4, a=0.5):
    return -math.log2((1 - a**j) ** pieces)
for k, js in [(1,[12]),(2,[6,6]),(3,[4]*3),(4,[3]*4),(5,[3,3,2,2,2]),(6,[2]*6),(12,[1]*12)]:
    B = sum(ell(j) for j in js)
    print(f"  k={k:2d} B={B:6.2f} bits  m must exceed {2**B:,.1f}")
p = 2 ** -(4*ell(3)); m = 10
q = 0.0
for _ in range(10000):
    q = (1 - p + p*q) ** m
print(f"  m=10, P={p:.4f}, mean {m*p:.3f}, survival {1-q:.3f}")
# Jensen: a song can live with MEAN bits lacking above log2 m
print("  Jensen example: half the hearers lack 0 bits, half lack 10; mean 5 bits;")
P = 0.5*1 + 0.5*2**-10
print(f"    mean chance {P:.4f} = {-math.log2(P):.2f} bits; with m=4 (log2 m = 2): mP = {4*P:.2f} > 1, lives, though mean bits 5 > 2")

print("== A16: expected life of a piece, two ways of counting (a = 1/2)")
a = 0.5
for j in range(1, 7):
    pj = 1 - a**j
    keep = pj/(1-pj); incl = 1/(1-pj)
    half = math.log(2)/-math.log(pj)
    print(f"  j={j}: singers who keep it {keep:6.2f}; counting the one who loses it {incl:6.2f}; half-life {half:5.1f}")
def bestj(T, a=0.5, jmax=60):
    return max(range(1, jmax), key=lambda j: (1 - a**j)**T / j)
print("  best j by T:", {T: bestj(T) for T in [1,2,4,8,16,100,1000]})
print("  twelve lines of 12 bits, bits left:")
for T in [1,3,10,30]:
    row = []
    for k in [1,2,3,4,6,12]:
        j = 12//k
        row.append(round(144*(1-a**j)**T/j, 1))
    print(f"    T={T:2d}", row)

print("== A19 (i): a counterexample when the way is not evenly drawn")
K = 5
songs = [(i, (2*i) % K) for i in range(K)]          # five songs, each its own step, so no song is another moved
pi = [0.9] + [0.025]*(K-1)                          # the key: drawn afresh, independent of the song, uneven
# task: after the FIRST note, say how the song goes on (the second note) -- a task only about the song
# way-keeping listener: guesses the song whose first note in key 0 is x1, says its second note
keep = sum((1/K)*pi[k] for i in range(K) for k in range(K)
           if (songs[(songs[i][0]+k) % K][1]) % K == (songs[i][1]+k) % K)
# a listener that ignores the way gives the same answer for every key of x1, so at note 1 it gives one answer;
# its answer must be a STEP (second minus first), since it cannot know the key; the steps are spread evenly
ign = max(sum(1/K for i in range(K) if (songs[i][1]-songs[i][0]) % K == s) for s in range(K))
print(f"  way-keeping listener: {keep:.3f}; best listener that ignores the way: {ign:.3f}")
print("  with keys drawn evenly the way-keeping one also falls to",
      round(sum((1/K)*(1/K) for i in range(K) for k in range(K)
           if (songs[(songs[i][0]+k) % K][1]) % K == (songs[i][1]+k) % K),3))

print("== A21: profiles, and the best fixed rule at its worst (Shtarkov sum over patterns)")
def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n-k, k): yield (k,) + rest
def n_patterns(prof):
    n = sum(prof); c = math.factorial(n)
    for x in prof: c //= math.factorial(x)
    from collections import Counter
    for v in Counter(prof).values(): c //= math.factorial(v)
    return c
def pattern_prob(prof, w, q):
    # chance of a pattern with these label counts under a habit with atoms w and continuous mass q
    # (q gives a fresh, never-repeated line at each draw, so it can serve only lines sung once).
    # Labels are taken in order; dp[used atoms] = summed weight. Each label is an atom not yet used,
    # or (if sung once) the continuous part.
    A = len(w); dp = {0: 1.0}
    for c in prof:
        nd = {}
        for used, v in dp.items():
            for a_ in range(A):
                if not used >> a_ & 1:
                    k = used | (1 << a_); nd[k] = nd.get(k, 0.0) + v * w[a_] ** c
            if c == 1:
                nd[used] = nd.get(used, 0.0) + v * q
        dp = nd
    return sum(dp.values())
def pml(prof):
    m = len(prof); best = 0.0
    nr = sum(1 for x in prof if x >= 2)
    for A in range(nr, m + 1):
        if A == 0:
            best = max(best, pattern_prob(prof, [], 1.0)); continue
        def f(z):
            e = np.exp(np.append(z, 0.0)); e /= e.sum()
            return -pattern_prob(prof, list(e[:A]), e[A])
        for s_ in range(4):
            r = minimize(f, np.random.RandomState(s_).randn(A), method="L-BFGS-B")
            best = max(best, -r.fun)
    return best
for n in [4, 8]:
    profs = list(partitions(n))
    S = sum(n_patterns(p) * pml(p) for p in profs)
    print(f"  n={n}: profiles {len(profs)} -> log2 = {math.log2(len(profs)):.2f};  Shtarkov log2 = {math.log2(S):.2f}")
print(f"  told rule, all new: 8 lines {math.log2(math.factorial(8)):.1f}, 64 lines {math.log2(math.factorial(64)):.1f}")
print(f"  p(16) = {len(list(partitions(16)))}, log2 {math.log2(len(list(partitions(16)))):.2f}; p(64) log2 = {math.log2(1741630):.2f}")

print("== A22: a stretch by 3 on twelve classes is not a twin")
print("  3*4 mod 12 =", (3*4) % 12, " (a major third above the first note lands on it)")
print("== A22 added count: lines on five heights, one per key, and what sameness of steps leaves open")
from collections import Counter
for n in [4, 6, 8]:
    lines = [t for t in itertools.product(range(5), repeat=n) if min(t) == 0]
    def form(seq):
        d = {}; return tuple(d.setdefault(x, len(d)) for x in seq)
    cls = Counter(form(tuple(t[i+1]-t[i] for i in range(n-1))) for t in lines)
    N = len(lines); H = sum(c/N*math.log2(c) for c in cls.values())
    cls2 = Counter(form(t) for t in lines); H2 = sum(c/N*math.log2(c) for c in cls2.values())
    print(f"  n={n}: lines {N:,}  bits {math.log2(N):.1f}  open after sameness of steps {H:.1f}  (of notes {H2:.1f})")
