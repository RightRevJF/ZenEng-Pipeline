"""d1_design_events (PREDICTION.md): the five design-event features against y_foreign within artist (Hooktheory)."""
import os, sys, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run15/experiments"); sys.path.insert(0, E + "/run11/experiments")
import common15 as C15, common11 as C11
F = json.load(open("/home/claude/dl/d1/features.json")); cache = json.load(open(C15.C12.RUN11_CACHE))
md5i = lambda s: int(hashlib.md5(s.encode()).hexdigest(), 16); K = 5; ALPHA = 0.05 / K; PRED = 0.02
rows = []
for r in C11.rows(verbose=False):
    f = F.get(r["vid"])
    if f is None: continue
    cc = cache.get(r["vid"], {}); row = dict(src="H", vid=r["vid"], artist=r["artist"], r=r, ln_notes=cc.get("ln_notes"), ch_rep=r.get("ch_rep"), half=md5i(r["artist"] + "d1b") % 2); row.update(f); rows.append(row)
info = C15.load_outcomes(rows, HERE, [os.path.join(HERE, "test.py"), os.path.join(HERE, "features.py")])
out = dict(outcome_info=info, alpha=ALPHA, tests=[])
for name in ("top_once", "top_late", "chorus_lift", "head_return", "rest_top"):
    x = np.array([r[name] for r in rows], float); n = C15.n_within(rows, x); pw, se_a = C15.power(PRED, n, ALPHA); counted = pw >= 0.2
    m, Rk, X = C15.pooled(rows, x, "y"); hv = [C15.pooled([r for r in rows if r["half"] == h], x[[i for i, r in enumerate(rows) if r["half"] == h]], "y")[0] for h in (0, 1)]
    cl = C15.cond_logit(Rk, X, "y"); fit = C15.pooled(rows, x, "FIT")[0]
    lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]
    cl_ok = not (cl.get("converged") and cl.get("beta", 0) <= 0)
    passed = counted and m["p"] < ALPHA and m["beta"] > 0 and all(h["beta"] > 0 for h in hv) and cl_ok
    v = "passed (a lead on seen songs)" if passed else ("killed" if counted and not (lo <= PRED <= hi) else ("unsettled" if counted else ("estimate (would be killed)" if not (lo <= PRED <= hi) else "estimate")))
    t = dict(name=name, prediction=PRED, counted=counted, power=pw, se_assumed=se_a, n_within=n, main=m, range=[lo, hi], halves=hv, cond_logit=cl, FIT=fit, verdict=v); out["tests"].append(t)
    print(name, v, "beta", round(m["beta"], 4), "se", round(m["se"], 4), "p", round(m["p"], 4), "n", m["n"], "power", round(pw, 2), "halves", [round(h["beta"], 3) for h in hv], "logit", {k: (round(c, 3) if isinstance(c, float) else c) for k, c in cl.items()}, "FIT", round(fit["beta"], 3), round(fit["se"], 3))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
