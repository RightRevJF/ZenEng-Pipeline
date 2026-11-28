"""A small IDyOM-style variable-order Markov (PPM) model in pure Python/numpy.

This is a SUBSTITUTE for IDyOM, not IDyOM. Choices (all ours, stated so they can be changed):
  * interpolated smoothing, escape method C (Moffat 1990 / IDyOM's default family), order bound 5;
  * two pitch viewpoints, cpint (interval, clipped to +-12) and cpintfref (pitch class above the
    tonic), each mapped onto a 25-pitch candidate set (previous pitch +-12 semitones);
  * one rhythm viewpoint, ioi-ratio (log2 of IOI_k / IOI_{k-1}, rounded to half-steps, +-3);
  * a long-term model (LTM, "the culture": a training corpus) and a short-term model
    (STM, "the song so far": reset per song, updated note by note);
  * entropy-weighted geometric combination across viewpoints and across LTM/STM, with
    weight (H / H_max)^(-b), b = 2 (IDyOM exposes this bias as a parameter; 2 is our choice).
"""
import math
from collections import defaultdict
import numpy as np

INT_SYMS = list(range(-12, 13))                     # 25
FREF_SYMS = list(range(12))
IOI_SYMS = [x / 2 for x in range(-6, 7)]            # 13
ORDER = 5
BIAS = 2.0


class PPM:
    def __init__(self, nsym, order=ORDER):
        self.n = nsym
        self.order = order
        self.c = defaultdict(lambda: np.zeros(nsym))

    def update_seq(self, seq, sign=1.0):
        for i in range(len(seq)):
            self.update_at(seq, i, sign)

    def update_at(self, seq, i, sign=1.0):
        x = seq[i]
        if x is None:
            return
        for k in range(0, self.order + 1):
            if i - k < 0:
                break
            ctx = tuple(seq[i - k:i])
            if None in ctx:
                break
            self.c[ctx][x] += sign

    def dist(self, ctx_seq):
        p = np.full(self.n, 1.0 / self.n)
        for k in range(0, self.order + 1):
            if k > len(ctx_seq):
                break
            ctx = tuple(ctx_seq[len(ctx_seq) - k:]) if k else tuple()
            if None in ctx:
                break
            cnt = self.c.get(ctx)
            if cnt is None:
                break
            T = cnt.sum()
            if T <= 0:
                break
            u = float((cnt > 0).sum())
            p = (cnt + u * p) / (T + u)
        return p


def entropy(p):
    q = p[p > 0]
    return float(-(q * np.log2(q)).sum())


def combine(dists, bias=BIAS):
    """Entropy-weighted geometric mean of distributions over the same support."""
    hmax = math.log2(len(dists[0]))
    ws, logs = [], []
    for d in dists:
        d = np.clip(d, 1e-12, None)
        h = max(entropy(d / d.sum()), 1e-6)
        ws.append((h / hmax) ** (-bias))
        logs.append(np.log(d))
    ws = np.array(ws) / sum(ws)
    lp = sum(w * l for w, l in zip(ws, logs))
    p = np.exp(lp - lp.max())
    return p / p.sum()


def seqs_for(midis, tonic, iois):
    ints = [None] + [int(np.clip(midis[k] - midis[k - 1], -12, 12)) + 12 for k in range(1, len(midis))]
    fref = [int((m - tonic) % 12) for m in midis]
    rr = [None]
    for k in range(1, len(iois)):
        a, b = iois[k - 1], iois[k]
        if a <= 0 or b <= 0:
            rr.append(None)
        else:
            r = round(2 * math.log2(b / a)) / 2
            rr.append(int(np.clip(r, -3, 3) * 2) + 6)
    return ints, fref, rr


class Models:
    """LTM counts for one corpus (three viewpoints)."""

    def __init__(self):
        self.int = PPM(25)
        self.fref = PPM(12)
        self.ioi = PPM(13)

    def add(self, s, sign=1.0):
        ints, fref, rr = s
        self.int.update_seq(ints[1:] if ints and ints[0] is None else ints, sign)
        self.fref.update_seq(fref, sign)
        self.ioi.update_seq([x for x in rr], sign)


def _pitch_dist(int_model, fref_model, ints, fref, k, prev, tonic):
    """Distribution over the 25 candidate pitches prev-12..prev+12 for note k."""
    ctx_i = [x for x in ints[1:k]]
    di = int_model.dist(ctx_i)                         # over intervals -12..12 = candidates
    df = fref_model.dist(fref[:k])
    cand = np.arange(prev - 12, prev + 13)
    pcs = (cand - tonic) % 12
    mult = np.array([np.sum(pcs == pc) for pc in pcs])
    dfc = df[pcs] / mult
    dfc = dfc / dfc.sum()
    return di, dfc


def run_song(midis, onsets, tonic, ltm, compute_parts=True):
    """Note-by-note IC and entropy under LTM, STM and both. Note 0 is unpredicted (NaN)."""
    iois = [onsets[k] - onsets[k - 1] if k else 0.0 for k in range(len(onsets))]
    ints, fref, rr = seqs_for(midis, tonic, iois)
    stm = Models()
    n = len(midis)
    out = {key: np.full(n, np.nan) for key in
           ('ic', 'h', 'ic_ltm', 'ic_stm', 'h_ltm', 'h_stm', 'ic_r', 'h_when')}
    for k in range(n):
        if k >= 1:
            prev = midis[k - 1]
            di_l, df_l = _pitch_dist(ltm.int, ltm.fref, ints, fref, k, prev, tonic)
            di_s, df_s = _pitch_dist(stm.int, stm.fref, ints, fref, k, prev, tonic)
            pl = combine([di_l, df_l])
            ps = combine([di_s, df_s])
            pb = combine([pl, ps])
            j = int(np.clip(midis[k] - prev, -12, 12)) + 12
            out['ic'][k] = -math.log2(pb[j]); out['h'][k] = entropy(pb)
            out['ic_ltm'][k] = -math.log2(pl[j]); out['h_ltm'][k] = entropy(pl)
            out['ic_stm'][k] = -math.log2(ps[j]); out['h_stm'][k] = entropy(ps)
        if k >= 2 and rr[k] is not None and None not in rr[2:k]:
            ctx = rr[2:k]
            pr = combine([ltm.ioi.dist(ctx), stm.ioi.dist(ctx)])
            out['ic_r'][k] = -math.log2(pr[rr[k]]); out['h_when'][k] = entropy(pr)
        # update STM with note k
        if k >= 1:
            stm.int.update_at(ints[1:], k - 1)
        stm.fref.update_at(fref, k)
        if rr[k] is not None:
            stm.ioi.update_at(rr, k)
    return out
