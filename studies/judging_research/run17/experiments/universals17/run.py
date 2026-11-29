"""universals17 (PREDICTION.md, notes only, no outcome): the Listener's laws 3 and 1 (round 2 forms) and law 2 as a reading, on hit
melodies (Hooktheory within-artist songs, notes17.json), Lakh skylines (replication, no vote) and the engine (run 17 builds 150-299)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open("/home/claude/dl/run17/notes17.json"))

def H(xs):
    c = np.array(list(collections.Counter(xs).values()), float); q = c / c.sum(); return float(-(q * np.log2(q)).sum())

def law3_row(ns, bs):
    if bs is None or not (0.4 <= bs <= 0.9) or len(ns) < 60: return None
    ns = ns[:60]; span = (ns[59][0] - ns[0][0]) * bs
    if span <= 0: return None
    sym = [(int(p) % 12, int(round(d * 12))) for _, d, p in ns]
    b, b1, b2 = H(sym), H(sym[:30]), H(sym[30:])
    if min(b, b1, b2) <= 0: return None
    return dict(lrate=float(np.log(59 / span)), lbits=float(np.log(b)), l1=float(np.log(b1)), l2=float(np.log(b2)))

def law3(rows):
    rows = [r for r in rows if r]
    if len(rows) < 30: return dict(n=len(rows))
    x = np.array([r["lbits"] for r in rows]); y = np.array([r["lrate"] for r in rows])
    b = float(np.polyfit(x, y, 1)[0]); rh = float(np.corrcoef([r["l1"] for r in rows], [r["l2"] for r in rows])[0, 1])
    rel = 2 * rh / (1 + rh) if rh > 0 else np.nan
    return dict(n=len(rows), slope_raw=b, half_r=rh, reliability=rel, slope_corrected=float(b / rel) if rel and np.isfinite(rel) else np.nan)

def law1_row(ns):
    p = np.array([q for _, _, q in ns[:60]], float)
    if len(p) < 30 or p.max() == p.min(): return None
    x = p - p.mean(); g0 = (x * x).mean(); r1 = (x[1:] * x[:-1]).sum() / len(x) / g0; r2 = (x[2:] * x[:-2]).sum() / len(x) / g0
    return float(r2 - r1 ** 2)

def law2_song(ns, cuts, bs):
    cut = set(cuts or []); ph = []; cur = []
    for i, n in enumerate(ns):
        if i in cut and cur: ph.append(cur); cur = []
        cur.append(n)
        if i + 1 < len(ns) and ns[i + 1][0] - (n[0] + n[1]) >= 0.5: ph.append(cur); cur = []
    if cur: ph.append(cur)
    rs = []
    for q in ph:
        if len(q) < 4: continue
        m = np.median([d for _, d, _ in q[:-1]])
        if m > 0: rs.append(q[-1][1] / m)
    if len(rs) < 3: return None
    return dict(ratio=float(np.median(rs)), share21=float(np.mean([(1.41 <= r <= 2.45) for r in rs])), bs=bs)

def law2(rows):
    rows = [r for r in rows if r]
    if not rows: return dict(n=0)
    out = dict(n=len(rows), median_ratio=float(np.median([r["ratio"] for r in rows])), median_share_in_2to1=float(np.median([r["share21"] for r in rows])),
               mean_share_in_2to1=float(np.mean([r["share21"] for r in rows])))
    t = [r for r in rows if r["bs"] and 0.3 <= r["bs"] <= 1.2 and r["ratio"] > 0]
    if len(t) > 30: out["tempo_slope"] = float(np.polyfit(np.log([r["bs"] for r in t]), np.log([r["ratio"] for r in t]), 1)[0])
    return out

def med(v):
    v = [x for x in v if x is not None and np.isfinite(x)]; return dict(n=len(v), median=float(np.median(v)) if v else None)

res = {}
hk = D["hook"].values(); lk = D["lakh"].values()
eng = [(b, e["beat_sec"]) for e in D["engine"].values() for b in e["builds"]]
res["law3"] = dict(hook=law3([law3_row(s["notes"], s["beat_sec"]) for s in hk]), lakh=law3([law3_row(s["notes"], s["beat_sec"]) for s in lk]),
                   engine=law3([law3_row(sorted(b), bs) for b, bs in eng]))
res["law1"] = dict(hook=med([law1_row(s["notes"]) for s in hk]), lakh=med([law1_row(s["notes"]) for s in lk]), engine=med([law1_row(sorted(b)) for b, _ in eng]))
res["law2_reading"] = dict(hook=law2([law2_song(s["notes"], s["cuts"], s["beat_sec"]) for s in hk]), engine=law2([law2_song(sorted(b), [], bs) for b, bs in eng]))
L3 = res["law3"]["hook"]["slope_corrected"]; L1 = res["law1"]["hook"]["median"]
res["verdicts"] = dict(law3=("held" if -1.3 <= L3 <= -0.7 else "killed"), law3_engine_misses=bool(not (-1.3 <= res["law3"]["engine"].get("slope_corrected", np.nan) <= -0.7)),
                       law1=("held" if -0.05 <= L1 <= 0.05 else "killed"))
json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
