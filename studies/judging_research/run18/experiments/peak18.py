"""peak18 final scores (run 18 Inventor; notes only, no outcome).
scores(ns) -> dict(R1, R2, BIG, RBIG, LOCK) for ns = [(onset_beats, duration_beats, midi_pitch), ...].
Input is expected sorted with the top note per onset and the first 60 notes; prep() re-applies that (idempotent).
Returns NaN for every score when fewer than 8 notes; RBIG and LOCK are NaN when every rhythm symbol is equal (no swap changes anything).
  R1   ROOM: share of one-note slips (each note +-1, +-2 semitones) that add no new distinct pitch transition (edge count not raised)
  R2   least travel: among swaps of two notes 1 or 2 positions apart with different pitches, share that lengthen total |interval|
       (strictly worse), ties counted half
  BIG  the same percentile with objective M = number of distinct pitch transitions (higher = worse)
  RBIG the same as BIG on rhythm symbols round(log2(IOI / median IOI), 2), last IOI = median, IOI <= 0 -> 1e-3 beat
  LOCK BIG - RBIG
"""
import collections
import numpy as np

CAP, MINN = 60, 8
NAN = float("nan")

def prep(ns):
    ns = sorted(((float(o), float(d), int(p)) for o, d, p in ns), key=lambda t: (t[0], t[2]))
    out = []
    for o, d, p in ns:
        if out and abs(out[-1][0] - o) < 1e-6:
            if p > out[-1][2]: out[-1] = (o, d, p)
        else:
            out.append((o, d, p))
    return out[:CAP]

def ioi_sym(ns):
    on = np.array([o for o, _, _ in ns], float); g = np.diff(on); g = np.append(g, np.median(g)); g = np.where(g <= 0, 1e-3, g)
    return np.round(np.log2(g / np.median(g)), 2)

def M(x): return len(set(zip(list(x[:-1]), list(x[1:]))))
def travel(x): return float(np.abs(np.diff(x)).sum())

def swaps(x):
    for d in (1, 2):
        for k in range(len(x) - d):
            if x[k] != x[k + d]:
                y = x.copy(); y[k], y[k + d] = y[k + d], y[k]; yield y

def pct_low(f, x):
    v0 = f(x); v = np.array([f(y) for y in swaps(x)])
    if len(v) == 0: return NAN
    return float((v > v0 + 1e-12).mean() + 0.5 * (np.abs(v - v0) <= 1e-12).mean())

def room(p):
    x = [int(q) for q in p]; E0 = collections.Counter(zip(x[:-1], x[1:])); m0 = len(E0); ok = n = 0
    for k in range(len(x)):
        for d in (-2, -1, 1, 2):
            E = E0.copy(); ch = []
            if k > 0: ch.append(((x[k - 1], x[k]), (x[k - 1], x[k] + d)))
            if k < len(x) - 1: ch.append(((x[k], x[k + 1]), (x[k] + d, x[k + 1])))
            for e, f in ch:
                E[e] -= 1; E[f] += 1
                if E[e] == 0: del E[e]
            n += 1; ok += len(E) <= m0
    return ok / n

def scores(ns):
    ns = prep(ns)
    if len(ns) < MINN: return dict(R1=NAN, R2=NAN, BIG=NAN, RBIG=NAN, LOCK=NAN)
    p = np.array([q for _, _, q in ns], np.int64); r = ioi_sym(ns)
    big, rbig = pct_low(M, p), pct_low(M, r)
    return dict(R1=room(p), R2=pct_low(travel, p), BIG=big, RBIG=rbig, LOCK=big - rbig)

if __name__ == "__main__":
    print(scores([(0, 1, 60), (1, 1, 62), (2, 1, 64), (3, 1, 62), (4, 1, 60), (5, 1, 62), (6, 1, 64), (7, 1, 65), (8, 2, 64)]))
    print(scores([(0, 1, 60)] * 3))
