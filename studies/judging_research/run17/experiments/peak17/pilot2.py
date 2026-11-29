"""Pilot 2 (no outcome): E3 transmission attractor residual beyond repetition and I1; its shuffle control; the rhythm version (T2)."""
import sys, json, random, time, collections
import numpy as np
sys.argv = [sys.argv[0], "300"]
import pilot as PL, peak as P16
t0 = time.time()
G = {"H": PL.real(), "E": PL.engine()}
def att(x, dels):
    L = len(x); a = np.concatenate([[-999], x[:-1]]); b = np.concatenate([x[1:], [-999]]); off = ~np.eye(L, dtype=bool)
    D = np.array(dels); X = x[None, :] + D[:, None]; hit = (x[None, None, :] == X[:, :, None]) & off[None]
    pu = (hit.sum(2) + 0.5) / (L - 1 + 12.5)
    mA = (a[:, None] == a[None, :]) & off; mC = mA & (b[:, None] == b[None, :])
    pl = ((hit & mA[None]).sum(2) + pu) / (mA.sum(1)[None] + 1); pc = ((hit & mC[None]).sum(2) + pl) / (mC.sum(1)[None] + 1)
    bs = pc[1:].max(0); c = np.where(pc[0] > bs + 1e-12, 1.0, np.where(np.abs(pc[0] - bs) <= 1e-12, 0.5, 0.0))
    return float(np.mean(-np.log2(pu[0]) * c))
def pedits(p):
    s = PL.isym(p); out = []
    for j in range(len(p)):
        for d in (-2, -1, 1, 2):
            q = p.copy(); q[j] += d
            if not np.array_equal(PL.isym(q), s): out.append(q)
    return out
def rsy(ts):
    ioi = np.diff(ts); ioi = np.append(ioi, np.median(ioi)); ioi = np.where(ioi <= 0, 1e-3, ioi)
    return np.clip(np.round(2 * np.log2(ioi / np.median(ioi))), -6, 6).astype(int), ioi
rows = {}
for g, items in G.items():
    rows[g] = []
    for k, p, ts in items:
        r = {}
        f0 = att(p, [0, -1, 1, -2, 2]); r["e3"] = PL.pct(f0, [att(q, [0, -1, 1, -2, 2]) for q in pedits(p)])
        q = p.copy(); random.Random(len(p) * 7 + int(p[0])).shuffle(q)
        r["e3_shuf"] = PL.pct(att(q, [0, -1, 1, -2, 2]), [att(z, [0, -1, 1, -2, 2]) for z in pedits(q)])
        rs, ioi = rsy(ts)
        f0 = att(rs, [0, -2, 2]); fr = []
        for j in range(len(rs)):
            for d in (-2, 2):
                z = rs.copy(); z[j] = np.clip(z[j] + d, -6, 6)
                if z[j] != rs[j]: fr.append(att(z, [0, -2, 2]))
        r["t2"] = PL.pct(f0, fr)
        r["jrep4"] = P16.joint_rep4(p, ioi); r["n"] = len(p); r["i1"] = P16.i1(p)[0]
        r["song"] = k.split(":")[1] if g == "E" else "H"
        rows[g].append(r)
    print(g, "%.0fs" % (time.time() - t0), flush=True)
allr = rows["H"] + rows["E"]
med = lambda g, k: float(np.nanmedian([r[k] for r in rows[g]]))
res = {k: dict(H=med("H", k), E=med("E", k), gap=100 * (med("H", k) - med("E", k))) for k in ("e3", "e3_shuf", "t2", "i1", "jrep4")}
for name, cols in (("res_jrep4_n", ["jrep4", "n"]), ("res_jrep4_n_i1", ["jrep4", "n", "i1"])):
    X = np.array([[1.0] + [r[c] for c in cols] for r in allr]); y = np.array([r["e3"] for r in allr]); b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b; nH = len(rows["H"]); res[name] = dict(gap=100 * (np.median(e[:nH]) - np.median(e[nH:])), coef=b.tolist())
# bootstrap engine songs + real clips
rng = np.random.default_rng(17); songs = sorted({r["song"] for r in rows["E"]}); bt = []
for _ in range(400):
    H = rng.choice([r["e3"] for r in rows["H"]], len(rows["H"])); ss = rng.choice(songs, len(songs))
    E = np.concatenate([rng.choice([r["e3"] for r in rows["E"] if r["song"] == s], sum(r["song"] == s for r in rows["E"])) for s in ss])
    bt.append(100 * (np.median(H) - np.median(E)))
res["e3_gap_boot95"] = [float(np.percentile(bt, 2.5)), float(np.percentile(bt, 97.5))]
res["e3_by_song"] = {s: float(np.median([r["e3"] for r in rows["E"] if r["song"] == s])) for s in songs}
res["share_H_above_E_median_e3"] = float(np.mean([r["e3"] > med("E", "e3") for r in rows["H"]]))
res["seconds"] = time.time() - t0
json.dump(res, open("pilot2.json", "w"), indent=1); print(json.dumps(res, indent=1))
