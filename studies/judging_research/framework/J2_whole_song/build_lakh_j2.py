"""J2 notes side on Lakh (no outcome): measures_j2.all_measures on each file's LPD-5 skyline (run14's lakh14.skyline, unchanged),
song value = mean over files. Songs: run 12's notes-side list (outcome keys removed). -> /home/claude/dl/j2/lakh_j2.json"""
import os, sys, json
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(JR, "run14", "experiments")]
import measures_j2 as M, lakh14 as L
LPD = "/home/claude/dl/lpd/lpd_5/lpd_5_cleansed"; OUT = "/home/claude/dl/j2/lakh_j2.json"
def job(a):
    key, path = a
    try: ns = L.skyline(path)
    except Exception: return key, None
    if len(ns) < 24: return key, None
    return key, M.all_measures(ns, 4)
if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
    for s in S:
        for tid, md5 in zip(s["tids"], s["md5s"]):
            p = os.path.join(LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")
            if os.path.exists(p): jobs.append((s["key"], p))
    out = {}
    with Pool(2) as P:
        for i, (key, v) in enumerate(P.imap_unordered(job, jobs, chunksize=10)):
            if v: out.setdefault(key, []).append(v)
            if i % 1000 == 0: print(i, len(jobs), flush=True)
    names = list(next(iter(out.values()))[0].keys())
    res = {k: {n: float(np.nanmean([x[n] for x in v])) if any(np.isfinite(x[n]) for x in v) else None for n in names} | {"files": len(v)} for k, v in out.items()}
    json.dump(dict(songs=res), open(OUT, "w")); print(len(res), "songs of", len(S))
