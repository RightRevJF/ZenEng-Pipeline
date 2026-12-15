"""FORMULAS v1: the arithmetic behind reports/formulas/FORMULAS.md.

No song is read. Every number below comes from a formula in FORMULAS.md or from a
made-up random walk. Run:  python3 reports/formulas/code/formulas_v1.py
Output is kept beside this file as formulas_v1_output.txt.
"""
import math
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq

rng = np.random.default_rng(20261215)


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


# ---------------------------------------------------------------- L1 the alphabet
head("L1. How many pitches to the octave")
print("N_max = 12 / (2 z sigma): places a semitone-noise sigma keeps apart on the octave circle")
print("z = 1.96 (a neighbour mistaken 1 time in 20); and the capacity form 12 / (sigma sqrt(2 pi e))")
for sigma in (0.3, 0.45, 0.6, 0.75, 0.9):
    n_dec = 12 / (2 * 1.96 * sigma)
    n_cap = 12 / (sigma * math.sqrt(2 * math.pi * math.e))
    print(f"  sigma {sigma:4.2f} st : decision form {n_dec:5.2f}   capacity form {n_cap:5.2f}")

print("\nStacked fifths (3:2) folded into the octave: how many different step sizes?")
fifth = 1200 * math.log2(1.5)
two_sizes = []
for n in range(2, 25):
    pts = sorted((k * fifth) % 1200 for k in range(n))
    steps = [round(b - a, 3) for a, b in zip(pts, pts[1:] + [pts[0] + 1200])]
    sizes = sorted(set(steps))
    if len(sizes) <= 2:
        two_sizes.append(n)
    if n in (5, 6, 7, 8, 12):
        print(f"  N {n:2d}: step sizes (cents) {sizes}")
print("  N with only two step sizes, 2..24:", two_sizes)

# ---------------------------------------------------------------- L2 drift
head("L2. An interval code drifts; a place code does not")
print("After n notes sung by interval alone the place error is sigma_I sqrt(n).")
print("It reaches half a step (d/2) at n* = (d / (2 sigma_I))^2 notes:")
for d in (1.0, 2.0):
    for s in (0.3, 0.5, 0.9):
        print(f"  step d {d:3.1f} st, interval noise {s:3.1f} st : n* = {(d / (2 * s)) ** 2:5.1f} notes")

# ---------------------------------------------------------------- L3 radix
head("L3. Groups of two and three: the cost of a hierarchy")
print("To span N units with groups of g: levels = ln N / ln g.")
print("cost A = g per level (places to tell apart);  cost B = g - 1 per level (distinctions to make)")
for g in range(2, 9):
    print(f"  g {g}:  A  g/ln g = {g / math.log(g):5.3f}     B  (g-1)/ln g = {(g - 1) / math.log(g):5.3f}")

# ---------------------------------------------------------------- L4 steps
head("L4. Steps: the most varied tune a given mean step allows")
print("Maximum entropy with mean |step| = m fixed:  p(k) = (1-q)/(1+q) q^|k|,  m = 2q/(1-q^2)")


def q_from_mean(m):
    return brentq(lambda q: 2 * q / (1 - q * q) - m, 1e-9, 1 - 1e-9)


def geo_entropy(q, kmax=400):
    ks = np.arange(-kmax, kmax + 1)
    p = (1 - q) / (1 + q) * q ** np.abs(ks)
    return float(-(p * np.log2(p)).sum())


for m in (0.8, 1.0, 1.2, 1.5, 2.0):
    q = q_from_mean(m)
    p0 = (1 - q) / (1 + q)
    print(f"  mean step {m:3.1f}: q {q:5.3f}  p(0) {p0:5.3f}  p(+-1) {2 * p0 * q:5.3f}  "
          f"p(+-2) {2 * p0 * q * q:5.3f}  p(3 or more) {2 * p0 * q ** 3 / (1 - q):5.3f}  "
          f"entropy {geo_entropy(q):4.2f} bits a note")

