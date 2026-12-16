"""FORMULAS v4: the number of places from P itself, with no tolerance; and how often home sounds.

No song is read.  python3 reports/formulas/code/formulas_v4.py
"""
import math
import numpy as np
from scipy.stats import norm


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


def Ustar(eps, c=2):
    Ls = np.arange(1, 400)
    U = (1 - eps) * (1 - (1 - eps) ** Ls) / (eps * (Ls + c))
    i = int(np.argmax(U))
    return float(U[i]), int(Ls[i])


head("L1 (v4). The number of places that carries the most identity a note")
print("N places evenly round the octave are 12/N apart; a note is misplaced with chance eps(N) = 2 Q(6/(N sigma)).")
print("A note on N places carries log2 N bits. What a misplaced note costs is not known, so two ends:")
print("  dear : it loses the thread, as in L5 (rate = log2 N x U*(eps), end cost 2)")
print("  cheap: it loses itself only          (rate = log2 N x (1 - eps))")
print("N* = the best N; in brackets, every N within 5% of the best.\n")
print(" sigma   dear end: N*  (5% band)  eps    line it allows | cheap end: N*  (5% band)  eps")
for sigma in (0.3, 0.4, 0.45, 0.5, 0.6, 0.75, 0.9):
    A, B = [], []
    for N in range(2, 40):
        eps = min(2 * norm.sf(6 / (N * sigma)), 0.999)
        U, L = Ustar(eps)
        A.append((math.log2(N) * U, N, eps, L))
        B.append((math.log2(N) * (1 - eps), N, eps))
    a, b = max(A), max(B)
    na = [n for v, n, *_ in A if v > 0.95 * a[0]]
    nb = [n for v, n, *_ in B if v > 0.95 * b[0]]
    print(f"  {sigma:4.2f}        {a[1]:2d}     ({na[0]:2d} to {na[-1]:2d})   {a[2]:5.3f}    {a[3]:2d} notes      |      {b[1]:2d}     ({nb[0]:2d} to {nb[-1]:2d})   {b[2]:5.3f}")
print("\nFor sigma 0.4 to 0.6 the two ends bracket 4 to 10, and the only fifth-built sets inside are 5 and 7.")
print("At the dear end a pitch is misplaced 3 to 12 times in a thousand, which would allow lines of 17 to 38 notes.")
print("Lines are 6 to 13 (L5, eps 0.03 to 0.08). So the loss that sets a line's length is NOT pitch misplaced:")
print("A9's 'one chance of loss' cannot include L1. The tie of z to eps (v2) is withdrawn.")

head("L2 step 6. How often home sounds")
print("If the frame is lost with chance e a note and only a sounding of the origin re-sets it, and an origin")
print("note carries no identity (cost 1 slot), the best gap is L5's law with c = 1. Share of notes on the origin:")
for e in (0.02, 0.03, 0.05, 0.08, 0.12):
    U, n = Ustar(e, c=1)
    print(f"  e {e:4.2f}: an origin note every {n + 1:2d} notes, share {1 / (n + 1):5.3f}")
print("If the frame is lost as the thread is (e = eps of L5, a named sub-assumption), a line of best length")
print("for end cost c holds about this many origin notes:")
for c in (2, 3):
    row = []
    for e in (0.03, 0.05, 0.08):
        _, L = Ustar(e, c)
        _, n = Ustar(e, 1)
        row.append(f"e {e:4.2f}: L* {L:2d}, origin notes {L / (n + 1):4.2f}")
    print(f"  c {c}: " + " | ".join(row) + f"    (root of c = {math.sqrt(c):4.2f})")
