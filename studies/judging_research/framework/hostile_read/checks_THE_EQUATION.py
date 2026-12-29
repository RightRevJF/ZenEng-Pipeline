"""Judging research, 29 Dec 2026 18:17 pass: arithmetic for the hostile reading of
first principles' THE_EQUATION.md (branch first-principles, 4d1acc5) and the
checkable figures of candidates 2 and 3. Made-up lines only; no song opened.
Written without reading the other windows' scripts."""
import itertools, math
from math import comb, log2, factorial
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

def mahonian(n):
    c = [1]
    for k in range(2, n + 1):
        new = [0] * (len(c) + k - 1)
        for i, v in enumerate(c):
            for j in range(k):
                new[i + j] += v
        c = new
    return np.array(c, dtype=float)

def dear(x):  # pairs with the higher note later
    return sum(1 for i in range(len(x)) for j in range(i + 1, len(x)) if x[j] > x[i])

def check_mahonian(n):
    N = mahonian(n); M = np.zeros_like(N)
    for p in itertools.permutations(range(n)):
        M[dear(p)] += 1
    assert (N == M).all()

check_mahonian(6)
N6 = mahonian(6)
print("Mahonian n=6:", N6.astype(int).tolist())

def gibbs(N, th):
    E = np.arange(len(N)); w = N * 2.0 ** (-th * E); Z = w.sum()
    return E, w / Z, Z

def theta_for(N, e):
    mid = (len(N) - 1) / 2
    if e >= mid: return 0.0
    f = lambda th: (gibbs(N, th)[0] * gibbs(N, th)[1]).sum() - e
    return brentq(f, 1e-12, 60)

def S(N, e):
    if e <= 0: return 0.0
    th = theta_for(N, e); E, p, Z = gibbs(N, th)
    return th * e + log2(Z)

def split(N, e):
    th = theta_for(N, e); E, p, Z = gibbs(N, th)
    nz = p > 0
    HE = -(p[nz] * np.log2(p[nz])).sum()
    Hx_E = (p[nz] * np.log2(N[nz])).sum()
    return HE + Hx_E, HE, Hx_E

print("\n[cand 2 sec 3] S(e), six notes:")
for e in [0, 1, 2, 3, 4, 5, 7, 7.5]:
    print(f"  e={e}: S={S(N6, e):.3f}")

print("\n[THE_EQUATION sec 5] the maker's freedom split (chain rule), six notes:")
for e in [0.1, 0.25, 0.5, 0.75, 1, 3, 5, 7, 7.5]:
    s, he, hx = split(N6, e)
    print(f"  e={e}: S={s:.3f} shows={he:.3f} hidden={hx:.3f} share hidden={hx/s:.3f}")

N10 = mahonian(10)
print("\n[THE_EQUATION sec 5] ten notes (max dear 45, middle 22.5):")
for e in [0.5, 1, 3, 5, 7, 10, 15, 20, 22.5]:
    s, he, hx = split(N10, e)
    print(f"  e={e}: S={s:.3f} shows={he:.3f} hidden={hx:.3f} share={hx/s:.3f}")
print("  same efforts scaled by 45/15 (e=3,9,15,21):")
for e in [3, 9, 15, 21]:
    s, he, hx = split(N10, e); print(f"  e={e}: share={hx/s:.3f}")

print("\n[sec 5] twins: A of dear 1:", int(N6[1]), " B of dear 7:", int(N6[7]), " dear 8:", int(N6[8]),
      " product", int(N6[1] * N6[7]))
fall = 1
for k in range(8): fall *= (29 - k)
print("  eight lines of dear 3: 29^8 =", 29 ** 8, "; eight DIFFERENT lines (form keeps them apart):",
      fall, f"({fall/29**8:.3f} of 29^8)")

# --- section 2 worked example: h from candidate 3's sum
def beta(a, b): return factorial(a) * factorial(b) / factorial(a + b + 1)
def p_hist(x, L, r):
    return beta(x, L + r - x) * beta(0, L + r) + sum(beta(x, L + i - x) * beta(1, L + i) for i in range(r))
def h_next(x, L, r):
    return beta(x + 1, L + r - x) * beta(0, L + r + 1) / p_hist(x, L, r)
def plan_bits(form):
    out = []; seen = {}
    for t, lab in enumerate(form):
        hs = {}
        for l, places in seen.items():
            first = places[0]; x = len(places) - 1; L = places[-1] - first; r = t - 1 - places[-1]
            hs[l] = h_next(x, L, r)
        hnew = 1 - sum(hs.values())
        out.append(log2(1 / hs[lab]) if lab in hs else log2(1 / hnew))
        seen.setdefault(lab, []).append(t)
    return out
