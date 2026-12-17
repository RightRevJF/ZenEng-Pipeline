"""MOTION.md section 14: what path does the quantity itself like best? (formulas window, 17 Dec 2026; made-up curves)
The level-by-level reading of motion2._read is climbed blindly from random starts, on a path of 24 equal steps that must
begin and end at home. Printed: the shape it ends in. Then four named shapes are read for comparison."""
import numpy as np
from motion2 import _read

rng = np.random.default_rng(5)
n = 24


def val(inner):
    Y = np.concatenate([[0.0], np.clip(inner, 0, None), [0.0]])
    r = _read(Y)
    return -1.0 if r is None else r


def climb(start, iters=6000):
    x, v = start.copy(), val(start)
    for i in range(iters):
        y = x.copy()
        k = rng.integers(0, len(x))
        if rng.random() < 0.3:
            j = rng.integers(0, len(x)); y[k], y[j] = y[j], y[k]
        else:
            y[k] = max(0.0, y[k] + rng.normal(0, 0.4))
        vy = val(y)
        if vy > v:
            x, v = y, vy
    return x, v


def show(x):
    m = max(x.max(), 1e-9)
    return " ".join(str(int(round(9 * a / m))) for a in x)


print("Blind climbs from random starts (each row: the path's height at 22 inner steps, 0 to 9; home at both ends)")
ends = []
for s in range(6):
    x, v = climb(np.abs(rng.normal(0, 1, n - 2)))
    ends.append(x)
    print(f"  reading {v:.3f}   top at {np.argmax(x) / (n - 3):.2f}   {show(x)}")

t = np.linspace(0, 1, n - 2)
shapes = {"rise to the end, then drop home": t ** 2, "even arch": np.sin(np.pi * t), "leap out, step home": 1 - t,
          "late top (0.8), short release": np.where(t < 0.8, (t / 0.8) ** 2, (1 - t) / 0.2),
          "three small journeys, each higher": np.concatenate([np.linspace(0.1, 0.4, 7), [0.05], np.linspace(0.2, 0.7, 6), [0.05], np.linspace(0.3, 1.0, 7)]),
          "three small journeys, each lower": np.concatenate([np.linspace(0.3, 1.0, 7), [0.05], np.linspace(0.2, 0.7, 6), [0.05], np.linspace(0.1, 0.4, 7)]),
          "flat": np.ones(n - 2)}
print("\nNamed shapes read by the same quantity:")
for nm, x in shapes.items():
    print(f"  {nm:36s} {val(x):.3f}")
