"""IDENTITY 8.18: the size of a margin, defined before any margin is found (formulas window, 17 Dec 2026). Arithmetic only.

A pair is two sound builds of one song. theta_p = the share of all hearers who would choose the first build of pair p.
    M = the mean over pairs of (2 theta_p - 1)^2        0: hearers split evenly on every pair; 1: every hearer agrees on every pair
M is the chance that two hearers agree on a pair, rescaled: agree = (1 + M) / 2.
With H hearers of whom k chose the first build, an UNBIASED reading of (2 theta_p - 1)^2 is
    m_p = 1 - 4 k (H - k) / (H (H - 1))
so M_hat = the mean of m_p over the pairs. With no margin its mean is 0 exactly and its spread is known exactly
(binomial with theta = 1/2), so the test needs no fitted constant. One-sided, 0.05, by the exact count (exact_mark), not the bell curve.
What M bounds: a law that names the better build of each pair can agree with a single hearer at most
    C = the mean of max(theta_p, 1 - theta_p)     (0.5 with no margin).
"""
from math import comb, sqrt
import random


def null_sd(H):
    ev = ev2 = 0.0
    for k in range(H + 1):
        p = comb(H, k) / 2 ** H
        m = 1 - 4 * k * (H - k) / (H * (H - 1))
        ev += p * m
        ev2 += p * m * m
    return sqrt(ev2 - ev * ev)


def exact_mark(K, H, alpha=0.05):
    """the largest total of k(H-k) over K pairs that coin-tossing reaches with chance at most alpha: found exactly by
    convolving the one-pair distribution K times. A margin is 'found' when the total is at or below this mark."""
    one = {}
    for k in range(H + 1):
        one[k * (H - k)] = one.get(k * (H - k), 0.0) + comb(H, k) / 2 ** H
    dist = {0: 1.0}
    for _ in range(K):
        nxt = {}
        for a_, pa in dist.items():
            for b_, pb in one.items():
                nxt[a_ + b_] = nxt.get(a_ + b_, 0.0) + pa * pb
        dist = nxt
    cum, mark = 0.0, -1
    for v in sorted(dist):
        if cum + dist[v] > alpha:
            break
        cum += dist[v]
        mark = v
    return mark, cum


def power(K, H, draw_theta, trials=4000, seed=1):
    """draw_theta(rng) gives a pair's theta, or a function hearer_group -> theta when hearers differ"""
    rng = random.Random(seed)
    mark, _ = exact_mark(K, H)
    hit = 0
    tot = 0.0
    for _ in range(trials):
        s = 0.0
        raw = 0
        for _ in range(K):
            th = draw_theta(rng)
            if callable(th):
                k = sum(rng.random() < th(i % 2) for i in range(H))
            else:
                k = sum(rng.random() < th for _ in range(H))
            raw += k * (H - k)
            s += 1 - 4 * k * (H - k) / (H * (H - 1))
        tot += s / K
        hit += raw <= mark
    return hit / trials, tot / trials


if __name__ == "__main__":
    print("How often a margin is found (one-sided 0.05), and the M read on average\n")
    cases = [
        ("no margin: every pair 0.50", lambda r: 0.5, 0.0, 0.5),
        ("every pair leans 0.60", lambda r: 0.6 if r.random() < 0.5 else 0.4, 0.04, 0.6),
        ("every pair leans 0.65", lambda r: 0.65 if r.random() < 0.5 else 0.35, 0.09, 0.65),
        ("every pair leans 0.70", lambda r: 0.7 if r.random() < 0.5 else 0.3, 0.16, 0.7),
        ("one pair in three leans 0.80, the rest 0.50", lambda r: (0.8 if r.random() < 0.5 else 0.2) if r.random() < 1 / 3 else 0.5, 0.12, 0.6),
        ("two kinds of hearer who lean opposite ways, 0.70 and 0.30", lambda r: (lambda g: 0.7 if g == 0 else 0.3), 0.0, 0.5),
    ]
    print(f"{'the case':60s} {'true M':>7s} {'best a law can do':>18s}   " + "  ".join(f"{K}p x {H}h" for K, H in ((12, 20), (30, 20), (30, 40), (60, 20))))
    for nm, f, M, C in cases:
        row = []
        for K, H in ((12, 20), (30, 20), (30, 40), (60, 20)):
            pw, mh = power(K, H, f, trials=3000)
            row.append(f"{pw:5.2f} ({mh:+.3f})")
        print(f"{nm:60s} {M:7.2f} {C:18.2f}   " + "  ".join(row))
    print("\nThe last case read inside each kind of hearer (10 of each, 30 pairs): ", end="")
    pw, mh = power(30, 10, lambda r: 0.7 if r.random() < 0.5 else 0.3, trials=3000)
    print(f"found {pw:.2f} of the time, M read {mh:+.3f} (true 0.16)")
