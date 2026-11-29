"""rename17 (PREDICTION.md): does the share of repeated notes add anything once pitch-class information and seconds a beat are held?
All songs with a beat time, both sources; the pooled model of chair.md with z(inf_Hpc) and z(beat_sec) as extra controls. Counted."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common17 as C
K, ALPHA = C.K_alpha()
R = C.tables(); info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), C.SELECTED])
x = np.array([r["unison_share"] if np.isfinite(r.get("beat_sec", np.nan)) else np.nan for r in R], float)
nw = C.n_within(R, x); pw, se_a = C.power(0.015, nw, ALPHA)
t = C.full_test(R, x, 0.015, pw >= 0.2, ALPHA, extra=("inf_Hpc", "beat_sec")); t.update(power=pw, se_assumed=se_a, n_within=nw, K=K)
iH = [i for i, r in enumerate(R) if r["src"] == "H"]
t["readings"] = dict(
    FIT=C.pooled([R[i] for i in iH], x[iH], "FIT", ("inf_Hpc", "beat_sec"))[0],
    plus_inf_Hjoint=C.pooled(R, x, "y", ("inf_Hpc", "beat_sec", "inf_Hjoint"))[0],
    no_extra_controls_same_rows=C.pooled(R, x, "y")[0],
    pick1_unison_minus_rp_exit_step=C.pooled(R, np.where(np.isfinite(x), C.zsrc(R, [r["unison_share"] for r in R]) - C.zsrc(R, [r["rp_exit_step"] for r in R]), np.nan), "y", ("inf_Hpc", "beat_sec"))[0],
    skeptic_kill_reading_beta_below_minus_0_005=bool(t["main"]["beta"] < -0.005))
json.dump(dict(outcome_info=info, test=t), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = t["main"]; print("rename17", t["verdict"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power %.2f" % pw, "halves", [round(h["beta"], 4) for h in t["halves"]], t["cond_logit"], {s: round(v["beta"], 4) for s, v in t["by_source"].items()})
for k, v in t["readings"].items(): print(" ", k, v if isinstance(v, bool) else {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})
