"""PATH section 13: F3's memory has no time constant (ACT-R traces fall as a power of time, exponent beta about 0.5).
With anticipation as the power-law-weighted memory of doubt, a(t) = integral d(s) (t - s)^(-beta) ds, the only time
scales left are the journey's length L and the return's length r, so the best L is a fixed multiple of r.
Rough estimate: a(L) ~ L^(1 - beta), area ~ D a(L), per unit of time best at L = r (1 - beta) / beta."""
import numpy as np
def area(L, r, beta, dt):
    n1, n2 = int(L / dt), int(r / dt)
    d = np.r_[np.zeros(1), np.ones(n1), np.zeros(n2)]
    t = np.arange(len(d)) * dt + dt / 2
    k = t ** -beta
    a = np.array([np.sum(d[:i + 1][::-1] * k[:i + 1]) * dt for i in range(len(d))])
    x, y = d - d[0], a - a[0]
    return 0.5 * float(np.sum((x[1:] + x[:-1]) / 2 * np.diff(y) - (y[1:] + y[:-1]) / 2 * np.diff(x)))
if __name__ == "__main__":
    for beta in (0.3, 0.5, 0.7):
        for r in (1.0, 4.0):
            dt = r / 200; Ls = r * np.linspace(0.1, 6, 60)
            rate = [area(L, r, beta, dt) / (L + r) for L in Ls]
            print(f"beta {beta} r {r}: best L = {Ls[int(np.argmax(rate))] / r:.2f} r  (rough estimate {(1 - beta) / beta:.2f})")
