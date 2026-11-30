"""Run 18's grammar additions (chair.md; search18/PREDICTION.md). Key-free and metre-free; no outcome read.
On the grammar's 8-bar window (features13.window via features14._with_bpb(4, ...)), notes (on, dur, pitch):
  nm_near, nm_near4  the Geometer's near misses (nm18.py, copied unchanged from round 2): share of 4-note (5-note) figures whose nearest
                     earlier figure is 1-2 semitones away in city-block interval distance (back with one note nudged)
  R1, LOCK           the Inventor's ROOM and LOCK (peak18.py, copied unchanged from round 2; top note per onset, first 60 notes of the window)
  nz_abs_int         mean |interval| over non-zero intervals (the paper's interval size with repeated notes left out; the Skeptic's EaseL3)
  leap7              share of all intervals larger than 7 semitones (the paper's 11.9% line; EaseL3)
Usage: python3 geo18.py -> /home/claude/dl/run18/geo18.json (hook: within44 clip key -> values; lakh: song key -> window-weighted mean)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import nm18, peak18
KEYS = ["nm_near", "nm_near4", "R1", "LOCK", "nz_abs_int", "leap7"]
OUT = "/home/claude/dl/run18/geo18.json"

def feats(w):
    if w is None or len(w) < 12: return None
    w = sorted(w, key=lambda t: (t[0], t[2])); f = dict(nm18.feats(w)); s = peak18.scores(w); f["R1"] = s["R1"]; f["LOCK"] = s["LOCK"]
    p = np.array([t[2] for t in w], float); iv = np.abs(np.diff(p)); nz = iv[iv > 0]
    f["nz_abs_int"] = float(nz.mean()) if len(nz) else np.nan; f["leap7"] = float((iv > 7).mean())
    return {k: (float(f[k]) if f.get(k) is not None and np.isfinite(f[k]) else np.nan) for k in KEYS}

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

def hook_job(item):
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
    import features14 as F14
    k, a = item; h = F14.from_hooktheory(a, 4) if a else None
    if h is None: return k, None
    return k, feats(F14._with_bpb(4, F14.F13.window, h[0]))

if __name__ == "__main__":
    import warnings; warnings.filterwarnings("ignore")
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
    import common11 as C11, lakh14 as L
    from multiprocessing import Pool
    RAW = C11.C5.raw_clips(); out = dict(hook={}, lakh={})
    items = [(c["k"], RAW.get(c["k"])) for r in C11.rows(verbose=False) for c in r["clips"]]
    with Pool(2) as P:
        for k, g in P.imap(hook_job, items, chunksize=50):
            if g: out["hook"][k] = g
    print("hook", len(out["hook"]), flush=True)
    S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
    for s in S:
        for tid, md5 in zip(s["tids"], s["md5s"]): jobs.append((s["key"], os.path.join(L.LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")))
    res = {}
    with Pool(2) as P:
        for key, v in zip([j[0] for j in jobs], P.imap(lakh_job, [j[1] for j in jobs], chunksize=20)):
            if v: res.setdefault(key, []).append(v)
    for key, vs in res.items():
        w = np.array([v[1] for v in vs], float); M = np.array([v[0] for v in vs], float)
        out["lakh"][key] = {k: (float(np.nansum(np.where(np.isfinite(M[:, j]), M[:, j], 0) * w) / w[np.isfinite(M[:, j])].sum()) if np.isfinite(M[:, j]).any() else np.nan) for j, k in enumerate(KEYS)}
    json.dump(out, open(OUT, "w")); print({k: len(v) for k, v in out.items()})
