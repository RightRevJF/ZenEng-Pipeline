"""P3, the ideal-listener ceiling (IDEA_the_ideal_listener_ceiling.md; JOB_B P3). Judging research, 24 Dec 2026.

The question: having heard lines 1..t of a P3 song, is line t+1 the end of a phrase?
The ideal listener knows the generator G (build_instruments.G) and nothing else, holds the endings of its last M lines and
knows how many lines it has heard. It reads one thing from the notes: whether each held line ends on the home degree.
Its answer is the exact posterior P(line t+1 ends a phrase | what it holds), by Bayes over (k, phase). Nothing is fitted.

d' from the area under the ROC curve over every (song, t) question, t = 1..7: d' = sqrt(2) * Phi^-1(AUC), ties half.
A system's d' comes the same way from any score it gives (only its order matters). Efficiency eta = (d'_sys / d'_ideal(M))^2
at the system's declared memory M; and against the full-memory ceiling M = 8.
"""
import math, json
from statistics import NormalDist

def ends_home(line, key=0): return (int(line[-1][1]) - 60 - key) % 12 == 0

def lines_of(s): return [ln for sec in s["sections"] for ln in sec["lines"]]

def ideal_p(flags_held, t, M, G):
    """flags_held: home-ending flags of lines max(0, t-M)..t-1 (0-based); returns P(line t is phrase-final)"""
    q1, q0 = G["q_final_on_1"], G["q_other_on_1"]
    num = den = 0.0
    first = max(0, t - M)
    for k, pk in zip(G["k_values"], G["k_prior"]):
        for ph in range(k):
            w = pk / k
            for j, f in zip(range(first, t), flags_held):
                fin = (j + ph) % k == k - 1
                p1 = q1 if fin else q0
                w *= p1 if f else (1 - p1)
            den += w
            if (t + ph) % k == k - 1: num += w
    return num / den

def questions(songs):
    """every (song, t) question with its truth, t = 1..7 (line t, 0-based, asked after hearing lines 0..t-1)"""
    for s in songs:
        for t in range(1, len(lines_of(s))):
            yield s, t, bool(s["meta"]["final"][t])

def auc(scores, truth):
    pos = [x for x, y in zip(scores, truth) if y]; neg = [x for x, y in zip(scores, truth) if not y]
    if not pos or not neg: return float("nan")
    allv = sorted(set(scores)); rank = {}
    # Mann-Whitney with ties: average ranks
    pairs = sorted((x, i) for i, x in enumerate(scores)); r = [0.0] * len(scores); i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]: j += 1
        for k in range(i, j + 1): r[pairs[k][1]] = (i + j) / 2 + 1
        i = j + 1
    rp = sum(r[i] for i, y in enumerate(truth) if y)
    return (rp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))

def dprime(a):
    a = min(max(a, 1e-6), 1 - 1e-6)
    return math.sqrt(2) * NormalDist().inv_cdf(a)

def ceiling_table(songs, G, spans=range(1, 9)):
    qs = list(questions(songs)); truth = [y for _, _, y in qs]; out = {}
    for M in spans:
        sc = []
        for s, t, _ in qs:
            L = lines_of(s); first = max(0, t - M)
            sc.append(ideal_p([ends_home(ln, s["key"]) for ln in L[first:t]], t, M, G))
        a = auc(sc, truth); out[M] = {"auc": a, "dprime": dprime(a)}
    return out, len(qs), sum(truth)

def bootstrap_se(score_fn, songs, G, B=200, seed=1):
    """SE of a d' by resampling songs (questions within a song stay together)"""
    import random
    rng = random.Random(seed); ds = []
    for _ in range(B):
        bs = [songs[rng.randrange(len(songs))] for _ in songs]
        qs = list(questions(bs)); sc = [score_fn(s, t) for s, t, _ in qs]
        ds.append(dprime(auc(sc, [y for _, _, y in qs])))
    m = sum(ds) / B
    return math.sqrt(sum((d - m) ** 2 for d in ds) / (B - 1))
