import importlib.util, numpy as np, warnings
warnings.filterwarnings("ignore")
s = importlib.util.spec_from_file_location("m1", "/home/claude/rv/reports/research_vectors/code/m1_spacing_optimum.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
from scipy.optimize import minimize
D, L, R = 180.0, 8.0, 7
def best_with(n, P, k=None):
    """best schedule with gap k (0-based) forced to L (massed pair k,k+1); others share the free time."""
    free = (D - L) - (n - 1) * L
    idx = [j for j in range(n - 1) if j != k]
    def tf(x):
        z = np.concatenate([[0.0], x]); w = np.exp(z - z.max()); w /= w.sum()
        g = np.full(n - 1, L); g[idx] += free * w
        return np.concatenate([[0.0], np.cumsum(g)])
    f = lambda x: -m.activation_after(list(tf(x)), D, R, P)
    dim = len(idx) - 1
    if dim == 0: return -f(np.zeros(0))
    rng = np.random.default_rng(2)
    starts = [np.zeros(dim), np.linspace(0, -2, dim + 1)[1:], np.linspace(0, 2, dim + 1)[1:]] + [rng.normal(0, 1, dim) for _ in range(5)]
    return -min(minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-10)).fun for x0 in starts)
for name, P in m.SETS.items():
    for n in (4, 6, 8):
        mb = best_with(n, P)
        costs = [np.exp(best_with(n, P, k) - mb) - 1 for k in range(n - 1)]
        print(f"{name:8s} n {n}: change in strength when pair k is massed (k=1 first pair): " + "  ".join(f"{k+1}:{c*100:+.1f}%" for k, c in enumerate(costs)))
