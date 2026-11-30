"""room18 (PREDICTION.md; the Inventor's peak objective R1, ROOM): the share of one-note slips (each note +-1, +-2 semitones) that add no
new distinct pitch transition, on the grammar's window (geo18.py). Within artist, all songs, z(inf_Hpc), z(unison_share), z(pitch_rep3)
held. Prediction +0.020 per SD. Counted."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common18 as C
K, ALPHA = C.K_alpha()
R = C.tables(); info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), C.SELECTED])
EX = ("inf_Hpc", "unison_share", "pitch_rep3"); x = np.array([r["R1"] for r in R], float)
nw = C.n_within(R, x); pw, se_a = C.power(0.020, nw, ALPHA)
t = C.full_test(R, x, 0.020, pw >= 0.2, ALPHA, extra=EX); t.update(power=pw, se_assumed=se_a, n_within=nw, K=K)
iH = [i for i, r in enumerate(R) if r["src"] == "H"]
t["readings"] = dict(no_extra_controls=C.pooled(R, x, "y")[0], FIT=C.pooled([R[i] for i in iH], x[iH], "FIT", EX)[0],
                     plus_O1_held=C.pooled(R, x, "y", EX + ("O1",))[0], plus_EaseL3_held_H=C.pooled([R[i] for i in iH], x[iH], "y", EX + ("EaseL3",))[0])
json.dump(dict(outcome_info=info, test=t), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = t["main"]; print("room18", t["verdict"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power %.2f" % pw, "halves", [round(h["beta"], 4) for h in t["halves"]], t["cond_logit"], {s: round(v["beta"], 4) for s, v in t["by_source"].items()})
for k, v in t["readings"].items(): print(" ", k, {a: (round(c, 4) if isinstance(c, float) else c) for a, c in v.items()})
