"""search14: step 'gates' (notes only), 'discover' (split half 0 only; writes selected.json), 'confirm' (split half 1; needs selected.json pushed)."""
import os, sys, json, itertools, hashlib, collections
import numpy as np
from scipy.stats import spearmanr, norm
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run13", "experiments")))
import common13 as C
ALPHA = 0.05 / 4
H = json.load(open("/home/claude/dl/run14/hook14.json"))["within44"]; names = sorted(next(iter(H.values()))["f"])
Rr = C.C11.rows(verbose=False); cache = json.load(open(C.C12.RUN11_CACHE)); byv = collections.defaultdict(list)
for k, v in H.items(): byv[v["vid"]].append(v)
R = []
for r in Rr:
    cs = byv.get(r["vid"])
    if not cs: continue
    w = np.array([c["n"] for c in cs], float); row = dict(vid=r["vid"], artist=r["artist"], r=r)
    for n in names:
        v = np.array([c["f"][n] for c in cs], float); ok = np.isfinite(v); row[n] = float(np.average(v[ok], weights=w[ok])) if ok.any() else np.nan
    row["_c12"] = (cs[0]["f"], cs[1]["f"]) if len(cs) >= 2 else None; cc = cache.get(r["vid"], {})
    row.update(ln_notes=cc.get("ln_notes"), REP=cc.get("REP"), ch_rep=r.get("ch_rep"))
    row["split"] = int(hashlib.md5((r["artist"] + "run14").encode()).hexdigest(), 16) % 2; row["quarter"] = int(hashlib.md5((r["artist"] + "run14b").encode()).hexdigest(), 16) % 2
    R.append(row)
mu = {n: float(np.nanmean([r[n] for r in R])) for n in names}; sd = {n: float(np.nanstd([r[n] for r in R])) for n in names}
def zv(n, rows): return (np.array([r[n] for r in rows], float) - mu[n]) / sd[n]
def zd(n, d): return (np.array([d[n] for d in d_list], float))
def value(spec, rows):
    if spec[0] == "base": return zv(spec[1], rows)
    a, b = zv(spec[1], rows), zv(spec[2], rows); return a - b if spec[0] == "diff" else a * b
def value_c(spec, fl):   # on clip feature dicts
    g = lambda n: (np.array([f[n] for f in fl], float) - mu[n]) / sd[n]
    if spec[0] == "base": return g(spec[1])
    return g(spec[1]) - g(spec[2]) if spec[0] == "diff" else g(spec[1]) * g(spec[2])
cands = {n: ("base", n) for n in names}
for a, b in itertools.combinations(names, 2): cands[f"{a} - {b}"] = ("diff", a, b); cands[f"{a} * {b}"] = ("prod", a, b)
LEDGER = json.load(open(os.path.join(EXP, "..", "..", "formulas_ledger.json")))["formulas"]
D0 = [r for r in R if r["split"] == 0]; D1 = [r for r in R if r["split"] == 1]; P = [r for r in D0 if r["_c12"]]
led_vals = [value(tuple(f["spec"]), D0) for f in LEDGER]
def gates():
    ref = {k: np.array([r[k] if r[k] is not None else np.nan for r in D0], float) for k in ("REP", "ch_rep", "ln_notes")}; g = {}; stops = collections.Counter()
    for k, spec in cands.items():
        if k in {f["name"] for f in LEDGER}: stops["in ledger"] += 1; continue
        v0 = value(spec, D0)
        if np.isfinite(v0).sum() < 2000: stops["coverage"] += 1; continue
        a = value_c(spec, [r["_c12"][0] for r in P]); b = value_c(spec, [r["_c12"][1] for r in P]); ok = np.isfinite(a) & np.isfinite(b)
        st = spearmanr(a[ok], b[ok])[0] if ok.sum() > 100 else np.nan
        if not (st >= 0.20): stops["stability"] += 1; continue
        def rho(u, w): m = np.isfinite(u) & np.isfinite(w); return abs(spearmanr(u[m], w[m])[0])
        if max(rho(v0, rv) for rv in ref.values()) >= 0.70: stops["overlap"] += 1; continue
        if led_vals and max(rho(v0, lv) for lv in led_vals) >= 0.90: stops["near a ledger formula"] += 1; continue
        g[k] = dict(spec=spec, stability=float(st))
    return g, dict(stops)
