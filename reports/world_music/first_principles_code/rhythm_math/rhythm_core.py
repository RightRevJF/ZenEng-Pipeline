"""Core definitions for the first-principles bar-rhythm enumeration.

A bar rhythm is a binary onset vector x of length n on a metric grid.
Notes are held to the next onset (onset-only, legato representation);
the bar is treated as cyclic (the bar, or the two-bar window, repeats),
as in Toussaint's and Milne's circular treatment of rhythm.

Metric trees are given as lists of divisions, top down:
  3/4 at eighths   [3, 2]      6/8 at eighths   [2, 3]
  3/4 at 16ths     [3, 2, 2]   6/8 at 16ths     [2, 3, 2]
  4/4 at eighths   [2, 2, 2]   4/4 at 16ths     [2, 2, 2, 2]
  two-bar windows prepend a 2.
Weight of slot s = -(first level l at which s is a boundary)  (LHL style).
"""
import cmath
import math
from functools import lru_cache

TREES = {
    "3/4@8":  [3, 2],
    "6/8@8":  [2, 3],
    "4/4@8":  [2, 2, 2],
    "3/4@16": [3, 2, 2],
    "6/8@16": [2, 3, 2],
    "4/4@16": [2, 2, 2, 2],
    "3/4x2@8": [2, 3, 2],     # two bars of 3/4 at eighths (12 slots)
    "6/8x2@8": [2, 2, 3],     # two bars of 6/8 at eighths (12 slots)
}
# level index of the tactus (beat) in each tree (0 = top span)
BEAT_LEVEL = {"3/4@8": 1, "6/8@8": 1, "4/4@8": 2, "3/4@16": 1, "6/8@16": 1,
              "4/4@16": 2, "3/4x2@8": 2, "6/8x2@8": 2}
# 4/4: beat level is the quarter (level 2: bar -> half -> quarter)


def weights(divs):
    n = math.prod(divs)
    units = [n]
    for d in divs:
        units.append(units[-1] // d)
    w = []
    for s in range(n):
        for l, u in enumerate(units):
            if s % u == 0:
                w.append(-l)
                break
    return w


def tree_info(name):
    divs = TREES[name]
    n = math.prod(divs)
    w = weights(divs)
    bl = BEAT_LEVEL[name]
    beats = [s for s in range(n) if w[s] >= -bl]
    return n, w, beats


def onsets(x):
    return [i for i, v in enumerate(x) if v]


def iois(x):
    on = onsets(x)
    n = len(x)
    if not on:
        return []
    return [((on[(j + 1) % len(on)] - on[j]) % n) or n for j in range(len(on))]


def lhl(x, w):
    """Longuet-Higgins & Lee syncopation, cyclic (Fitch & Rosenfeld 2007 form):
    for each sounded note N followed by silence (rest or held/tied note),
    if the strongest silent position R before the next onset has weight > w(N),
    add w(R) - w(N)."""
    n = len(x)
    on = onsets(x)
    if not on:
        return None
    total = 0
    for j, p in enumerate(on):
        q = on[(j + 1) % len(on)]
        span = [(p + k) % n for k in range(1, ((q - p) % n) or n)]
        if span:
            R = max(w[s] for s in span)
            if R > w[p]:
                total += R - w[p]
    return total


def cross_equal(x, w):
    """MPR5a-type length penalty: number of notes that are held through a
    position of the SAME weight as their own onset (a note on beat 2 of 3/4
    held through beat 3; in 6/8 an eighth-slot note held over the next
    eighth slot of the same level) without being already syncopated."""
    n = len(x)
    on = onsets(x)
    c = 0
    for j, p in enumerate(on):
        q = on[(j + 1) % len(on)]
        span = [(p + k) % n for k in range(1, ((q - p) % n) or n)]
        if span:
            R = max(w[s] for s in span)
            if R == w[p] and w[p] < 0:
                c += 1
    return c


def ratio_ok(x, allowed=(1, 2, 3), cyclic=False):
    """Adjacent inter-onset-interval ratios all in {1:1, 2:1, 3:1} (either
    order). Default: pairs inside the bar only (the pair across the bar line
    depends on the next bar). One onset: trivially ok."""
    d = iois(x)
    if len(d) <= 1:
        return True
    pairs = zip(d, d[1:] + d[:1]) if cyclic else zip(d[:-1], d[1:])
    for a, b in pairs:
        hi, lo = max(a, b), min(a, b)
        if hi % lo != 0 or hi // lo not in allowed:
            return False
    return True


def ioi_set_ok(x, allowed=(1, 2, 3)):
    d = sorted(set(iois(x)))
    for i in range(len(d)):
        for j in range(i + 1, len(d)):
            if d[j] % d[i] != 0 or d[j] // d[i] not in allowed:
                return False
    return True


def dft(x):
    n = len(x)
    return [sum(x[j] * cmath.exp(-2j * math.pi * k * j / n) for j in range(n))
            for k in range(n // 2 + 1)]


def balance(x):
    K = sum(x)
    F = dft(x)
    return 1 - abs(F[1]) / K


def evenness(x):
    K = sum(x)
    n = len(x)
    F = dft(x + [])
    k = K % n
    if k == 0:
        return 1.0
    kk = min(k, n - k)
    return abs(F[kk]) / min(K, n - K) if min(K, n - K) else 1.0


def offbeatness(x):
    n = len(x)
    return sum(1 for i in onsets(x) if math.gcd(i, n) == 1)


def wnbd(x, beats):
    """Gomez et al. 2005 weighted note-to-beat distance, cyclic; beats are the
    tactus positions. Uses 2/T for notes crossing more than one beat (the
    paper's stated intent; its printed third case reads 1/T)."""
    n = len(x)
    on = onsets(x)
    if not on:
        return None
    B = sorted(beats)
    period = B[1] - B[0] if len(B) > 1 else n
    tot = 0.0
    for j, p in enumerate(on):
        if p in B:
            continue
        end = p + (((on[(j + 1) % len(on)] - p) % n) or n)
        prev_b = max(b for b in B if b < p) if any(b < p for b in B) else B[-1] - n
        next_b = prev_b + period
        T = min(p - prev_b, next_b - p) / period
        if end <= next_b:
            tot += 1 / T
        else:
            tot += 2 / T
    return tot / len(on)


def pe_accents(x):
    """Povel & Essens (1985) accent rules on a cyclic grid: an isolated onset,
    the second of a two-onset cluster, the first and last of longer clusters
    are accented. Cluster = run of onsets in adjacent grid slots."""
    n = len(x)
    if all(x):
        return {0}
    # rotate so that we start after a silence
    start = next(i for i in range(n) if not x[i])
    acc = set()
    run = []
    for k in range(1, n + 1):
        i = (start + k) % n
        if x[i]:
            run.append(i)
        if (not x[i] or k == n) and run:
            if len(run) == 1:
                acc.add(run[0])
            elif len(run) == 2:
                acc.add(run[1])
            else:
                acc.add(run[0]); acc.add(run[-1])
            run = []
    return acc


def pe_cscore(x, period, phase=0, W=4):
    """Povel & Essens clock C-score: W * ticks on silence + ticks on
    unaccented onsets. Lower = stronger clock induction."""
    n = len(x)
    acc = pe_accents(x)
    s = u = 0
    for t in range(phase, n, period):
        if not x[t]:
            s += 1
        elif t not in acc:
            u += 1
    return W * s + u


def all_patterns(n):
    for m in range(1, 2 ** n):
        yield [(m >> (n - 1 - i)) & 1 for i in range(n)]


def to_str(x, beats=None):
    return "".join("x" if v else "." for v in x)
