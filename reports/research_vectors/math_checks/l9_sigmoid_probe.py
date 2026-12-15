"""FORMULAS v2, L9 step 2: is E_i/s_i equal at the optimum "whatever phi is"? An S-shaped phi (as F3's logistic recall) with
scarce time: the optimum puts all protection on one note. Made-up surprisals only."""
import numpy as np
from scipy.optimize import minimize
s = np.array([1.0, 2.0, 3.0, 4.0, 6.0]); T = 6.0
def phi(x): return 1 / (1 + np.exp(-(x - 2.0) * 3))
def neg(z):
    w = np.exp(z) / np.exp(z).sum(); E = T * w
    return -np.sum(s * phi(E / s))
best = min((minimize(neg, np.random.default_rng(k).normal(0, 2, len(s)), method="Nelder-Mead",
                     options=dict(maxiter=20000, fatol=1e-12, xatol=1e-9)) for k in range(30)), key=lambda r: r.fun)
E = T * np.exp(best.x) / np.exp(best.x).sum()
print("optimum E", np.round(E, 3), "E/s", np.round(E / s, 3), "value", round(-best.fun, 4))
eq = T * s / s.sum(); print("equal-ratio allocation value", round(float(np.sum(s * phi(eq / s))), 4))
