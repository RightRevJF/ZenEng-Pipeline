import math, numpy as np
from scipy.stats import norm
def Ustar(eps, c=2):
    Ls = np.arange(1, 400); U = (1 - eps) * (1 - (1 - eps) ** Ls) / (eps * (Ls + c)); return float(U.max())
SETS = {2: [5, 7], 3: [5, 5, 2], 5: [2, 2, 3, 2, 3], 7: [2, 2, 1, 2, 2, 2, 1], 12: [1] * 12}   # steps, semitones (fifth-built)
def eps_set(steps, s):
    n = len(steps); e = 0
    for i in range(n):
        lo, hi = steps[i - 1], steps[i]
        e += norm.sf(lo / (2 * s)) + norm.sf(hi / (2 * s))
    return min(e / n, 0.999)
def eps_even(N, s): return min(2 * norm.sf(6 / (N * s)), 0.999)
print("sigma | dear end N* (even spacing; real fifth-built spacing) | cheap end N* (even; real) ; eps at 7 even/real")
for s in (0.3, 0.4, 0.45, 0.5, 0.6, 0.75, 0.9):
    row = []
    for f in ("dear", "cheap"):
        ev = max((math.log2(N) * (Ustar(eps_even(N, s)) if f == "dear" else 1 - eps_even(N, s)), N) for N in SETS)
        re = max((math.log2(N) * (Ustar(eps_set(SETS[N], s)) if f == "dear" else 1 - eps_set(SETS[N], s)), N) for N in SETS)
        row.append(f"{f}: {ev[1]:2d} ; {re[1]:2d}")
    print(f"{s:4.2f} | " + " | ".join(row) + f" ; eps7 {eps_even(7, s):.3f}/{eps_set(SETS[7], s):.3f}, eps5 {eps_even(5, s):.3f}/{eps_set(SETS[5], s):.3f}")
