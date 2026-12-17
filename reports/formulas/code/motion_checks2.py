"""MOTION.md, second piece: the derivations checked on made-up curves (formulas window, 17 Dec 2026). No song, no data.

DERIVATION 6 (speed). Add a cost on how fast the path moves: maximise
      integral of X(t) k(r - t) dt  -  gamma * integral of X^2 dt  -  mu * integral of (dX/dt)^2 dt
with X = 0 at leaving (t = 0) and at the return (t = D). Setting the first variation to nothing gives the path's
EQUATION OF MOTION:      2 mu X'' = 2 gamma X - k(r - t)
(mass mu; a pull home 2 gamma X; a push outward k that grows as the return nears). Solved here by finite differences.
The path can no longer drop in no time, so the top comes BEFORE the return. Where?
"""
import numpy as np

N = 2000
t = (np.arange(1, N) / N)                              # interior points of a journey of length 1
h = 1.0 / N


def solve(gamma, mu, kern):
    # -2 mu X'' + 2 gamma X = k   with X(0) = X(1) = 0
    main = np.full(N - 1, 4 * mu / h ** 2 + 2 * gamma)
    off = np.full(N - 2, -2 * mu / h ** 2)
    A = np.diag(main) + np.diag(off, 1) + np.diag(off, -1)
    return np.linalg.solve(A, kern)


print("DERIVATION 6. Where the top of the best journey falls (0 = leaving, 1 = the return),")
print("by how dear speed is against distance (a = sqrt(gamma/mu) x journey length) and how fast tension is forgotten (lambda x journey length).\n")
lams = (0.0, 1.0, 2.0, 4.0, 8.0)
print(f"{'a (speed cheap ->)':>20s} " + " ".join(f"lam {l:>4.1f}" for l in lams) + "     (power-law memory)")
for a in (0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0):
    row = []
    for lam in lams:
        X = solve(a * a, 1.0, np.exp(-lam * (1 - t)))
        row.append(t[np.argmax(X)])
    Xp = solve(a * a, 1.0, (1 - t + 0.02) ** -0.5)
    print(f"{a:20.1f} " + " ".join(f"{v:8.2f}" for v in row) + f"     {t[np.argmax(Xp)]:8.2f}")

print("\nThe same journey's rise against its fall (a = 8, lambda = 4): ", end="")
X = solve(64.0, 1.0, np.exp(-4 * (1 - t)))
pk = np.argmax(X)
print(f"top at {t[pk]:.2f}; it rises for {t[pk]:.2f} of the journey and falls in {1 - t[pk]:.2f}; steepest rise {np.max(np.diff(X)) / h:.2f}, steepest fall {-np.min(np.diff(X)) / h:.2f} (per unit time, top = {X.max():.3f})")
Xr = X[::-1]
kern = np.exp(-4 * (1 - t))
def value(Y): return float((Y * kern).sum() * h - 64.0 * (Y ** 2).sum() * h - (np.diff(Y, prepend=0, append=0) ** 2).sum() / h)
print(f"its worth by the principle {value(X):.5f}; walked backwards {value(Xr):.5f}; a plain arch of the same cost {value(np.sin(np.pi * t) * np.sqrt((X ** 2).sum() / (np.sin(np.pi * t) ** 2).sum())):.5f}")

print("\nDERIVATION 7 (the journey of journeys). The memory is scale-free, k(u) proportional to u^(-1/2), so the law has no scale of its own:")
print("stretch time by c and the best journey is the same curve stretched (checked: tops at the same place).")
for c in (1, 4, 16):
    n = 400
    tt = (np.arange(1, n) / n) * c
    hh = c / n
    kern = (c - tt + 1e-9) ** -0.5
    main = np.full(n - 1, 4 * (c ** 2 / 64.0) / hh ** 2 + 2.0)       # mu scaled so that a x length is held at 8
    off = np.full(n - 2, -2 * (c ** 2 / 64.0) / hh ** 2)
    Xc = np.linalg.solve(np.diag(main) + np.diag(off, 1) + np.diag(off, -1), kern)
    print(f"  journey {c:2d} times as long: top at {tt[np.argmax(Xc)] / c:.3f} of it")
