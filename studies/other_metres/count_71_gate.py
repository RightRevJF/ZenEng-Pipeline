"""Reads spent songs' run records and decomposes the joint gate's distance by reading.  python3 count_71_gate.py NAME=RECORD ... (LUTHIER_TABLE_6_8 set as the package sets it)"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "..", "lib", "luthier")]
import metre_engine as M, luthier_judge7 as J7
def decomp(J, r):
    z = (np.array([float(r[n]) for n in J.names]) - J.mu) / J.sd; w = J.Si @ z; return float(np.sqrt(z @ w)), {n: dict(value=round(float(r[n]), 3), kept_mean=round(float(m), 3), z=round(float(a), 2), share_of_squared_distance=round(float(a * b / (z @ w)), 3)) for n, m, a, b in zip(J.names, J.mu, z, w)}
out = {}
for a in sys.argv[1:]:
    nm, f = a.split("=", 1); j = json.load(open(f)); sp = j["spec"]; E = M.Engine(sp); J = J7.Judge7(sp.get("table") or sp["metre"].replace("/", "-") + "_sung"); o = dict(gate=round(J.gate, 3), recorded=dict(pick=j["judge7"]["pick_distance"], old_pick=j["judge7"]["the_old_pick"]["distance"], builds_quartiles=j["judge7"]["builds_distance_quartiles"], passed=j["judge7"]["pass_the_gate"]))
    made = [dict(on=n["on"], dur=n["dur"], p=n["midi"], sec=n["sec"], line=n["line"], stress=n.get("stress")) for n in j["melody"]["notes"] if n.get("melisma") != "second"]
    for lab, ns in (("pick (the record's notes, second notes taken off)", made),):
        try: d, parts = decomp(J, E.readings(ns)); o[lab] = dict(distance=round(d, 3), by_reading=parts)
        except Exception as e: o[lab] = "could not be read: %r" % (e,)
    out[nm] = o
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "RESULT_count_71_gate.json"), "w"), indent=1)
