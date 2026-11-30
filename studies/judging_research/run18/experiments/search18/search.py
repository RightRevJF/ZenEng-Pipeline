"""search18 (PREDICTION.md; a copy of run 17 search17 on run 18 grammar (UNIV18) and split (h18); K written into selected.json): step 'gates' (notes only), 'discover' (discovery rows only; writes selected.json), 'confirm' (held-out third;
needs selected.json pushed)."""
import os, sys, json, itertools, collections
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common18 as C
FILES = [os.path.join(HERE, "search.py"), os.path.join(EXP, "geo18.py")]
R = C.tables(); names = C.UNIV18
Z = {n: C.zsrc(R, [r[n] for r in R]) for n in names}
cands = {n: ("base", n) for n in names}
for a, b in itertools.combinations(names, 2): cands[f"{a} - {b}"] = ("diff", a, b)
def value(spec, idx=None):
    v = Z[spec[1]] if spec[0] == "base" else Z[spec[1]] - Z[spec[2]]
    return v if idx is None else v[idx]
LEDGER = json.load(open(os.path.join(EXP, "..", "..", "formulas_ledger.json")))["formulas"]
D = np.array([r["h18"] == 0 for r in R]); Hd = np.array([r["src"] == "H" for r in R]) & D; Ld = np.array([r["src"] == "L" for r in R]) & D
def rho(u, w):
    m = np.isfinite(u) & np.isfinite(w); return abs(spearmanr(u[m], w[m])[0]) if m.sum() > 50 else 0.0
def clipval(spec, fl):
    g = lambda n: np.array([f.get(n, np.nan) for f in fl], float)
    return g(spec[1]) if spec[0] == "base" else (g(spec[1]) - np.nanmean(g(spec[1]))) / np.nanstd(g(spec[1])) - (g(spec[2]) - np.nanmean(g(spec[2]))) / np.nanstd(g(spec[2]))
def ledger_value(f):
    s = f["spec"]
    if any(x not in Z for x in s[1:]): return None
    a = Z[s[1]]
    if s[0] == "base": return a
    return a - Z[s[2]] if s[0] == "diff" else a * Z[s[2]]
def gates():
    refH = {k: np.array([np.nan if r[k] is None else r[k] for r in R], float) for k in ("REP", "ch_rep", "ln_notes")}
    P = [i for i in np.where(Hd)[0] if R[i]["_c12"]]; led = [(f["name"], ledger_value(f)) for f in LEDGER]; led = [(n, v) for n, v in led if v is not None]
    g = {}; stops = collections.Counter(); lednames = {f["name"] for f in LEDGER}
    for k, spec in cands.items():
        if k in lednames: stops["in ledger"] += 1; continue
        v = value(spec)
        if np.isfinite(v[D]).sum() < 2000: stops["coverage"] += 1; continue
        a = clipval(spec, [R[i]["_c12"][0] for i in P]); b = clipval(spec, [R[i]["_c12"][1] for i in P]); ok = np.isfinite(a) & np.isfinite(b)
        st = spearmanr(a[ok], b[ok])[0] if ok.sum() > 100 else np.nan
        if not (st >= 0.20): stops["stability"] += 1; continue
        ov = max([rho(v[Hd], refH[c][Hd]) for c in refH] + [rho(v[Ld], refH[c][Ld]) for c in refH])
        if ov >= 0.70: stops["renaming"] += 1; continue
        if led and max(rho(v[Hd], lv[Hd]) for _, lv in led) >= 0.90: stops["near a ledger formula"] += 1; continue
        g[k] = dict(spec=spec, stability=float(st), max_rename_rho=float(ov))
    return g, dict(stops)
if __name__ == "__main__":
    step = sys.argv[1]; g, stops = gates(); print(len(cands), "candidates;", len(g), "gated;", stops, flush=True)
    if step == "gates": sys.exit(0)
    if step == "discover":
        idx = np.where(D)[0]; RD = [R[i] for i in idx]; info = C.load_outcomes(RD, HERE, FILES); res = []
        for k, gg in g.items():
            m, _, _ = C.pooled(RD, value(gg["spec"], idx), "y"); res.append((m["p"], k, m))
        res.sort(key=lambda t: t[0]); sel = []
        for p, k, m in res:
            x = value(g[k]["spec"], idx)
            if any(rho(x, s["_x"]) >= 0.70 for s in sel): continue
            sel.append(dict(name=k, spec=g[k]["spec"], discovery=m, stability=g[k]["stability"], _x=x))
            if len(sel) == 3: break
        NEWF = set(C.NEW)
        top = [dict(name=k, beta=m["beta"], p=m["p"], uses_new=any(x in NEWF for x in g[k]["spec"][1:])) for p, k, m in res[:25]]
        plain = sorted([(m["p"], k, m["beta"]) for p, k, m in res if g[k]["spec"][0] == "base"])[:12]
        nh_list = []
        for sx in sel:
            xh = value(sx["spec"], np.where(~D)[0]); nh = C.n_within([R[i] for i in np.where(~D)[0]], xh); nh_list.append((nh, C.power(0.5 * sx["discovery"]["beta"], nh, 0.05 / 5)[0]))
        counted = [pw >= 0.2 for _, pw in nh_list]; Kf = 2 + sum(counted)
        for sx, (nh, pw), c in zip(sel, nh_list, counted): sx.update(n_held_within=nh, power_at_05_over_5=pw, counted=bool(c))
        out = dict(K=Kf, alpha=0.05 / Kf, K_rule="2 (ease18, room18) + picks with power >= 0.2 at .05/5 (chair.md)", outcome_info=info, gated=len(g), stops=stops, tested=len(res), discovery_rows=int(D.sum()), selected=[{a: b for a, b in s.items() if a != "_x"} for s in sel],
                   top25=top, top25_using_new_operators=sum(t["uses_new"] for t in top), p_under_001=int(sum(p < 0.001 for p, _, _ in res)), expected_under_001=round(0.001 * len(res), 2),
                   p_under_01=int(sum(p < 0.01 for p, _, _ in res)), expected_under_01=round(0.01 * len(res), 1), top12_plain_features=[dict(name=k, p=p, beta=b) for p, k, b in plain])
        json.dump(out, open(os.path.join(HERE, "selected.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
    if step == "confirm":
        S = json.load(open(os.path.join(HERE, "selected.json"))); idx = np.where(~D)[0]; RH = [R[i] for i in idx]
        info = C.load_outcomes(RH, HERE, FILES + [os.path.join(HERE, "selected.json")]); K, ALPHA = S["K"], S["alpha"]; out = dict(outcome_info=info, K=K, alpha=ALPHA, tests=[])
        for s in S["selected"]:
            x = value(tuple(s["spec"]), idx); pred = 0.5 * s["discovery"]["beta"]; nh = C.n_within(RH, x); pw, se_a = C.power(pred, nh, ALPHA)
            t = C.full_test(RH, x, pred, bool(s["counted"]) and pw >= 0.2, ALPHA); t.update(name=s["name"], power=pw, se_assumed=se_a, n_held_within=nh)
            t["FIT_reading"] = C.pooled([r for r in RH if r["src"] == "H"], x[[i for i, r in enumerate(RH) if r["src"] == "H"]], "FIT")[0]
            out["tests"].append(t)
        json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
        for t in out["tests"]: print(t["name"], t["verdict"], round(t["prediction"], 4), "power", round(t["power"], 2), {k: round(v, 4) for k, v in t["main"].items()}, [round(h["beta"], 3) for h in t["halves"]], t["cond_logit"], "FIT", round(t["FIT_reading"]["beta"], 3))
