"""Q3 focus: local-cache generator, finer lambda grid, more samples, and the
growth curve D(t) of distinct bar rhythms through a 16-bar section under the
optimal DP and the optimal cache (shape test). Rerun: python3 -I q3_cache_focus.py"""
import numpy as np, json, importlib.util
spec = importlib.util.spec_from_file_location("q3", "/home/claude/fp_sims/information/q3_repetition.py")
q3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(q3)
out = {"cache": [], "growth": {}}
for N in (16, 64, 128):
    G0 = q3.base_probs(N)
    for W in (4, 8):
        rows = []
        for lam in (0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9):
            B, ED, qq = q3.cache_binding(lam, G0, 16, W, 1000)
            rows.append(dict(N=N, W=W, lam=lam, B=round(B, 2), ED=round(ED, 2), repeat_share=round(1 - ED / 16, 3)))
        b = max(rows, key=lambda r: r["B"])
        band = [r for r in rows if r["B"] >= 0.9 * b["B"]]
        print("N", N, "W", W, "best", b, "band lam", band[0]["lam"], band[-1]["lam"], "D", band[-1]["ED"], band[0]["ED"])
        out["cache"] += rows
# growth curves: mean distinct after t bars
rng = np.random.default_rng(3)
def dp_growth(alpha, reps=20000, n=16):
    D = np.zeros(n)
    for _ in range(reps):
        k = 0
        for t in range(n):
            if rng.random() < alpha / (t + alpha): k += 1
            D[t] += k
    return (D / reps).round(2).tolist()
def cache_growth(lam, W, N, reps=20000, n=16):
    D = np.zeros(n)
    for _ in range(reps):
        x = []
        for t in range(n):
            w = x[max(0, t - W):t]
            x.append(w[rng.integers(len(w))] if (w and rng.random() < lam) else int(rng.integers(N)))
            D[t] += len(set(x))
    return (D / reps).round(2).tolist()
out["growth"]["dp_alpha2"] = dp_growth(2.0)
out["growth"]["dp_alpha3"] = dp_growth(3.0)
out["growth"]["cache_lam0.7_W4_N64"] = cache_growth(0.7, 4, 64)
out["growth"]["iid_N15"] = cache_growth(0.0, 4, 15)
for k, v in out["growth"].items(): print(k, v)
json.dump(out, open("/home/claude/fp_sims/information/q3_cache_focus.json", "w"), indent=1)
