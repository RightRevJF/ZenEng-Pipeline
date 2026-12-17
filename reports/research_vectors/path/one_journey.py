"""PATH.md section 4: one journey, analytically and on the grid. Made-up numbers only.
Departure d jumps to depth D for L time units, then home (d = 0) for r units. Anticipation a is the leaky integral of d
(time constant tau). The loop's area is D * a(L) = D^2 (1 - exp(-L / tau)). Per unit of time: D^2 (1 - e^(-L/tau)) / (L + r).
Its best L solves e^x = 1 + x + r / tau, x = L / tau. If a journey of depth D keeps the listener with chance
exp(-D / kappa) (F2: decoding bounded; the further from home the likelier the frame is lost), the best depth is 2 kappa."""
import numpy as np
from scipy.optimize import brentq

def area_grid(D, L, r, tau, dt=0.001):
    n1, n2 = int(L / dt), int(r / dt)
    d = np.r_[np.zeros(1), np.full(n1, D), np.zeros(n2)]
    a = np.zeros_like(d)
    for i in range(1, len(d)): a[i] = a[i - 1] + dt / tau * (d[i] - a[i - 1])
    x, y = d - d[0], a - a[0]
    return 0.5 * float(np.sum((x[1:] + x[:-1]) / 2 * np.diff(y) - (y[1:] + y[:-1]) / 2 * np.diff(x)))

D, tau = 1.0, 1.0
for r in (0.5, 1.0, 2.0):
    x = brentq(lambda x: np.exp(x) - 1 - x - r / tau, 1e-6, 20)
    Ls = np.linspace(0.05, 6, 120)
    best = Ls[np.argmax([area_grid(D, L, r, tau) / (L + r) for L in Ls])]
    print(f"return time r = {r} tau: best journey L* = {x:.2f} tau by the formula, {best:.2f} tau on the grid")
print("area of one loop, formula against grid (L = 1.5 tau, r = 3 tau):", round(D * D * (1 - np.exp(-1.5)), 3), round(area_grid(D, 1.5, 3.0, tau), 3))
for kappa in (0.5, 1.0):
    Ds = np.linspace(0.05, 5, 200)
    print(f"kappa = {kappa}: best depth by D^2 exp(-D/kappa) = {Ds[np.argmax(Ds**2 * np.exp(-Ds / kappa))]:.2f} (2 kappa = {2 * kappa})")
