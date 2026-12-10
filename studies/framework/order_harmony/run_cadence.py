"""run_cadence.py: CADENCE_ARRIVAL on the floor (rule in PREDICTION_cadence.md)."""
import sys, os, glob, json
from scipy.stats import binom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O, run_floor as F
L = sys.argv[1].rstrip("/") + "/"; rows = []; origs = {}
for name, path, key, turns in F.songs(L):
    o = O.cadence_arrival(O.Rec(O.load(path), key, turns)); origs[name] = o
    for f in sorted(glob.glob(L + f"studies/framework/degraded/{name}/{name}__*.json.gz")):
        tag = os.path.basename(f).split("__")[1].replace(".json.gz", ""); k = tag.split("_")[0]
        if k in ("k1", "k6", "k9a", "k9b"):
            rows.append((name, tag, k, o, O.cadence_arrival(O.Rec(O.load(f), key, turns))))
r = sum(1 for x in rows if x[3] is not None and x[4] is not None and x[3] > x[4] + 1e-12)
w = sum(1 for x in rows if x[3] is not None and x[4] is not None and x[4] > x[3] + 1e-12)
n = sum(1 for x in rows if x[3] is not None and x[4] is not None); t = n - r - w
sh = r / n; pv = binom.sf(r - 1, n, 0.5)
v = "PASS" if sh >= 0.75 and pv < 0.005 else "out" if sh < 0.60 else "unsettled"
byk = {}
for x in rows: byk.setdefault(x[2], [0, 0]); byk[x[2]][0] += x[3] > x[4] + 1e-12; byk[x[2]][1] += 1
res = dict(n=n, right=r, wrong=w, tie=t, share=sh, p=pv, verdict=v, by_kind=byk, originals=origs,
           pairs=[dict(song=a, copy=b, orig=c, dam=d) for a, b, k, c, d in rows])
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "result_cadence.json"), "w"), indent=1)
print({k: v for k, v in res.items() if k != "pairs"})
