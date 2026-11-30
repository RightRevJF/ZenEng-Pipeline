"""ease18 (PREDICTION.md; the Skeptic's sharp test from the paper, Anglada-Tort et al. 2023): does ease of reproduction by ear, with repeated
notes left out, go with uptake within artist once pitch information, repeated notes, shuttling and tempo are held?
EaseL3 = -z(nz_abs_int) - z(leap7) - z(phrase_range) (z over Hooktheory rows; common18.tables). Hooktheory only (Lakh skylines leap).
Prediction (the ease route) +0.03 per SD. Counted."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common18 as C
K, ALPHA = C.K_alpha()
R0 = C.tables(); R = [r for r in R0 if r["src"] == "H"]
info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), C.SELECTED])
EX = ("inf_Hpc", "unison_share", "gr_recip", "beat_sec")
x = np.array([r["EaseL3"] for r in R], float)
nw = C.n_within(R, x); pw, se_a = C.power(0.03, nw, ALPHA)
t = C.full_test(R, x, 0.03, pw >= 0.2, ALPHA, extra=EX); t.update(power=pw, se_assumed=se_a, n_within=nw, K=K)
b = t["main"]["beta"]; se = t["main"]["se"]
g = lambda n: np.array([r[n] for r in R], float)
pick2 = C.zsrc(R, g("inf_Hpc")) - C.zsrc(R, g("gr_recip"))
t["readings"] = dict(
    better_account_band_0_pm_0_01=bool(-0.01 <= b <= 0.01),
    no_extra_controls=C.pooled(R, x, "y")[0],
    FIT=C.pooled(R, x, "FIT", EX)[0],
    inf_Hpc_slope_tempo_held=C.pooled(R, g("inf_Hpc"), "y", ("beat_sec",))[0],
    inf_Hpc_slope_tempo_and_EaseL3_held=C.pooled(R, g("inf_Hpc"), "y", ("beat_sec", "EaseL3"))[0],
    unison_slope_inf_Hpc_tempo_held=C.pooled(R, g("unison_share"), "y", ("inf_Hpc", "beat_sec"))[0],
    unison_slope_inf_Hpc_tempo_EaseL3_held=C.pooled(R, g("unison_share"), "y", ("inf_Hpc", "beat_sec", "EaseL3"))[0],
    pick2_tempo_held=C.pooled(R, pick2, "y", ("beat_sec",))[0],
    pick2_tempo_EaseL3_held=C.pooled(R, pick2, "y", ("beat_sec", "EaseL3"))[0],
    parts=dict((n, C.pooled(R, -g(n), "y", EX)[0]) for n in ("nz_abs_int", "leap7", "phrase_range")))
json.dump(dict(outcome_info=info, test=t), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = t["main"]; print("ease18", t["verdict"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "power %.2f" % pw, "halves", [round(h["beta"], 4) for h in t["halves"]], t["cond_logit"])
for k, v in t["readings"].items(): print(" ", k, v if isinstance(v, bool) else ({a: (round(c["beta"], 4), round(c["se"], 4)) for a, c in v.items()} if k == "parts" else {a: (round(c, 4) if isinstance(c, float) else c) for a, c in v.items()}))
