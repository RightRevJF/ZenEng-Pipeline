"""Run 15 shared code: the pooled song table (Hooktheory + Lakh, notes side), the pooled within-artist model of chair.md and the
guarded outcome join. No outcome is read except inside load_outcomes, which refuses unless every listed file is committed,
unmodified and pushed to origin/judging-research.
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, hashlib, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run12", "experiments")))
import common12 as C12
C5 = C12.C5; C11 = C12.C11
DL = "/home/claude/dl/run15"
UNIV = ["range", "pitch_sd", "int_entropy", "step_share", "leap_share", "unison_share", "mean_abs_int", "third_share", "turn_share",
        "up_minus_down_size", "leap_recovery", "dur_entropy", "n_dur", "dur_cv", "ioi_cv", "rest_share", "pitch_rep2", "pitch_rep3",
        "pitch_rep4", "rhythm_rep2", "rhythm_rep3", "rhythm_rep4", "joint_rep2", "joint_rep3", "joint_rep4", "phrase_notes", "phrase_range",
        "n_phrases", "rqa_rr", "rqa_det", "contour_rep3",
        "inf_Hpc", "inf_Hdur", "inf_Hjoint", "inf_ratio", "inf_mi", "inf_nr_p", "inf_nr_r", "inf_nr_j", "inf_nr_rmp", "inf_T", "inf_bpb",
        "walk_area", "walk_area_pd", "sym_seq", "sym_mirror", "vl_dist"]
md5i = lambda s: int(hashlib.md5(s.encode()).hexdigest(), 16)

def _split(r):
    r["held"] = int(md5i(r["artist"] + "run15") % 3 == 0); r["half15"] = md5i(r["artist"] + "run15b") % 2; r["fold"] = md5i(r["artist"] + "run15f") % 5

def tables():
    """(rows, names): one row per song with a value, src 'H' or 'L'. Hooktheory: song means over 4/4 within-artist clips (weights =
    window notes), _c12 = (clip 1, clip 2) features for the stability gate. Lakh: lakh15 song means (+ geo15)."""
    H = json.load(open(f"{DL}/hook15.json"))["within44"]; G = json.load(open(f"{DL}/geo15.json")); LK = json.load(open(f"{DL}/lakh15.json"))["songs"]
    cache = json.load(open(C12.RUN11_CACHE)); byv = collections.defaultdict(list)
    for k, v in H.items():
        f = dict(v["f"]); f.update(G["hook"].get(k, {})); byv[v["vid"]].append(dict(n=v["n"], f=f))
    rows = []
    for r in C11.rows(verbose=False):
        cs = byv.get(r["vid"])
        if not cs: continue
        w = np.array([c["n"] for c in cs], float); row = dict(src="H", vid=r["vid"], artist=r["artist"], r=r)
        for n in UNIV:
            v = np.array([c["f"].get(n, np.nan) for c in cs], float); ok = np.isfinite(v)
            row[n] = float(np.average(v[ok], weights=w[ok])) if ok.any() else np.nan
        row["_c12"] = (cs[0]["f"], cs[1]["f"]) if len(cs) >= 2 else None; cc = cache.get(r["vid"], {})
        row.update(ln_notes=cc.get("ln_notes"), REP=cc.get("REP"), ch_rep=r.get("ch_rep")); _split(row); rows.append(row)
    for r in C12.lakh_rows():
        s = LK.get(r["key"])
        if s is None: continue
        if not all(r.get(c) is not None and np.isfinite(r[c]) for c in C12.LAKH_BASE + C12.LAKH_SKEPTIC + ["ch_rep"]): continue
        row = dict(src="L", key=r["key"], artist=r["artist"], r=r, _c12=None, ch_rep=r["ch_rep"], REP=r.get("REP_L"), ln_notes=r.get("LNEV"))
        g = G["lakh"].get(r["key"], {})
        for n in UNIV: row[n] = float(s["f"][n]) if n in s["f"] and s["f"][n] is not None else float(g.get(n, np.nan))
        _split(row); rows.append(row)
    return rows

def zsrc(rows, vals):
    """z within source (H and L separately) of a value array."""
    v = np.asarray(vals, float).copy(); out = np.full(len(v), np.nan)
    for s in ("H", "L"):
        i = np.array([r["src"] == s for r in rows]); ok = i & np.isfinite(v)
        if ok.sum() > 1: out[ok] = (v[ok] - v[ok].mean()) / v[ok].std()
    return out

def pooled(rows, x, yk="y"):
    """chair.md's model: z(y) on z(x), artist FE (sources apart), each source's controls, CR1 by artist."""
    x = np.asarray(x, float)
    keep = [i for i, r in enumerate(rows) if np.isfinite(x[i]) and r.get(yk) is not None and np.isfinite(r[yk]) and (r["src"] == "L" or (r["ln_notes"] is not None and np.isfinite(r["ln_notes"]) and r["ch_rep"] is not None and np.isfinite(r["ch_rep"])))]
    cnt = collections.Counter(rows[i]["src"] + ":" + rows[i]["artist"] for i in keep); keep = [i for i in keep if cnt[rows[i]["src"] + ":" + rows[i]["artist"]] >= 2]
    Rk = [rows[i] for i in keep]; xk = x[keep]; n = len(Rk)
    zx = zsrc(Rk, xk); y = zsrc(Rk, [r[yk] for r in Rk])
    blocks = [zx[:, None]]
    iH = np.array([r["src"] == "H" for r in Rk]); iL = ~iH
    if iH.sum():
        RH = [r for r in Rk if r["src"] == "H"]; _, CH = C5.controls([r["r"] for r in RH])
        CH = np.column_stack([CH, C5.zs([r["ln_notes"] for r in RH]), C5.zs([r["ch_rep"] for r in RH])]); B = np.zeros((n, CH.shape[1])); B[iH] = CH; blocks.append(B)
    if iL.sum():
        RL = [r["r"] for r in Rk if r["src"] == "L"]; CL = C12.lakh_controls(RL); CL = np.column_stack([CL, C5.zs([r["ch_rep"] for r in RL])])
        B = np.zeros((n, CL.shape[1])); B[iL] = CL; blocks.append(B)
    X = np.column_stack(blocks); g = [r["src"] + ":" + r["artist"] for r in Rk]
    m = C5.lpm(X, y, g)
    return dict(beta=float(m["b"][0]), se=float(m["se"][0]), p=float(m["p"][0]), n=int(m["N"]), artists=int(m["G"]), n_H=int(iH.sum()), n_L=int(iL.sum())), Rk, X

def cond_logit(Rk, X, yk="y"):
    yb = (np.array([r[yk] for r in Rk], float) > 0).astype(float)
    try:
        pr, bse, pv, conv, ks, kg = C5.cond_logit(X, yb, [r["src"] + ":" + r["artist"] for r in Rk]); return dict(beta=float(pr[0]), se=float(bse[0]), converged=bool(conv))
    except Exception as e: return dict(error=str(e)[:200])

def full_test(rows, x, pred, alpha, counted, yk="y"):
    """main fit, halves (half15), conditional logit, verdict by chair.md's rule."""
    x = np.asarray(x, float); m, Rk, X = pooled(rows, x, yk); hv = []
    for h in (0, 1):
        idx = [i for i, r in enumerate(rows) if r["half15"] == h]; hv.append(pooled([rows[i] for i in idx], x[idx], yk)[0])
    cl = cond_logit(Rk, X, yk) if yk == "y" else dict(skipped="not binary")
    lo, hi = m["beta"] - 1.96 * m["se"], m["beta"] + 1.96 * m["se"]; sg = np.sign(pred)
    passed = counted and m["p"] < alpha and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in hv) and np.sign(cl.get("beta", 0)) == sg
    v = "passed (a lead on seen songs)" if passed else ("killed" if counted and not (lo <= pred <= hi) else ("unsettled" if counted else "estimate"))
    by = {}
    for s in ("H", "L"):
        idx = [i for i, r in enumerate(rows) if r["src"] == s]
        if idx: by[s] = pooled([rows[i] for i in idx], x[idx], yk)[0]
    return dict(prediction=pred, counted=counted, main=m, range=[lo, hi], halves=hv, cond_logit=cl, by_source=by, verdict=v)

