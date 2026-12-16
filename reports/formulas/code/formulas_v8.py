"""FORMULAS v8: the band of hearings, and A A B A with a bolder A. Made-up values only; no song is read.
python3 reports/formulas/code/formulas_v8.py
"""
import math
import numpy as np

L, S_MIN, S_MAX = 8, 1.5, 5.0   # notes a line; bits a note of the plainest and the boldest line (made up)
FORMS = {
    "logistic, knee 1.0": lambda x: 1 / (1 + math.exp(-4 * (x - 1.0))) - 1 / (1 + math.exp(4.0)),
    "logistic, knee 1.5": lambda x: 1 / (1 + math.exp(-4 * (x - 1.5))) - 1 / (1 + math.exp(6.0)),
}


def knee(phi):
    xs = np.linspace(0.05, 12, 6000)
    return float(xs[int(np.argmax([phi(x) / x for x in xs]))])


def best_line(h, phi):
    """the worth of one line heard h times when it is made as bold as its hearings allow"""
    Is = np.linspace(L * S_MIN, L * S_MAX, 2000)
    vals = [I * phi(L * h / I) for I in Is]
    i = int(np.argmax(vals))
    return float(vals[i]), float(Is[i] / L)


print("240 sung notes, split into lines of 8 notes each heard h times, every line as bold as its hearings allow.")
print("Worth for each sung note (bits), by h:\n")
for name, phi in FORMS.items():
    xs = knee(phi)
    lo, hi = xs * S_MIN, xs * S_MAX
    row = []
    for h in (1, 2, 3, 5, 6, 10, 15, 30):
        v, s = best_line(h, phi)
        row.append(f"h {h:2d}: {v / (L * h):5.3f} ({s:3.1f} b/note)")
    print(f"  {name} (x* {xs:4.2f}; band of hearings {lo:3.1f} to {hi:3.1f}, ratio {S_MAX / S_MIN:3.1f}):")
    print("     " + "  ".join(row))
print("\nInside the band the worth of a sung note is the same however the time is split: fewer, bolder lines heard")
print("more, or more, plainer lines heard less. Below the band a line cannot be plain enough to be kept; above it a")
print("line cannot be bold enough to use its hearings. The band's ratio is the lattice's own, s_max / s_min.")

print("\nA chorus heard H times: A B C D, against A A B A with a plain A, against A A B A with its A as bold as it can use.")
for name, phi in FORMS.items():
    print(f"  {name}:")
    for H in (2, 3, 4, 6):
        one, s1 = best_line(H, phi)          # a line heard H times, at its best boldness
        abcd = 4 * one
        I_plain = L * s1                     # the same tune as A B C D's A, now heard 3H times
        plain = I_plain * phi(L * 3 * H / I_plain) + one
        boldA, s3 = best_line(3 * H, phi)
        bold = boldA + one
        print(f"     H {H}: A B C D {abcd:5.1f}   A A B A plain {plain:5.1f}   A A B A bold {bold:5.1f} (its A at {s3:3.1f} b/note)")
print("  This page: A B C D over A A B A once 3H passes the band's top, even with the boldest A; and a bold A over a")
print("  plain A at every H. FRAMEWORK, with no identity term, cannot tell the bold A from the plain one.")
