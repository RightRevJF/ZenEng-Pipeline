import os, sys, json
import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import common14 as C, features14 as F
H = json.load(open("/home/claude/dl/run14/hook14.json"))["threes"]; names = sorted(next(iter(H.values()))["f"])
real = [v["f"] for v in H.values()]
d, eng = C.engine_sections("/home/claude/dl/run14/b68.json", 3, 400, 14)
pk = {}
for on, p, dur, sec, line in d["pick"]: pk.setdefault(sec, []).append((on / d["BEAT"], dur / d["BEAT"], int(p)))
picks = [f for f in (F.all_features(ns, d["tonic_midi"] % 12, bpb=3) for ns in pk.values()) if f]
Xr, Xe, Xp = C.mat(real, names), C.mat([e[2] for e in eng], names), C.mat(picks, names)
X = np.vstack([Xr, Xe]); y = np.r_[np.ones(len(Xr)), np.zeros(len(Xe))]; grp = np.r_[np.arange(len(Xr)), 10**6 + np.array([e[0] for e in eng])]
oof = np.zeros(len(y)); ug = np.unique(grp); rng = np.random.default_rng(14); fold_of = dict(zip(ug, rng.integers(0, 5, len(ug)))); fo = np.array([fold_of[g] for g in grp])
for k in range(5):
    tr, te = fo != k, fo == k; sc = C.fit(X[tr & (y == 1)], X[tr & (y == 0)]); oof[te] = sc(X[te])
auc = float(roc_auc_score(y, oof)); full = C.fit(Xr, Xe); pick_scores = full(Xp)
T13 = ["unison_share", "top_pc_share", "pc_entropy", "n_dur", "rhythm_rep3", "phrase_range", "phrase_notes", "n_phrases", "rest_share", "ac_1bar", "turn_share", "range"]
R13 = json.load(open(os.path.join(HERE, "..", "..", "..", "run13", "experiments", "gap_engine", "result.json")))["per_feature"]
per = {}
for j, n in enumerate(names):
    a = X[:, j]; ok = np.isfinite(a)
    per[n] = dict(auc=float(roc_auc_score(y[ok], a[ok])), real_median=float(np.nanmedian(Xr[:, j])), engine_median=float(np.nanmedian(Xe[:, j])), pick_median=float(np.nanmedian(Xp[:, j])) if len(Xp) else None)
same = {n: bool(np.sign(per[n]["real_median"] - per[n]["engine_median"]) == np.sign(R13[n]["real_median"] - R13[n]["engine_median"])) for n in T13}
gap = sorted([n for n in names if abs(per[n]["auc"] - 0.5) >= 0.15], key=lambda n: -abs(per[n]["auc"] - 0.5))
P = dict(P1_auc_at_least_0_85=auc >= 0.85, P2_at_least_8_of_12_same_sign=sum(same.values()) >= 8, same_sign_count=sum(same.values()),
         P3_engine_rhythm_rep3_below_real=per["rhythm_rep3"]["engine_median"] < per["rhythm_rep3"]["real_median"],
         P4_pick_below_real_median=bool(np.median(pick_scores) < np.median(full(Xr))))
out = dict(real_clips=len(Xr), engine_sections=len(Xe), survivors=len(d["builds"]), made=d["made"], picks_sections=len(Xp), oof_auc=auc, predictions=P, same_sign=same, gap_list=gap, per_feature=per,
           pick_realness_median=float(np.median(pick_scores)) if len(Xp) else None, real_realness_median=float(np.median(full(Xr))), engine_realness_median=float(np.median(full(Xe))))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
print("AUC", round(auc, 3), P)
for n in gap[:16]: print(f"  {n}: AUC {per[n]['auc']:.3f} real {per[n]['real_median']:.3f} engine {per[n]['engine_median']:.3f} pick {per[n]['pick_median']}")
