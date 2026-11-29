"""PREDICTION_count_272.md.  python3 studies/other_metres/count_272.py NAME=RECORD ... -> RESULT_count_272.json (LUTHIER_TABLE_6_8 set as the package sets it)"""
import os, sys, json, random, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "..", "lib", "luthier")]
import metre_engine as M
out = {}
for a in sys.argv[1:]:
    nm, f = a.split("=", 1); sp = json.load(open(f))["spec"]; E = M.Engine(json.loads(json.dumps(sp))); rng = random.Random(1); liv = []; parts = collections.defaultdict(list)
    for k in range(300):
        c, err = E.build(rng)
        if err or E.gates(c): continue
        r = c.get("readings") or E.readings(c["notes"]); ch = E.charge(r); ch = ch[0] if isinstance(ch, tuple) else ch; liv.append(dict(n=k, charge=ch, ok=E.derived(c["notes"])["passes"]))
        for q, (lo, m, hi) in E.Q.items():
            if q in r and q not in M.UNCHARGED: sp_ = ((hi - lo) or M.FLOOR(m)); parts[q].append(max(0.0, lo - r[q]) / sp_ + max(0.0, r[q] - hi) / sp_)
    half = float(np.median([x["charge"] for x in liv])); lo_ = [x for x in liv if x["charge"] <= half]; hi_ = [x for x in liv if x["charge"] > half]
    pool_with = [x for x in lo_ if x["ok"]]; pool_without = [x for x in liv if x["ok"]]
    out[nm] = dict(living=len(liv), median_charge=round(half, 3), passing_the_judge_in_100=dict(least_half=round(100 * float(np.mean([x["ok"] for x in lo_])), 1), greater_half=round(100 * float(np.mean([x["ok"] for x in hi_])), 1) if hi_ else None), pool_with_the_charge_gate=len(pool_with), pool_without=len(pool_without), pick_with=min(pool_with, key=lambda x: x["n"])["n"] if pool_with else None, pick_without=min(pool_without, key=lambda x: x["n"])["n"] if pool_without else None, the_readings_that_carry_the_charge={q: round(float(np.mean(v)), 3) for q, v in sorted(parts.items(), key=lambda kv: -np.mean(kv[1]))[:6]})
    out[nm]["same_pick"] = out[nm]["pick_with"] == out[nm]["pick_without"]
json.dump(out, open(os.path.join(HERE, "RESULT_count_272.json"), "w"), indent=1); print(json.dumps(out, indent=1))
