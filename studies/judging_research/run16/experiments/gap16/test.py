"""gap16 (PREDICTION.md): inf_nr_rmp (+0.02) and walk_area (-0.02) on run 15's held-out third; estimates by power."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common16 as C
R = C.tables(); idx = [i for i, r in enumerate(R) if r["held"] == 1]; RH = [R[i] for i in idx]
info = C.load_outcomes(RH, HERE, [os.path.join(HERE, "test.py"), os.path.join(EXP, "geo16.py")]); out = dict(outcome_info=info, alpha=C.ALPHA, tests=[])
iH = [i for i, r in enumerate(RH) if r["src"] == "H"]
for n, pred in (("inf_nr_rmp", 0.02), ("walk_area", -0.02)):
    x = C.zsrc(R, [r[n] for r in R])[idx]; nh = C.n_within(RH, x); pw, se_a = C.power(pred, nh, C.ALPHA)
    t = C.full_test(RH, x, pred, pw >= 0.2); t.update(name=n, power=pw, se_assumed=se_a, n_held_within=nh, FIT_reading=C.pooled([RH[i] for i in iH], x[iH], "FIT")[0])
    out["tests"].append(t); m = t["main"]
    print(n, t["verdict"], "pred", pred, "beta", round(m["beta"], 4), "se", round(m["se"], 4), "p", round(m["p"], 4), "power", round(pw, 2), "halves", [round(h["beta"], 3) for h in t["halves"]], {k: round(v["beta"], 3) for k, v in t["by_source"].items()}, "FIT", round(t["FIT_reading"]["beta"], 3))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
