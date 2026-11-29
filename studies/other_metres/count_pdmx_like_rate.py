"""PREDICTION_pdmx_like_rate.md.  python3 studies/other_metres/count_pdmx_like_rate.py -> RESULT_pdmx_like_rate.json"""
import os, sys, json
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "words")]
import count_pdmx_sung as CP, pdmx_words as PW
if __name__ == "__main__":
    d = PW.selection(); jobs = [(c, True, l, os.path.join(PW.D, "x", p.lstrip("./"))) for c, l, p in zip(d.cat, d.license, d.mxl) if os.path.exists(os.path.join(PW.D, "x", p.lstrip("./")))]
    with Pool(4) as pool: rows = [r for r in pool.map(CP.one, jobs, chunksize=40) if r and r["eng"] and r["metre"] in ("3/4", "4/4")]
    for r in rows: r["spb"] = r["syl_a_bar"] / (3.0 if r["metre"] == "3/4" else 4.0)
    bins = (("under 0.7", 0, 0.7), ("0.7 to under 0.9", 0.7, 0.9), ("0.9 to under 1.1", 0.9, 1.1), ("1.1 and over", 1.1, 99)); out = dict(scores=len(rows), bins={}); fac = []
    for nm, lo, hi in bins:
        a = [r["share"] for r in rows if r["metre"] == "3/4" and lo <= r["spb"] < hi]; b = [r["share"] for r in rows if r["metre"] == "4/4" and lo <= r["spb"] < hi]
        o = dict(scores_3_4=len(a), scores_4_4=len(b), median_3_4=round(float(np.median(a)), 2) if a else None, median_4_4=round(float(np.median(b)), 2) if b else None)
        o["readable"] = bool(len(a) >= 30 and len(b) >= 30 and o["median_3_4"] >= 2.0 and o["median_4_4"] >= 2.0); o["factor"] = round(o["median_3_4"] / o["median_4_4"], 3) if o["readable"] else None
        if o["readable"]: fac.append(o["factor"])
        out["bins"][nm] = o
    out["readable_bins"] = len(fac); out["median_of_the_readable_factors"] = round(float(np.median(fac)), 3) if len(fac) >= 2 else None
    out["all_scores_factor_without_binning"] = round(float(np.median([r["share"] for r in rows if r["metre"] == "3/4"])) / float(np.median([r["share"] for r in rows if r["metre"] == "4/4"])), 3)
    out["syllables_a_beat_medians"] = {m: round(float(np.median([r["spb"] for r in rows if r["metre"] == m])), 3) for m in ("3/4", "4/4")}
    json.dump(out, open(os.path.join(HERE, "RESULT_pdmx_like_rate.json"), "w"), indent=1); print(json.dumps(out, indent=1))
