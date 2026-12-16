"""FORMULAS v7: the hook law in dose form. Made-up values only; no song is read.

How particular should a line be, given how many times it is heard?  python3 reports/formulas/code/formulas_v7.py
"""
import math
import numpy as np
from scipy.optimize import minimize_scalar

PHI = {
    "1 - exp(-x)        (concave)": lambda x: 1 - math.exp(-x),
    "x / (1 + x)        (concave)": lambda x: x / (1 + x),
    "logistic, knee 1.0 (S-shaped)": lambda x: 1 / (1 + math.exp(-4 * (x - 1.0))) - 1 / (1 + math.exp(4.0)),
    "logistic, knee 1.5 (S-shaped)": lambda x: 1 / (1 + math.exp(-4 * (x - 1.5))) - 1 / (1 + math.exp(6.0)),
}
L = 8          # notes in a line
S_MIN = 1.5    # bits a note of the plainest line the walk allows (made up)
S_MAX = 5.0    # bits a note of the boldest line still on the lattice and in range (made up)

print("A line of 8 notes heard h times has protection E = 8h. Its worth is I x phi(E / I).")
print("The best identity I*(h), between the plainest line (12 bits) and the boldest (40 bits):\n")
for name, phi in PHI.items():
    row = []
    for h in (1, 2, 3, 4, 5, 6, 8):
        res = minimize_scalar(lambda I: -I * phi(L * h / I), bounds=(L * S_MIN, L * S_MAX), method="bounded")
        row.append(f"h {h}: {res.x / L:4.2f}")
    xs = np.linspace(0.05, 12, 4000)
    xstar = xs[int(np.argmax([phi(x) / x for x in xs]))]
    tag = f"x* = {xstar:4.2f}, so I*/L = h / x*" if xstar > 0.06 else "no knee: as bold as the lattice allows at every h"
    print(f"  {name}: bits a note  " + "  ".join(row) + f"    ({tag})")
print("\nUnder P read strictly (every part given back with chance 1 - delta): I <= E / x_delta, so the most a")
print("line may carry is in proportion to its hearings, for any rising phi.")
print("So: under the strict reading and under the S-shaped forms, a line's surprise a note rises in step with")
print("the number of times it is heard, from the plainest line up to the lattice's ceiling. Under the concave")
print("forms read loosely there is no relation: every line is as bold as it can be.")
print("\nWhat the lore alone gives: hooks leap, other lines are speech-like. That is a step between the hook")
print("(or the chorus) and the rest, with no count in it: among lines that are not the hook, a line heard")
print("twice or three times is no bolder than a line heard once; among chorus lines, the same.")
