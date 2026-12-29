"""Hostile reading of ledger A23 to A29: the arithmetic the proofs lean on.
Judging research, 29 Dec 2026 (10:17 pass). Made-up numbers only; no song, no corpus.
Written independently of formulas' and deep reading's scripts.
Run: python3 checks_A23_A29.py
"""
import math, itertools, random
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import quad

random.seed(1); np.random.seed(1)
N, H = 6, 5                      # six notes on five heights
LINES = list(itertools.product(range(H), repeat=N))

def tails(x):
    """T[L][s] = number of notes at height >= L sung at place >= s (places 0..n-1)."""
    n = len(x)
    return tuple(tuple(sum(1 for t in range(s, n) if x[t] >= L) for s in range(n)) for L in range(1, max(H, max(x) + 1)))

def compare(x, y):
    """For every body whose cost of a note has increasing differences in (height, place)
    and whose other parts cancel between x and y (same heights, same places):
    'le' if x costs no more than y for every such body (and differs), 'ge', 'eq', or 'dep'."""
    a, b = tails(x), tails(y)
    le = all(p <= q for ra, rb in zip(a, b) for p, q in zip(ra, rb))
    ge = all(p >= q for ra, rb in zip(a, b) for p, q in zip(ra, rb))
    if le and ge: return 'eq'
    if le: return 'le'
    if ge: return 'ge'
    return 'dep'

print("== A26: every line of six notes on five heights against its reverse")
cnt = {'le': 0, 'ge': 0, 'eq': 0, 'dep': 0}
for x in LINES:
    cnt[compare(x, x[::-1])] += 1
tot = len(LINES)
print("  ", {k: f"{v} ({100*v/tot:.1f}%)" for k, v in cnt.items()}, "of", tot)

