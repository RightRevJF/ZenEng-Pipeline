"""engine_gap18 (PREDICTION.md, no outcome): run 17's engine_gap17 on fresh builds (seeds 4600 + song), with geo18 (nm_near, LOCK) added to the rule trials; checks P1-P5 of PREDICTION.md."""
import os, sys, json, random, collections
import numpy as np
from sklearn.metrics import roc_auc_score
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run15", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run14", "experiments")))
import features15 as F, common14 as C14
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run16", "experiments"))); import geo16 as G16
G16H = json.load(open(G16.OUT))["hook"]
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run17", "experiments"))); import geo17 as G17
sys.path.insert(0, EXP); import geo18 as G18
G18H = json.load(open(G18.OUT))["hook"]
G17H = json.load(open(G17.OUT))["hook"]
H = json.load(open("/home/claude/dl/run15/hook15.json"))["within44"]; names = sorted(next(iter(H.values()))["f"])
real = [v["f"] for v in H.values()]; Xr = C14.mat(real, names)
SONGS = ["50", "54", "55", "58", "60", "61", "62", "66"]; CAP = 150; eng = []; cells_e = collections.Counter(); bid = []; gx = []
for s in SONGS:
    d = json.load(open(f"/home/claude/dl/run18/e_{s}.json")); bl = d["builds"][:]; random.Random(int(s)).shuffle(bl); B = d["BEAT"]
    for bi, b in enumerate(bl[:CAP]):
        secs = collections.OrderedDict()
        for on, p, dur, sec, line, st in b: secs.setdefault(sec, []).append((on / B, (dur or 0) / B, int(p)))
        for sec, ns in secs.items():
            f = F.all_features(ns, 0, bpb=4)
            if f:
                eng.append((s, f)); bid.append(f"{s}:{bi}")
                w0 = F.F14._with_bpb(4, F.F13.window, ns); gg = dict(G16.feats(w0) or {}); gg.update(G17.feats(w0) or {}); gg.update(G18.feats(w0) or {}); gx.append(gg)
                w = F.F14._with_bpb(4, F.F13.window, ns); cells_e.update(F.F14_show(c, 4) for c in F.cells_and_form(w, 4)[0])
Xe = C14.mat([f for _, f in eng], names); es = np.array([s for s, _ in eng])
X = np.vstack([Xr, Xe]); y = np.r_[np.ones(len(Xr)), np.zeros(len(Xe))]
grp = np.r_[np.array(list(H.keys())), np.array(bid)]; ug = sorted(set(grp)); rng = np.random.default_rng(15); fo_of = dict(zip(ug, rng.integers(0, 5, len(ug))))
fo = np.array([fo_of[g] for g in grp]); oof = np.zeros(len(y))
for k in range(5):
    tr, te = fo != k, fo == k; sc = C14.fit(X[tr & (y == 1)], X[tr & (y == 0)]); oof[te] = sc(X[te])
auc = float(roc_auc_score(y, oof)); full = C14.fit(Xr, Xe)
per = {}
for j, n in enumerate(names):
    a = X[:, j]; ok = np.isfinite(a)
    if len(set(a[ok].tolist())) < 2: continue
    sg = [np.sign(np.nanmedian(Xr[:, j]) - np.nanmedian(Xe[es == s, j])) for s in SONGS]
    per[n] = dict(auc=float(roc_auc_score(y[ok], a[ok])), real_median=float(np.nanmedian(Xr[:, j])), engine_median=float(np.nanmedian(Xe[:, j])),
                  songs_same_sign=int(max(sum(x > 0 for x in sg), sum(x < 0 for x in sg))))
