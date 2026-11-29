"""Notes only: sung notes a bar (bars that hold a sung note) in real hit sections, by beats a bar (Hooktheory clips), and Lakh 4/4 skylines.
Usage: python3 density_real.py -> density_real.json"""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run11/experiments"); sys.path.insert(0, E + "/run14/experiments")
import common11 as C11, lakh14 as L
pc = lambda v: {k: round(float(np.percentile(v, q)), 2) for k, q in (("p10", 10), ("p25", 25), ("p50", 50), ("p75", 75), ("p90", 90))} | {"n": len(v)}
def npb(ns, bpb):
    c = collections.Counter(int(o // bpb + 1e-9) for o, _, _ in ns); return float(np.mean(list(c.values()))) if c else np.nan
by = collections.defaultdict(list)
for k, a in C11.C5.raw_clips().items():
    bpb = ((a.get("meters") or [{"beats_per_bar": 4}])[0].get("beats_per_bar") or 4)
    ns = [(float(n["onset"]), 0, 0) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]]
    if len(ns) >= 8: by[bpb].append(npb(ns, bpb))
out = {f"hooktheory_{b}_beats": pc(v) for b, v in by.items() if b in (3, 4, 6)}
side = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); lv = []
for s in side[:3000]:
    t, m = s["tids"][0], s["md5s"][0]
    try: ns = L.skyline(os.path.join(L.LPD, t[2], t[3], t[4], t, m + ".npz"))
    except Exception: continue
    if len(ns) >= 32: lv.append(npb(ns, 4))
out["lakh_4_beats_first3000"] = pc(lv)
json.dump(out, open(os.path.join(HERE, "density_real.json"), "w"), indent=1); print(json.dumps(out))
