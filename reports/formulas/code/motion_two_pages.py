"""MOTION.md section 13: where the two pages part, checked (formulas window, 17 Dec 2026; made-up curves only).
Research vectors' JOURNEY (their PATH.md section 5): d = how far from home, a = its leaky memory (da/dt = (d - a)/tau),
JOURNEY = the area of the loop that d sweeps against a = integral of d (d - a) / tau dt.
My account (motion_path.account): one conserved store, paid at falls.
The same made-up journeys, all of the same cost (integral of d^2), are read by both."""
import numpy as np
from motion_path import account

n = 24
t = np.linspace(0, 1, n - 2)


def journey_rv(x, tau=6.0, rest=8):
    d = np.concatenate([[0.0], x, np.zeros(rest)])       # home, the journey, then home for a while
    a, area = 0.0, 0.0
    for v in d:
        area += v * (v - a) / tau
        a += (v - a) / tau
    return area


shapes = {"jump out, hold, drop home (a plateau)": np.ones(n - 2), "rise toward the return (the mirror of memory)": (1 - t + 1 / 22) ** -0.5,
          "leap out, step home": 1 - t + 0.02, "even arch": np.sin(np.pi * t) + 0.02, "late top (0.8), short release": np.where(t < 0.8, (t / 0.8) ** 2, (1 - t) / 0.2) + 0.02,
          "a comb (out and home at every step)": np.where(np.arange(n - 2) % 2 == 0, 1.0, 0.02)}
print(f"{'a made-up journey, all of one cost':46s} {'their JOURNEY':>14s} {'my account':>11s}")
rows = []
for nm, x in shapes.items():
    x = x / np.sqrt((x ** 2).sum())
    rows.append((nm, journey_rv(x), account(np.concatenate([[0.0], x, [0.0]]))))
mj = max(r[1] for r in rows)
for nm, j, a in rows:
    print(f"{nm:46s} {j / mj:14.2f} {a:11.2f}")
