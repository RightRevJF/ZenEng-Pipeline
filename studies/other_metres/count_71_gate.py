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
    d, parts = decomp(J, E.readings(made)); o["pick, whole song"] = dict(distance=round(d, 3), by_reading=parts); top = sorted(parts.items(), key=lambda kv: -kv[1]["share_of_squared_distance"])[:2]; o["two readings carrying most"] = {k: v["share_of_squared_distance"] for k, v in top}; o["their share together"] = round(sum(v["share_of_squared_distance"] for _, v in top), 3)
    secs = []; bysec = {}
    for n in made:
        if n["sec"] not in secs: secs.append(n["sec"])
    for sc in secs:
        ns = [n for n in made if n["sec"] == sc]
        try: d, parts = decomp(J, E.readings(ns)); bysec[sc] = dict(distance=round(d, 3), bars=len(set(n["on"] // E.BAR for n in ns)), figure_again=parts["bars on a figure already sung"]["value"], rhythm_again=parts["bars on a rhythm already sung"]["value"], inside=bool(d <= J.gate))
        except Exception as e: bysec[sc] = "could not be read: %r" % (e,)
    ok = [v["distance"] for v in bysec.values() if isinstance(v, dict)]; o["pick, one section at a time"] = bysec; o["by section: median distance"] = round(float(np.median(ok)), 3); o["by section: inside the gate"] = "%d of %d" % (sum(x <= J.gate for x in ok), len(ok))
    first = [n for n in made if n["sec"] in secs[:2]]; d, parts = decomp(J, E.readings(first)); o["pick, first verse and first chorus only"] = dict(sections=secs[:2], distance=round(d, 3), figure_again=parts["bars on a figure already sung"]["value"], rhythm_again=parts["bars on a rhythm already sung"]["value"])
    o["sung bars in the song"] = len(set(n["on"] // E.BAR for n in made))
    out[nm] = o
X = json.load(open(os.path.join(HERE, "trial_tables", "6-8_folk_sung.rows.json"))); out["kept 6/8 folk tunes (Essen, 907)"] = dict(figure_again_quartiles=[round(float(x), 3) for x in np.percentile([r[X["names"].index("bars on a figure already sung")] for r in X["rows"]], [25, 50, 75, 90])], rhythm_again_quartiles=[round(float(x), 3) for x in np.percentile([r[X["names"].index("bars on a rhythm already sung")] for r in X["rows"]], [25, 50, 75, 90])])
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "RESULT_count_71_gate.json"), "w"), indent=1)
