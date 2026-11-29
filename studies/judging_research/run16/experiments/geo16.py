"""Run 16's operator family (search16/PREDICTION.md) and the chant score (chant16/PREDICTION.md), key-free and metre-free; no outcome read.
On an 8-bar window (features13.window via features14._with_bpb(4, ...)), notes (on, dur, pitch) in beats sorted by onset:
  z12_1..z12_6  |FFT_12(duration-weighted pitch-class histogram, sum 1)[k]|
  fz_drift5     circular distance / pi of the phase of coefficient 5 between the window's two halves (N // 2)
  ph_jitter     share of the contour barcode (0-dim sublevel persistence, repeats merged) carried by bars under 3 semitones
  rp_ioi_same, rp_end_long, rp_exit_step   repeat geometry, add-one shares
  chant         rp_ioi_same minus the same add-one share for the IOIs of the other steps
  npb           window notes / 32 (a control for chant16)
Usage: python3 geo16.py -> /home/claude/dl/run16/geo16.json (hook: within44 clip key -> values; lakh: song key -> mean over windows and files)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ["z12_1", "z12_2", "z12_3", "z12_4", "z12_5", "z12_6", "fz_drift5", "ph_jitter", "rp_ioi_same", "rp_end_long", "rp_exit_step", "chant", "npb"]
OUT = "/home/claude/dl/run16/geo16.json"

def _F(p, du):
    h = np.zeros(12); np.add.at(h, p % 12, du); s = h.sum()
    return np.fft.fft(h / s) if s > 0 else None

def _circ(a, b):
    d = abs(a - b) % (2 * np.pi); return min(d, 2 * np.pi - d) / np.pi

def _bars(x):
    x = [v for i, v in enumerate(x) if i == 0 or v != x[i - 1]]; n = len(x)
    if n < 3: return []
    order = sorted(range(n), key=lambda i: (x[i], i)); par = [-1] * n; mn = [None] * n; out = []
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i in order:
        par[i] = i; mn[i] = x[i]
        for j in (i - 1, i + 1):
            if 0 <= j < n and par[j] != -1:
                a, b = find(i), find(j)
                if a == b: continue
                if mn[a] > mn[b]: a, b = b, a
                if x[i] - mn[b] > 0: out.append(x[i] - mn[b])
                par[b] = a
    return out

def _same(U):
    U = np.asarray(U, float); pairs = max(len(U) - 1, 0)
    same = int(np.sum(np.isclose(U[1:], U[:-1]))) if pairs else 0
    return (same + 1) / (pairs + 2)

def feats(w):
    w = sorted([n for n in w if n[1] > 0], key=lambda x: (x[0], x[2])); N = len(w)
    if N < 12: return None
    on = np.array([x[0] for x in w], float); du = np.array([x[1] for x in w], float); p = np.array([x[2] for x in w], int)
    f = {}; F = _F(p, du)
    for k in range(1, 7): f[f"z12_{k}"] = float(abs(F[k])) if F is not None else np.nan
    m = N // 2; Fa = _F(p[:m], du[:m]); Fb = _F(p[m:], du[m:])
    f["fz_drift5"] = _circ(np.angle(Fa[5]), np.angle(Fb[5])) if Fa is not None and Fb is not None and abs(Fa[5]) >= 1e-9 and abs(Fb[5]) >= 1e-9 else np.nan
    b = _bars(p.tolist()); tot = sum(b); f["ph_jitter"] = float(sum(q for q in b if q < 3) / tot) if tot > 0 else 0.0
    ioi = np.diff(on); eq = p[1:] == p[:-1]
    f["rp_ioi_same"] = _same(ioi[eq]); f["chant"] = f["rp_ioi_same"] - _same(ioi[~eq])
    runs = []; i = 0
    while i < N:
        j = i
        while j + 1 < N and p[j + 1] == p[i]: j += 1
        if j > i: runs.append((i, j))
        i = j + 1
    endl = sum(1 for i, j in runs if du[j] > np.median(du[i:j])); nx = [(i, j) for i, j in runs if j + 1 < N]
    f["rp_end_long"] = (endl + 1) / (len(runs) + 2); f["rp_exit_step"] = (sum(1 for i, j in nx if abs(p[j + 1] - p[j]) <= 2) + 1) / (len(nx) + 2)
    f["npb"] = N / 32.0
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
