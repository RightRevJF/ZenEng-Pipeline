"""notes_first (step 1, no outcome): engine_gap15 rerun on fresh builds (seeds 1600 + song) of the latest engine; printed beside run 15."""
import os, sys, json, random, collections
import numpy as np
from sklearn.metrics import roc_auc_score
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run15", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", "run14", "experiments")))
import features15 as F, common14 as C14
H = json.load(open("/home/claude/dl/run15/hook15.json"))["within44"]; names = sorted(next(iter(H.values()))["f"])
real = [v["f"] for v in H.values()]; Xr = C14.mat(real, names)
SONGS = ["50", "54", "55", "58", "60", "61", "62", "66"]; CAP = 150; eng = []; cells_e = collections.Counter(); bid = []
for s in SONGS:
    d = json.load(open(f"/home/claude/dl/run16/b_{s}.json")); bl = d["builds"][:]; random.Random(int(s)).shuffle(bl); B = d["BEAT"]
    for bi, b in enumerate(bl[:CAP]):
        secs = collections.OrderedDict()
        for on, p, dur, sec, line, st in b: secs.setdefault(sec, []).append((on / B, (dur or 0) / B, int(p)))
        for sec, ns in secs.items():
            f = F.all_features(ns, 0, bpb=4)
            if f:
                eng.append((s, f)); bid.append(f"{s}:{bi}")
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
# rule trial: gate B (repeated notes at or below the real 75th percentile), per song, builds as units, realness from a model trained without that song
ix = {n: i for i, n in enumerate(names)}; thrB = float(np.nanpercentile(Xr[:, ix["unison_share"]], 75)); trial = {}
bids = np.array(bid)
for s in SONGS:
    sc = C14.fit(Xr, Xe[es != s]); m = es == s; r_ = sc(Xe[m]); b_ = bids[m]; u_ = Xe[m, ix["unison_share"]]
    bs = sorted(set(b_.tolist())); rb = {b: float(np.median(r_[b_ == b])) for b in bs}; ub = {b: float(np.nanmedian(u_[b_ == b])) for b in bs}
    kept = [b for b in bs if ub[b] <= thrB]
    trial[s] = dict(builds=len(bs), kept_share=len(kept) / len(bs), realness_all=float(np.median(list(rb.values()))), realness_kept=float(np.median([rb[b] for b in kept])) if kept else None)
cr = collections.Counter()
for k, v in H.items(): pass
T = json.load(open("/home/claude/dl/run15/tables15.json"))["4"]; tot_e = sum(cells_e.values())
cells = [dict(cell=c, real_share=T["cells"][c] / T["n_cells"], engine_share=cells_e[c] / tot_e) for c in T["top5"]]
P = dict(P1_auc_at_least_0_90=auc >= 0.90, P2_at_least_4_of_6_still_open=sum(v["still_open_half"] for v in still.values()) >= 4, still_open=sum(v["still_open_half"] for v in still.values()),
         P3_gateB=bool(sum(trial[s]["kept_share"] >= 0.10 for s in SONGS) >= 6 and np.median([trial[s]["realness_kept"] - trial[s]["realness_all"] for s in SONGS if trial[s]["realness_kept"] is not None]) >= 0.3))
out = dict(engine_commit="main 5889d0a3 (lib tree c8b590f3, the same as 6285b5bd), fresh seeds 1600 + song", real_clips=len(Xr), engine_sections=len(Xe), oof_auc=auc, predictions=P, headline=still, gap_list=gap, per_feature=per, gateB_threshold=thrB, rule_trial=trial, cells_4_4=cells,
           realness_median_real=float(np.median(full(Xr))), realness_median_engine=float(np.median(full(Xe))))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
print("AUC", round(auc, 3), P)
for n in HEAD: print(" ", n, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in still[n].items()})
for n in gap[:18]: print(f"  gap {n}: AUC {per[n]['auc']:.3f} real {per[n]['real_median']:.3f} engine {per[n]['engine_median']:.3f}")
for s in SONGS: print(" trial", s, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in trial[s].items()})
for c in cells: print(" cell", c)
# step 1 reading: beside run 15 (same engine lib, other seeds)
R15 = json.load(open(os.path.join(EXP, "..", "..", "run15", "experiments", "engine_gap15", "result.json")))
print("run 15 AUC", round(R15["oof_auc"], 3), "this pass", round(auc, 3))
for n in HEAD + ["inf_nr_rmp", "inf_Hpc", "inf_T"]:
    a = R15["per_feature"].get(n); b = per.get(n)
    if a and b: print(f"  {n}: real {b['real_median']:.3f} | engine run15 {a['engine_median']:.3f} now {b['engine_median']:.3f} | AUC run15 {a['auc']:.3f} now {b['auc']:.3f}")
print("gap list run15:", R15["gap_list"][:14]); print("gap list now  :", gap[:14])
