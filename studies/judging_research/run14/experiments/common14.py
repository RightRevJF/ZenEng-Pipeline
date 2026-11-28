import os, sys, json, random, collections
import numpy as np
from sklearn.linear_model import LogisticRegression
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import features14 as F
def engine_sections(path, bpb, cap, seed):
    d = json.load(open(path)); bl = d["builds"][:]; random.Random(seed).shuffle(bl); out = []
    for bi, b in enumerate(bl[:cap]):
        secs = collections.OrderedDict()
        for on, p, dur, sec, line, st in b: secs.setdefault(sec, []).append((on / d["BEAT"], (dur or 0) / d["BEAT"], int(p)))
        for s, ns in secs.items():
            f = F.all_features(ns, 0, bpb=bpb)
            if f: out.append((bi, s, f, ns))
    return d, out
def mat(fs, names): return np.array([[f[n] for n in names] for f in fs], float)
def fit(Xr, Xe):
    X = np.vstack([Xr, Xe]); y = np.r_[np.ones(len(Xr)), np.zeros(len(Xe))]; med = np.nanmedian(X, 0); X = np.where(np.isfinite(X), X, med)
    mu, sd = X.mean(0), X.std(0) + 1e-12; w = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    m = LogisticRegression(C=1.0, max_iter=3000).fit((X - mu) / sd, y, sample_weight=w)
    return lambda Z: m.decision_function((np.where(np.isfinite(Z), Z, med) - mu) / sd)
