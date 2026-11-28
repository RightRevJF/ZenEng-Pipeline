"""gap_phrase (PREDICTION.md). Guarded: python3 test.py run"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common15 as C
K = 6; ALPHA = 0.05 / K; PRED = 0.02
R = C.tables(); x = np.array([r["phrase_notes"] for r in R], float)
n0 = C.n_within(R, x); pw, se_a = C.power(PRED, n0, ALPHA); print("within", n0, "power", round(pw, 3), "se", round(se_a, 4))
if sys.argv[1:] != ["run"]: sys.exit(0)
info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), os.path.join(EXP, "features15.py")])
out = dict(outcome_info=info, alpha=ALPHA, power_before_join=pw, se_assumed=se_a, test=C.full_test(R, x, PRED, ALPHA, pw >= 0.2))
out["fit_reading"] = C.pooled([r for r in R if r["src"] == "H"], x[[i for i, r in enumerate(R) if r["src"] == "H"]], "FIT")[0]
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
