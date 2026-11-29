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
