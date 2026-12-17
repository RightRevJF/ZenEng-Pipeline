"""PATH section 12: the retransition law, checked. Two homes; a sticky chain (home moves with chance rho a step);
evidence delta nats a step. Once the away home is settled, its log-odds sit at l* where the hazard's loss each step
equals delta: l* ~ log(delta / rho), however long it lasted. Going home then takes about l* / delta steps of home
evidence (an upper estimate; the hazard helps a little)."""
import numpy as np
def step(l, rho, delta):
    p = 1 / (1 + np.exp(-l)); p = p * (1 - rho) + (1 - p) * rho; return np.log(p / (1 - p)) + delta
for rho in (1 / 16, 1 / 64, 1 / 256):
    for delta in (0.1, 0.3):
        l = 0.0
        for _ in range(400): l = step(l, rho, delta)
        lmax, n = l, 0
        while l > 0: l = step(l, rho, -delta); n += 1
        print(f"rho 1/{round(1 / rho):3d}, delta {delta}: settled log-odds {lmax:4.2f} (log(delta/rho) {np.log(delta / rho):4.2f}); "
              f"steps home {n:2d} (estimate {np.log(delta / rho) / delta:4.1f})")