print("\nThe plain form's ceiling: p(+-1) = 2q(1-q)/(1+q) is greatest at q = sqrt(2)-1:",
      f"{2 * (math.sqrt(2) - 1) * (2 - math.sqrt(2)) / math.sqrt(2):5.3f}")
print("If a repeated note costs what a step costs (formed AFTER reading Module 0.4; earns nothing from it):")
for q in (0.3, 0.4, 0.5):
    Z = q + 2 * q / (1 - q)
    p = [q / Z, 2 * q / Z, 2 * q * q / Z]
    ks = np.arange(1, 400)
    pk = np.concatenate(([q / Z], np.repeat(q ** ks / Z, 2)))
    print(f"  q {q:3.1f}: p(0) {p[0]:5.3f}  p(+-1) {p[1]:5.3f}  p(+-2) {p[2]:5.3f}  p(3 or more) {1 - sum(p):5.3f}"
          f"  entropy {float(-(pk * np.log2(pk)).sum()):4.2f} bits a note")
print("\nThe turn back after a leap, from the range alone (exact, a walk shut inside S places):")


def chain(S, q):
    P = np.zeros((S, S))
    for x in range(S):
        w = q ** np.abs(np.arange(S) - x)
        P[x] = w / w.sum()
    vals, vecs = np.linalg.eig(P.T)
    pi = np.real(vecs[:, np.argmax(np.real(vals))])
    pi = pi / pi.sum()
    return P, pi


def reversal(S, q, leap):
    P, pi = chain(S, q)
    mid = (S - 1) / 2
    out = {}
    for name, test in (("lands above the middle", lambda y: y > mid),
                       ("lands at or below the middle", lambda y: y <= mid),
                       ("all", lambda y: True)):
        num = den = 0.0
        for x in range(S):
            for y in range(x + leap, S):
                if not test(y):
                    continue
                w = pi[x] * P[x, y]
                den += w
                down = P[y, :y].sum()
                up = P[y, y + 1:].sum()
                num += w * down / (down + up)  # among moves that change pitch
        out[name] = num / den if den > 0 else float("nan")
    return out


for S in (10, 12, 15):
    for leap in (1, 3, 5):
        r = reversal(S, q_from_mean(1.2), leap)
        print(f"  {S:2d} places, upward move of {leap} or more: turn back  all {r['all']:.3f}   "
              f"above middle {r['lands above the middle']:.3f}   at or below {r['lands at or below the middle']:.3f}")
print("  Three notes drawn at random from any one spread: turn back after a rise = 2/3 exactly.")

# ---------------------------------------------------------------- L5 checkpoint
head("L5. How long a phrase: the checkpoint law")
print("Each note loses the thread with chance eps; a loss wastes the rest of the phrase;")
print("a phrase end costs c note-slots that carry nothing new.")
print("Useful share U(L) = (1-eps)(1-(1-eps)^L) / (eps (L+c)); best L against sqrt(2c/eps):")


def best_L(c, eps):
    Ls = np.arange(1, 400)
    U = (1 - eps) * (1 - (1 - eps) ** Ls) / (eps * (Ls + c))
    i = int(np.argmax(U))
    return int(Ls[i]), float(U[i])


for c in (1, 2, 3, 4):
    row = []
    for eps in (0.02, 0.03, 0.05, 0.08, 0.12):
        L, U = best_L(c, eps)
        row.append(f"eps {eps:4.2f}: L* {L:2d} (root law {math.sqrt(2 * c / eps):4.1f}, U {U:4.2f})")
    print(f"  c {c}: " + " | ".join(row))

print("\nThe hold at an end grows with what it closes:  c(level) = c0 ln(S/c0), S the unit's size.")
print("With units doubling, each level up adds c0 ln 2 = 0.693 c0: equal additions.")
for c0 in (1.0, 1.5):
    print("  c0", c0, ":", ", ".join(f"S {S:3d} -> {c0 * math.log(S / c0):4.2f}" for S in (8, 16, 32, 64, 128)))

