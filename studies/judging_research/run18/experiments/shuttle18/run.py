"""shuttle18 (PREDICTION.md; notes only)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import common18 as C
R = C.tables(); N = ["gr_recip", "inf_Hpc", "unison_share", "turn_share"]; out = {}
for s in ("H", "L", "all"):
    rows = [r for r in R if (s == "all" or r["src"] == s) and all(np.isfinite(r.get(n, np.nan)) for n in N)]
    g = collections.defaultdict(list)
    for r in rows: g[r["src"] + ":" + r["artist"]].append(r)
    M = []
    for k, rs in g.items():
        if len(rs) < 2: continue
        A = np.array([[r[n] for n in N] for r in rs], float); M.append(A - A.mean(0))
    M = np.vstack(M); M = M / M.std(0); y = M[:, 0]; X = np.column_stack([np.ones(len(y)), M[:, 1:]])
    b = np.linalg.lstsq(X, y, rcond=None)[0]; r2 = 1 - ((y - X @ b) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    out[s] = dict(n=len(y), corr_inf_Hpc_gr_recip=float(np.corrcoef(M[:, 1], y)[0, 1]), r2=float(r2), coefs=dict(zip(N[1:], map(float, b[1:]))))
out["verdict"] = dict(corr_in_band=bool(-0.6 <= out["all"]["corr_inf_Hpc_gr_recip"] <= -0.2), r2_at_most_0_5=bool(out["all"]["r2"] <= 0.5), killed=bool(out["all"]["r2"] >= 0.7))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1); print(json.dumps(out, indent=1))
