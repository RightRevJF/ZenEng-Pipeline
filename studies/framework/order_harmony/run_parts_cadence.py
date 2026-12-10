"""run_parts_cadence.py: PART_MOTION and CADENCE_IN on the floor (rule in PREDICTION_parts_cadence.md)."""
import sys, os, glob, json
from scipy.stats import binom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O, run_floor as F
L = sys.argv[1].rstrip("/") + "/"
SC = dict(PART_MOTION=("k8a", "k8b"), CADENCE_IN=("k1", "k6", "k9a", "k9b"))
FN = dict(PART_MOTION=O.part_motion, CADENCE_IN=O.cadence_in)
out = {}
for m in SC:
    rows = []; origs = {}
    for name, path, key, turns in F.songs(L):
        o = FN[m](O.Rec(O.load(path), key, turns)); origs[name] = o
        for f in sorted(glob.glob(L + f"studies/framework/degraded/{name}/{name}__*.json.gz")):
            tag = os.path.basename(f).split("__")[1].replace(".json.gz", ""); k = tag.split("_")[0]
            if k in SC[m]: rows.append((name, tag, k, o, FN[m](O.Rec(O.load(f), key, turns))))
    rows = [x for x in rows if x[3] is not None and x[4] is not None]
    r = sum(x[3] > x[4] + 1e-12 for x in rows); w = sum(x[4] > x[3] + 1e-12 for x in rows); n = len(rows)
    sh = r / n; pv = binom.sf(r - 1, n, 0.5)
    byk = {}
    for x in rows: byk.setdefault(x[2], [0, 0]); byk[x[2]][0] += x[3] > x[4] + 1e-12; byk[x[2]][1] += 1
    out[m] = dict(n=n, right=int(r), wrong=int(w), tie=int(n - r - w), share=sh, p=pv,
                  verdict="PASS" if sh >= 0.75 and pv < 0.005 else "out" if sh < 0.60 else "unsettled", by_kind=byk, originals=origs,
                  missed=[f"{a} {b}: {c:.3f} vs {d:.3f}" for a, b, k, c, d in rows if not c > d + 1e-12])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "result_parts_cadence.json"), "w"), indent=1)
for m, v in out.items(): print(m, json.dumps(v, indent=1, default=float))
