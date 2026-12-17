"""Quick checks of the second form of the quantity (equations.py), on bare paths, no songs (formulas window, 17 Dec).
A. One scale: which journey length does the account like, at several p? (Derivation 3 says: x/((1+x)ln(1+x)) = (2-p)/p.)
B. One scale: the nine paths of MOTION section 12 at p = 1.3 (they were ranked at p = 2).
C. Every scale at once: climb Q blindly on a bare grid (4 beats x 4 bars x 4 lines x 2 sections) and print what it finds,
   beside the field the solver builds (same journey at every scale, same size at every scale).
"""
import math, random, sys
import numpy as np
import equations as E


def rate(Z, p):
    w, c = E.account(Z, None, p)
    n = len(Z)
    return (w / n) / (c / n) ** (p / 2) if c > 0 else 0.0


def journey(D):
    """D units away rising as the mirror of memory, then one unit home"""
    return list((D - np.arange(D)) ** -0.5) + [0.0]


if __name__ == "__main__":
    print("A. worth a unit of time at a given effort, for a path made of equal journeys (D units away, one home):")
    print("   p     " + "  ".join(f"D={D:<3d}" for D in (1, 2, 3, 4, 5, 6, 8, 12, 16, 32)) + "   best D by the formula")
    for p in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0):
        row = []
        for D in (1, 2, 3, 4, 5, 6, 8, 12, 16, 32):
            Z = np.array(journey(D) * (960 // (D + 1)))
            row.append(rate(Z, p))
        print(f"   {p:.1f}   " + "  ".join(f"{x:5.3f}" for x in row) + (f"   {E.away_for(p):.1f}" if p < 2 else "   none (ever longer)"))
    n = 32
    t = np.arange(n)
    paths = {"mirror of memory": (n - t) ** -0.5 * (t < n - 1),
             "ramp": t * (t < n - 1) / n,
             "plateau": 1.0 * ((t > 0) & (t < n - 1)),
             "late top (0.8)": np.where(t < 26, t / 26, (n - 1 - t) / 5.0).clip(0),
             "arch": np.sin(np.pi * t / (n - 1)),
             "leap out, step home": (n - 1 - t) / n,
             "three rising arches": np.concatenate([a * np.sin(np.pi * np.arange(k) / (k - 1)) for a, k in ((0.5, 11), (0.75, 11), (1.0, 10))]),
             "eight journeys of 4": np.array(journey(3) * 8),
             "comb": 1.0 * (t % 2 == 1) * (t < n - 1)}
    print("\nB. one scale, 32 units, the reading (worth a unit over effort a unit to the p/2):")
    print("   path                      p=1.3    p=2.0")
    for nm, Z in paths.items():
        print(f"   {nm:24s}  {rate(np.asarray(Z, float), 1.3):6.3f}   {rate(np.asarray(Z, float), 2.0):6.3f}")

    # C. every scale at once
    beats, bars, lines, secs = 4, 4, 4, 2
    N = beats * bars * lines * secs
    on, dur = np.arange(N, dtype=float), np.ones(N)
    scales = [("bar", np.arange(0, N + 1, beats, dtype=float)), ("line", np.arange(0, N + 1, beats * bars, dtype=float)),
              ("section", np.arange(0, N + 1, beats * bars * lines, dtype=float))]

    def show(X, tag):
        q, parts = E.core(on, dur, X, scales, detail=True)
        Xs = (X - X.min()) / max(X.max() - X.min(), 1e-9)
        print(f"   {tag}: Q {q:.3f};  share of the worth by scale " + ", ".join(f"{k} {v[0] / max(sum(x[0] for x in parts.values()), 1e-9):.2f}" for k, v in parts.items())
              + ";  share of the effort " + ", ".join(f"{v[1] / max(sum(x[1] for x in parts.values()), 1e-9):.2f}" for v in parts.values()))
        print("      bars (0-9): " + " | ".join(" ".join(str(int(round(9 * Xs[b * beats:(b + 1) * beats].mean()))) for b in range(l * bars, (l + 1) * bars)) for l in range(lines * secs)))
        print("      beats of the first four bars: " + " | ".join(" ".join(str(int(round(9 * v))) for v in Xs[b * beats:(b + 1) * beats]) for b in range(4)))

    print("\nC. every scale at once, on a bare grid of", N, "beats:")
    F = E.field_grid(beats, bars, lines, secs)
    show(F, "the solver's field")
    for seed in (1, 2, 3):
        rng = random.Random(seed)
        X = np.array([rng.random() for _ in range(N)])
        q = E.core(on, dur, X, scales)
        for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30000):
            Y = X.copy()
            k = rng.randrange(N)
            if rng.random() < 0.3:                                # move a whole bar or line
                w = rng.choice((beats, beats * bars))
                a = (k // w) * w
                Y[a:a + w] = np.clip(Y[a:a + w] + rng.gauss(0, 0.15), 0, 1)
            else:
                Y[k] = min(1.0, max(0.0, Y[k] + rng.gauss(0, 0.2)))
            q2 = E.core(on, dur, Y, scales)
            if q2 >= q:
                X, q = Y, q2
        show(X, f"blind climb, seed {seed}")
    rng = random.Random(9)
    X = F.copy(); q = E.core(on, dur, X, scales)
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30000):
        Y = X.copy(); k = rng.randrange(N)
        Y[k] = min(1.0, max(0.0, Y[k] + rng.gauss(0, 0.1)))
        q2 = E.core(on, dur, Y, scales)
        if q2 >= q:
            X, q = Y, q2
    show(X, "climbed on from the solver's field")