if __name__ == "__main__":
    step = sys.argv[1]; g, stops = gates(); print(len(cands), "candidates;", len(g), "gated;", stops, flush=True)
    files = [os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "search.py"), os.path.join(EXP, "features14.py"), os.path.join(EXP, "build14.py")]
    if step == "discover":
        info = C.load_y(D0, files); res = []
        for k, gg in g.items(): m, _, _ = C.within(D0, value(gg["spec"], D0), "y"); res.append((m["p"], k, m))
        res.sort(key=lambda t: t[0]); sel = []
        for p, k, m in res:
            x = value(g[k]["spec"], D0)
            if any(abs(spearmanr(x[np.isfinite(x) & np.isfinite(s["_x"])], s["_x"][np.isfinite(x) & np.isfinite(s["_x"])])[0]) >= 0.70 for s in sel): continue
            sel.append(dict(name=k, spec=g[k]["spec"], discovery=m, stability=g[k]["stability"], _x=x))
            if len(sel) == 3: break
        NEWF = set(["bc1", "bc2", "bc3", "bc4", "rqa_rr", "rqa_det", "form_p1", "form_p2", "form_p4", "contour_rep3"])
        top = [dict(name=k, beta=m["beta"], p=m["p"], uses_new=any(x in NEWF for x in g[k]["spec"][1:])) for p, k, m in res[:25]]
        plain = sorted([(m["p"], k, m["beta"]) for p, k, m in res if g[k]["spec"][0] == "base"])[:10]
        out = dict(outcome_info=info, gated=len(g), stops=stops, tested=len(res), discovery_rows=len(D0), selected=[{a: b for a, b in s.items() if a != "_x"} for s in sel],
                   top25=top, top25_using_new_operators=sum(t["uses_new"] for t in top), p_under_001=int(sum(p < 0.001 for p, _, _ in res)), expected_under_001=round(0.001 * len(res), 1),
                   top10_plain_features=[dict(name=k, p=p, beta=b) for p, k, b in plain])
        json.dump(out, open(os.path.join(HERE, "selected.json"), "w"), indent=1, default=float)
        print(json.dumps({k: v for k, v in out.items()}, indent=1, default=float))
    if step == "confirm":
        S = json.load(open(os.path.join(HERE, "selected.json"))); info = C.load_y(D1, files + [os.path.join(HERE, "selected.json")])
        n1 = sum(1 for r in D1 if r["ln_notes"] is not None); se_a = 0.011 * (9588 / n1) ** 0.5; zc = norm.isf(ALPHA / 2); out = dict(outcome_info=info, tests=[])
        for s in S["selected"]:
            pred = 0.5 * s["discovery"]["beta"]; pw = float(norm.cdf(abs(pred) / se_a - zc) + norm.cdf(-abs(pred) / se_a - zc)); counted = pw >= 0.2
            spec = tuple(s["spec"]); m, Rk, X = C.within(D1, value(spec, D1), "y")
            qs = [C.within([r for r in D1 if r["quarter"] == h], value(spec, [r for r in D1 if r["quarter"] == h]), "y")[0] for h in (0, 1)]
            cl = C.cond_logit_sign(Rk, X, "y"); sg = np.sign(s["discovery"]["beta"]); lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]
            passed = counted and m["p"] < ALPHA and np.sign(m["beta"]) == sg and all(np.sign(q["beta"]) == sg for q in qs) and np.sign(cl.get("beta", 0)) == sg
            v = "passed (a lead on seen songs)" if passed else ("killed" if counted and not (lo <= pred <= hi) else ("unsettled" if counted else "estimate"))
            out["tests"].append(dict(name=s["name"], prediction=pred, power=pw, counted=counted, main=m, range=[lo, hi], quarters=qs, cond_logit=cl, verdict=v))
        json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
        for t in out["tests"]: print(t["name"], t["verdict"], round(t["prediction"], 4), round(t["power"], 2), {k: round(v, 4) for k, v in t["main"].items()}, [round(q["beta"], 3) for q in t["quarters"]], t["cond_logit"])
