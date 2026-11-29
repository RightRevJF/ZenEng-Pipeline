"""Run 16 shared code (chair.md): run 15's pooled song table plus this pass's geo16 family, the chant score and its controls; the run 16
splits; the pooled model with optional extra controls; the verdict rule of chair.md; the guarded outcome join (run 15's, which refuses
unless the listed files are committed, unmodified and pushed).
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run15", "experiments")))
import common15 as C15
C5 = C15.C5; C12 = C15.C12; md5i = C15.md5i; zsrc = C15.zsrc; power = C15.power; n_within = C15.n_within; cond_logit = C15.cond_logit
NEW = ["z12_1", "z12_2", "z12_3", "z12_4", "z12_5", "z12_6", "fz_drift5", "ph_jitter", "rp_ioi_same", "rp_end_long", "rp_exit_step"]
UNIV16 = C15.UNIV + NEW
K = 7; ALPHA = 0.05 / K
GEO16 = "/home/claude/dl/run16/geo16.json"

def tables():
    R = C15.tables(); G = json.load(open(GEO16)); H = json.load(open(f"{C15.DL}/hook15.json"))["within44"]; LK = json.load(open(f"{C15.DL}/lakh15.json"))["songs"]
    byv = collections.defaultdict(list)
    for k, v in H.items():
        g = G["hook"].get(k)
        if g is not None: byv[v["vid"]].append(dict(n=v["n"], g=g, bs=v.get("beat_sec")))
    for r in R:
        r["h16"] = int(md5i(r["artist"] + "run16") % 3 == 0); r["half16"] = md5i(r["artist"] + "run16b") % 2
        if r["src"] == "H":
            cs = byv.get(r["vid"], []); w = np.array([c["n"] for c in cs], float)
            for n in NEW + ["chant", "npb"]:
                v = np.array([c["g"].get(n, np.nan) for c in cs], float); ok = np.isfinite(v)
                r[n] = float(np.average(v[ok], weights=w[ok])) if ok.any() else np.nan
            bs = [c["bs"] for c in cs if c["bs"] is not None and np.isfinite(c["bs"])]; r["beat_sec"] = float(np.median(bs)) if bs else np.nan
            if r["_c12"] is not None and len(cs) >= 2:
                a, b = dict(r["_c12"][0]), dict(r["_c12"][1]); a.update(cs[0]["g"]); b.update(cs[1]["g"]); r["_c12"] = (a, b)
        else:
            g = G["lakh"].get(r["key"], {})
            for n in NEW + ["chant", "npb"]: r[n] = float(g.get(n, np.nan)) if g.get(n) is not None else np.nan
            s = LK.get(r["key"], {}); r["beat_sec"] = float(s["beat_sec"]) if s.get("beat_sec") else np.nan
    return R

def pooled(rows, x, yk="y", extra=()):
    """chair.md's model (common15.pooled) with extra controls entering as z-within-source columns (rows lacking one are dropped)."""
    x = np.asarray(x, float)
    if extra:
        E = np.column_stack([np.array([r.get(e, np.nan) for r in rows], float) for e in extra]); x = np.where(np.isfinite(E).all(1), x, np.nan)
    m, Rk, X = C15.pooled(rows, x, yk)
    if not extra: return m, Rk, X
    pos = {id(r): i for i, r in enumerate(rows)}; ix = [pos[id(r)] for r in Rk]
    Ez = np.column_stack([zsrc(Rk, E[ix, j]) for j in range(E.shape[1])])
    X2 = np.column_stack([X, Ez]); y = zsrc(Rk, [r[yk] for r in Rk]); g = [r["src"] + ":" + r["artist"] for r in Rk]
    mm = C5.lpm(X2, y, g)
    return dict(m, beta=float(mm["b"][0]), se=float(mm["se"][0]), p=float(mm["p"][0]), n=int(mm["N"]), artists=int(mm["G"]), extra=list(extra)), Rk, X2

def full_test(rows, x, pred, counted, yk="y", extra=(), need_H=False):
    """main fit, halves (half16), conditional logit (blocks a pass only where it converges with the wrong sign), verdict (chair.md)."""
    x = np.asarray(x, float); m, Rk, X = pooled(rows, x, yk, extra); hv = []
    for h in (0, 1):
        idx = [i for i, r in enumerate(rows) if r["half16"] == h]; hv.append(pooled([rows[i] for i in idx], x[idx], yk, extra)[0])
    cl = cond_logit(Rk, X, yk) if yk == "y" else dict(skipped="not binary")
    by = {}
    for s in ("H", "L"):
        idx = [i for i, r in enumerate(rows) if r["src"] == s]
        if idx: by[s] = pooled([rows[i] for i in idx], x[idx], yk, extra)[0]
    lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]; sg = np.sign(pred)
    cl_ok = not (cl.get("converged") and np.sign(cl.get("beta", 0)) != sg)
    h_ok = (not need_H) or np.sign(by.get("H", {}).get("beta", 0)) == sg
    passed = counted and m["p"] < ALPHA and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in hv) and cl_ok and h_ok
    v = "passed (a lead on seen songs)" if passed else ("killed" if not (lo <= pred <= hi) and counted else ("unsettled" if counted else ("estimate (would be killed)" if not (lo <= pred <= hi) else "estimate")))
    return dict(prediction=pred, counted=counted, main=m, range=[lo, hi], halves=hv, cond_logit=cl, by_source=by, verdict=v)

def load_outcomes(rows, folder, files):
    return C15.load_outcomes(rows, folder, list(files) + [os.path.join(HERE, "common16.py")])
