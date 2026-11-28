"""749.271, derivation J1: how many different bar rhythms a section of n bars should hold, from binding information alone (no song is read).
The model and the three functions below are the world-music branch's (reports/world_music/first_principles_code/information/q3_repetition.py), copied so this file stands alone:
a listener predicts each bar's rhythm from the bars heard; the section's binding information B (Abdallah and Plumbley) is what each bar tells about the others;
bars are drawn by a Dirichlet process over N possible bar rhythms with concentration alpha (small alpha: few rhythms, much reuse; large: all new).
python3 -I derive_271_bar_rhythms.py -> DERIVED_271_bar_rhythms.json"""
import json, os
import numpy as np
rng = np.random.default_rng(20261128)
def pred_dp(c, m, alpha, G0): p = (c + alpha * G0) / (m + alpha); return p / p.sum()
def H2(p): p = p[p > 0]; return -(p * np.log2(p)).sum()
def sample(alpha, G0, n, reps):
    N = len(G0); h = np.zeros(n); D = np.zeros(reps)
    for r in range(reps):
        c = np.zeros(N)
        for m in range(n):
            p = pred_dp(c, m, alpha, G0); h[m] += H2(p); c[rng.choice(N, p=p)] += 1
        D[r] = (c > 0).sum()
    return h / reps, float(D.mean())
def binding(h, n): return float(sum(h[t - 1] - h[n - 1] for t in range(1, n + 1)))      # whole-section memory: each bar against all the others
out = {}
for n in (8, 12, 16):
    for N in (16, 64, 300):
        rows = []
        for alpha in (0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 6, 8, 12, 20, 50):
            h, ED = sample(alpha, np.ones(N) / N, n, 400); rows.append((alpha, round(ED, 2), round(binding(h, n), 3)))
        best = max(rows, key=lambda r: r[2]); near = [r for r in rows if r[2] >= 0.85 * best[2]]
        out[f"{n} bars, {N} possible rhythms"] = dict(rhythms_at_the_peak=best[1], band_within_85_in_100_of_the_peak=[min(r[1] for r in near), max(r[1] for r in near)], all_new_bars_would_give=round(float(N * (1 - (1 - 1 / N) ** n)), 2), rows=rows)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DERIVED_271_bar_rhythms.json"), "w"), indent=1)
for k, v in out.items(): print(k, "peak", v["rhythms_at_the_peak"], "band", v["band_within_85_in_100_of_the_peak"], "all new", v["all_new_bars_would_give"])