gap = sorted([n for n in per if abs(per[n]["auc"] - 0.5) >= 0.15 and per[n]["songs_same_sign"] >= 7], key=lambda n: -abs(per[n]["auc"] - 0.5))
R13 = json.load(open(os.path.join(EXP, "..", "..", "run13", "experiments", "gap_engine", "result.json")))["per_feature"]
HEAD = ["unison_share", "top_pc_share", "rhythm_rep3", "phrase_range", "phrase_notes", "n_dur"]
still = {n: dict(run13_gap=R13[n]["real_median"] - R13[n]["engine_median"], run15_gap=per[n]["real_median"] - per[n]["engine_median"]) for n in HEAD}
for n in HEAD: still[n]["still_open_half"] = bool(np.sign(still[n]["run15_gap"]) == np.sign(still[n]["run13_gap"]) and abs(still[n]["run15_gap"]) >= 0.5 * abs(still[n]["run13_gap"]))
# P3-P5: rule trials (builds as units; realness from the run-15 model trained without that song)
ix = {n: i for i, n in enumerate(names)}; bids = np.array(bid)
GE = {k: np.array([g.get(k, np.nan) for g in gx], float) for k in ("rp_ioi_same", "chant", "gr_recip", "gr_cyc", "sp_beta", "nm_near", "LOCK", "nz_abs_int")}
GR = {k: np.array([(G16H if k in ("rp_ioi_same", "chant") else (G18H if k in ("nm_near", "LOCK", "nz_abs_int") else G17H)).get(c, {}).get(k, np.nan) for c in H.keys()], float) for k in ("rp_ioi_same", "chant", "gr_recip", "gr_cyc", "sp_beta", "nm_near", "LOCK", "nz_abs_int")}
def col(n, real):
    if n in GE: return GR[n] if real else GE[n]
    return Xr[:, ix[n]] if real else Xe[:, ix[n]]
ITEMS = ["unison_share", "top_pc_share", "rhythm_rep3", "phrase_range", "phrase_notes", "n_dur", "inf_nr_rmp", "rp_ioi_same", "chant", "gr_recip", "sp_beta", "nm_near", "LOCK"]
side = {n: (1 if np.nanmedian(col(n, False)) > np.nanmedian(col(n, True)) else -1) for n in ITEMS}   # +1: engine above real, keep at or below the real 75th
thr = {n: float(np.nanpercentile(col(n, True), 75 if side[n] > 0 else 25)) for n in ITEMS}
gapsz = {n: float(np.nanmedian(col(n, True)) - np.nanmedian(col(n, False))) for n in HEAD + ["inf_nr_rmp", "chant", "gr_recip", "sp_beta", "nm_near"]}
real_ = {}; bmed = {}
for s in SONGS:
    sc = C14.fit(Xr, Xe[es != s]); m = es == s; r_ = sc(Xe[m]); b_ = bids[m]; bs = sorted(set(b_.tolist()))
    real_[s] = {b: float(np.median(r_[b_ == b])) for b in bs}
    bmed[s] = {n: {b: float(np.nanmedian(col(n, False)[m][b_ == b])) for b in bs} for n in set(ITEMS) | set(gapsz)}
def trial(keep_fn):
    per = {}
    for s in SONGS:
        bs = list(real_[s]); kept = [b for b in bs if keep_fn(s, b)]
        mv = {}
        for n in gapsz:
            allm = np.nanmedian([bmed[s][n][b] for b in bs]); km = np.nanmedian([bmed[s][n][b] for b in kept]) if kept else np.nan
            mv[n] = float((km - allm) / gapsz[n]) if gapsz[n] else np.nan
        per[s] = dict(builds=len(bs), kept=len(kept), kept_share=len(kept) / len(bs), realness_all=float(np.median(list(real_[s].values()))),
                      realness_kept=float(np.median([real_[s][b] for b in kept])) if kept else None, moves=mv)
    gains = [per[s]["realness_kept"] - per[s]["realness_all"] for s in SONGS if per[s]["realness_kept"] is not None]
    summ = dict(kept_share_median=float(np.median([per[s]["kept_share"] for s in SONGS])), songs_keeping_10pct=int(sum(per[s]["kept_share"] >= 0.10 for s in SONGS)),
                songs_keeping_5pct=int(sum(per[s]["kept_share"] >= 0.05 for s in SONGS)), realness_gain_median=float(np.median(gains)) if gains else None,
                moves_median={n: float(np.nanmedian([per[s]["moves"][n] for s in SONGS])) for n in gapsz})
    return dict(per_song=per, summary=summ)
