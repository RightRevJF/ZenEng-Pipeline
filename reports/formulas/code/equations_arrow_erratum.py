"""equations_arrow_erratum.py (formulas window, 23 Dec 2026). A check by number of one sentence in FOR_the_arrow.md that
was too wide: "every stationary Gaussian law is reversible". True of one stream. Of two streams read together it is
true only when neither leads the other. Random numbers only; no song. Theorem 1 itself (which assumes reversibility)
is not touched by this."""
import math
import numpy as np
rng = np.random.default_rng(7)


def stationary(Am, Sig):
    S = Sig.copy()
    for _ in range(4000):
        S = Am @ S @ Am.T + Sig
    return S


def logN(x, m, V):
    d = x - m
    return -0.5 * (len(x) * math.log(2 * math.pi) + np.linalg.slogdet(V)[1] + d @ np.linalg.solve(V, d))


def arrow(path, Am, Sig):
    f = sum(logN(path[i + 1], Am @ path[i], Sig) for i in range(len(path) - 1)); r = path[::-1]
    b = sum(logN(r[i + 1], Am @ r[i], Sig) for i in range(len(r) - 1))
    return f - b


for name, Am in (("neither stream leads (each regresses alone)", np.array([[0.7, 0.0], [0.0, 0.4]])),
                 ("the first stream leads the second", np.array([[0.7, 0.0], [0.5, 0.4]])),
                 ("the two turn about each other", np.array([[0.6, -0.4], [0.4, 0.6]]))):
    Sig = np.eye(2); S = stationary(Am, Sig); worst = 0.0
    for _ in range(200):
        path = rng.normal(0, 1.5, (int(rng.integers(3, 30)), 2))
        end = -0.5 * path[-1] @ np.linalg.solve(S, path[-1]) + 0.5 * path[0] @ np.linalg.solve(S, path[0])
        worst = max(worst, abs(arrow(path, Am, Sig) - end))
    print("%-45s reversible: %-5s  largest difference from the endpoint term over 200 random paths: %.2e"
          % (name, bool(np.allclose(Am @ S, S @ Am.T)), worst))
