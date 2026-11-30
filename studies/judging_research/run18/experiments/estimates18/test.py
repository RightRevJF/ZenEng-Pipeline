"""estimates18 (PREDICTION.md): three estimates (not counted), all songs unless said: near misses (nm_near) -0.010; LOCK +0.010; the amateur octave (Hooktheory only: z(excess over 12.5 semitones of the window range)
with z(min(range, 12.5)) held) -0.03."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common18 as C
K, ALPHA = C.K_alpha()
R = C.tables(); info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), C.SELECTED])
g = lambda rows, n: np.array([r[n] for r in rows], float); out = {}
out["nm_near"] = C.full_test(R, g(R, "nm_near"), -0.010, False, ALPHA)
out["lock"] = C.full_test(R, g(R, "LOCK"), 0.010, False, ALPHA)
RH = [r for r in R if r["src"] == "H"]
for r in RH: r["_below"] = min(r["range"], 12.5) if np.isfinite(r["range"]) else np.nan
out["octave"] = C.full_test(RH, np.maximum(g(RH, "range") - 12.5, 0), -0.03, False, ALPHA, extra=("_below",))
X = dict(nm_near=(R, g(R, "nm_near"), ()), lock=(R, g(R, "LOCK"), ()), octave=(RH, np.maximum(g(RH, "range") - 12.5, 0), ("_below",)))
for k, (rows, xv, ex) in X.items():
    ih = [i for i, r in enumerate(rows) if r["src"] == "H"]; out[k]["FIT"] = C.pooled([rows[i] for i in ih], xv[ih], "FIT", ex)[0]
json.dump(dict(outcome_info=info, tests=out), open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
for k, t in out.items():
    m = t["main"]; print(k, t["verdict"], "pred", t["prediction"], "beta %.4f se %.4f p %.4f n %d" % (m["beta"], m["se"], m["p"], m["n"]), "halves", [round(h["beta"], 4) for h in t["halves"]], {s: round(v["beta"], 4) for s, v in t["by_source"].items()}, "FIT %.3f" % t["FIT"]["beta"])
