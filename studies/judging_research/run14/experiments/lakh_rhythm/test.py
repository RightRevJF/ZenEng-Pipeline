"""lakh_rhythm: run 13's lead (z(rhythm_rep2) - z(step_share)) on Lakh skyline melodies, within artist. Guarded: refuses unless
PREDICTION.md, this file, lakh14.py and features14.py are committed, unmodified and pushed."""
import os, sys, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run12", "experiments")))
import common12 as C12
C5 = C12.C5; ALPHA = 0.05 / 4; PRED = 0.03
L14 = json.load(open("/home/claude/dl/run14/lakh14.json"))["songs"]
R = [r for r in C12.lakh_rows() if r["key"] in L14 and all(np.isfinite(r.get(c, np.nan)) for c in C12.LAKH_BASE + C12.LAKH_SKEPTIC)]
for r in R: r.update({k: L14[r["key"]]["f"][k] for k in ("rhythm_rep2", "rhythm_rep3", "step_share")})
R = [r for r in R if all(np.isfinite(r[k]) for k in ("rhythm_rep2", "rhythm_rep3", "step_share"))]
z = lambda k: (lambda v: (v - v.mean()) / v.std())(np.array([r[k] for r in R], float))
X = dict(FORM13=z("rhythm_rep2") - z("step_share"), rhythm_rep2=z("rhythm_rep2"), rhythm_rep3=z("rhythm_rep3"))
def model(rows, x):
    from collections import Counter
    c = Counter(r["artist"] for r in rows); idx = [i for i, r in enumerate(rows) if c[r["artist"]] >= 2 and np.isfinite(r.get("y_foreign", np.nan))]
    rr = [rows[i] for i in idx]; xx = np.asarray(x, float)[idx]; Cm = C12.lakh_controls(rr)
    M = np.column_stack([(xx - xx.mean()) / xx.std(), Cm]); y = np.array([r["y_foreign"] for r in rr], float); y = (y - y.mean()) / y.std()
    m = C5.lpm(M, y, [r["artist"] for r in rr]); return dict(beta=float(m["b"][0]), se=float(m["se"][0]), p=float(m["p"][0]), n=int(m["N"]), artists=int(m["G"])), rr, M
n0 = len(C12.within_artist(R)); se_assumed = 0.021 * (5848 / max(n0, 1)) ** 0.5
from scipy.stats import norm
pw = float(norm.cdf(PRED / se_assumed - norm.isf(ALPHA / 2)) + norm.cdf(-PRED / se_assumed - norm.isf(ALPHA / 2)))
print("rows", len(R), "within-artist", n0, "power before the join", round(pw, 3), flush=True)
if sys.argv[1:] != ["run"]: sys.exit(0)
for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "test.py"), os.path.join(EXP, "lakh14.py"), os.path.join(EXP, "features14.py")):
    if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not pushed")
T = {s["key"]: s for s in json.load(open(C12.LAKH_TABLE))["songs"]}
for r in R: o = T.get(r["key"]); r["y_foreign"] = np.nan if (o is None or o.get("y_foreign") is None) else float(o["y_foreign"])
out = dict(alpha=ALPHA, prediction=PRED, power_before_join=pw, counted=pw >= 0.2, tests={})
for k, x in X.items():
    m, rr, M = model(R, x); hv = []
    for h in (0, 1):
        idx = [i for i, r in enumerate(R) if r["half"] == h]; hv.append(model([R[i] for i in idx], x[idx])[0])
    yb = (np.array([r["y_foreign"] for r in rr]) > 0).astype(float)
    try: pr, bse, pv, conv, ks, kg = C5.cond_logit(M, yb, [r["artist"] for r in rr]); cl = dict(beta=float(pr[0]), se=float(bse[0]))
    except Exception as e: cl = dict(error=str(e)[:150])
    out["tests"][k] = dict(main=m, halves=hv, cond_logit=cl)
m = out["tests"]["FORM13"]; b, se = m["main"]["beta"], m["main"]["se"]; lo, hi = b - 1.96 * se, b + 1.96 * se
passed = out["counted"] and m["main"]["p"] < ALPHA and b > 0 and all(h["beta"] > 0 for h in m["halves"]) and m["cond_logit"].get("beta", -1) > 0
out["verdict"] = "passed (a lead)" if passed else ("killed" if out["counted"] and not (lo <= PRED <= hi) else ("unsettled" if out["counted"] else "estimate"))
out["range"] = [lo, hi]
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
