"""IDENTITY 8.15, law 2 checked: the spread left in what a ranking judge reads, best of n (formulas window, 17 Dec 2026).
Made-up points. Predicted: the best of n lies about as far from the judge's best point as the nearest of n draws does,
r = (V_R n p0)^(-1/R), with V_R the volume of the unit ball in R directions and p0 the maker's density at that point;
the spread in each direction is then about r / sqrt(R + 2)."""
import math
import numpy as np

rng = np.random.default_rng(1217)


def predicted(n, R):
    p0 = (2 * math.pi) ** (-R / 2) * math.exp(-R / 2)          # standard normal maker, judge's best at +1 in each direction
    V = math.pi ** (R / 2) / math.gamma(R / 2 + 1)
    return (V * n * p0) ** (-1 / R) / math.sqrt(R + 2)


def measured(n, R, trials=3000):
    X = rng.standard_normal((trials, n, R))
    best = X[np.arange(trials), np.argmin(((X - 1.0) ** 2).sum(-1), axis=1)]
    return float(np.sqrt(((best - 1.0) ** 2).mean()))


if __name__ == "__main__":
    print(f"{'the judge reads':>16s} {'best of':>8s} {'spread measured':>16s} {'predicted':>10s} {'n^(-1/R)':>9s}")
    for R in (1, 3, 6):
        for n in (10, 100, 1000):
            print(f"{R:16d} {n:8d} {measured(n, R):16.3f} {predicted(n, R):10.3f} {n ** (-1 / R):9.3f}")
