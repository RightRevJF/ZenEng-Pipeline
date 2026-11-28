"""universals15 (PREDICTION.md): six numeric laws and the arch, on hit melodies (Hooktheory, Lakh) with the engine beside them. No outcome."""
import os, sys, json, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import features15 as F, geo15 as G
N = json.load(open("/home/claude/dl/run15/notes15.json")); GJ = json.load(open("/home/claude/dl/run15/geo15.json"))

def H(c):
    c = np.array([v for v in collections.Counter(c).values()], float); p = c / c.sum(); return float(-(p * np.log2(p)).sum())

def phrases_sec(notes, bs, cuts=()):
    if not bs or len(notes) < 2: return []
    du = np.array([d for _, d, _ in notes]); md = du.mean(); out = []; a = 0; cuts = set(cuts)
    for i in range(len(notes)):
        last = i == len(notes) - 1
        brk = last or (i + 1 in cuts) or ((notes[i + 1][0] - (notes[i][0] + notes[i][1])) * bs >= 0.3) or (notes[i][1] >= 1.5 * md)
        if brk:
            if i - a + 1 >= 2: out.append((notes[i][0] + notes[i][1] - notes[a][0]) * bs)
            a = i + 1
    return out

def laws(notes, bs, cuts=()):
    ns = sorted([n for n in notes if n[1] > 0], key=lambda x: (x[0], x[2])); o = {}
    ph = phrases_sec(ns, bs, cuts); o["L1"] = float(np.median(ph)) if ph and bs and 0.3 <= bs <= 1.2 else np.nan
    w = ns[:60]; n = len(w)
    pc = [p % 12 for _, _, p in w]; dq = [int(round(d * 12)) for _, d, _ in w]; jt = list(zip(pc, dq))
    if n >= 60:
        o["L2"] = H(jt) * F.strip_len(jt)
        span = (w[-1][0] + w[-1][1] - w[0][0]) * bs if bs else np.nan
        o["L6"] = H(jt) * n / span if bs and span > 0 else np.nan
    else: o["L2"] = o["L6"] = np.nan
    if n >= 24:
        c = sorted(collections.Counter(dq).values(), reverse=True); o["L3"] = float(sum(c[:4]) / n >= 0.9)
        o["L4"] = H(pc); iv = np.abs(np.diff([p for _, _, p in w])); o["L5"] = float(np.mean(iv <= 3))
    else: o["L3"] = o["L4"] = o["L5"] = np.nan
    return o

def summarise(vals):
    V = {k: np.array([v[k] for v in vals], float) for k in ("L1", "L2", "L3", "L4", "L5", "L6")}; s = {}
    for k, v in V.items():
        v = v[np.isfinite(v)]; s[k] = dict(n=int(len(v)), median=float(np.median(v)) if len(v) else None, mean=float(np.mean(v)) if len(v) else None,
                                         p10=float(np.percentile(v, 10)) if len(v) else None, p90=float(np.percentile(v, 90)) if len(v) else None)
    v = V["L4"][np.isfinite(V["L4"])]; s["L4"]["share_inside"] = float(np.mean((v >= 1.7) & (v <= 2.8))) if len(v) else None
    v = V["L2"][np.isfinite(V["L2"])]; s["L2"]["share_80_144"] = float(np.mean((v >= 80) & (v <= 144))) if len(v) else None
    return s, V

def verdicts(s, tempo_gap):
    m = lambda k: s[k]["median"]
    return dict(L1=bool(4.3 <= m("L1") <= 5.3 and tempo_gap <= 1.0), L2=bool(90 <= m("L2") <= 110), L3=bool(s["L3"]["mean"] >= 0.80),
                L4=bool(s["L4"]["share_inside"] >= 0.85), L5=bool(0.657 <= m("L5") <= 0.803), L6=bool(5.4 <= m("L6") <= 6.6))

out = {}
for src in ("hook", "lakh"):
    vals = []; beats = []
    for k, v in N[src].items():
        vals.append(laws([tuple(x) for x in v["notes"]], v["beat_sec"], v.get("cuts", ()))); beats.append(v["beat_sec"] or np.nan)
    s, V = summarise(vals); b = np.array(beats, float); ok = np.isfinite(V["L1"]) & np.isfinite(b); med = np.median(b[ok])
    gap = float(abs(np.median(V["L1"][ok & (b <= med)]) - np.median(V["L1"][ok & (b > med)])))
    s["L1"]["tempo_split"] = dict(median_beat_sec=float(med), slow_median=float(np.median(V["L1"][ok & (b > med)])), fast_median=float(np.median(V["L1"][ok & (b <= med)])), gap=gap)
    s["verdicts"] = verdicts(s, gap); out[src] = s
ev = []; geo_e = []
for sng, e in N["engine"].items():
    for b in e["builds"]:
        ev.append(laws([tuple(x) for x in b], e["beat_sec"]))
        w = F.F14._with_bpb(4, F.F13.window, [tuple(x) for x in b]); g = G.geo(w) if len(w) >= 12 else None
        if g: geo_e.append(g["walk_area"])
s, V = summarise(ev); out["engine"] = s
wa = {"hook": np.array([g["walk_area"] for g in GJ["hook"].values()], float), "lakh": np.array([g["walk_area"] for g in GJ["lakh"].values()], float), "engine": np.array(geo_e, float)}
out["G1"] = {k: dict(median=float(np.nanmedian(v)), share_negative=float(np.mean(v[np.isfinite(v)] < 0)), n=int(np.isfinite(v).sum())) for k, v in wa.items()}
out["G1"]["verdict_hook"] = bool(out["G1"]["hook"]["median"] < 0 and out["G1"]["hook"]["share_negative"] >= 0.55)
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
for src in ("hook", "lakh", "engine"):
    s = out[src]; print(src, {k: (round(s[k]["median"], 3) if s[k]["median"] is not None else None, s[k]["n"]) for k in ("L1", "L2", "L4", "L5", "L6")}, "L3 share", round(s["L3"]["mean"], 3), "L4 inside", round(s["L4"]["share_inside"], 3), s.get("verdicts"), s["L1"].get("tempo_split"))
print("G1", out["G1"])
