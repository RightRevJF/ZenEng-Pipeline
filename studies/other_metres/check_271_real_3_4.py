"""PREDICTION_271_3_4.md: the derived judge's four quantities on real 3/4 songs.  python3 studies/other_metres/check_271_real_3_4.py -> CHECK_271_real_3_4.json"""
import os, sys, json, gzip, collections
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "words")]
import derived_judge as DJ, check_271_real as C6, hooktheory_tables as HT
Q = ("J2", "J3", "J4", "J5")
def summ(rows):
    o = dict(tunes=len(rows))
    for k in Q:
        v = [r[k]["inside"] for r in rows if r[k]["inside"] is not None]; o[k] = dict(read=len(v), inside_in_100=round(100 * float(np.mean(v)), 1) if v else None, holds=bool(v and np.mean(v) >= 0.75))
    o["range_quartiles"] = [float(x) for x in np.percentile([r["J2"]["range"] for r in rows], [10, 25, 50, 75])]; o["notes_median"] = float(np.median([r["J4"]["notes"] for r in rows]))
    return o
if __name__ == "__main__":
    import count_pdmx_sung as CP, pdmx_words as PW
    d = PW.selection(); jobs = [(c, True, l, os.path.join(PW.D, "x", p.lstrip("./"))) for c, l, p in zip(d.cat, d.license, d.mxl) if os.path.exists(os.path.join(PW.D, "x", p.lstrip("./")))]
    with Pool(4) as pool: rows = pool.map(CP.one, jobs, chunksize=40)
    paths = [j[3] for j, r in zip(jobs, rows) if r and r["eng"] and r["metre"] == "3/4"]
    with Pool(4) as pool: T = [t for t in pool.map(C6.pdmx_one, paths, chunksize=10) if t and len(t) >= 16]
    RR = {"PDMX 3/4, English, public domain or CC0": [DJ.read([t], "3/4") for t in T]}
    D = json.load(gzip.open(HT.SRC)); songs = collections.defaultdict(list)
    for k, x in D.items():
        m = x["annotations"]["meters"]
        if len(m) != 1 or (m[0]["beats_per_bar"], m[0]["beat_unit"]) != (3, 4) or "MELODY" not in x["tags"] or HT.left_out(x["hooktheory"]): continue
        ns = HT.clip_notes(x, 12)
        if ns: songs[(x["hooktheory"]["artist"], x["hooktheory"]["song"])].append(ns)
    H = []
    for v in songs.values():
        t = []; off = 0
        for ns in v:
            t += [((off + n[0]) // 36, ((off + n[0]) % 36) / 12.0, n[2]) for n in ns]; off += (max(n[0] + n[1] for n in ns) // 36 + 1) * 36
        if len(t) >= 16: H.append(DJ.read([t], "3/4"))
    RR["Hooktheory 3/4 clips, by song"] = H
    out = {nm: summ(r) for nm, r in RR.items()}
    for k in Q: out[k + " holds in both sources"] = bool(all(out[nm][k]["holds"] for nm in RR))
    left = [k for k in Q if out[k + " holds in both sources"] or (k == "J2" and out["PDMX 3/4, English, public domain or CC0"]["J2"]["holds"])]; out["quantities left in the judge (J2 kept if it holds on PDMX's whole tunes, as the rule file says)"] = left
    out["passing every quantity left, in 100"] = {nm: round(100 * float(np.mean([all(r[k]["inside"] for k in left if r[k]["inside"] is not None) for r in rows])), 1) for nm, rows in RR.items()}
    json.dump(out, open(os.path.join(HERE, "CHECK_271_real_3_4.json"), "w"), indent=1); print(json.dumps(out, indent=1))
