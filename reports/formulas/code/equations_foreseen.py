"""The return foreseen: a derivation by number (formulas window, 17 Dec 2026, evening; bare paths only).

Version 1's store looks only back, so its best journey rises slowly and returns at once, and at the scale of the sung
line that is the reverse of what the paper holds (Window 124: a quick rise and a long fall, the top a quarter through).
What is missing is what looks forward. A return that the listener can see coming is enjoyed before it comes
(anticipation: Loewenstein 1987 on savouring; Salimpoor et al. 2011, dopamine in the caudate BEFORE the peak;
Huron's tension response). A path that is coming down toward home is a return seen coming. So:

    worth of a return = (what the store pays)^p  x  ( 1 + s A ),

    A = the time for which the return was seen coming, discounted: at each unit of the fall the listener carries the
        last step forward ("at this pace, home is t_go away") and enjoys the return ahead by exp(-t_go / H), for as
        long as the unit lasts. For a steady descent lasting D_f this is  A = 1 - exp(-D_f / H);  A is never more.
    H = how far ahead a return can be enjoyed, in real time (the span of the felt present; borrowed range 2 to 8 s);
    s = how much a return seen coming adds, at most.

A drop at once has no fall to see and gains nothing: version 1 exactly.
(Two earlier forms, kept in the record. First: A = 1 - exp(-(the fall's length)/H) for any fall; its best journey was
a plateau sinking by a hair's breadth, a "fall" nobody could see (equations_foreseen_output_first_form.txt). Second:
A weighted by the share of the way home already come; its best short journey leapt out, dropped half-way and hovered
(equations_foreseen_output_second_form.txt): a hover is not an approach. A return is seen coming by the PACE of the
approach, which is what this form reads.)
This file asks, on one scale, what journey of n units is then best, as the unit's length u (in spans H) and s vary.
"""
import math, random, sys
import numpy as np

P = 1.3


def account_f(Z, unit=1.0, s=0.0, H=8.0, p=P):
    """as equations.account for units of equal length, with the return foreseen. -> (worth, cost)"""
    Z = np.asarray(Z, float); n = len(Z)
    cost = float((Z * Z).sum())
    if n < 2 or cost <= 0:
        return 0.0, cost
    kept = np.zeros(n); kept[0] = 1.0
    worth, j = 0.0, 1
    idx = np.arange(n, dtype=float)
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top, e = j - 1, j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1
            kept[j:e] = 1.0
            wk = 2.0 * (np.sqrt(e - idx[:e] + 1.0) - np.sqrt(e - idx[:e]))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            seen = 0.0                                            # how long, and how surely, the return was seen coming
            for i in range(top + 1, e):                           # the units of the fall before the landing
                step = Z[i - 1] - Z[i]                            # the listener carries the last step forward:
                togo = unit * (Z[i] - Z[e]) / step                # at this pace home is this far off
                seen += math.exp(-max(togo - unit, 0.0) / H) * (1.0 - math.exp(-unit / H))
            seen = min(seen, 1.0 - math.exp(-(e - top - 1) * unit / H))
            worth += (held * share) ** p * (1.0 + s * seen)
            kept[:e] *= (1.0 - share); kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0; j += 1
    return worth, cost


def rate(Z, **kw):
    w, c = account_f(Z, **kw)
    n = len(Z)
    return (w / n) / (c / n) ** (kw.get("p", P) / 2) if c > 0 else 0.0


def best_journey(n, unit, s, H=8.0, reps=4, tiles=6, seed=0, iters=2500):
    """the best journey of n units (the last at home), repeated; found by climbing from random starts and from four
    shaped ones (the mirror of memory; a quick rise and a long fall; an arch; out at once and a level stay)"""
    rng = random.Random(seed)
    t = np.arange(n - 1)
    starts = [np.array([rng.random() for _ in range(n - 1)]) for _ in range(reps)]
    starts += [(n - 1 - t) ** -0.5, (n - 1.0 - t) / (n - 1), np.sin(np.pi * (t + 0.5) / (n - 1)), np.ones(n - 1),
               np.concatenate([[0.5], (n - 2.0 - t[:-1]) / (n - 2)])]
    best = (-1, None)
    for z0 in starts:
        z = np.concatenate([np.clip(z0, 0, 1), [0.0]])
        q = rate(np.tile(z, tiles), unit=unit, s=s, H=H)
        for it in range(iters):
            y = z.copy(); k = rng.randrange(n - 1)
            y[k] = min(1.0, max(0.0, y[k] + rng.gauss(0, 0.12)))
            q2 = rate(np.tile(y, tiles), unit=unit, s=s, H=H)
            if q2 >= q:
                z, q = y, q2
        if q > best[0]:
            best = (q, z / max(z.max(), 1e-9))
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print(f"The best journey of {n} units (the last at home), by the unit's length u in spans H, and s.")
    print("Each row: the journey's shape (0 to 9), where its top stands (0 = first unit, 1 = last unit away), its reading.")
    for s in (0.0, 1.0, 2.0, 3.0):
        for u in (1 / 8, 1 / 4, 1 / 2, 1.0, 2.0, 4.0, 16.0):
            q, z = best_journey(n, unit=u * 8.0, s=s)
            top = int(np.argmax(z))
            print(f"   s = {s:3.1f}   u = {u:6.3f} H   " + " ".join(str(int(round(9 * v))) for v in z) + f"   top at {top / (n - 2):.2f}   reading {q:.3f}")