# ---------------------------------------------------------------- L6 the arch
head("L6. The shape of a phrase: a walk pinned at its end, above a floor")
print("Mean height at time t (0..1), start a above the end, in units of sigma sqrt(n):")
print("  H(t) = s sqrt(2/pi) exp(-m^2/2s^2) + (m + s^2/m) erf(m/(s sqrt 2)),  m = a(1-t), s^2 = t(1-t)")


def H(t, a):
    t = np.asarray(t, float)
    s = np.sqrt(t * (1 - t))
    m = a * (1 - t)
    if a == 0:
        return 2 * s * math.sqrt(2 / math.pi)
    with np.errstate(divide="ignore", invalid="ignore"):
        val = s * math.sqrt(2 / math.pi) * np.exp(-m * m / (2 * s * s)) + (m + s * s / m) * erf(m / (s * math.sqrt(2)))
    return np.where(s == 0, m, val)


ts = np.linspace(0.0005, 0.9995, 4000)
print("   a     peak at t   peak height   height at t=.25  .5  .75")
for a in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0, 1.25, 2.0):
    h = H(ts, a)
    i = int(np.argmax(h))
    tp = 0.0 if (a >= 1.0) else ts[i]
    print(f"  {a:4.2f}    {tp:5.3f}      {max(float(h[i]), a):5.3f}        "
          f"{float(H(0.25, a)):5.3f} {float(H(0.5, a)):5.3f} {float(H(0.75, a)):5.3f}")
print("  Near the start H = a + t(1/a - a): the line rises above its start only when a < 1.")

# made-up walks to check the a = 0 formula (no song): +-1 walks of n steps, never below 0, ending at 0
n = 64
steps = rng.choice(np.array([-1, 1], dtype=np.int8), size=(1_500_000, n))
paths = np.cumsum(steps, axis=1, dtype=np.int16)
ok = (paths.min(axis=1) >= 0) & (paths[:, -1] == 0)
kept = paths[ok]
print(f"\n  Check by made-up walks: {ok.sum()} walks of {n} steps that never go under their end and end on it.")
print("  (a lattice walk that may touch its floor is the smooth law moved by one place: read (height+1)/sqrt(n+2))")
for frac in (0.125, 0.25, 0.5, 0.75, 0.875):
    k = int(frac * n)
    print(f"    t {frac:5.3f}: walks' mean height {(kept[:, k - 1].mean() + 1) / math.sqrt(n + 2):5.3f}   formula {float(H(frac, 0.0)):5.3f}")
a_lat = 6  # start 6 places above the end
p2 = a_lat + paths
ok2 = (p2.min(axis=1) >= 0) & (p2[:, -1] == 0)
k2 = p2[ok2]
a_eff = (a_lat + 1) / math.sqrt(n + 2)  # the same one-place move applies to the start
print(f"  The same with a start {a_eff:5.3f} above the end ({ok2.sum()} walks):")
for frac in (0.125, 0.25, 0.5, 0.75):
    k = int(frac * n)
    print(f"    t {frac:5.3f}: walks' mean height {(k2[:, k - 1].mean() + 1) / math.sqrt(n + 2):5.3f}   formula {float(H(frac, a_eff)):5.3f}")
free = paths[(paths[:, -1] == 0)]
print(f"  With no floor ({len(free)} walks ending on their start): mean height at t .25 .5 .75 = "
      + " ".join(f"{free[:, int(f * n) - 1].mean() / math.sqrt(n):+5.3f}" for f in (0.25, 0.5, 0.75))
      + "  (flat: no arch without the floor)")

# ---------------------------------------------------------------- L7 hearings
head("L7. How many hearings inside the song")
print("One hearing keeps a unit with chance r; n hearings keep it with 1-(1-r)^n; to reach 1-delta:")
for r in (0.2, 0.3, 0.4, 0.5, 0.6):
    print(f"  r {r:3.1f}: " + "  ".join(f"delta {d:4.2f} -> n {math.log(d) / math.log(1 - r):4.1f}" for d in (0.2, 0.1, 0.05)))

