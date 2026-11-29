"""Run 17's operator family for the search grammar (search17/PREDICTION.md): the pitch-transition graph and the 1/f slope of the
pitch line (the Geometer's round 1 recipes, gr_recip, gr_cyc and sp_beta; round 2 kept gr_recip and gr_cyc; the chair adds sp_beta,
the Skeptic having asked that all enter the grammar). Key-free and metre-free; no outcome read.
On an 8-bar window (features13.window via features14._with_bpb(4, ...)), notes (on, dur, pitch) sorted by (on, pitch), N >= 12:
  T = moves (p[i], p[i+1]) with p[i] != p[i+1]; if T is empty, gr_* = NaN
  gr_recip = share of moves whose reverse move also occurs in the window (the line shuttling a-b-a)
  gr_cyc   = (undirected distinct edges - pitches in T + 1) / pitches in T (independent loops a pitch)
  sp_beta  = minus the log-log slope of the power spectrum of the pitch sequence (over note index, mean removed, frequencies k >= 1
             with power > 1e-12; NaN if fewer than 4 or the line is flat): high = slow drifts that travel, low = noise-like wiggle
Usage: python3 geo17.py -> /home/claude/dl/run17/geo17.json (hook: within44 clip key -> values; lakh: song key -> mean over windows and files)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ["gr_recip", "gr_cyc", "sp_beta"]
OUT = "/home/claude/dl/run17/geo17.json"

def _beta(x):
    x = np.asarray(x, float); x = x - x.mean(); P = np.abs(np.fft.rfft(x)) ** 2; k = np.arange(len(P)); m = (k >= 1) & (P > 1e-12)
    return np.nan if m.sum() < 4 else float(-np.polyfit(np.log(k[m]), np.log(P[m]), 1)[0])

def feats(w):
    if w is None or len(w) < 12: return None
    w = sorted(w, key=lambda t: (t[0], t[2])); p = [int(t[2]) for t in w]; N = len(p); f = {}
    T = [(p[i], p[i + 1]) for i in range(N - 1) if p[i] != p[i + 1]]
    if T:
        cnt = collections.Counter(T); f["gr_recip"] = sum(c for (a, b), c in cnt.items() if (b, a) in cnt) / len(T)
        nodes = {x for e in T for x in e}; V = len(nodes); und = {(min(a, b), max(a, b)) for a, b in T}
        f["gr_cyc"] = (len(und) - V + 1) / V
    else:
        f["gr_recip"] = np.nan; f["gr_cyc"] = np.nan
    f["sp_beta"] = np.nan if max(p) == min(p) else _beta(p)
    return {k: (float(v) if v is not None and np.isfinite(v) else np.nan) for k, v in f.items()}

def lakh_job(path):
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
    import lakh14 as L, features14 as F14
    try: ns = L.skyline(path)
    except Exception: return None
    if len(ns) < 12: return None
    b0 = int(ns[0][0] // 4) * 4; end = ns[-1][0]; vals = []
    for w0 in np.arange(b0, end, 32):
        win = [(o - w0, d, q) for o, d, q in ns if w0 <= o < w0 + 32]
        if len(win) >= 12:
            g = feats(F14._with_bpb(4, F14.F13.window, win))
            if g: vals.append([g[k] for k in KEYS])
    if not vals: return None
    return np.nanmean(np.array(vals, float), 0).tolist(), len(vals)

if __name__ == "__main__":
    import warnings; warnings.filterwarnings("ignore")
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
    import common11 as C11, features14 as F14, lakh14 as L
    from multiprocessing import Pool
    RAW = C11.C5.raw_clips(); out = dict(hook={}, lakh={})
    for r in C11.rows(verbose=False):
        for c in r["clips"]:
            a = RAW.get(c["k"]); h = F14.from_hooktheory(a, 4) if a else None
            if h is None: continue
            g = feats(F14._with_bpb(4, F14.F13.window, h[0]))
            if g: out["hook"][c["k"]] = g
    S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
    for s in S:
        for tid, md5 in zip(s["tids"], s["md5s"]): jobs.append((s["key"], os.path.join(L.LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")))
    res = {}
    with Pool(2) as P:
        for key, v in zip([j[0] for j in jobs], P.imap(lakh_job, [j[1] for j in jobs], chunksize=20)):
            if v: res.setdefault(key, []).append(v)
    for key, vs in res.items():
        w = np.array([v[1] for v in vs], float); M = np.array([v[0] for v in vs], float)
        out["lakh"][key] = {k: (float(np.nansum(M[:, j] * w) / w[np.isfinite(M[:, j])].sum()) if np.isfinite(M[:, j]).any() else np.nan) for j, k in enumerate(KEYS)}
    json.dump(out, open(OUT, "w")); print({k: len(v) for k, v in out.items()})
