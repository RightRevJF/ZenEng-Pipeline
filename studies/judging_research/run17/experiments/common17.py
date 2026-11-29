"""Run 17 shared code (chair.md): run 16's pooled song table plus this pass's geo17 family (gr_recip, gr_cyc, sp_beta) and the peak
score O1 (peak17); the run 17 splits; the pooled model with extra controls (run 16's); the verdict rule of chair.md; the guarded
outcome join (run 15's, which refuses unless every listed file is committed, unmodified and pushed).
K (chair.md): the counted tests are rename17 and peak17 plus every search17 pick whose power is at least 0.2 at .05/5; K is written
into search17/selected.json by the discovery step, before any held-out or all-song test is read.
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run16", "experiments")))
import common16 as C16
C15 = C16.C15; C5 = C16.C5; md5i = C16.md5i; zsrc = C16.zsrc; n_within = C16.n_within; cond_logit = C16.cond_logit; power = C16.power
NEW = ["gr_recip", "gr_cyc", "sp_beta"]
UNIV17 = C16.UNIV16 + NEW
GEO17 = "/home/claude/dl/run17/geo17.json"; PK_H = "/home/claude/dl/run17/peak17_hook.json"; PK_L = "/home/claude/dl/run17/peak17_lakh.json"
SELECTED = os.path.join(HERE, "search17", "selected.json")

def K_alpha():
    s = json.load(open(SELECTED)); return int(s["K"]), 0.05 / int(s["K"])

def tables():
    R = C16.tables(); G = json.load(open(GEO17)); H = json.load(open(f"{C15.DL}/hook15.json"))["within44"]
    PH = json.load(open(PK_H)) if os.path.exists(PK_H) else {}; PL = json.load(open(PK_L)) if os.path.exists(PK_L) else {}
    byv = collections.defaultdict(list); byo = collections.defaultdict(list)
    for k, v in H.items():
        g = G["hook"].get(k)
        if g is not None: byv[v["vid"]].append(dict(n=v["n"], g=g, k=k))
    for k, v in PH.items():
        h = H.get(k)
        if h is not None and v.get("O1") is not None and np.isfinite(v["O1"]): byo[h["vid"]].append(v["O1"])
    for r in R:
        r["h17"] = int(md5i(r["artist"] + "run17") % 3 == 0); r["half17"] = md5i(r["artist"] + "run17b") % 2
        if r["src"] == "H":
            cs = byv.get(r["vid"], []); w = np.array([c["n"] for c in cs], float)
            for n in NEW:
                v = np.array([c["g"].get(n, np.nan) for c in cs], float); ok = np.isfinite(v)
                r[n] = float(np.average(v[ok], weights=w[ok])) if ok.any() else np.nan
            if r["_c12"] is not None and len(cs) >= 2:
                a, b = dict(r["_c12"][0]), dict(r["_c12"][1]); a.update(cs[0]["g"]); b.update(cs[1]["g"]); r["_c12"] = (a, b)
            o = byo.get(r["vid"]); r["O1"] = float(np.mean(o)) if o else np.nan
        else:
            g = G["lakh"].get(r["key"], {})
            for n in NEW: r[n] = float(g[n]) if g.get(n) is not None and np.isfinite(g[n]) else np.nan
            o = PL.get(r["key"]); r["O1"] = float(o["O1"]) if o and o.get("O1") is not None and np.isfinite(o["O1"]) else np.nan
    return R

pooled = C16.pooled

def full_test(rows, x, pred, counted, alpha, yk="y", extra=()):
    """main fit, halves (half17), conditional logit (blocks a pass only where it converges with the wrong sign), by source, verdict."""
    x = np.asarray(x, float); m, Rk, X = pooled(rows, x, yk, extra); hv = []
    for h in (0, 1):
        idx = [i for i, r in enumerate(rows) if r["half17"] == h]; hv.append(pooled([rows[i] for i in idx], x[idx], yk, extra)[0])
    cl = cond_logit(Rk, X, yk) if yk == "y" else dict(skipped="not binary")
    by = {}
    for s in ("H", "L"):
        idx = [i for i, r in enumerate(rows) if r["src"] == s]
        if idx: by[s] = pooled([rows[i] for i in idx], x[idx], yk, extra)[0]
    lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]; sg = np.sign(pred)
    cl_ok = not (cl.get("converged") and np.sign(cl.get("beta", 0)) != sg)
    passed = counted and m["p"] < alpha and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in hv) and cl_ok
    inside = lo <= pred <= hi
    v = "passed (a lead on seen songs)" if passed else ("killed" if counted and not inside else ("unsettled" if counted else ("estimate (would be killed)" if not inside else "estimate")))
    return dict(prediction=pred, counted=counted, alpha=alpha, main=m, range=[lo, hi], halves=hv, cond_logit=cl, by_source=by, verdict=v,
                strict_run16_convention=dict(alpha=0.05 / 7, would_pass=bool(passed and m["p"] < 0.05 / 7)))

def load_outcomes(rows, folder, files):
    return C16.load_outcomes(rows, folder, list(files) + [os.path.join(HERE, "common17.py")])
