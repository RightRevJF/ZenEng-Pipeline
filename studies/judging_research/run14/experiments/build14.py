"""Notes side only. (1) features14 for every within-artist 4/4 Hooktheory clip (the search); (2) every 3/4 and 6/8 Hooktheory clip
(the engine comparison in threes). -> /home/claude/dl/run14/hook14.json"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
import common11 as C11, features14 as F
R = C11.rows(verbose=False); RAW = C11.C5.raw_clips(); out = dict(within44={}, threes={}, sixes={})
for r in R:
    for c in r["clips"]:
        a = RAW.get(c["k"]); h = F.from_hooktheory(a, 4) if a else None
        if h is None: continue
        f = F.all_features(*h, bpb=4)
        if f: out["within44"][c["k"]] = dict(vid=r["vid"], artist=r["artist"], n=len(F.F13.window(h[0])), f=f)
for k, a in RAW.items():
    for bpb, key in ((3, "threes"), (6, "sixes")):
        h = F.from_hooktheory(a, bpb)
        if h is None: continue
        f = F.all_features(*h, bpb=bpb)
        if f: out[key][k] = dict(f=f)
json.dump(out, open("/home/claude/dl/run14/hook14.json", "w")); print({k: len(v) for k, v in out.items()})
