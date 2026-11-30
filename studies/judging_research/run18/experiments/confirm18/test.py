"""confirm18 (PREDICTION.md): run 17's search pick 2, z(inf_Hpc) - z(gr_recip) (z within source over all rows, as search17 built it),
confirmed a second time on the run 18 held-out third (md5(artist + "run18") mod 3 == 0). Prediction -0.020 per SD (run 17's first
principles, 5B). An estimate by the power floor (0.17 at .05/2; chair.md)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common18 as C
K, ALPHA = C.K_alpha()
R = C.tables(); x_all = C.zsrc(R, [r["inf_Hpc"] for r in R]) - C.zsrc(R, [r["gr_recip"] for r in R])
idx = [i for i, r in enumerate(R) if r["h18"] == 1]; RH = [R[i] for i in idx]; x = x_all[idx]
info = C.load_outcomes(RH, HERE, [os.path.join(HERE, "test.py"), C.SELECTED])
nw = C.n_within(RH, x); pw, se_a = C.power(-0.020, nw, 0.05 / 2)
t = C.full_test(RH, x, -0.020, False, ALPHA); t.update(power_at_05_over_2=pw, power_at_05=C.power(-0.020, nw, 0.05)[0], se_assumed=se_a, n_within=nw, K=K)
iH = [i for i, r in enumerate(RH) if r["src"] == "H"]
t["readings"] = dict(
    inf_Hpc_alone=C.pooled(RH, np.array([r["inf_Hpc"] for r in RH], float), "y")[0],
    gr_recip_alone=C.pooled(RH, np.array([r["gr_recip"] for r in RH], float), "y")[0],
    unison_and_turns_held=C.pooled(RH, x, "y", ("unison_share", "turn_share"))[0],
    FIT=C.pooled([RH[i] for i in iH], x[iH], "FIT")[0],
    run17_kill_rule_prediction_outside_range=bool(not (t["range"][0] <= -0.020 <= t["range"][1])))
json.dump(dict(outcome_info=info, test=t), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = t["main"]; print("confirm18", t["verdict"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power(.025) %.2f" % pw, "halves", [round(h["beta"], 4) for h in t["halves"]], t["cond_logit"], {s: round(v["beta"], 4) for s, v in t["by_source"].items()})
for k, v in t["readings"].items(): print(" ", k, v if isinstance(v, bool) else {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})
