"""The Geometer's universal operator family (round2_geometer.md), key-free and metre-free; no outcome read.
On a note list (on, dur, pitch) in beats (the 8-bar window of features13 for the grammar, or any note list):
  walk_area     signed Levy area of the path (t = rank/(N-1), y = z-scored pitch): 0.5 * sum(tc*dy - yc*dt), (tc, yc) = point - first point
                at the start of each step; negative = rise then fall (an arch)
  walk_area_pd  the same area on (y, z), z = z-scored log2 IOI (the last note uses its duration), divided by N - 1
  sym_seq       share of interval 3-grams that come back 3 or more notes later at a different pitch level (a sequence)
  sym_mirror    share of interval 3-grams g whose inversion -g (if -g != g) or retrograde reverse(-g) (if != g) occurs in the window
  vl_dist       mean circular earth-mover distance between successive phrases' duration-weighted pitch-class distributions
                (phrases cut where the IOI is at least 2 x the median IOI or the rest is at least the median IOI; phrases of 3+ notes)
Usage: python3 geo15.py  -> /home/claude/dl/run15/geo15.json (hook within44 clips by clip key; lakh songs by key, mean over windows)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = ["walk_area", "walk_area_pd", "sym_seq", "sym_mirror", "vl_dist"]

def _z(v):
    v = np.asarray(v, float); s = v.std(); return (v - v.mean()) / s if s > 0 else v * 0

def _area(x, y):
    xc, yc = x - x[0], y - y[0]; dx, dy = np.diff(x), np.diff(y)
    return float(0.5 * np.sum(xc[:-1] * dy - yc[:-1] * dx))

def geo(notes):
    w = sorted([n for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))
    N = len(w)
    if N < 12: return None
    on = np.array([x[0] for x in w], float); du = np.array([x[1] for x in w], float); p = np.array([x[2] for x in w], int)
    f = {}; t = np.arange(N) / (N - 1); y = _z(p)
    f["walk_area"] = _area(t, y)
    ioi = np.diff(on); ioi = np.concatenate([ioi, [du[-1]]]); ioi = np.where(ioi > 0, ioi, du)
    z = _z(np.log2(np.maximum(ioi, 1e-3))); f["walk_area_pd"] = _area(y, z) / (N - 1)
    iv = np.diff(p); g = [tuple(iv[i:i + 3].tolist()) for i in range(len(iv) - 2)]
    if g:
        seq = 0
        for i, gi in enumerate(g):
            if any(g[j] == gi and p[j] != p[i] for j in range(i + 3, len(g))): seq += 1
        f["sym_seq"] = seq / len(g); S = set(g); mir = 0; cnt = 0
        for gi in g:
            inv = tuple(-x for x in gi); ret = tuple(reversed(inv)); opts = [o for o in (inv, ret) if o != gi]
            if not opts: continue
            cnt += 1; mir += any(o in S for o in opts)
        f["sym_mirror"] = mir / cnt if cnt else np.nan
    else: f["sym_seq"] = f["sym_mirror"] = np.nan
    ioi2 = np.diff(on); rest = ioi2 - du[:-1]; mi = np.median(ioi2) if len(ioi2) else 0
    cuts = [0] + [i + 1 for i in range(len(ioi2)) if mi > 0 and (ioi2[i] >= 2 * mi or rest[i] >= mi)] + [N]
    H = []
    for a, b in zip(cuts, cuts[1:]):
        if b - a >= 3:
            h = np.zeros(12); np.add.at(h, p[a:b] % 12, du[a:b]); H.append(h / h.sum())
    if len(H) >= 2:
        ds = []
        for A, B in zip(H, H[1:]):
            c = np.cumsum(A - B); ds.append(float(np.abs(c - np.median(c)).sum()))
        f["vl_dist"] = float(np.mean(ds))
    else: f["vl_dist"] = np.nan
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
            g = geo(F14._with_bpb(4, F14.F13.window, win))
            if g: vals.append([g[k] for k in GEO])
    if not vals: return None
    return np.nanmean(np.array(vals, float), 0).tolist(), len(vals)

if __name__ == "__main__":
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
    import common11 as C11, features14 as F14, lakh14 as L
    from multiprocessing import Pool
    RAW = C11.C5.raw_clips(); out = dict(hook={}, lakh={})
    for r in C11.rows(verbose=False):
        for c in r["clips"]:
            a = RAW.get(c["k"]); h = F14.from_hooktheory(a, 4) if a else None
            if h is None: continue
            g = geo(F14._with_bpb(4, F14.F13.window, h[0]))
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
        out["lakh"][key] = {k: (float(np.nansum(M[:, j] * w) / w[np.isfinite(M[:, j])].sum()) if np.isfinite(M[:, j]).any() else np.nan) for j, k in enumerate(GEO)}
    json.dump(out, open("/home/claude/dl/run15/geo15.json", "w")); print({k: len(v) for k, v in out.items()})
