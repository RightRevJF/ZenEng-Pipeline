"""FORMULAS v9 section 8.2 step 1, checked: a rising phi with two knees, inside the lattice's bounds, gives a fall (a jump down)."""
import math, numpy as np
def sg(x, k, a): return 1 / (1 + math.exp(-a * (x - k)))
L = 8; Is = np.linspace(L * 1.5, L * 5, 4000)
phi = lambda x: 0.1 * sg(x, 0.5, 12) + 0.9 * sg(x, 2.0, 12)
for h in np.arange(0.5, 6, 0.25):
    print(f"h {h:4.2f}  bits a note {Is[int(np.argmax([I * phi(L * h / I) for I in Is]))] / L:4.2f}")
