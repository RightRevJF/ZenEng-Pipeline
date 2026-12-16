"""FORMULAS v5: L1 recomputed on the real fifth-built sets, with a note's worth taken from L4's walk.

Asked by test songs (v4 check: even spacing was wrong for the real sets; log2 N overstates) and by
research vectors (under information alone there is no finite optimum: name the cost).
No song is read.  python3 reports/formulas/code/formulas_v5.py
"""
import math
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


FIFTH = 12 * math.log2(1.5)


def real_set(N):
    pts = sorted((k * FIFTH) % 12 for k in range(N))
    return [b - a for a, b in zip(pts, pts[1:] + [pts[0] + 12])]


def eps_real(N, sigma):
    st = real_set(N)
    tot = 0.0
    for i in range(N):
        tot += norm.sf(st[i] / (2 * sigma)) + norm.sf(st[i - 1] / (2 * sigma))
    return min(tot / N, 0.999)


def eps_even(N, sigma):
    return min(2 * norm.sf(6 / (N * sigma)), 0.999)


def Ustar(eps, c=2):
    Ls = np.arange(1, 400)
    U = (1 - eps) * (1 - (1 - eps) ** Ls) / (eps * (Ls + c))
    i = int(np.argmax(U))
    return float(U[i]), int(Ls[i])


def walk_entropy(N, mean_semitones):
    """bits a note of L4's walk (two-sided geometric in places) on N places, mean |step| fixed in semitones"""
    m = mean_semitones * N / 12.0  # mean step in places
    q = brentq(lambda q: 2 * q / (1 - q * q) - m, 1e-9, 1 - 1e-9)
    ks = np.arange(-400, 401)
    p = (1 - q) / (1 + q) * q ** np.abs(ks)
    return float(-(p * np.log2(p)).sum())


head("The real sets' steps (semitones) and the chance a note is taken for a neighbour")
for N in (3, 5, 7, 12):
    print(f"  N {N:2d}: steps " + " ".join(f"{s:4.2f}" for s in real_set(N)))
print("\n sigma   eps at 5: even / real     eps at 7: even / real")
for s in (0.3, 0.4, 0.45, 0.5, 0.6, 0.75, 0.9):
    print(f"  {s:4.2f}        {eps_even(5, s):5.3f} / {eps_real(5, s):5.3f}            {eps_even(7, s):5.3f} / {eps_real(7, s):5.3f}")
print("  (test songs' figures at 7 real places, 0.028, 0.069, 0.123 at sigma 0.3, 0.4, 0.5, are confirmed if these agree)")

head("A note's worth: log2 N against the entropy of L4's walk at a fixed mean step in semitones")
for ms in (1.7, 2.0):
    print(f"  mean step {ms} st: " + "  ".join(f"N {N}: walk {walk_entropy(N, ms):4.2f} (log2 {math.log2(N):4.2f})" for N in (3, 5, 7, 12)))
print("  If cost were counted in places, not semitones, the walk's entropy would not depend on N at all,")
print("  and more places would add nothing. A3 says the cost is the size of the change, so semitones.")

head("L1 step 3 on the real sets {3, 5, 7} (12 is out for voices, step 7): which carries most a note")
print("worth = L4's walk at mean step 2 st; dear = a misplaced note loses the thread (c = 2); cheap = itself only")
print(" sigma   dear: 3     5     7   best | cheap: 3     5     7   best")
for s in (0.3, 0.4, 0.45, 0.5, 0.6, 0.75, 0.9):
    dear, cheap = {}, {}
    for N in (3, 5, 7):
        e = eps_real(N, s)
        h = walk_entropy(N, 2.0)
        dear[N] = h * Ustar(e)[0]
        cheap[N] = h * (1 - e)
    bd, bc = max(dear, key=dear.get), max(cheap, key=cheap.get)
    print(f"  {s:4.2f}      " + " ".join(f"{dear[N]:5.2f}" for N in (3, 5, 7)) + f"    {bd}   |      "
          + " ".join(f"{cheap[N]:5.2f}" for N in (3, 5, 7)) + f"    {bc}")

head("Step 4 again, on the real sets: can one chance of loss serve L1 and L5?")
print("L5's lines of 6 to 13 notes need eps of 0.03 to 0.08. The voice noise at which each set meets that:")
for N in (5, 7):
    lo = brentq(lambda s: eps_real(N, s) - 0.03, 0.05, 2.0)
    hi = brentq(lambda s: eps_real(N, s) - 0.08, 0.05, 2.0)
    print(f"  N {N}: sigma from {lo:4.2f} to {hi:4.2f}")
print("So it can, at one voice noise for each set: version 4's contradiction came from even spacing. Withdrawn.")
print("But then, at ONE voice noise, five places and seven would have very different best line lengths:")
for s in (0.3, 0.35, 0.4, 0.45):
    e5, e7 = eps_real(5, s), eps_real(7, s)
    for c in (2,):
        print(f"  sigma {s:4.2f}: eps5 {e5:6.4f} -> L* {Ustar(e5, c)[1]:3d};  eps7 {e7:6.4f} -> L* {Ustar(e7, c)[1]:3d};  ratio {Ustar(e5, c)[1] / Ustar(e7, c)[1]:4.1f}")
