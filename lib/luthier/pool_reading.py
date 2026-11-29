# 749.303: copied whole from judging research (branch judging-research, studies/judging_research/run16/assist/r16_7_self_cloze/self_cloze.py,
# rule files PREDICTION.md and PREDICTION_distinct.md there). Their work; not edited here. Read by design_spec.py only under DESIGN_PAPER=1.
"""The self-consistency peak (judging research run 16, peak16 'I1'; R16-7, the maintainer's 749.310). Notes only, no file reads, no randomness.

score(pitches): how many of a melody's one-note edits (each note moved -2, -1, +1 or +2 semitones) make it LESS consistent with itself.
Each note's interval is scored by how much better its two neighbouring intervals, counted from the rest of the same melody (that note's own
occurrence left out), predict it than its plain frequency does (mean log2 ratio over the melody). The score is the share of edits whose value
falls below the melody's own, ties counted half: 1 = every edit is worse (a peak), 0.5 = no better than its neighbours.
Real hit melodies 0.83 (median), the engine's builds 0.77, a hit's own pitches shuffled 0.54 (run 16); song 32's exact lines 0.826.
Credit: run 16's peak16 (studies/judging_research/run16/experiments/peak16/peak.py), lifted out unchanged."""
import math, collections

ALPHABET = 25


def _symbols(p):
    return [max(-12, min(12, p[i + 1] - p[i])) for i in range(len(p) - 1)]


def _cloze(s, V=ALPHABET):
    L = len(s); pad = [None] + list(s) + [None]
    T = collections.Counter(); C = collections.Counter(); B = collections.Counter(); Bc = collections.Counter(); U = collections.Counter(s)
    for k in range(L):
        a, x, b = pad[k], pad[k + 1], pad[k + 2]
        T[(a, x, b)] += 1; C[(a, b)] += 1; B[(a, x)] += 1; Bc[a] += 1
    tot = 0.0
    for k in range(L):
        a, x, b = pad[k], pad[k + 1], pad[k + 2]
        pu = (U[x] - 1 + 0.5) / (L - 1 + 0.5 * V)
        pl = (B[(a, x)] - 1 + pu) / (Bc[a] - 1 + 1)
        pc = (T[(a, x, b)] - 1 + pl) / (C[(a, b)] - 1 + 1)
        tot += math.log2(pc) - math.log2(pu)
    return tot / L


def score(pitches):
    """Share of one-note edits (+-1, +-2 semitones) that score worse than the melody; None under 4 notes."""
    p = [int(x) for x in pitches]
    if len(p) < 4: return None
    s = _symbols(p); f0 = _cloze(s); below = ties = n = 0
    for j in range(len(p)):
        for d in (-2, -1, 1, 2):
            q = list(p); q[j] += d; s2 = _symbols(q)
            if s2 == s: continue
            f = _cloze(s2); n += 1
            if f < f0 - 1e-12: below += 1
            elif abs(f - f0) <= 1e-12: ties += 1
    return (below + 0.5 * ties) / n if n else None


def score_lines(lines):
    """score() of several lines' pitches joined in the order given."""
    return score([x for line in lines for x in line])


# ---------- distinct (R16-8): how far a build's lines stand from the same lines in the engine's own pool ----------
def line_distance(a, b):
    """Levenshtein distance between two lines' interval sequences (clipped at +-12), divided by the longer length."""
    x = tuple(_symbols([int(v) for v in a])); y = tuple(_symbols([int(v) for v in b]))
    return _lev(x, y)


_LEV = {}


def _lev(a, b):
    k = (a, b) if a <= b else (b, a)
    if k in _LEV: return _LEV[k]
    if not a and not b: v = 0.0
    else:
        prev = list(range(len(b) + 1))
        for i, x in enumerate(a, 1):
            cur = [i]
            for j, y in enumerate(b, 1): cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
            prev = cur
        v = prev[-1] / max(len(a), len(b))
    if len(_LEV) < 2_000_000: _LEV[k] = v
    return v


def distinct(line, pool_lines):
    """Mean line_distance from `line` to the same line in other builds; None if the pool is empty."""
    pool_lines = list(pool_lines)
    if not pool_lines: return None
    return sum(line_distance(line, q) for q in pool_lines) / len(pool_lines)


def distinct_song(lines, pool):
    """lines: {key: pitches}; pool: {key: [pitches in each other build]}; mean distinct over shared keys; None if none."""
    v = [distinct(lines[k], pool[k]) for k in lines if k in pool and pool[k]]
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None
