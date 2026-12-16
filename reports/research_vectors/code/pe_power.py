"""Pe's power and shape, made-up hymns only (research vectors, 16 Dec 13:5x; no hymn read).
1. Shape: under F3 the cost of a misfit leap in a refrain is proportional to R(H), the refrain's recall 7 days after a
   hymn whose refrain is sung H times, one stanza-and-refrain apart (stanza 30 s, refrain 15 s). Printed for H = 2..8.
2. Power: refrain hymns N, H drawn from 2..6, each refrain ~ 24 notes after the first; misfit leaps binomial with rate
   p(H) = p0 * (1 - k * (R(H) - R(2)) / (R(6) - R(2))). Share of 2000 made-up books in which Pe's test passes
   (Spearman rho < 0, one-sided p < .05), for k = 0 (no effect: the false-pass rate) and k = 0.3, 0.5, 0.8."""
import importlib.util, os, math
import numpy as np
from scipy.stats import spearmanr
_h = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m1", os.path.join(_h, "m1_spacing_optimum.py"))
m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)

def R(H, P, stanza=30.0, refrain=15.0):
    ts = [stanza + i * (stanza + refrain) for i in range(H)]
    D = ts[-1] + refrain
    return m1.recall(m1.activation_after(ts, D, 7, P), P)

rng = np.random.default_rng(20261216)
for name, P in m1.SETS.items():
    r = {H: R(H, P) for H in range(1, 9)}
    print(name, "R(H):", " ".join(f"{H}:{r[H]:.3f}" for H in r), " R(6)/R(2) =", round(r[6] / r[2], 2))
    for N in (20, 40, 80):
        row = []
        for k in (0.0, 0.3, 0.5, 0.8):
            hits = 0
            for _ in range(2000):
                Hs = rng.integers(2, 7, N)
                p = 0.08 * (1 - k * (np.array([r[h] for h in Hs]) - r[2]) / (r[6] - r[2]))
                share = rng.binomial(24, np.clip(p, 0, 1)) / 24
                rho, pv = spearmanr(Hs, share)
                hits += (rho < 0) and (pv / 2 < .05)
            row.append(f"k {k}: {hits / 2000:.2f}")
        print(f"   N {N}: " + "; ".join(row))