# The ledger's wording: pairs from the two ends inward.
def pair_rule(x):
    n = len(x); res = set()
    for L in range(1, H):
        for k in range(1, n // 2 + 1):
            early = sum(1 for t in range(k) if x[t] >= L and x[n-1-t] < L)
            late = sum(1 for t in range(k) if x[n-1-t] >= L and x[t] < L)
            res.add((early >= late, early <= late))
    right = all(e for e, _ in res); wrong = all(w for _, w in res)
    return 'eq' if right and wrong else 'le' if right else 'ge' if wrong else 'dep'
agree = sum(1 for x in LINES if pair_rule(x) == compare(x, x[::-1]))
print(f"   the ledger's pair wording agrees with the orthant test on {agree} of {tot} lines")

# Random bodies from research vectors' derivation (29 Dec 07:03): effort E convex in the
# pressure the muscles supply, p(h) increasing (pressure for height), r(t) decreasing (recoil).
def body():
    p = np.cumsum(np.random.rand(H)); r = -np.cumsum(np.random.rand(N)) + np.random.rand() * N
    c = np.random.rand(3)
    E = lambda u: c[0] * u**2 + c[1] * np.abs(u) + c[2] * np.maximum(u, 0)**3
    return lambda x: sum(E(p[h] - r[t]) for t, h in enumerate(x))
bad = 0; tries = 0
sample = random.sample([x for x in LINES if compare(x, x[::-1]) == 'le'], 300)
for _ in range(100):
    f = body()
    for x in sample:
        tries += 1
        if f(x) > f(x[::-1]) + 1e-9: bad += 1
print(f"   convex-effort bodies: lines meeting the condition dearer than their reverse: {bad} of {tries}")
# The indicator body 1{h>=L}1{t>=s} is itself such a body: E(u) = max(0, u-1), p = 1{h>=L}, -r = 1{t>=s}.
E = lambda u: max(0, u - 1)
print("   E(p+g) with E(u)=max(0,u-1), p,g in {0,1}:", [E(p + g) for p in (0, 1) for g in (0, 1)], "= the indicator product, so 'only if' survives")

# The ledger's plain words: "an arch with its top early and its end low is right; an arch with its
# top late, and a valley, are wrong" (formulas' script shows one example of each).
from collections import Counter
def shape(x):
    n = len(x)
    for p in range(1, n - 1):
        if all(x[i] <= x[i+1] for i in range(p)) and all(x[i] >= x[i+1] for i in range(p, n-1)) and x[p] > x[0] and x[p] > x[-1]: return 'arch'
        if all(x[i] >= x[i+1] for i in range(p)) and all(x[i] <= x[i+1] for i in range(p, n-1)) and x[p] < x[0] and x[p] < x[-1]: return 'valley'
sh = Counter()
for x in LINES:
    k = shape(x)
    if not k: continue
    lt = len(x) - 1 - x[::-1].index(max(x)); ft = x.index(max(x))
    if k == 'arch': key = 'arch, top early, end below start' if (lt < 3 and x[-1] < x[0]) else 'arch, top late' if ft >= 3 else None
    else: key = 'valley, start above end' if x[0] > x[-1] else 'valley, start below end' if x[0] < x[-1] else 'valley, ends level'
    if key: sh[(key, compare(x, x[::-1]))] += 1
for k in sorted(sh): print("  ", k, sh[k])
print("   an early-top arch that depends: 1 1 4 3 3 0 ->", compare((1,1,4,3,3,0), (0,3,3,4,1,1)))

print("== A23 (a): balanced lines against their upside-down")
def flip(x, c): return tuple(c - h for h in x)
def balanced_any(x):
    c = min(x) + max(x)
    return sorted(flip(x, c)) == sorted(x), c
def balanced_fixed(x):
    return sorted(flip(x, H - 1)) == sorted(x)
bal = [(x, balanced_any(x)[1]) for x in LINES if balanced_any(x)[0]]
print(f"   balanced about their own middle (any key): {len(bal)}; about the middle of the five heights only: {sum(balanced_fixed(x) for x in LINES)}")
cb = {'le': 0, 'ge': 0, 'eq': 0, 'dep': 0}
for x, c in bal: cb[compare(x, flip(x, c))] += 1
print("   any-key balanced, line against its upside-down:", cb)
cbf = {'le': 0, 'ge': 0, 'eq': 0, 'dep': 0}
for x in LINES:
    if balanced_fixed(x): cbf[compare(x, flip(x, H - 1))] += 1
print("   fixed-middle balanced:", cbf)

print("== A23 'both at once' (turned over and backwards): balanced lines, by the breath alone")
cr = {'le': 0, 'ge': 0, 'eq': 0, 'dep': 0}; ex_le = None
for x, c in bal:
    r = compare(x, flip(x, c)[::-1]); cr[r] += 1
    if r == 'le' and ex_le is None: ex_le = x
print("   line against itself turned both ways:", cr, " e.g.", ex_le)
# why none is settled: summed over every height L and place s, the tail counts give sum of h*(place+1),
# which a balanced line and its double turn share; so 'no more everywhere' forces 'equal everywhere'.
mism = sum(1 for x, c in bal if sum(h*(t+1) for t, h in enumerate(x)) != sum(h*(t+1) for t, h in enumerate(flip(x, c)[::-1])))
print(f"   balanced lines whose sum of height x (place+1) differs from their double turn's: {mism}")
def Cof(x):
    n = len(x); m = sum(x) / n; tm = (n - 1) / 2
    return sum((h - m) * (t - tm) for t, h in enumerate(x))
if ex_le:
    print(f"   C of that line {Cof(ex_le):.3f}, of its double turn {Cof(flip(ex_le, min(ex_le)+max(ex_le))[::-1]):.3f} (the even bowl hears no difference)")

print("== A23 (b): even bowl a*h^2, breath b*h*place, best key")
def best_cost(x, a, b, keys=None):
    n = len(x); t = np.arange(n)
    if keys is None:   # continuous key: closed form minimum over k
        k = -(2 * a * np.sum(x) + b * np.sum(t)) / (2 * a * n)
        keys = [k]
    return min(np.sum(a * (np.array(x) + k)**2 + b * (np.array(x) + k) * t) for k in keys)
miss = 0; miss_grid = 0
for _ in range(3000):
    n = random.randint(3, 10); x = np.random.randn(n) * 3; a, b = np.random.rand() + .1, np.random.rand()
    d = best_cost(x, a, b) - best_cost(-x, a, b) - 2 * b * Cof(list(x))
    miss = max(miss, abs(d))
print(f"   largest miss from 2bC with the key free: {miss:.1e}")
# the key on a grid of semitones, heights whole numbers
worst = 0
for _ in range(3000):
    n = random.randint(3, 8); x = np.random.randint(0, 12, n); a, b = .05, .3
    keys = np.arange(-40, 41)
    d = best_cost(x, a, b, keys) - best_cost(-x, a, b, keys) - 2 * b * Cof(list(x))
    C = Cof(list(x))
    if abs(C) > 1e-9: worst = max(worst, abs(d) / (2 * b * abs(C)))
    if abs(C) > 1e-9 and np.sign(best_cost(x, a, b, keys) - best_cost(-x, a, b, keys)) != np.sign(Cof(list(x))):
        miss_grid += 1
print(f"   key on whole steps: sign of 2bC wrong on {miss_grid} of 3000; largest relative miss {worst:.2f}")
zeroC = sum(1 for x in LINES if abs(Cof(x)) < 1e-9)
print(f"   lines with C = 0 (neither rise nor fall): {zeroC} of {tot} = {100*zeroC/tot:.1f}%")

print("== A24: the beat for the waits")
w, J = 0.04, 0.030
print(f"   (ii) J/(sqrt2 w) = {J/(math.sqrt(2)*w):.3f} s; with J 49: {0.049/(math.sqrt(2)*w):.3f}")
print("   table (thousandths):", [(d, round(1000*math.sqrt(2)*w*d), round(1000*math.sqrt(2)*w*math.sqrt(d*.5)), round(1000*math.sqrt(2)*w*.5)) for d in (.25, .5, 1, 2, 4)])
print(f"   at 157 a minute: {1000*math.sqrt(2)*w*60/157:.1f}")
alpha = 0.25   # each corrects a share alpha of the last miss: A' = (1-2alpha)A + e1 - e2
sd_ratio = math.sqrt(2 / (1 - (1 - 2*alpha)**2)) / math.sqrt(2)
print(f"   share 1/4 corrected: the miss grows by {sd_ratio:.3f}; borne wait {J/(math.sqrt(2)*w)/sd_ratio:.3f} s")
# simulate to be sure
A = 0; s = []
for _ in range(200000):
    A = (1 - 2*alpha) * A + np.random.randn() - np.random.randn(); s.append(A)
print(f"   simulated: {np.std(s)/math.sqrt(2):.3f}")
# (i) common measure: smallest k (units in the shortest) with a free unit q, every length within share w
def units(lengths, w):
    d = min(lengths)
    for k in range(1, 200):
        lo, hi = d * (1 - w) / k, d * (1 + w) / k   # q such that k*q is within w of d
        # each other length L: need some n with |L - n q| <= w L  ->  q in [L(1-w)/n, L(1+w)/n]
        ivs = [(lo, hi)]
        for L in lengths:
            new = []
            for (a, b) in ivs:
                for n in range(max(1, int(L*(1-w)/b) - 1), int(L*(1+w)/a) + 2):
                    a2, b2 = max(a, L*(1-w)/n), min(b, L*(1+w)/n)
                    if a2 <= b2: new.append((a2, b2))
            ivs = new
            if not ivs: break
        if ivs: return k
print("   units in the shortest, blur 1 in 20:",
      [units(L, .05) for L in ([1, 1.5, 2], [1, math.sqrt(2)], [1, math.sqrt(2), math.sqrt(3)], [1, 1.27, (1+5**.5)/2, 5**.5])])
mx = max(units([1] + [1 + 2*random.random() for _ in range(random.randint(1, 6))], .05) for _ in range(1500))
print(f"   1,500 random sets of 2 to 7 lengths (1 to 3): most units needed {mx} (promise: at most 1/(2w) = 10)")
# onsets on one grid: rounding every onset to the grid; inter-onset error up to q
def onset_ok(lengths_seq, q, w):
    on = np.cumsum([0] + lengths_seq); r = np.round(on / q) * q
    return all(abs((r[i+1]-r[i]) - (on[i+1]-on[i])) <= w * (on[i+1]-on[i]) + 1e-12 for i in range(len(lengths_seq)))
seq_fail_2w = seq_fail_w = 0
for _ in range(2000):
    seq = [1 + 2*random.random() for _ in range(12)]; d = min(seq)
    seq_fail_2w += not onset_ok(seq, 2*.05*d, .05); seq_fail_w += not onset_ok(seq, .05*d, .05)
print(f"   onsets rounded to one grid over 12 notes: unit 2w*shortest fails {seq_fail_2w} of 2000; unit w*shortest fails {seq_fail_w}")

print("== A25: a line is a breath")
def dp(e, T):
    n = len(e)   # places 1..n-1 may hold a breath; the song runs 0..n
    F = [math.inf] * (n + 1); F[0] = 0
    for j in range(1, n + 1):
        cj = 0 if j == n else e[j]
        F[j] = cj + min(F[i] for i in range(max(0, j - T), j))
    return F[n]
def brute(e, T):
    n = len(e); best = math.inf
    for m in range(n):
        for S in itertools.combinations(range(1, n), m):
            pts = [0, *S, n]
            if all(b - a <= T for a, b in zip(pts, pts[1:])):
                best = min(best, sum(e[s] for s in S))
    return best
bad = 0
for _ in range(300):
    n = random.randint(4, 13); T = random.randint(2, 6); e = [random.choice([0, 0, 1, 2, 3, 5]) for _ in range(n)]
    bad += dp(e, T) != brute(e, T)
print(f"   (i) one pass against every placing: {bad} disagreements in 300")
def lp_dual(e, T):
    n = len(e); places = list(range(1, n))
    wins = [[p for p in places if i < p <= i + T - 0] for i in range(0, n - T)]   # each stretch (i, i+T] ... must hold a breath if i+T < n
    wins = [[p for p in places if i < p < i + T + 1] for i in range(0, n - T)]
    if not wins: return 0, 0
    A = np.zeros((len(wins), len(places)))
    for r, W in enumerate(wins):
        for p in W: A[r, places.index(p)] = 1
    c = np.array([e[p] for p in places], float)
    pr = linprog(c, A_ub=-A, b_ub=-np.ones(len(wins)), bounds=(0, None), method="highs")
    du = linprog(-np.ones(len(wins)), A_ub=A.T, b_ub=c, bounds=(0, None), method="highs")
    return pr.fun, -du.fun, pr.x
bad = 0; frac = 0
for _ in range(400):
    n = random.randint(5, 16); T = random.randint(2, 6); e = [random.choice([0, 1, 2, 3, 5]) for _ in range(n)]
    out = lp_dual(e, T)
    if len(out) == 3:
        p, d, xs = out
        bad += abs(p - d) > 1e-7 or abs(p - dp(e, T)) > 1e-7
        frac += any(1e-7 < v < 1 - 1e-7 for v in xs)
print(f"   (ii) least cost = greatest laid on stretches = one pass's answer: failures {bad} of 400; fractional optima {frac}")
def tune(lines, T=8, half=False):
    pos = 0; e = []
    for l in lines:
        for t in range(l):
            e.append(0 if t == 0 else (1 if half and t == l // 2 else 3))
        pos += l
    return e
for name, lines, half in [("four of 6", [6]*4, 0), ("three of 8", [8]*3, 0), ("three of 10 in halves", [10]*3, 1),
                          ("three of 10, no half", [10]*3, 0), ("six of 4", [4]*6, 0), ("eight of 3", [3]*8, 0)]:
    print(f"   {name}: least cost {dp(tune(lines, half=half), 8)}")
def ways(l, k=6, T=8):
    c = 0
    for S in itertools.product((0, 1), repeat=k - 1):
        pts = [0] + [i + 1 for i, s in enumerate(S) if s] + [k]
        c += all((b - a) * l <= T for a, b in zip(pts, pts[1:]))
    return c
print("   ways to breathe at the ends of six lines, by length 3..8:", {l: ways(l) for l in range(3, 9)})

print("== A27: worth holding")
mark = lambda h: (1 - h) ** (-(1 - h) / h)
hs = np.linspace(1e-4, 1 - 1e-4, 2000); ms = [mark(h) for h in hs]
print(f"   mark near 0: {mark(1e-6):.4f} (e = {math.e:.4f}); at 1/2: {mark(.5):.4f}; near 1: {mark(1-1e-6):.4f}; falls throughout: {all(a > b for a, b in zip(ms, ms[1:]))}")
def gain(h, g, q): return h * math.log(q / g) + (1 - h) * math.log(1 - q)
err = 0
for _ in range(2000):
    h = random.uniform(.01, .99); g = random.uniform(.001, .99)
    qs = np.linspace(.001, .999, 999); best = max(gain(h, g, q) for q in qs)
    err += (best > 1e-9) != (h / g > mark(h))
print(f"   named route, best q = h: the rule 'h/g > mark' disagrees with a search over q in {err} of 2000")
q_wrong = [(h, g) for h, g in [(.5, .2)]]
print(f"   with q not h (h .5, g .2, mark 2, h/g 2.5): q=.5 gain {gain(.5,.2,.5):.3f}; q=.9 gain {gain(.5,.2,.9):.3f}  (the mark assumes the listener sets q = h)")

print("== A28: may have moved on (s held even)")
for r in (1, 3, 7):
    v, _ = quad(lambda s: (1 - s)**r, 0, 1); print(f"   (i) P(no change in {r} gaps) = {v:.4f} = 1/{r+1}")
for n, r in [(3, 2), (7, 7)]:
    v = quad(lambda s: (1 - s)**(n + r), 0, 1)[0] / quad(lambda s: (1 - s)**n, 0, 1)[0]
    print(f"   after {n} gaps, P({r} more) = {v:.4f} = {(n+1)/(n+r+1):.4f}")
for n in (1, 3, 7):
    p = 1 - quad(lambda s: (1 - s)**(n + 1), 0, 1)[0] / quad(lambda s: (1 - s)**n, 0, 1)[0]
    print(f"   (iii) change after {n} quiet gaps: {-math.log2(p):.3f} bits = log2({n+2})")
for n, k in [(8, 0), (8, 2), (12, 3)]:
    v = quad(lambda s: s**k * (1 - s)**(n - 1 - k), 0, 1)[0]
    print(f"   (ii) one placing of {k} changes in {n} lines: {-math.log2(v):.3f} bits = log2 n + log2 C(n-1,k) = {math.log2(n) + math.log2(math.comb(n-1, k)):.3f}")

print("== A29 (ii): the chance of a stop at the next beat after u with none")
T = 8
print("   stops spread evenly over 1..T:", [f"{1/(T-u):.3f}" for u in range(T)])
print("   one unknown chance per beat, held even:", [f"{quad(lambda s: s*(1-s)**u, 0, 1)[0]/quad(lambda s: (1-s)**u, 0, 1)[0]:.3f}=1/{u+2}" for u in range(4)])
