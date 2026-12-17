"""EQUATIONS.md part 4: what field does the quantity itself ask for? (made-up curves; formulas window, 17 Dec 2026)
A path on a grid of 64 beats (16 bars) is climbed blindly on Q's own three scales (beats in a bar; bars in four;
four-bar units in the song). Printed: the path it ends in, bar by bar and beat by beat."""
import numpy as np
from equations_v1 import account

rng = np.random.default_rng(11)
BEATS, RHO, NB = 4, 4, 16


def q_of(X):
    bars = X.reshape(NB, BEATS).mean(1)
    four = bars.reshape(NB // RHO, RHO).mean(1)
    rs = [account(np.clip(X - np.repeat(bars, BEATS), 0, None)), account(np.clip(bars - np.repeat(four, RHO), 0, None)),
          account(np.clip(four - four.mean(), 0, None))]
    rs = [r if r is not None else 0.0 for r in rs]
    return float(np.mean(rs)), rs


def climb(iters=40000):
    x = np.abs(rng.normal(1, 0.5, NB * BEATS)); x[-1] = 0.0
    v = q_of(x)[0]
    for _ in range(iters):
        y = x.copy()
        k = rng.integers(0, len(x) - 1)
        if rng.random() < 0.2:
            b = rng.integers(0, NB); y[b * BEATS:(b + 1) * BEATS] = np.clip(y[b * BEATS:(b + 1) * BEATS] + rng.normal(0, 0.3), 0, None)
        else:
            y[k] = max(0.0, y[k] + rng.normal(0, 0.3))
        y[-1] = 0.0
        vy = q_of(y)[0]
        if vy > v:
            x, v = y, vy
    return x, v


for s in range(3):
    x, v = climb()
    bars = x.reshape(NB, BEATS).mean(1)
    print(f"Q {v:.3f}  by scale {[round(r, 2) for r in q_of(x)[1]]}")
    print("   bars (0-9):  " + " ".join(str(int(round(9 * b / bars.max()))) for b in bars))
    print("   beats of bars 1-4:  " + " | ".join(" ".join(str(int(round(9 * a / x.max()))) for a in x[i * 4:(i + 1) * 4]) for i in range(4)))
