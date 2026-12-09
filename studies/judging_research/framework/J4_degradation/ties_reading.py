"""J4, a reading written after the run of record (not in the rule file; no verdict changes): for each measure, over its in-scope pairs, how many
read right, how many tie and how many read the damage above the song; and the share right among the pairs that differ."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], "--dry"]                      # import the scope rules only; the guard is skipped and no record is read here
import importlib.util
spec = importlib.util.spec_from_file_location("j4", os.path.join(HERE, "run.py")); J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
r = json.load(open(os.path.join(HERE, "result.json"))); out = {}
for c, sg in J.ALL:
    rt = tie = wr = 0
    for p in r["pairs"]:
        ins = p["kind"] in J.SCOPE[c] or (c in J.VOICE_SCOPED and p["kind"] in J.KNOWN_ONLY and p["known"])
        x0, x1 = r["songs"][p["song"]]["original"][c], p["copy"][c]
        if not ins or x0 is None or x1 is None: continue
        d = sg * (x0 - x1)
        if abs(d) <= 1e-12: tie += 1
        elif d > 0: rt += 1
        else: wr += 1
    out[c] = dict(right=rt, ties=tie, wrong=wr, share_right_of_differing=round(rt / (rt + wr), 3) if rt + wr else None)
json.dump(out, open(os.path.join(HERE, "ties_reading.json"), "w"), indent=1)
for c, v in sorted(out.items(), key=lambda kv: -(kv[1]["share_right_of_differing"] or 0)): print(c, v)
