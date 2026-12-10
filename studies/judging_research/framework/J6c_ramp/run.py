"""J6c (PREDICTION.md): RAMP_SECONDS (research vector 69) before chorus starts and section peaks, on CoCoPops, within song.
J6's parser, features and analysable bars are imported from ../J6_moments/run.py unchanged. The guard refuses, before any rating is read, unless
PREDICTION.md and this file are committed, unmodified and pushed. --dry puts seeded noise in place of every rating and rms.
Usage: python3 run.py [--dry]   (CoCoPops clone at /home/claude/corp/CoCoPops, outside the repository; CC BY-NC 4.0)."""
import os, sys, math, json, random, glob, collections, importlib.util
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating read")
spec = importlib.util.spec_from_file_location("j6", os.path.join(FW, "J6_moments", "run.py")); J6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(J6)
K = 4; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.25
GROUPS = ["NONE", "SHORT", "MEDIUM", "LONG"]


def zs(vals):
    xs = [v for v in vals if v is not None]
    if len(xs) < 2: return [None if v is None else 0.0 for v in vals]
    m, s = float(np.mean(xs)), float(np.std(xs))
    return [None if v is None else ((v - m) / s if s > 0 else 0.0) for v in vals]


def composite(S):
    bars = S["bars"]; nb = len(bars)
    zp = zs(S["bmax"]); zo = zs([float(x) for x in S["bons"]]); zr = zs([b["rms"] for b in bars])
    c = []
    for k in range(nb):
        t = [v for v in (zp[k], zo[k], zr[k]) if v is not None]
        c.append(float(np.mean(t)) if t else None)
    return c, zp


def ramp(c, ts, b):
    """vector 69's ramp: seconds and bars (0, 0 if none)"""
    if b < 1 or c[b] is None or c[b - 1] is None or c[b] - c[b - 1] < 0: return 0.0, 0
    rmin = b
    while rmin - 1 >= 0 and c[rmin - 1] is not None and c[rmin] >= c[rmin - 1] - 0.25: rmin -= 1
    r = next((k for k in range(rmin, b) if c[b] - c[k] >= 0.5), None)
    if r is None or ts[b] is None or ts[r] is None: return 0.0, 0
    return float(ts[b] - ts[r]), b - r


def group(sec):
    if sec <= 0: return "NONE"
    return "SHORT" if sec < 4 else ("MEDIUM" if sec <= 10 else "LONG")


def resp2(S, r):
    """mean within-song z of arousal (J6's z over analysable bars) at b and b+1"""
    bars = S["bars"]; ok = [i for i, b in enumerate(bars) if b["ok"]]
    y = np.array([np.mean(bars[i]["A"]) if r == "mean" else bars[i]["A"][r] for i in ok], float)
    s = y.std(); z = (y - y.mean()) / s if s > 0 else y * 0; zb = dict(zip(ok, z))
    return {b: float(np.mean([zb[x] for x in (b, b + 1) if x in zb])) for b in ok}


def song_events(S):
    bars = S["bars"]; info = S["info"]; nb = len(bars)
    c, zp = composite(S); ts = [b["ts"] for b in bars]
    tt = [t for t in ts if t is not None]; t0, t1 = (min(tt), max(tt)) if tt else (0, 0)
    ok = lambda b: 0 <= b < nb and bars[b]["ok"]
    fam = {"CHORUS_START": [], "PEAK": []}
    for iid, d in info.items():
        lab = S["labels"][iid] if 0 <= iid < len(S["labels"]) else ""
        if lab == "chorus" and ok(d["bars"][0]): fam["CHORUS_START"].append((d["bars"][0], lab))
    sung = [i for i in info if info[i]["sung"]]
    for b in sorted({info[i]["T"] for i in sung if info[i]["T"] is not None}):
        if ok(b):
            iid = bars[b]["inst"]; fam["PEAK"].append((b, S["labels"][iid] if iid is not None and 0 <= iid < len(S["labels"]) else ""))
    out = {}
    for f, evs in fam.items():
        rows = []
        for b, lab in evs:
            sec, nbars = ramp(c, ts, b)
            tenth = min(9, int(10 * (ts[b] - t0) / (t1 - t0))) if t1 > t0 else 0
            rows.append(dict(b=b, sec=sec, bars=nbars, grp=group(sec), pitch=zp[b] if zp[b] is not None else 0.0, tenth=float(tenth),
                             chorus=float(lab == "chorus"), verse=float(lab == "verse")))
        out[f] = rows
    return out


