"""Run 18 shared code (chair.md): run 17's pooled song table (common17.tables(): Hooktheory 4/4 within-artist songs + Lakh skylines,
with geo15/16/17 and O1) plus this pass's geo18 family (nm_near, nm_near4, R1, LOCK, nz_abs_int, leap7) and EaseL3; the run 18 splits
(h18: md5(artist + "run18") mod 3 == 0 is the held-out third; half18: md5(artist + "run18b") mod 2); the verdict rule of chair.md; the
guarded outcome join (run 15's, which refuses unless every listed file is committed, unmodified and pushed).
K (chair.md): the counted tests are ease18 and room18 (power about 0.5 each at .05/2) plus any search18 pick with power >= 0.2 at .05/5,
written into search18/selected.json before the held-out third is read. confirm18 (run 17's pick 2) has power 0.17 at .05/2: an estimate.
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run17", "experiments")))
import common17 as C17
C16 = C17.C16; C15 = C17.C15; C5 = C17.C5; md5i = C17.md5i; zsrc = C17.zsrc; n_within = C17.n_within; cond_logit = C17.cond_logit; power = C17.power
pooled = C17.pooled
NEW = ["nm_near", "nm_near4", "R1", "LOCK", "nz_abs_int", "leap7"]
UNIV18 = C17.UNIV17 + NEW
GEO18 = "/home/claude/dl/run18/geo18.json"
SELECTED = os.path.join(HERE, "search18", "selected.json")

def K_alpha():
    s = json.load(open(SELECTED)); return int(s["K"]), 0.05 / int(s["K"])

def tables():
    R = C17.tables(); G = json.load(open(GEO18)); H = json.load(open(f"{C15.DL}/hook15.json"))["within44"]
    byv = collections.defaultdict(list)
    for k, v in H.items():
        g = G["hook"].get(k)
        if g is not None: byv[v["vid"]].append(dict(n=v["n"], g=g))
    for r in R:
        r["h18"] = int(md5i(r["artist"] + "run18") % 3 == 0); r["half18"] = md5i(r["artist"] + "run18b") % 2
        if r["src"] == "H":
            cs = byv.get(r["vid"], []); w = np.array([c["n"] for c in cs], float)
            for n in NEW:
                v = np.array([c["g"].get(n, np.nan) for c in cs], float); ok = np.isfinite(v)
                r[n] = float(np.average(v[ok], weights=w[ok])) if ok.any() else np.nan
            if r["_c12"] is not None and len(cs) >= 2:
                a, b = dict(r["_c12"][0]), dict(r["_c12"][1]); a.update(cs[0]["g"]); b.update(cs[1]["g"]); r["_c12"] = (a, b)
        else:
            g = G["lakh"].get(r["key"], {})
            for n in NEW: r[n] = float(g[n]) if g.get(n) is not None and np.isfinite(g[n]) else np.nan
    # EaseL3 (the Skeptic's sharp test; Hooktheory only): -z(nz_abs_int) - z(leap7) - z(phrase_range), z over Hooktheory rows
    iH = [i for i, r in enumerate(R) if r["src"] == "H"]
    def zH(n):
        v = np.array([R[i][n] for i in iH], float); ok = np.isfinite(v); out = np.full(len(v), np.nan); out[ok] = (v[ok] - v[ok].mean()) / v[ok].std(); return out
    e = -zH("nz_abs_int") - zH("leap7") - zH("phrase_range")
    for j, i in enumerate(iH): R[i]["EaseL3"] = float(e[j])
    for r in R:
        if r["src"] == "L": r["EaseL3"] = np.nan
    return R

def full_test(rows, x, pred, counted, alpha, yk="y", extra=()):
    """main fit, halves (half18), conditional logit (blocks a pass only where it converges with the wrong sign), by source, verdict."""
    x = np.asarray(x, float); m, Rk, X = pooled(rows, x, yk, extra); hv = []
    for h in (0, 1):
        idx = [i for i, r in enumerate(rows) if r["half18"] == h]; hv.append(pooled([rows[i] for i in idx], x[idx], yk, extra)[0])
    cl = cond_logit(Rk, X, yk) if yk == "y" else dict(skipped="not binary")
    by = {}
    for s in ("H", "L"):
        idx = [i for i, r in enumerate(rows) if r["src"] == s]
        if idx and np.isfinite(x[idx]).sum() > 100: by[s] = pooled([rows[i] for i in idx], x[idx], yk, extra)[0]
    lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]; sg = np.sign(pred)
    cl_ok = not (cl.get("converged") and np.sign(cl.get("beta", 0)) != sg)
    passed = counted and m["p"] < alpha and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in hv) and cl_ok
    inside = lo <= pred <= hi
    v = "passed (a lead on seen songs)" if passed else ("killed" if counted and not inside else ("unsettled" if counted else ("estimate (would be killed)" if not inside else "estimate")))
    return dict(prediction=pred, counted=counted, alpha=alpha, main=m, range=[lo, hi], halves=hv, cond_logit=cl, by_source=by, verdict=v)

def load_outcomes(rows, folder, files):
    return C17.load_outcomes(rows, folder, list(files) + [os.path.join(HERE, "common18.py"), os.path.join(HERE, "geo18.py"), os.path.join(HERE, "nm18.py"), os.path.join(HERE, "peak18.py")])
