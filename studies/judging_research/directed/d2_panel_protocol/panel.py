"""Combine a blind AI panel's marks by PROTOCOL.md (steps 5 to 7).
Usage: python3 panel.py marks.csv key.csv
marks.csv columns: batch, session, rater_family, code, overall (and optionally melody, rhythm, harmony, words, setting), pair_with, pair_winner
key.csv columns: code, song, role   (role: new | high | low | repeat:<code of its twin>)"""
import sys, csv, collections
import numpy as np
M = list(csv.DictReader(open(sys.argv[1]))); KEY = {r["code"]: r for r in csv.DictReader(open(sys.argv[2]))}
for b in sorted(set(r["batch"] for r in M)):
    R = [r for r in M if r["batch"] == b]; by = collections.defaultdict(list)
    for r in R: by[r["code"]].append(float(r["overall"]))
    med = {c: float(np.median(v)) for c, v in by.items()}
    high = [med[c] for c in med if KEY[c]["role"] == "high"]; hm = float(np.median(high)) if high else float("nan")
    sess = sorted(set(r["session"] for r in R)); codes = sorted(by)
    X = np.array([[next((float(r["overall"]) for r in R if r["session"] == s and r["code"] == c), np.nan) for s in sess] for c in codes])
    ok = ~np.isnan(X).any(1); Y = X[ok]; n, k = Y.shape; icc = float("nan")
    if n >= 2 and k >= 2:
        g = Y.mean(); msr = k * ((Y.mean(1) - g) ** 2).sum() / (n - 1); msc = n * ((Y.mean(0) - g) ** 2).sum() / (k - 1)
        mse = ((Y - Y.mean(1, keepdims=True) - Y.mean(0, keepdims=True) + g) ** 2).sum() / ((n - 1) * (k - 1)); icc = (msr - mse) / (msr + (msc - mse) / n)
    rep = [(c, KEY[c]["role"].split(":")[1]) for c in codes if KEY[c]["role"].startswith("repeat:")]
    rep_ok = all(abs(med[a] - med[t]) <= 1.0 for a, t in rep if t in med)
    lows = [c for c in codes if KEY[c]["role"] == "low"]; highs = [c for c in codes if KEY[c]["role"] == "high"]
    low_ok = all(sum(1 for s in sess if all(np.nanmean([float(r["overall"]) for r in R if r["session"] == s and r["code"] == lc]) < np.nanmean([float(r["overall"]) for r in R if r["session"] == s and r["code"] == hc]) for hc in highs)) >= 0.78 * len(sess) for lc in lows)
    print(f"batch {b}: ICC(2,k) {icc:.2f}; repeat check {'ok' if rep_ok else 'FAIL'}; low-anchor check {'ok' if low_ok else 'FAIL'}; high anchors' median {hm:.2f}")
    for c in codes:
        if KEY[c]["role"] != "new": continue
        pw = [r for r in R if r.get("pair_with") and (r["code"] == c)]; wins = sum(1 for r in pw if r.get("pair_winner") in (c, "tie"))
        share = wins / len(pw) if pw else float("nan"); gap = med[c] - hm
        ready = rep_ok and low_ok and (icc >= 0.7) and gap >= -0.5 and (share >= 0.4 if pw else True)
        print(f"  {KEY[c]['song']} ({c}): median {med[c]:.2f} (range {min(by[c]):.0f} to {max(by[c]):.0f}, {len(by[c])} marks); gap to high anchors {gap:+.2f}; pairwise win/tie share {share:.2f}; {'READY for the writer' if ready else 'BACK'}")