def gate(n): return lambda s, b: (bmed[s][n][b] <= thr[n]) if side[n] > 0 else (bmed[s][n][b] >= thr[n])
trials = {n: trial(gate(n)) for n in ITEMS}
for n in ITEMS:
    sm = trials[n]["summary"]; sm["sorted_as"] = "a gate can fix now" if (sm["songs_keeping_10pct"] >= 6 and (sm["realness_gain_median"] or 0) >= 0.3) else "only a change to the generator can fix it"
RMP = trials["inf_nr_rmp"]["summary"]; NMT = trials["nm_near"]["summary"]
R17 = json.load(open(os.path.join(EXP, "..", "..", "run17", "experiments", "engine_gap17", "result.json"))); R16 = R17
def _auc(a, b):
    a = a[np.isfinite(a)]; b = b[np.isfinite(b)]; return float(roc_auc_score(np.r_[np.ones(len(a)), np.zeros(len(b))], np.r_[a, b]))
P = dict(P1_auc_at_least_0_90=auc >= 0.90, P2_at_least_4_of_6_still_open=sum(v["still_open_half"] for v in still.values()) >= 4, still_open=sum(v["still_open_half"] for v in still.values()),
         P3_rmp_gate_gain_at_least_0_5=bool((RMP["realness_gain_median"] or -9) >= 0.5), P3_gain=RMP["realness_gain_median"],
         P4_nm_near_gap_auc_at_most_0_35=bool(_auc(GR["nm_near"], GE["nm_near"]) <= 0.35), P4_auc=_auc(GR["nm_near"], GE["nm_near"]),
         P5_nm_near_gate_gain_at_least_0_3=bool((NMT["realness_gain_median"] or -9) >= 0.3), P5_gain=NMT["realness_gain_median"])
gap16 = R16["gap_list"]; moved = {n: dict(real=per[n]["real_median"], engine_run17=R16["per_feature"][n]["engine_median"], engine_now=per[n]["engine_median"]) for n in HEAD + ["inf_nr_rmp", "inf_Hpc", "turn_share"] if n in R16["per_feature"]}
T = json.load(open("/home/claude/dl/run15/tables15.json"))["4"]; tot_e = sum(cells_e.values())
cells = [dict(cell=c, real_share=T["cells"][c] / T["n_cells"], engine_share=cells_e[c] / tot_e) for c in T["top5"]]
out = dict(engine_commit="main 344ef437 (metre_engine.py blob 5037d14a, unchanged since run 15), seeds 4600 + song", gap_list_run17=gap16, beside_run17=moved, real_clips=len(Xr), engine_sections=len(Xe), oof_auc=auc, predictions=P, headline=still, gap_list=gap, per_feature=per,
           thresholds=thr, sides=side, gap_sizes=gapsz, rule_trials={n: t["summary"] for n, t in trials.items()}, per_song={n: t["per_song"] for n, t in trials.items()},
           cells_4_4=cells, real_medians_geo={k: float(np.nanmedian(GR[k])) for k in GR}, engine_medians_geo={k: float(np.nanmedian(GE[k])) for k in GE})
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
print("AUC", round(auc, 3), P)
for n in HEAD: print(" ", n, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in still[n].items()})
for n in gap[:16]: print(f"  gap {n}: AUC {per[n]['auc']:.3f} real {per[n]['real_median']:.3f} engine {per[n]['engine_median']:.3f}")
print("geo real", out["real_medians_geo"], "engine", out["engine_medians_geo"])
for n in ITEMS:
    sm = trials[n]["summary"]; print(" trial", n, "thr", round(thr[n], 3), "kept", round(sm["kept_share_median"], 2), "10%songs", sm["songs_keeping_10pct"], "gain", None if sm["realness_gain_median"] is None else round(sm["realness_gain_median"], 2), sm["sorted_as"], {k: round(v, 2) for k, v in sm["moves_median"].items()})
print("gap list run17:", gap16); print("gap list now  :", gap[:16])
for n, v in moved.items(): print("  beside run17", n, {k: round(x, 3) for k, x in v.items()})
for c in cells: print(" cell", c)
