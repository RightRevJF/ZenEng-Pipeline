"""
Sensitivity of the beats-only fixed point to the placement rule sigma_j ~ W_j^gamma
(gamma = 1 is linear probability matching, used in fixedpoint.py; gamma > 1 is a writer who
over-weights the strongest slot).  Flat gain, critical-Hopf cube-root response.

Also: the bar-level gain ratio g needed for a given first-beat share under gamma = 1.

Run: python3 gamma.py
"""
import numpy as np

def fp(n, gamma, g=1.0, iters=20000):
    s = np.ones(n) / n; s[0] += 1e-3; s /= s.sum()
    j = np.arange(n)
    for _ in range(iters):
        Cb = abs(np.sum(s * np.exp(-2j * np.pi * j / n)))   # bar component
        Ct = abs(np.sum(s))                                  # beat component (= 1)
        x = (g * Cb) ** (1 / 3) / Ct ** (1 / 3)
        W = np.ones(n); W[0] += x
        new = W ** gamma / np.sum(W ** gamma)
        if np.max(abs(new - s)) < 1e-14:
            break
        s = 0.5 * s + 0.5 * new
    return s[0]

print("first-beat share of on-beat stresses, sigma ~ W^gamma, flat gain")
for gamma in [1, 1.5, 2, 3, 4]:
    print("  gamma=%.1f  3/4: %.3f   6/8 (beat level): %.3f" % (gamma, fp(3, gamma), fp(2, gamma)))
print("gain ratio g = G_bar/G_beat needed (gamma = 1): x^3 + n x^2 = g, x = (n s - 1)/(1 - s)")
for n, targets in [(3, [0.40, 0.434, 0.45, 0.50, 0.583, 0.633]), (2, [0.55, 0.618, 0.65, 0.70])]:
    for s in targets:
        x = (n * s - 1) / (1 - s)
        print("  n=%d s1=%.3f -> x=%.3f, g=%.2f" % (n, s, x, x ** 3 + n * x ** 2))


def fp44(gamma, iters=20000):
    """4/4 beats-only with half-bar level (beat P=1, half P=2, bar P=4), flat gain."""
    n = 4; j = np.arange(n)
    s = np.ones(n) / n; s[0] += 1e-3; s /= s.sum()
    for _ in range(iters):
        A = {P: abs(np.sum(s * np.exp(-2j * np.pi * (n // P) * j / n))) ** (1 / 3) for P in (1, 2, 4)}
        W = np.zeros(n)
        for P, a in A.items():
            W += a * (j % P == 0)
        new = W ** gamma / np.sum(W ** gamma)
        if np.max(abs(new - s)) < 1e-14:
            break
        s = 0.5 * s + 0.5 * new
    return s

print("4/4 check (beat, half, bar), flat gain; Essen 4/4 onsets: b1 share 0.336, b1/b2 1.88, b1/b3 1.35")
for gamma in [1, 2]:
    s = fp44(gamma)
    print("  gamma=%d  b1=%.3f b2=%.3f b3=%.3f b4=%.3f  b1/b2=%.2f b1/b3=%.2f" %
          (gamma, s[0], s[1], s[2], s[3], s[0] / s[1], s[0] / s[2]))

from fixedpoint import gain
print("tempo tables, beats only: s1 = (1+x)^gamma / ((1+x)^gamma + n - 1), x^3 = g (n s1 - 1)/(n - 1)")
for n, name, nb in [(3, "3/4 (T = crotchet)", 3), (2, "6/8 (T = dotted crotchet)", 2)]:
    for mode in ["flat", "loggauss", "vnm_1.0"]:
        for gamma in [1, 2]:
            row = []
            for T in [300, 400, 500, 600, 700, 800, 1000, 1200]:
                g = gain(1000.0 / (nb * T), mode) / gain(1000.0 / T, mode)
                print_s = fp(n, gamma, g)
                row.append("%d:%.3f" % (T, print_s))
            print("  %-26s %-9s gamma=%d  %s" % (name, mode, gamma, " ".join(row)))