print("\nL5 and L7 tied, exactly. At the best length dU/dL = 0 gives, with r = (1-eps)^L the chance")
print("one hearing keeps the line whole:   r ln(1/r) / (1 - r) = L / (L + c).   r depends on c/L alone.")
print("Then n = ln(delta)/ln(1-r) hearings (delta 0.1); first-order form r ~ exp(-2c/L) beside it:")


def r_exact(L, c):
    return brentq(lambda r: r * math.log(1 / r) / (1 - r) - L / (L + c), 1e-9, 1 - 1e-9)


for c in (1, 2, 3):
    print(f"  c {c}: " + "  ".join(
        f"L {L:2d} -> r {r_exact(L, c):4.2f} (~{math.exp(-2 * c / L):4.2f}), n {math.log(0.1) / math.log(1 - r_exact(L, c)):3.1f}"
        for L in (5, 6, 8, 10, 12, 16)))
# check the exact law against the brute-force optimum of U(L)
for c, eps in ((2, 0.05), (3, 0.03), (2, 0.08)):
    L, _ = best_L(c, eps)
    print(f"  check: c {c}, eps {eps}: best whole L {L}; r from eps {(1 - eps) ** L:5.3f}; r from the law at that L {r_exact(L, c):5.3f}")

# ---------------------------------------------------------------- L8 the core
head("L8. The smallest part that can be the song")
print("To be one song among M it must carry log2 M bits; at h bits a note that is log2 M / h notes.")
print("h from L4 (pitch only, mean step m) plus rhythm bits a note:")
print("  With the paper's own figure, 2.8 bits a note mid-line (Window 123): " + "  ".join(f"M {M:>10,d} -> {math.log2(M) / 2.8:3.1f} notes" for M in (1_000, 100_000, 10_000_000)))
for m in (1.0, 1.2, 1.5):
    hp = geo_entropy(q_from_mean(m))
    for hr in (0.5, 1.0):
        print(f"  mean step {m:3.1f} (pitch {hp:4.2f} bits) + rhythm {hr:3.1f}: " + "  ".join(
            f"M {M:>9,d} -> {math.log2(M) / (hp + hr):4.1f} notes" for M in (1_000, 100_000, 10_000_000)))

# ---------------------------------------------------------------- range
head("Range of a tune sung by many")
print("A voice of range R can move a tune by octaves only, so it sits up to 6 st off the tune's centre.")
for R in (19, 22, 24):
    print(f"  R {R} st: every voice can sing a tune of {R - 12} st; the middle voice (3 st off) {R - 6} st; "
          f"one voice choosing the key {R} st")

# ---------------------------------------------------------------- first checks against figures the paper holds
head("First checks against figures the paper already holds (read after the laws were written)")
tt = np.linspace(0.0005, 0.9995, 20000)


def peak_t(a):
    return float(tt[int(np.argmax(H(tt, a)))])


a_q = brentq(lambda a: peak_t(a) - 0.25, 0.5, 0.999)
mean_h = float(np.mean(H(tt, a_q)))
print(f"Window 123: a line's top comes a quarter of the way through -> a = {a_q:5.3f} (under the threshold 1).")
print(f"At that a the line's mean stands {mean_h:5.3f} sigma sqrt(n) above its last note.")
for n_notes, rms in ((8, 2.0), (8, 2.5), (10, 2.0)):
    print(f"  n {n_notes}, rms step {rms} st: law {mean_h * rms * math.sqrt(n_notes):4.1f} st above the end; Window 123 reads 1.2 st")
print("Module 0.4: steps 0.394 to 0.578 of intervals; the plain form of L4 cannot exceed 0.343.")
print("Module 0.4: a leap is turned back 0.43 to 0.73 of the time; L4's walk gives 0.57 to 0.67 (upward moves of 3 or more).")
