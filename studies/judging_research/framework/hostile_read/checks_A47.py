"""Hostile reading of A47 (first principles' CANDIDATE_10_there_is_no_best_line, first-principles 10e1641
and its mends to 12:19): arithmetic checks. Made-up numbers only; no song, no corpus opened.
Judging research, 30 Dec 2026 18:17 pass."""
import math, itertools, random

def p_share(N, n):
    """chance that n songs, each drawing uniformly from N passed lines, have two alike"""
    if n > N: return 1.0
    q = 1.0
    for i in range(n): q *= (N - i) / N
    return 1 - q

def first_n_over_half(N):
    n = 1
    while p_share(N, n) <= 0.5: n += 1
    return n

print("1. Section 2's table (songs before two are likelier than not to share their B)")
for N in (1, 6, 17, 101):
    n = first_n_over_half(N)
    print(f"   N={N:3d}: n={n}  (P at n-1 = {p_share(N,n-1):.3f}, at n = {p_share(N,n):.3f})")
print(f"   mend's figures for N=17: by 5th {p_share(17,5):.2f}, by 6th {p_share(17,6):.2f}")
print(f"   steps of six over 101: ceil(101/6) = {math.ceil(101/6)}; log2(101) = {math.log2(101):.2f}, "
      f"log2(17) = {math.log2(17):.2f}, left = 6.66 - 2.6 = {math.log2(101)-2.6:.2f}")

print("\n2. Section 1 is the chain rule: judged + left = chosen, any W, w")
for W, w in ((101, 1), (101, 17), (720, 101)):
    print(f"   W={W}, w={w}: {math.log2(W/w):.3f} + {math.log2(w):.3f} = {math.log2(W):.3f}")

print("\n3. Clones come from the USE (take the top), not from the ORDER existing.")
print("   One fixed total order on 101 twins; the maker DRAWS line r with weight 2^(-beta*r/100).")
print("   beta    bits the judge decides   bits left   songs till a shared B is likelier than not")
def draw_stats(beta, N=101, trials=0):
    w = [2 ** (-beta * r / (N - 1)) for r in range(N)]
    Z = sum(w); p = [x / Z for x in w]
    H = -sum(x * math.log2(x) for x in p)
    # P(no collision among n draws) exactly via elementary symmetric is heavy; use Monte Carlo
    rng = random.Random(1)
    cum = list(itertools.accumulate(p))
    def draw():
        u = rng.random()
        lo, hi = 0, N - 1
        while lo < hi:
            m = (lo + hi) // 2
            if cum[m] < u: lo = m + 1
            else: hi = m
        return lo
    # n at which collision prob > .5, by simulation
    T = 20000; counts = {}
    for _ in range(T):
        seen = set(); n = 0
        while True:
            n += 1; x = draw()
            if x in seen: break
            seen.add(x)
        counts[n] = counts.get(n, 0) + 1
    acc = 0
    for n in sorted(counts):
        acc += counts[n]
        if acc / T > 0.5: break
    return math.log2(N) - H, H, n
for beta in (0, 2, 5, 10, 20, 60):
    d, H, n = draw_stats(beta)
    print(f"   {beta:4d}   {d:6.2f}                    {H:5.2f}       {n}")
print("   (beta -> infinity is 'always take the best': n = 2.) The same order, drawn by chance,")
print("   leaves as many bits as the drawing allows. A47 section 2 proves that a greedy engine")
print("   on a fixed order clones; it does not prove that no fixed order exists among people.")

print("\n4. fit(x, c) with c = the tune's own earlier lines: a repeat always wins.")
print("   Any listener that learns the song: P(x|c) = (1-lam)*P0(x) + lam * (share of c that is x).")
lam = 0.3
lines = {"a (plain)": 0.020, "b (dear)": 0.002, "new plain": 0.020, "new dear": 0.002}
c = ["a (plain)", "b (dear)"]   # two earlier phrases, each sung once
for x, p0 in lines.items():
    share = c.count(x) / len(c)
    pxc = (1 - lam) * p0 + lam * share
    print(f"   {x:10s}: P0={p0:.3f}  P(x|c)={pxc:.4f}  fit={math.log2(pxc/p0):+.2f} bits")
print(f"   Every new line has fit = log2(1-lam) = {math.log2(1-lam):+.2f}, whatever it is;")
print("   the best is a repeat, and the dearest repeat best of all (fit grows as P0 falls).")
print("   So greedy on fit(x, rest of tune) writes the loop of section E; drawn by P(x|c) it")
print(f"   repeats a share lam = {lam} of the time and otherwise draws by custom alone.")
print("   fit with c = the rest of the tune cannot tell a reply from a repeat; A51 is needed for that.")

print("\n5. 'For twins P(x) is one and the same' holds under the one-cost stand-in only.")
print("   First principles' own recount (10:18): with the four costs the 505 are 265 kinds, 144 alone.")
print("   Then P(x) differs among most twins and fit and P(x|c) order them differently in general.")
