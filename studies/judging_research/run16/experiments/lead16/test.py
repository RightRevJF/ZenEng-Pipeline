"""lead16 (PREDICTION.md): run 15's lead unison_share - inf_Hjoint on the run 16 third; readings R1-R5."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common16 as C
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run11", "experiments"))); import common11 as C11
R = C.tables(); z = lambda n, rows: C.zsrc(rows, [r[n] for r in rows])
x_all = z("unison_share", R) - z("inf_Hjoint", R)
idx = [i for i, r in enumerate(R) if r["h16"] == 1]; RH = [R[i] for i in idx]; x = x_all[idx]
# R5 rows: within-artist Hooktheory songs with no 4/4 clip but 3/4 or 6-beat clips (built before the join)
H = json.load(open(f"{C.C15.DL}/hook15.json")); w44 = set(v["vid"] for v in H["within44"].values()); cache = json.load(open(C.C12.RUN11_CACHE)); R5 = []
for r in C11.rows(verbose=False):
    if r["vid"] in w44: continue
    fs = [H[s][c["k"]]["f"] for c in r["clips"] for s in ("threes", "sixes") if c["k"] in H[s]]
    if not fs: continue
    cc = cache.get(r["vid"], {}); row = dict(src="H", vid=r["vid"], artist=r["artist"], r=r, ln_notes=cc.get("ln_notes"), ch_rep=r.get("ch_rep"))
    for n in ("unison_share", "inf_Hjoint"): row[n] = float(np.nanmean([f.get(n, np.nan) for f in fs]))
    R5.append(row)
FILES = [os.path.join(HERE, "test.py"), os.path.join(EXP, "geo16.py")]
info = C.load_outcomes(RH, HERE, FILES); C.load_outcomes(R5, HERE, FILES)
nh = C.n_within(RH, x); pw, se_a = C.power(0.03, nh, C.ALPHA)
main = C.full_test(RH, x, 0.03, pw >= 0.2); main.update(power=pw, se_assumed=se_a, n_held_within=nh)
iH = [i for i, r in enumerate(RH) if r["src"] == "H"]; RHH = [RH[i] for i in iH]
r2 = C.pooled(RHH, x[iH], "y", extra=("inf_Hpc", "beat_sec"))[0]
r2["reading_verdict"] = "renaming of pitch-class entropy and tempo" if (not (r2["beta"] - 1.96 * r2["se"] <= 0.03 <= r2["beta"] + 1.96 * r2["se"]) or r2["beta"] <= 0) else "survives the sharper fit"
r3 = {n: C.pooled(RH, z(n, R)[idx], "y")[0] for n in ("unison_share", "inf_Hjoint")}
r4 = C.pooled(RHH, x[iH], "FIT")[0]
x5 = z("unison_share", R5) - z("inf_Hjoint", R5); r5 = C.pooled(R5, x5, "y")[0]; r5["rows"] = len(R5)
out = dict(outcome_info=info, alpha=C.ALPHA, main=main, R2_sharper_hooktheory=r2, R3_parts=r3, R4_FIT=r4, R5_non44=r5)
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
m = main["main"]; print("lead16", main["verdict"], "beta", round(m["beta"], 4), "se", round(m["se"], 4), "p", round(m["p"], 4), "n", m["n"], "power", round(pw, 2),
      "halves", [round(h["beta"], 3) for h in main["halves"]], "logit", main["cond_logit"], "by source", {k: round(v["beta"], 3) for k, v in main["by_source"].items()})
print("R2", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r2.items()}); print("R3", {k: round(v["beta"], 4) for k, v in r3.items()}); print("R4 FIT", round(r4["beta"], 4), round(r4["se"], 4)); print("R5", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r5.items()})
