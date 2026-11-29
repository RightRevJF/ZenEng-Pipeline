"""peak17 notes-side checks (PREDICTION.md; no outcome): 1,500 real 4/4 within-artist clips against 1,500 engine sections (run 17 builds
150-299), first 60 notes, O1 and its residual after joint_rep4, note count and I1 (peak16's self-cloze), from build.py engine."""
import os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open("/home/claude/dl/run17/peak17_engine.json")); E = D["engine"]; Rr = D["real"]
med = lambda rows, k: float(np.nanmedian([r[k] for r in rows]))
gap = 100 * (med(Rr, "O1") - med(E, "O1"))
allr = Rr + E; X = np.array([[1.0, r["jrep4"], r["n"], r["I1"]] for r in allr]); y = np.array([r["O1"] for r in allr]); ok = np.isfinite(X).all(1) & np.isfinite(y)
b, *_ = np.linalg.lstsq(X[ok], y[ok], rcond=None); e = np.full(len(y), np.nan); e[ok] = y[ok] - X[ok] @ b; nR = len(Rr)
resid = 100 * (np.nanmedian(e[:nR]) - np.nanmedian(e[nR:]))
songs = sorted({r["song"] for r in E}); by = {s: med([r for r in E if r["song"] == s], "O1") for s in songs}
out = dict(n_real=len(Rr), n_engine=len(E), O1_real=med(Rr, "O1"), O1_engine=med(E, "O1"), gap_points=gap, residual_gap_points=resid, coef=b.tolist(),
           engine_by_song=by, songs_below_real_median=int(sum(v < med(Rr, "O1") for v in by.values())), A_real=med(Rr, "A"), A_engine=med(E, "A"),
           I1_real=med(Rr, "I1"), I1_engine=med(E, "I1"),
           verdicts=dict(gap_16_pm_5=("held" if 11 <= gap <= 21 else "killed"), residual_at_least_3=("held" if resid >= 3 else "killed")))
json.dump(out, open(os.path.join(HERE, "notes_result.json"), "w"), indent=1); print(json.dumps(out, indent=1))