def fit_family(songs, f, r):
    """outcome on SHORT, MEDIUM, LONG dummies + controls, demeaned within song, CR1 by song; returns per-dummy beta, se, t, df"""
    Y, X, G = [], [], []
    for S in songs:
        R = S["R2"][r]; rs = [w for w in S["J6c"][f] if w["b"] in R]
        if not rs: continue
        a = []
        for w in rs:
            row = [R[w["b"]], float(w["grp"] == "SHORT"), float(w["grp"] == "MEDIUM"), float(w["grp"] == "LONG"), w["pitch"], w["tenth"]]
            if f == "PEAK": row += [w["chorus"], w["verse"]]
            a.append(row)
        a = np.array(a, float); a = a - a.mean(axis=0)
        for row in a: Y.append(row[0]); X.append(row[1:]); G.append(S["name"])
    Y = np.array(Y); X = np.array(X); G = np.array(G)
    keep = [j for j in range(X.shape[1]) if not np.allclose(X[:, j], 0)]
    names = ["SHORT", "MEDIUM", "LONG", "pitch", "tenth", "chorus", "verse"][:X.shape[1]]
    X = X[:, keep]; names = [names[j] for j in keep]
    XtX = X.T @ X; inv = np.linalg.pinv(XtX); beta = inv @ X.T @ Y; u = Y - X @ beta
    meat = np.zeros_like(XtX); gs = sorted(set(G))
    for g in gs:
        m = G == g; sg = X[m].T @ u[m]; meat += np.outer(sg, sg)
    n, k = X.shape; nG = len(gs)
    V = inv @ meat @ inv * (nG / (nG - 1)) * ((n - 1) / (n - k))
    out = {}
    for j, nm in enumerate(names):
        se = math.sqrt(V[j, j]) if V[j, j] > 0 else float("nan")
        out[nm] = dict(beta=float(beta[j]), se=se, t=float(beta[j] / se) if se > 0 else float("nan"), df=nG - 1)
    # LONG against MEDIUM (a reading)
    if "LONG" in names and "MEDIUM" in names:
        iL, iM = names.index("LONG"), names.index("MEDIUM"); d = beta[iL] - beta[iM]
        vd = V[iL, iL] + V[iM, iM] - 2 * V[iL, iM]; out["LONG_minus_MEDIUM"] = dict(beta=float(d), se=float(math.sqrt(vd)) if vd > 0 else float("nan"))
    out["_n"] = int(n); out["_G"] = nG
    return out


