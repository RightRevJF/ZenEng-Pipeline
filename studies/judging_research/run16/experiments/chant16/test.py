"""chant16 (PREDICTION.md): the chant score within artist on all songs, holding unison_share, notes per beat and beat_sec."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common16 as C
R = C.tables(); x = np.array([r["chant"] for r in R], float); EX = ("unison_share", "npb", "beat_sec")
info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), os.path.join(EXP, "geo16.py")])
xn = np.where(np.isfinite(np.column_stack([[r[e] for r in R] for e in EX]).astype(float)).all(1), x, np.nan)
nh = C.n_within(R, xn); pw, se_a = C.power(0.02, nh, C.ALPHA)
main = C.full_test(R, x, 0.02, pw >= 0.2, extra=EX, need_H=True); main.update(power=pw, se_assumed=se_a, n_within=nh)
rp = C.pooled(R, np.array([r["rp_ioi_same"] for r in R], float), "y", extra=EX)[0]
noex = C.pooled(R, x, "y")[0]
iH = [i for i, r in enumerate(R) if r["src"] == "H"]; fit = C.pooled([R[i] for i in iH], x[iH], "FIT", extra=EX)[0]
out = dict(outcome_info=info, alpha=C.ALPHA, main=main, reading_rp_ioi_same=rp, reading_no_extra_controls=noex, reading_FIT=fit)
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = main["main"]; print("chant16", main["verdict"], "beta", round(m["beta"], 4), "se", round(m["se"], 4), "p", round(m["p"], 4), "n", m["n"], "power", round(pw, 2),
      "halves", [round(h["beta"], 3) for h in main["halves"]], "logit", main["cond_logit"], "by source", {k: round(v["beta"], 3) for k, v in main["by_source"].items()})
print("rp_ioi_same", round(rp["beta"], 4), round(rp["se"], 4), "no extra", round(noex["beta"], 4), round(noex["se"], 4), "FIT", round(fit["beta"], 4), round(fit["se"], 4))
