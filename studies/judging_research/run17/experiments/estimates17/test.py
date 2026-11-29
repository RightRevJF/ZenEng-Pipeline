"""estimates17 (PREDICTION.md): two engine-gap features against uptake on all songs, estimates by power (not counted): the arch
(walk_area, -0.013) and the number of note lengths (n_dur, -0.01). The pooled model of chair.md, no extra controls."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common17 as C
K, ALPHA = C.K_alpha()
R = C.tables(); info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), C.SELECTED]); out = dict(outcome_info=info, tests=[])
for name, pred in (("walk_area", -0.013), ("n_dur", -0.01)):
    x = np.array([r[name] for r in R], float); nw = C.n_within(R, x); pw, se_a = C.power(pred, nw, ALPHA)
    t = C.full_test(R, x, pred, False, ALPHA); t.update(name=name, power=pw, se_assumed=se_a, n_within=nw)
    iH = [i for i, r in enumerate(R) if r["src"] == "H"]; t["FIT_reading"] = C.pooled([R[i] for i in iH], x[iH], "FIT")[0]; out["tests"].append(t)
    m = t["main"]; print(name, t["verdict"], "pred", pred, "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power %.2f" % pw, [round(h["beta"], 4) for h in t["halves"]], {s: round(v["beta"], 4) for s, v in t["by_source"].items()}, "FIT", round(t["FIT_reading"]["beta"], 4))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
