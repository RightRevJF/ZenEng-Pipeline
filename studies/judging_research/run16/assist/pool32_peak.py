"""Notes only: run 16's self-consistency peak (peak16 I1) on the song 32 test's living pool (third reading, 749.300), the judge's pick, and
song 32's own exact lines. I1 on (a) the 15 lines song 32 has exactly (songs/p32/song32_notes.json, kind 'exact'), concatenated in song order,
and (b) each build's first 60 notes. Inputs (read with git show, kept outside the repo): the pool, the pick's record, song 32's notes.
Usage: python3 pool32_peak.py <pool.json.gz> <third_reading.song.json> <song32_notes.json> -> pool32_peak.json"""
import os, sys, json, gzip
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "experiments", "peak16"))
import peak as PK
pool = json.load(gzip.open(sys.argv[1])); rec = json.load(open(sys.argv[2])); s32 = json.load(open(sys.argv[3]))
exact = [(l["section"], l["line"] - 1) for l in s32["lines"] if l["kind"] == "exact"]; ex = set(exact)
order = {k: i for i, k in enumerate(exact)}
def lines_p(notes):
    sel = [(order[tuple(pool["lines"][i])], n[0], n[2]) for i, n in enumerate(notes) if tuple(pool["lines"][i]) in ex]
    return np.array([p for _, _, p in sorted(sel)], int)
s32p = np.array([n["midi"] for l in sorted([l for l in s32["lines"] if l["kind"] == "exact"], key=lambda l: order[(l["section"], l["line"] - 1)]) for n in sorted(l["notes"], key=lambda n: n["on"])], int)
pick_notes = [[n["on"], n["dur"], n["midi"]] for n in rec["melody"]["notes"]]
rows = []
for b in pool["pool"]:
    p15 = lines_p(b["notes"]); p60 = np.array([n[2] for n in sorted(b["notes"])[:60]], int)
    rows.append(dict(fp=b["fp"], charge=b["charge"], i1_15=PK.i1(p15)[0], i1_60=PK.i1(p60)[0], range15=int(p15.max() - p15.min()), pitches15=len(set(p15.tolist())),
                     is_pick=sorted(map(tuple, b["notes"])) == sorted(map(tuple, pick_notes))))
s32_i1 = PK.i1(s32p)[0]
a15 = np.array([r["i1_15"] for r in rows]); a60 = np.array([r["i1_60"] for r in rows]); pk = [r for r in rows if r["is_pick"]]
top = sorted(rows, key=lambda r: -r["i1_15"])[:10]
out = dict(builds=len(rows), song32_exact_lines_i1=s32_i1, song32_range=int(s32p.max() - s32p.min()), song32_pitches=len(set(s32p.tolist())),
           pool_i1_15=dict(p25=float(np.percentile(a15, 25)), p50=float(np.median(a15)), p75=float(np.percentile(a15, 75)), max=float(a15.max())),
           song32_share_of_pool_below=float(np.mean(a15 < s32_i1)), pick=pk[0] if pk else None,
           pick_share_of_pool_below=float(np.mean(a15 < pk[0]["i1_15"])) if pk else None,
           pool_i1_60=dict(p50=float(np.median(a60)), p75=float(np.percentile(a60, 75))), top10_by_i1_15=top)
json.dump(out, open(os.path.join(HERE, "pool32_peak.json"), "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "top10_by_i1_15"}, indent=1))
for r in top: print(r)
