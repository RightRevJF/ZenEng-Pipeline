"""Q4 operating points: for each scale, the least-concentrated (max-entropy)
pitch distribution with which an ideal 24-key harmonic-template listener names
the intended key with probability >= P* after N i.i.d. notes.

Run:  python3 -I q4_operating.py        (~3-6 min)
Depends on q4_hierarchy.py in the same folder.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import q4_hierarchy as H

DRAWS = 8000


def share_at(sc, key, T, N, target, cmax, c_lo):
    lo, hi = c_lo, cmax * 0.995
    p_hi = H.maxent(sc, key, T, hi)
    if p_hi is None or H.p_correct(p_hi, sc, key, T, N, DRAWS) < target:
        return None
    p_lo = np.ones(len(sc)) / len(sc) if c_lo <= H.min_llr(np.ones(len(sc)) / len(sc), sc, key, T) else H.maxent(sc, key, T, lo)
    if H.p_correct(p_lo, sc, key, T, N, DRAWS) >= target:
        return lo, p_lo
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        p = H.maxent(sc, key, T, mid)
        if p is None or H.p_correct(p, sc, key, T, N, DRAWS) < target:
            lo = mid
        else:
            hi, p_hi = mid, p
    return hi, p_hi


if __name__ == "__main__":
    for gamma in (1.0, 0.5, 2.0):
        T = H.templates(gamma)
        print("=" * 78 + f"\ngamma = {gamma}")
        print(f"  {'scale':<40} {'N':>3} {'P*':>5}  commonest     share  2nd           share  H(bits)")
        for nm, (sc, t, mode) in H.SCALES.items():
            key = (t, mode)
            cmax, _ = H.cmax_lp(sc, key, T)
            c_lo = max(0.0, H.min_llr(np.ones(len(sc)) / len(sc), sc, key, T))
            for N in (10, 20, 30, 40):
                for target in (0.9,):
                    r = share_at(sc, key, T, N, target, cmax, c_lo)
                    if r is None:
                        print(f"  {nm[:40]:<40} {N:>3} {target:>5}  unreachable")
                        continue
                    c, p = r
                    o = np.argsort(-p)
                    Hb = -np.sum(p[p > 0] * np.log2(p[p > 0]))
                    print(f"  {nm[:40]:<40} {N:>3} {target:>5}  {H.deg_name(sc[o[0]], t, sc):<12} {p[o[0]]:.3f}  "
                          f"{H.deg_name(sc[o[1]], t, sc):<12} {p[o[1]]:.3f}  {Hb:.2f}")
