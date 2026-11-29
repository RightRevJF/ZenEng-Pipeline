"""peak17 counted test (PREDICTION.md): is the song's pitch-attractor score O1 (o1.py; build.py hook and lakh) higher for songs taken up
by other artists, within artist? All songs with O1, both sources; the pooled model with z(joint_rep3) as an extra control. Counted."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common17 as C
K, ALPHA = C.K_alpha()
R = C.tables(); info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), os.path.join(HERE, "o1.py"), os.path.join(HERE, "build.py"), C.SELECTED])
x = np.array([r["O1"] for r in R], float)
nw = C.n_within(R, x); pw, se_a = C.power(0.015, nw, ALPHA)
t = C.full_test(R, x, 0.015, pw >= 0.2, ALPHA, extra=("joint_rep3",)); t.update(power=pw, se_assumed=se_a, n_within=nw, K=K)
iH = [i for i, r in enumerate(R) if r["src"] == "H"]
t["readings"] = dict(FIT=C.pooled([R[i] for i in iH], x[iH], "FIT", ("joint_rep3",))[0],
                     plus_inf_Hpc_and_unison=C.pooled(R, x, "y", ("joint_rep3", "inf_Hpc", "unison_share"))[0],
                     no_extra_controls=C.pooled(R, x, "y")[0])
json.dump(dict(outcome_info=info, test=t), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = t["main"]; print("peak17", t["verdict"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power %.2f" % pw, "halves", [round(h["beta"], 4) for h in t["halves"]], t["cond_logit"], {s: round(v["beta"], 4) for s, v in t["by_source"].items()})
for k, v in t["readings"].items(): print(" ", k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})
