"""Q3, part 2: where the binding-information optimum sits as a function of
the base entropy H0 = log2(perplexity of the style's bar-rhythm table),
for a Dirichlet-process section of n bars. No collisions between fresh
draws (exact when the base is large; at small N use q3_repetition.py).

h(m) = E[ H(X_{m+1} | m bars) ] with the predictive
    p(seen type k) = c_k/(m+alpha),  p(new) = alpha/(m+alpha),
and a new bar costs H0 extra bits. Binding with a W-bar memory each way
uses exchangeability (see q3_repetition.binding_windowed).

Rerun: python3 -I q3_optimum_vs_N.py
"""
import numpy as np, json
rng = np.random.default_rng(7)

def h_curve(alpha, H0, n, reps=4000):
    h = np.zeros(n)
    for _ in range(reps):
        counts = []
        for m in range(n):
            tot = m + alpha
            ps = np.array(counts, float) / tot
            pn = alpha / tot
            H = -(ps * np.log2(ps)).sum() if len(counts) else 0.0
            H += -pn * np.log2(pn) + pn * H0
            h[m] += H
            u = rng.random() * tot
            if u < alpha or not counts:
                counts.append(1)
            else:
                k = np.searchsorted(np.cumsum(counts), u - alpha, side="right")
                counts[min(k, len(counts) - 1)] += 1
    return h / reps

def B(h, n, W):
    return sum(h[min(t - 1, W)] - h[min(t - 1, W) + min(n - t, W)] for t in range(1, n + 1))

def ED(alpha, n):
    return float((alpha / (alpha + np.arange(n))).sum())

alphas = [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 14]
out = []
for n in (8, 16, 32):
    hs = {a: h_curve(a, 0.0, n, reps=2500 if n < 32 else 1200) for a in alphas}
    for H0 in (3, 4, 5, 6, 7, 8, 10, 12, 16, 24):
        for W in (4, 8, n):
            # h depends on H0 linearly through p_new*H0, add analytically
            vals = []
            for a in alphas:
                h = hs[a] + H0 * a / (a + np.arange(n))
                vals.append(B(h, n, W))
            vals = np.array(vals); i = int(vals.argmax())
            band = [a for a, v in zip(alphas, vals) if v >= 0.9 * vals.max()]
            row = dict(n=n, H0=H0, W=W, alpha_star=alphas[i], D_star=round(ED(alphas[i], n), 2),
                       repeat_share=round(1 - ED(alphas[i], n) / n, 3),
                       D_band90=[round(ED(min(band), n), 2), round(ED(max(band), n), 2)],
                       B_max=round(float(vals.max()), 2))
            out.append(row); print(row)
json.dump(out, open("/home/claude/fp_sims/information/q3_optimum_vs_N.json", "w"), indent=1)
