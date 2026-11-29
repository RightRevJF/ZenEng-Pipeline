"""Run 17 peak objective O1, the pitch attractor (the Inventor's round 1, pilot2.py att(), copied unchanged in its arithmetic).
Notes only; reads no outcome.
  p = MIDI pitches of the first 60 notes (a melody needs >= 24 notes).
  A(x) = mean over notes k of [ -log2 P(x_k) * restored_k ], where a leave-one-out cloze from the rest of the melody
         (unigram -> bigram on the left neighbour -> trigram on both neighbours, add-prior smoothing, see att) ranks the true
         note above every +-1, +-2 semitone substitute (restored 1), ties 1/2, else 0. A drone scores 0 (the floor).
  Neighbourhood: every one-note edit p_j +- 1, +- 2 that changes the interval sequence (intervals clipped at +-12).
  O1 = percentile of A(original) among A(edits): share of edits strictly worse, ties half.
Transposition does not change O1 (the cloze counts are on equal pitches within the melody)."""
import numpy as np

CAP, MINN = 60, 24
DELS = [0, -1, 1, -2, 2]

def att(x, dels=DELS):
    L = len(x); a = np.concatenate([[-999], x[:-1]]); b = np.concatenate([x[1:], [-999]]); off = ~np.eye(L, dtype=bool)
    D = np.array(dels); X = x[None, :] + D[:, None]; hit = (x[None, None, :] == X[:, :, None]) & off[None]
    pu = (hit.sum(2) + 0.5) / (L - 1 + 12.5)
    mA = (a[:, None] == a[None, :]) & off; mC = mA & (b[:, None] == b[None, :])
    pl = ((hit & mA[None]).sum(2) + pu) / (mA.sum(1)[None] + 1); pc = ((hit & mC[None]).sum(2) + pl) / (mC.sum(1)[None] + 1)
    bs = pc[1:].max(0); c = np.where(pc[0] > bs + 1e-12, 1.0, np.where(np.abs(pc[0] - bs) <= 1e-12, 0.5, 0.0))
    return float(np.mean(-np.log2(pu[0]) * c))

def isym(p): return np.clip(np.diff(p), -12, 12)

def pedits(p):
    s = isym(p); out = []
    for j in range(len(p)):
        for d in (-2, -1, 1, 2):
            q = p.copy(); q[j] += d
            if not np.array_equal(isym(q), s): out.append(q)
    return out

def pct(f0, fs):
    if not fs: return float("nan")
    fs = np.asarray(fs); return float(((fs < f0 - 1e-12).sum() + 0.5 * (np.abs(fs - f0) <= 1e-12).sum()) / len(fs))

def o1(pitches):
    p = np.asarray(pitches, dtype=np.int64)[:CAP]
    if len(p) < MINN: return float("nan")
    return pct(att(p), [att(q) for q in pedits(p)])

def o1_and_a(pitches):
    p = np.asarray(pitches, dtype=np.int64)[:CAP]
    if len(p) < MINN: return float("nan"), float("nan")
    a0 = att(p); return pct(a0, [att(q) for q in pedits(p)]), a0
