"""universals16 (PREDICTION.md): three laws on where repeats go (U1 chant, U2 figure return lag, U3a heads repeat, U3b repeats early),
on hit melodies (Hooktheory decides; Lakh beside, no vote) with the engine beside them. Notes only: no outcome is read.
Melodies: /home/claude/dl/run16/notes16.json. Every law uses the song's first 60 notes (songs with fewer are dropped).
Phrase cut as run 15's L1 (universals15/run.py): a phrase ends at a silence of 0.3 s or more, at a note at least 1.5 x the song's
mean duration (that note ends the phrase), at a clip boundary (Hooktheory 'cuts', as run 15's code), or at the window's last note;
phrases of 2+ notes. The mean duration is the song's (all its notes), as in run 15."""
import os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
N = json.load(open("/home/claude/dl/run16/notes16.json"))
WIN = 60

def prep(notes):
    return sorted([tuple(x) for x in notes if x[1] > 0], key=lambda x: (x[0], x[2]))

def chant(w):
    on = [x[0] for x in w]; p = [x[2] for x in w]; n = len(w)
    U = [on[i + 1] - on[i] for i in range(n - 1) if p[i + 1] == p[i]]
    V = [on[i + 1] - on[i] for i in range(n - 1) if p[i + 1] != p[i]]
    su = sum(math.isclose(U[k + 1], U[k], rel_tol=1e-5) for k in range(len(U) - 1))
    sv = sum(math.isclose(V[k + 1], V[k], rel_tol=1e-5) for k in range(len(V) - 1))
    a = (su + 1) / (max(len(U) - 1, 0) + 2); b = (sv + 1) / (max(len(V) - 1, 0) + 2)
    return a - b, a, b

def lags(w, bs):
    on = [x[0] for x in w]; p = [x[2] for x in w]; n = len(w); ioi = [on[i + 1] - on[i] for i in range(n - 1)]
    last = {}; out = []
    for i in range(n - 3):
        if min(ioi[i:i + 3]) <= 0: continue
        fig = (p[i + 1] - p[i], p[i + 2] - p[i + 1], p[i + 3] - p[i + 2], round(ioi[i + 1] / ioi[i], 2), round(ioi[i + 2] / ioi[i + 1], 2))
        if fig in last: out.append((on[i] - on[last[fig]]) * bs)
        last[fig] = i
    return out

def phrases(w, bs, mean_dur, cuts):
    out = []; a = 0; cuts = set(cuts)
    for i in range(len(w)):
        last = i == len(w) - 1
        brk = last or (i + 1 in cuts) or ((w[i + 1][0] - (w[i][0] + w[i][1])) * bs >= 0.3) or (w[i][1] >= 1.5 * mean_dur)
        if brk:
            if i - a + 1 >= 2: out.append(list(range(a, i + 1)))
            a = i + 1
    return out

def song(notes, bs, cuts=()):
    ns = prep(notes)
    if len(ns) < WIN or not bs or not np.isfinite(bs) or bs <= 0: return None
    w = ns[:WIN]; p = [x[2] for x in w]; md = float(np.mean([x[1] for x in ns]))
    c, a, b = chant(w); L = lags(w, bs); ph = phrases(w, bs, md, [k for k in cuts if k < WIN])
    head = tail = pairs = 0; pos = []
    for q in ph:
        if len(q) >= 4:
            pos += [k / (len(q) - 2) for k in range(len(q) - 1) if p[q[k + 1]] == p[q[k]]]
    for q1, q2 in zip(ph, ph[1:]):
        if len(q1) >= 4 and len(q2) >= 4:
            i1 = [p[q1[k + 1]] - p[q1[k]] for k in range(len(q1) - 1)]; i2 = [p[q2[k + 1]] - p[q2[k]] for k in range(len(q2) - 1)]
            pairs += 1; head += i1[:2] == i2[:2]; tail += i1[-2:] == i2[-2:]
    return dict(chant=c, rp=a, other=b, bs=bs, lag_med=float(np.median(L)) if L else np.nan, n_copies=len(L),
                within48=float(np.mean(np.array(L) <= 4.8)) if L else np.nan, n48=int(np.sum(np.array(L) <= 4.8)),
                head=head, tail=tail, pairs=pairs, pos_sum=float(sum(pos)), pos_n=len(pos), n_phr=len(ph))

def q(v):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    return dict(n=int(len(v)), median=float(np.median(v)), mean=float(np.mean(v)), p25=float(np.percentile(v, 25)), p75=float(np.percentile(v, 75))) if len(v) else dict(n=0)

def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(x)
    X = np.c_[np.ones(n), x]; beta, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ beta
    s2 = r @ r / (n - 2); se = math.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
    from scipy import stats
    t = stats.t.ppf(0.975, n - 2)
    return dict(n=n, slope=float(beta[1]), se=float(se), lo=float(beta[1] - t * se), hi=float(beta[1] + t * se))