def power(pred, n, alpha):
    from scipy.stats import norm
    se = 0.011 * (9588 / max(n, 1)) ** 0.5; z = norm.isf(alpha / 2)
    return float(norm.cdf(abs(pred) / se - z) + norm.cdf(-abs(pred) / se - z)), se

def n_within(rows, x):
    x = np.asarray(x, float); c = collections.Counter(r["src"] + ":" + r["artist"] for i, r in enumerate(rows) if np.isfinite(x[i]))
    return sum(1 for i, r in enumerate(rows) if np.isfinite(x[i]) and c[r["src"] + ":" + r["artist"]] >= 2)

def load_outcomes(rows, folder, files):
    """GUARDED. y = y_foreign (Hooktheory: run 04's rule via C5.load_outcomes; Lakh: run 07's table); FIT for Hooktheory rows."""
    for p in [os.path.join(folder, "PREDICTION.md"), os.path.join(HERE, "common15.py")] + list(files):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: outcome NOT joined")
    RH = [r for r in rows if r["src"] == "H"]; info = C5.load_outcomes([r["r"] for r in RH], folder)
    FJ = json.load(open(C12.FITNESS_JSON))
    for r in RH:
        r["y"] = r["r"]["y_foreign"]; f = FJ.get(r["vid"]); r["FIT"] = float(f["FIT"]) if f else np.nan
    T = {s["key"]: s for s in json.load(open(C12.LAKH_TABLE))["songs"]}
    for r in rows:
        if r["src"] != "L": continue
        o = T.get(r["key"]); r["y"] = np.nan if (o is None or o.get("y_foreign") is None) else float(o["y_foreign"]); r["FIT"] = np.nan
    info["lakh_with_y"] = int(sum(1 for r in rows if r["src"] == "L" and np.isfinite(r["y"])))
    return info
