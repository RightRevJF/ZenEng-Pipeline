"""749.306: the composite that chose song 32's searched lines (songs/p32/melody_p32.py, evaluate, lines 668 to 725), taken out of that
script so the design route can call it. The numbers, gates and weights are that script's; nothing is new. Reads lib/carol/measures.py and
lib/pop's calibration and melody model (the paper's Modules 1 to 8 and Window 46's melody model).

    score(V, H, bar, tonic_pc, verse_cap=None) -> (death or None, readings or None)
    V, H: the first verse's and the first refrain's notes as (on, dur, pitch) in ticks (12 to a quarter); tonic_pc: the calibration tonic
    (the key's relative major, as song 32's script read D minor in F).
"""
import os, sys, json, pickle, collections
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _d in ("carol", "pop"):
    _p = os.path.join(_here, "..", _d)
    if _p not in sys.path: sys.path.insert(0, _p)
from measures import beta_pitch, s_spectral, cmp_score, m_horizon, PPM, ic_profile, feature_vec
CAL = json.load(open(os.path.join(_here, "..", "pop", "pop_calibration.json"))); C = CAL["cal"]
MU, SD = np.array(CAL["mu"]), np.array(CAL["sd"]); ZREF = np.array(CAL["Z"]); REAL_KNN = CAL["real_knn"]
PPMM = pickle.load(open(os.path.join(_here, "..", "pop", "pop_ppm.pkl"), "rb"))
WEIGHTS = dict(spectral=0.15, CMP=0.15, memory=0.10, fit=0.15, surprise=0.15, realness=0.25, constant=0.05)
def contour(ns, unit):
    acc = collections.OrderedDict()
    for o, d, p in ns:
        k = int(o // unit); w, t = acc.get(k, (0.0, 0.0)); acc[k] = (w + d, t + d * p)
    seq = [t / w for w, t in acc.values()]
    if max(seq) - min(seq) < 2: return "flat"
    turns, dirn = 0, 0
    for x, y in zip(seq, seq[1:]):
        if abs(y - x) < 1.0: continue
        s_ = 1 if y > x else -1
        if dirn and s_ != dirn: turns += 1
        dirn = s_
    i = seq.index(max(seq))
    if 0 < i < len(seq) - 1 and turns <= 2: return "arch"
    if turns == 0: return "ascending" if seq[-1] > seq[0] else "descending"
    return "wave"
def score(V, H, bar, tonic_pc, verse_cap=None):
    q = lambda ns: [(o / 12.0, d / 12.0, p) for o, d, p in ns]; qv, qh = q(V), q(H); bpb = bar / 12.0
    off = qv[-1][0] + 2 * bpb - qh[0][0]; tune = qv + [(o + off, d, p) for o, d, p in qh]      # the script set the refrain a fixed span after the verse's last note
    beta = beta_pitch(tune)
    if beta is None or not (C["beta"]["p05"] <= beta <= C["beta"]["p95"]): return ("spectral", beta and round(beta, 3)), None
    cmp_, _ = cmp_score(qh, bpb, tonic_pc)
    if cmp_ < C["cmp"]["p05"]: return ("cmp", round(cmp_, 3)), None
    mh, _, _ = m_horizon(qh, qv)
    if mh < C["mh"]["p05"]: return ("memory", round(mh, 3)), None
    bits = PPMM.bits(PPM.symbols(tune, tonic_pc))[len(V):]; hp = [p for _, _, p in H]
    ic, _ = ic_profile(bits, hp.index(max(hp)))
    if ic < C["ic"]["p05"]: return ("surprisal", round(ic, 3)), None
    fv = (feature_vec(qh, tonic_pc, bpb) - MU) / SD; dist = np.sort(np.sqrt(((ZREF - fv) ** 2).sum(1)))[:10].mean()
    real = sum(1 for x in REAL_KNN if x >= dist) / len(REAL_KNN)
    if real < C["realness"]["p05"]: return ("realness", round(real, 3)), None
    S_sp = s_spectral(beta, C["beta"]["p25"], C["beta"]["p75"]); lift = float(np.median(hp) - np.median([p for _, _, p in V])); u = 2 * bar
    fit_items = [contour(H, u) in ("arch", "ascending", "wave", "descending"), 1.0 if lift >= 4 else (0.5 if lift >= 2 else 0.0), contour(V, u) in ("flat", "wave", "arch"),
                 (max(p for _, _, p in V) <= verse_cap) if verse_cap is not None else True]
    fitv = float(np.mean([float(x) for x in fit_items]))
    comp = (0.15 * S_sp + 0.15 * min(1.0, cmp_ / 0.6) + 0.10 * min(1, mh) + 0.15 * fitv + 0.15 * ic + 0.25 * min(1.0, real / C["realness"]["p50"]) + 0.05 * 0.5)
    return None, dict(composite=round(float(comp), 4), spectral=round(float(S_sp), 3), beta=round(float(beta), 3), CMP=round(float(cmp_), 3), memory=round(float(mh), 3), surprise=round(float(ic), 3),
                      realness=round(float(real), 3), fit=round(fitv, 3), lift=lift, verse_contour=contour(V, u), refrain_contour=contour(H, u))