def summarise(S):
    o = {"n_songs": len(S)}
    o["U1"] = dict(chant=q([s["chant"] for s in S]), rp_ioi_same=q([s["rp"] for s in S]), other_even=q([s["other"] for s in S]))
    lm = np.array([s["lag_med"] for s in S]); bs = np.array([s["bs"] for s in S]); ok = np.isfinite(lm) & (lm > 0)
    u2 = dict(lag_median_s=q(lm[ok]), songs_without_copy=int((~ok).sum()), within48_song=q([s["within48"] for s in S]),
              within48_pooled=float(sum(s["n48"] for s in S) / max(1, sum(s["n_copies"] for s in S))), beat_sec=q(bs))
    x = np.log(bs[ok]); y = np.log(lm[ok])
    if ok.sum() > 3:
        med = float(np.median(bs[ok])); fast = bs[ok] <= med; slow = ~fast
        u2["split_beat_sec"] = med; u2["slope_all"] = ols(x, y)
        u2["slope_fast"] = ols(x[fast], y[fast]) if fast.sum() > 3 and np.ptp(x[fast]) > 0 else None
        u2["slope_slow"] = ols(x[slow], y[slow]) if slow.sum() > 3 and np.ptp(x[slow]) > 0 else None
    o["U2"] = u2
    H = sum(s["head"] for s in S); T = sum(s["tail"] for s in S); P = sum(s["pairs"] for s in S)
    o["U3a"] = dict(pairs=P, head_matches=H, tail_matches=T, head_rate=H / P if P else None, tail_rate=T / P if P else None, ratio=H / T if T else None)
    pn = sum(s["pos_n"] for s in S)
    o["U3b"] = dict(steps=pn, mean_position=sum(s["pos_sum"] for s in S) / pn if pn else None, phrases_median=q([s["n_phr"] for s in S]))
    return o

def verdicts(o):
    m = o["U1"]["chant"]["median"]; v = {}
    v["U1"] = "held" if 0.04 <= m <= 0.20 else ("killed" if m < 0.04 else "not held (above +0.20; the rule names no kill there)")
    excl = lambda d: d is not None and not (d["lo"] <= 1 <= d["hi"])
    v["U2"] = "held" if excl(o["U2"].get("slope_fast")) and excl(o["U2"].get("slope_slow")) else "killed"
    r = o["U3a"]["ratio"]; v["U3a"] = "held" if r is not None and r >= 1.5 else ("killed" if r is not None and r < 1.2 else "unsettled")
    mp = o["U3b"]["mean_position"]; v["U3b"] = "held" if mp <= 0.45 else ("killed" if mp > 0.47 else "unsettled")
    return v

out = {}
S = []; drop = dict(beat_out=0, short=0)
for k, v in N["hook"].items():
    bs = v.get("beat_sec")
    if not bs or not (0.3 <= bs <= 1.2): drop["beat_out"] += 1; continue
    s = song(v["notes"], bs, v.get("cuts", ()))
    if s is None: drop["short"] += 1; continue
    S.append(s)
out["hook"] = summarise(S); out["hook"]["dropped"] = drop; out["hook"]["verdicts"] = verdicts(out["hook"])
S = []; drop = dict(no_beat=0, short=0)
for k, v in N["lakh"].items():
    bs = v.get("beat_sec")
    if not bs or not np.isfinite(bs) or bs <= 0: drop["no_beat"] += 1; continue
    s = song(v["notes"], bs)
    if s is None: drop["short"] += 1; continue
    S.append(s)
out["lakh"] = summarise(S); out["lakh"]["dropped"] = drop; out["lakh"]["readings_by_rule"] = verdicts(out["lakh"])
S = []
for sng, e in N["engine"].items():
    for b in e["builds"]:
        s = song(b, e["beat_sec"])
        if s: S.append(s)
out["engine"] = summarise(S); out["engine"]["readings_by_rule"] = verdicts(out["engine"])
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
for src in ("hook", "lakh", "engine"):
    o = out[src]
    print(src, o["n_songs"], "U1", round(o["U1"]["chant"]["median"], 4), "rp", round(o["U1"]["rp_ioi_same"]["median"], 3), "other", round(o["U1"]["other_even"]["median"], 3),
          "| U2 lag", round(o["U2"]["lag_median_s"]["median"], 2), "w48", round(o["U2"]["within48_pooled"], 3),
          "slopes", {h: (None if o["U2"].get(h) is None else (round(o["U2"][h]["slope"], 3), round(o["U2"][h]["lo"], 3), round(o["U2"][h]["hi"], 3))) for h in ("slope_all", "slope_fast", "slope_slow")},
          "| U3a", o["U3a"], "| U3b", round(o["U3b"]["mean_position"], 4), o.get("verdicts") or o.get("readings_by_rule"))
