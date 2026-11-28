"""peak_o3 (PREDICTION.md): (a) notes-only readings from peak15.json; (b) guarded uptake test: python3 test.py run"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common15 as C
K = 6; ALPHA = 0.05 / K; PRED = 0.03
P = json.load(open("/home/claude/dl/run15/peak15.json"))
grp = lambda g: [v for k, v in P.items() if k.startswith(g + ":") and np.isfinite(v["delta"])]
notes = {g: dict(n=len(grp(g)), median_delta=float(np.median([v["delta"] for v in grp(g)])), median_p=float(np.median([v["p"] for v in grp(g)])),
                 median_p_sur=float(np.median([v["p_sur"] for v in grp(g)])), arrow_share=float(np.mean([v["arrow"] for v in grp(g)])), median_free_share=float(np.median([v["free_share"] for v in grp(g)])))
         for g in ("H", "L", "E")}
notes["a_real_minus_engine_points"] = 100 * (notes["H"]["median_delta"] - notes["E"]["median_delta"]); notes["a_holds_8_points"] = bool(notes["a_real_minus_engine_points"] >= 8)
print(json.dumps(notes, indent=1))
R = C.tables()
x = np.array([P.get(("H:" + r["vid"]) if r["src"] == "H" else ("L:" + r["key"]), {}).get("delta", np.nan) for r in R], float)
n0 = C.n_within(R, x); pw, se_a = C.power(PRED, n0, ALPHA); print("within", n0, "power", round(pw, 3), "se", round(se_a, 4))
if sys.argv[1:] != ["run"]:
    json.dump(dict(notes_only=notes), open(os.path.join(HERE, "result_notes.json"), "w"), indent=1); sys.exit(0)
info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), os.path.join(HERE, "peak.py"), os.path.join(EXP, "notes15.py")])
out = dict(outcome_info=info, alpha=ALPHA, power_before_join=pw, se_assumed=se_a, notes_only=notes, test=C.full_test(R, x, PRED, ALPHA, pw >= 0.2))
out["fit_reading"] = C.pooled([r for r in R if r["src"] == "H"], x[[i for i, r in enumerate(R) if r["src"] == "H"]], "FIT")[0]
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps({k: v for k, v in out.items() if k != "notes_only"}, indent=1, default=float))