def main():
    rng = random.Random(20261210)
    songs = []; skipped = {}
    for fpath in sorted(glob.glob(os.path.join(J6.DATA, "*.varms.hum"))):
        try:
            S = J6.parse(fpath, rng); J6.words_and_stress(S); J6.features(S)
            S["R2"] = {r: resp2(S, r) for r in ("mean", 0, 1, 2, 3)}; S["J6c"] = song_events(S); songs.append(S)
        except Exception as e:
            skipped[os.path.basename(fpath)] = str(e)[:120]
    z1 = stats.norm.ppf(1 - ALPHA)
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, songs=len(songs), skipped=skipped, families={}, tests={})
    for f in ("CHORUS_START", "PEAK"):
        cnt = collections.Counter(w["grp"] for S in songs for w in S["J6c"][f])
        secs = [w["sec"] for S in songs for w in S["J6c"][f] if w["sec"] > 0]
        fits = {r: fit_family(songs, f, r) for r in ("mean", 0, 1, 2, 3)}
        fam = dict(group_counts=dict(cnt), ramped_seconds_median=float(np.median(secs)) if secs else None, n=fits["mean"]["_n"], G=fits["mean"]["_G"],
                   readings={nm: fits["mean"].get(nm) for nm in ("SHORT", "LONG_minus_MEDIUM")})
        # seconds as a number on ramped bars (a reading): outcome on seconds among ramped bars, within song, no controls
        rows = [(S["name"], S["R2"]["mean"][w["b"]], w["sec"], 0, 0) for S in songs for w in S["J6c"][f] if w["sec"] > 0 and w["b"] in S["R2"]["mean"]]
        fs = J6.fit(rows, []) if rows else None
        fam["readings"]["seconds_slope_on_ramped"] = fs
        kills = []
        for g in ("MEDIUM", "LONG"):
            by = collections.defaultdict(lambda: [0, 0])
            for S in songs:
                for w in S["J6c"][f]:
                    if w["grp"] == g: by[S["name"]][0] += 1
                    elif w["grp"] == "NONE": by[S["name"]][1] += 1
            both = {s: v for s, v in by.items() if v[0] and v[1]}
            ng, n0 = sum(v[0] for v in both.values()), sum(v[1] for v in both.values())
            pw = float(stats.norm.cdf(EFFECT / math.sqrt(DEFF * (1 / ng + 1 / n0)) - z1)) if ng and n0 else 0.0
            o = dict(family=f, group=g, n_group=ng, n_none=n0, songs_both=len(both), power=round(pw, 3), counted=pw >= 0.2)
            m = fits["mean"].get(g)
            if m and math.isfinite(m["t"]):
                p = float(stats.t.sf(m["t"], m["df"])); o.update(beta=m["beta"], se=m["se"], t=m["t"], df=m["df"], p=p)
                o["raters"] = [(fits[r].get(g) or {}).get("beta") for r in (0, 1, 2, 3)]
                same = sum(1 for x in o["raters"] if x is not None and x > 0); o["raters_same_sign"] = same
                kills.append(m["beta"] <= 0)
                if not o["counted"]: v = "reading only (power below 0.2)"
                elif m["beta"] <= 0: v = "killed"
                elif p < ALPHA and same >= 3: v = "holds (a lead)"
                else: v = "unsettled"
            else:
                v = "no estimate"; kills.append(None)
            o["verdict"] = v; res["tests"][f"{f}_{g}"] = o
            print(f, g, {k: (round(x, 4) if isinstance(x, float) else x) for k, x in o.items() if k != "raters"}, flush=True)
        fam["family_killed"] = bool(len(kills) == 2 and all(k is True for k in kills))
        res["families"][f] = fam
        print(f, fam, flush=True)
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    fm = lambda x: "-" if x is None else (("%.3f" % x) if isinstance(x, float) else str(x))
    L = ["| # | test | power | counted | group / none (songs with both) | beta (sd) | se | p | raters same sign | verdict |", "|" + "---|" * 10]
    for i, (k, o) in enumerate(res["tests"].items(), 1):
        L.append(f"| {i} | {k} | {o['power']} | {o['counted']} | {o['n_group']} / {o['n_none']} ({o['songs_both']}) | {fm(o.get('beta'))} | {fm(o.get('se'))} | {fm(o.get('p'))} | {o.get('raters_same_sign', '-')} of 4 | {o['verdict']} |")
    L.append("")
    for f, fam in res["families"].items():
        rd = fam["readings"]; sh = rd.get("SHORT") or {}; lm = rd.get("LONG_minus_MEDIUM") or {}; ss = rd.get("seconds_slope_on_ramped") or {}
        L.append(f"- {f}: groups {fam['group_counts']}; median ramp {fm(fam['ramped_seconds_median'])} s; family killed: {fam['family_killed']}; "
                 f"SHORT vs NONE {fm(sh.get('beta'))} (se {fm(sh.get('se'))}); LONG minus MEDIUM {fm(lm.get('beta'))} (se {fm(lm.get('se'))}); "
                 f"seconds slope on ramped bars {fm(ss.get('beta'))} (se {fm(ss.get('se'))})")
    L.append(f"\nSongs read: {len(songs)}; skipped: {len(skipped)}.")
    open(os.path.join(HERE, "table_dry.md" if DRY else "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