pb = plan_bits("AABA")
print("\n[sec 2] which line it is, A A B A:", [round(v, 3) for v in pb], "sum", round(sum(pb), 3))
SA, SB = S(N6, 1), S(N6, 7.5)
matter = [SA, SA * .5, SB, SA * .25]
print("  matter (each line at its own rate):", [round(v, 3) for v in matter], "sum", round(sum(matter), 3))
# a listener with ONE rate for the song's new lines (A of dear 1, B of dear 7)
th = theta_for(N6, 4.0); _, _, Z = gibbs(N6, th)
pA, pB = th * 1 + log2(Z), th * 7 + log2(Z)
m1 = [pA, pA * .5, pB, pA * .25]
print(f"  one rate (theta={th:.3f}): A {pA:.3f}, B {pB:.3f}; matter", [round(v, 3) for v in m1], "sum", round(sum(m1), 3))
# old lines' chances up to nine lines, all new so far = worst case? check the max over forms of length <= 9
best = 0; bestform = None
for n in range(1, 10):
    for form in itertools.product("ABCDEFGHI", repeat=n):
        # canonical forms only (first appearance order)
        lab = []; mp = {}
        ok = True
        for c in form:
            if c not in mp:
                if len(mp) != "ABCDEFGHI".index(c): ok = False; break
                mp[c] = 1
        if not ok: continue
        seen = {}
        for t, l in enumerate(form):
            seen.setdefault(l, []).append(t)
        T = n
        tot = sum(h_next(len(p) - 1, p[-1] - p[0], T - 1 - p[-1]) for p in seen.values())
        if tot > best: best, bestform = tot, "".join(form)
print(f"  most the old lines' chances come to, before line 10: {best:.4f} after {bestform}")

# --- candidate 3 figures
print("\n[cand 3 (c)] closing A of ABCA:", round(plan_bits("ABCA")[-1], 3), " of AAAA:", round(plan_bits("AAAA")[-1], 3))
print("[cand 3 (d)] n in a row then again:", [round(plan_bits("A" * (n + 1))[-1], 3) for n in range(1, 6)],
      "formula", [round(2 * log2((n + 1) / n), 3) for n in range(1, 6)])
def not_gone(x, L, r):
    return beta(x, L + r - x) * beta(0, L + r) / p_hist(x, L, r)
# the line came 4 times, every gap-th place (last at 3*gap), then k strangers
row = lambda gap: [round(not_gone(3, 3 * gap, k), 2) for k in [1, 2, 3, 4, 5, 6, 8]]
print("[cand 3 table 3(a)] rows (in a row, 2nd, 3rd, 4th):")
for gap in [1, 2, 3, 4]: print("   ", row(gap))

# --- turning law: P(no more turns) = C(t,k+1)/C(n,k+1), rate of turning uniform
def turn_exact(n, t, k):
    # turns possible at lines 2..n (n-1 places); first t lines heard (t-1 places), k turns there
    num = quad(lambda p: p ** k * (1 - p) ** (n - 1 - k), 0, 1)[0]
    den = quad(lambda p: p ** k * (1 - p) ** (t - 1 - k), 0, 1)[0]
    return num / den
mx = 0
for n in range(3, 16):
    for t in range(1, n + 1):
        for k in range(0, t):
            mx = max(mx, abs(turn_exact(n, t, k) - comb(t, k + 1) / comb(n, k + 1)))
print(f"\n[sec 4 turning] largest miss of C(t,k+1)/C(n,k+1) against uniform rate over lines 2..n, n<=15: {mx:.2e}")

# --- candidate 2: g at dear 3/4/5/7/12 over a ground of dear 1
for d in [3, 4, 5, 7, 12]:
    g = S(N6, (1 + d) / 2) - (S(N6, 1) + S(N6, d)) / 2
    print(f"[cand 2 sec 5] dear {d}: g={g:.3f}")
# learning the rate: eight lines all of dear e, q = 2^-theta uniform on (0,1)
def Zq(q, n=6):
    return np.prod([(1 - q ** k) / (1 - q) for k in range(1, n + 1)])
for e in [1, 3, 7]:
    one = 8 * S(N6, e)
    val = quad(lambda q: q ** (8 * e) / Zq(q) ** 8, 0, 1, limit=200, points=[0.5, 0.9])[0]
    print(f"[cand 2 sec 2] eight lines of dear {e}: one rate {one:.2f}, learned {-log2(val):.2f}")

# --- the bound on a chance (formulas): with C bits, P(right) <= 2^C / Z(theta), theta >= 0
rng = np.random.default_rng(1)
perms = list(itertools.permutations(range(6))); Es = np.array([dear(p) for p in perms])
worst = 0
for trial in range(400):
    th = rng.uniform(0, 2); C = rng.integers(1, 9)
    w = 2.0 ** (-th * Es); Z = w.sum(); P = w / Z
    lab = rng.integers(0, 2 ** C, len(perms))
    right = sum(P[lab == v].max() for v in range(2 ** C) if (lab == v).any())
    worst = max(worst, right / (2 ** C / Z))
print(f"\n[bound] largest P(right) / (2^C/Z) over 400 random C-bit listeners: {worst:.3f} (<= 1 holds)")
