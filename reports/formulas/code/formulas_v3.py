"""FORMULAS v3: arithmetic added after the checks of v2 (research vectors 18:10 and 20:14; test songs 19:13).

No song is read. Made-up voices, walks and surprisals only.  python3 reports/formulas/code/formulas_v3.py
"""
import math
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(20261216)


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


# ---------------------------------------------------------------- the range law, restated
head("Range law (v3): a crowd's tune spans at most R - w")
print("Voice i sings comfortably within R/2 of its centre c_i and may move the tune by whole octaves.")
print("A tune of span S in key k fits voice i iff the folded distance of k from c_i is <= (R - S)/2.")
print("Best key: the largest folded distance is half the arc w (of the 12-semitone circle) the centres cover.")
print("Brute force on made-up crowds (R = 20), against R - w:")


def widest_span(centres, R, step=0.05):
    best = -1.0
    for k in np.arange(0, 12, step):
        d = np.abs((centres - k + 6) % 12 - 6).max()
        best = max(best, R - 2 * d)
    return best


def arc(centres):
    c = np.sort(centres % 12)
    gaps = np.diff(np.concatenate((c, [c[0] + 12])))
    return 12 - gaps.max()


for name, centres in (("two voices an octave apart", np.array([0.0, 12.0])),
                      ("centres within 3 st after folding", rng.uniform(0, 3, 40) + 12 * rng.integers(0, 2, 40)),
                      ("centres within 7 st after folding", rng.uniform(0, 7, 40) + 12 * rng.integers(0, 2, 40)),
                      ("centres anywhere", rng.uniform(0, 24, 400))):
    print(f"  {name:36s}: w {arc(centres):5.2f}   widest span by search {widest_span(centres, 20):5.2f}   R - w {20 - arc(centres):5.2f}")
print("  One voice choosing its own key: w = 0, span up to R. So solo ceiling minus crowd ceiling = w, at most 12.")

print("\nWhy lengths must be matched: the span of a made-up walk grows with its number of notes")
print("(steps as in v2's null walks, shut inside 15 places):")


def walk_span(n, trials=4000):
    ks = np.arange(1, 8)
    w = np.concatenate(([0.4], 0.4 ** ks, 0.4 ** ks))
    vals = np.concatenate(([0], ks, -ks))
    out = []
    for _ in range(trials):
        x, lo, hi = 7, 7, 7
        st = rng.choice(vals, size=n, p=w / w.sum())
        for s in st:
            y = x + s
            if 0 <= y <= 14:
                x = y
            lo, hi = min(lo, x), max(hi, x)
        out.append(hi - lo)
    return float(np.mean(out))


print("  " + "  ".join(f"{n} notes: {walk_span(n):4.1f}" for n in (30, 60, 120, 240, 480)))
print("  A long song reads wider than a short one for no reason but its length.")

# ---------------------------------------------------------------- L9 under an S-shaped curve
head("L9 (v3): what the first-order condition gives when the curve is S-shaped")
print("Research vectors: phi'(x) = mu fixes one ratio only if phi is concave. With an S-shaped phi and too")
print("little time, the optimum is a corner. In general (many notes): the kept notes share ONE ratio x*,")
print("x* = argmax phi(x)/x, and the rest get nothing.")
phi = lambda x: 1 / (1 + np.exp(-3 * (x - 2))) - 1 / (1 + np.exp(6))
xstar = minimize_scalar(lambda x: -phi(x) / x, bounds=(0.1, 10), method="bounded").x
print(f"  logistic centred at 2, slope 3: x* = {xstar:5.3f}, phi(x*)/x* = {phi(xstar) / xstar:5.3f}")
s = rng.uniform(0.5, 4.0, 60)
for T in (0.25, 0.5, 0.75, 1.0, 1.5):
    Ttot = T * xstar * s.sum()
    # greedy corner: fund notes at x* until time runs out; compare with equal ratio for all
    order = np.argsort(s)
    E = np.zeros_like(s)
    left = Ttot
    for i in order:
        need = xstar * s[i]
        if need <= left:
            E[i] = need
            left -= need
    kept = E > 0
    if kept.any():
        E[kept] += left * s[kept] / s[kept].sum()
    corner = float(np.sum(s * phi(E / s)))
    equal = float(np.sum(s * phi(np.full_like(s, Ttot / s.sum()))))
    print(f"  time = {T:4.2f} of what full keeping needs: corner keeps {kept.mean():4.2f} of the notes, value {corner:6.1f}; "
          f"equal ratio for all, value {equal:6.1f}")
print("  With time enough (1.0 and over) the two agree and every note has the same ratio.")
print("  Under P as section 0 states it (EVERY part given back with chance 1 - delta), the least time is")
print("  E_i = s_i x_delta for every note: one ratio, for any rising phi. No concavity is needed there.")
print("  The three curves of v2's check were 1 - exp(-x), x/(1+x) and sqrt(x): all concave.")
