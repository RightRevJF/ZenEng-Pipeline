"""IDENTITY 8.15: the ensemble answer (formulas window, 17 Dec 2026). Made-up points only; no song, no data.

A maker of songs is a cloud of points in a space of D independent directions. Four ways of choosing from the cloud are
compared by what they do to the cloud: how many bits of freedom they cost, how many directions they pin, and how soon
two of the chosen are "the same song" (within a tenth of the cloud's width in every direction that is still free...
here: within DELTA of each other in the whole space).

  FLOOR ......... keep a draw if it passes K yes/no tests, each passed by a share p of draws (tests on separate directions)
  GATE .......... keep a draw if a scalar judge J puts it in the top share q
  BEST OF n ..... draw n, keep the one J likes best (what a search with a ranking judge does)
  CLIMB ......... move a draw uphill on J until it stops (what yesterday's clone test did)
J is a smooth judge with one best point per direction it reads (it reads R of the D directions).
"""
import numpy as np

D, R, N = 12, 3, 400
DELTA = 1.6          # two points nearer than this are "the same song" (the base cloud's typical spacing is about 4.9)
rng = np.random.default_rng(20261217)


def J(x):                                   # reads the first R directions; best at +1 on each
    return -np.sum((x[..., :R] - 1.0) ** 2, axis=-1)


def participation(X):
    lam = np.linalg.eigvalsh(np.cov(X.T))
    lam = np.clip(lam, 0, None)
    return lam.sum() ** 2 / (lam ** 2).sum()


def pinned(X, base_sd=1.0):
    """directions whose spread has fallen below a third of the maker's own"""
    return int(np.sum(X.std(axis=0) < base_sd / 3))


def same(X):
    d = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    iu = np.triu_indices(len(X), 1)
    return float(np.mean(d[iu] < DELTA)), float(np.median(d[iu]))


def first_clone(draw, trials=60, cap=4000):
    """how many songs are made before two are the same song (median over trials)"""
    out = []
    for _ in range(trials):
        X = draw(cap if cap <= 400 else 400)
        hit = cap
        for i in range(1, len(X)):
            if np.min(np.sqrt(((X[:i] - X[i]) ** 2).sum(-1))) < DELTA:
                hit = i + 1
                break
        out.append(hit)
    return int(np.median(out))


def base(n):
    return rng.standard_normal((n, D))


def floor(n, K=3, p=0.7):
    z = 0.5244                                           # P(N(0,1) > -z) = 0.70
    out = []
    while len(out) < n:
        X = base(4 * n)
        out.extend(X[np.all(X[:, R:R + K] > -z, axis=1)])
    return np.array(out[:n])


def gate(n, q=0.1):
    out = []
    thr = np.quantile(J(base(200000)), 1 - q)
    while len(out) < n:
        X = base(20 * n)
        out.extend(X[J(X) >= thr])
    return np.array(out[:n])


def best_of(n, m=1000):
    X = base(n * m).reshape(n, m, D)
    return X[np.arange(n), np.argmax(J(X), axis=1)]


def climb(n):
    X = base(n)
    X[:, :R] = 1.0                                       # the uphill walk on J ends at J's best in what J reads
    return X


def three_judges(n, m=1000):                             # three ranking judges, one after another, each reading its own 3 directions
    X = base(n * m).reshape(n, m, D)
    score = -np.sum((X[..., :9] - 1.0) ** 2, axis=-1)
    return X[np.arange(n), np.argmax(score, axis=1)]


if __name__ == "__main__":
    ways = [("the maker alone", base, 0.0),
            ("FLOOR: 3 yes/no tests, 0.7 pass each", floor, 3 * np.log2(1 / 0.7)),
            ("GATE: judge's top tenth", gate, np.log2(10)),
            ("BEST OF 1000 by the judge", best_of, np.log2(1000)),
            ("CLIMB on the judge to its top", climb, float("inf")),
            ("BEST OF 1000 by a judge reading 9 directions", three_judges, np.log2(1000))]
    print(f"A maker with {D} free directions; the judge reads {R} of them. {N} songs chosen each way.\n")
    print(f"{'way of choosing':46s} {'bits given up':>13s} {'free directions':>16s} {'pinned':>7s} {'pairs the same':>15s} {'median apart':>13s} {'songs before a clone':>21s}")
    for nm, f, bits in ways:
        X = f(N)
        s, med = same(X)
        print(f"{nm:46s} {bits:13.1f} {participation(X):16.1f} {pinned(X):7d} {s:15.4f} {med:13.2f} {first_clone(f):21d}")
    print("\nSpread left along one direction the judge reads, as a share of the maker's own spread:")
    for nm, f, _ in ways[2:5]:
        print(f"  {nm:34s} {f(4000)[:, 0].std():.2f}")
    print("\nThe same, as the maker's own directions grow (BEST OF 1000 by a judge reading 3): pairs the same song")
    for d in (4, 6, 8, 12, 20):
        D = d
        X = best_of(N)
        print(f"  {d:3d} directions: {same(X)[0]:.4f}   free {participation(X):5.1f}")
