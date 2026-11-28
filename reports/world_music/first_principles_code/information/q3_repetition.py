"""Q3: how many distinct bar rhythms should a 16-bar section use?

Derivation pass (OUR INFERENCE). No song data is read here.

Objective: Abdallah & Plumbley's binding information (the predictive
information rate summed over the section),
    B = sum_t [ H(X_t | past) - H(X_t | past, future) ],
for a listener whose memory reaches W bars back and W bars ahead.

Generators:
  (1) exchangeable: Dirichlet process / Pitman-Yor with concentration alpha
      over a base distribution G0 of N bar rhythms;
  (2) local cache: with prob lam copy a bar from the last W bars,
      else draw fresh from G0 (Kuhn & De Mori style cache, as generator).

Rerun:  python3 -I q3_repetition.py      (about 1-3 minutes)
"""
import itertools, math, sys, json
import numpy as np

rng = np.random.default_rng(20261128)
LOG2 = math.log(2)

# ---------------------------------------------------------------- N
def count_bar_rhythms(slots=6):
    """Bar rhythms on an eighth grid: each slot is Onset, Hold or Rest.
    Hold may not follow Rest (nothing sounding to hold). A Hold in slot 1
    is a tie from the bar before. Returns counts under several readings."""
    allp = list(itertools.product("OHR", repeat=slots))
    ok = [p for p in allp if all(not (p[i] == "H" and p[i-1] == "R") for i in range(1, slots))]
    with_onset = [p for p in ok if "O" in p]
    onset_patterns = {tuple(c == "O" for c in p) for p in with_onset}
    # sung-bar reading: no rests inside the bar except at its end, onset on slot 1 or tie
    sung = [p for p in with_onset if "R" not in "".join(p).rstrip("R")]
    return dict(all_OHR=len(ok), with_onset=len(with_onset),
                onset_patterns=len(onset_patterns), no_inner_rest=len(sung))

# ---------------------------------------------------------------- base
def base_probs(N, zipf_s=0.0):
    r = np.arange(1, N + 1, dtype=float)
    p = r ** (-zipf_s)
    return p / p.sum()

def perplexity(p):
    p = p[p > 0]
    return 2 ** (-(p * np.log2(p)).sum())

# ------------------------------------------------- exchangeable (DP / PY)
def pred_dp(counts, m, alpha, d, G0):
    """Predictive over all N types given type counts (vector length N)."""
    K = (counts > 0).sum()
    p = (np.maximum(counts - d * (counts > 0), 0) + (alpha + d * K) * G0) / (m + alpha)
    return p / p.sum()

def H2(p):
    p = p[p > 0]
    return -(p * np.log2(p)).sum()

def sample_h_curve(alpha, d, G0, n, reps):
    """h(m) = E[ H(X_{m+1} | X_1..m) ] for m = 0..n-1, plus E[D] at n,
    by sampling the process from its own predictive."""
    N = len(G0)
    h = np.zeros(n)
    D = np.zeros(reps)
    for r in range(reps):
        c = np.zeros(N)
        for m in range(n):
            p = pred_dp(c, m, alpha, d, G0)
            h[m] += H2(p)
            x = rng.choice(N, p=p)
            c[x] += 1
        D[r] = (c > 0).sum()
    return h / reps, D.mean(), np.percentile(D, [25, 50, 75])

def binding_windowed(h, n, W):
    """Exchangeability: conditioning on any j other bars gives h(j).
    PIR_t = h(min(t-1,W)) - h(min(t-1,W)+min(n-t,W))."""
    tot = 0.0
    for t in range(1, n + 1):
        a = min(t - 1, W); b = min(n - t, W)
        tot += h[a] - h[a + b]
    return tot

# ------------------------------------------------- local cache generator
def cache_binding(lam, G0, n, W, reps):
    """Generator: x_t = copy of a uniformly chosen bar among the last
    min(W, t-1) bars with prob lam, else a fresh draw from G0.
    Listener knows the model and remembers W bars back and W ahead.
    Returns E[binding], E[D], quartiles of D. Exact per-sample
    conditionals by enumerating candidate values of x_t."""
    N = len(G0)
    Bs = np.zeros(reps); Ds = np.zeros(reps)
    for r in range(reps):
        x = []
        for t in range(n):
            w = x[max(0, t - W):t]
            if w and rng.random() < lam:
                x.append(w[rng.integers(len(w))])
            else:
                x.append(int(rng.choice(N, p=G0)))
        x = np.array(x)
        Ds[r] = len(set(x.tolist()))

        def p_cond(t, val, seq):
            w = seq[max(0, t - W):t]
            if len(w) == 0:
                return G0[val]
            return lam * np.mean(w == val) + (1 - lam) * G0[val]

        B = 0.0
        for t in range(n):
            past_p = p_cond(t, x[t], x)
            # candidates: every type seen in the window, plus "other" lumped
            lo, hi = max(0, t - W), min(n, t + W + 1)
            cand = sorted(set(x[lo:hi].tolist()))
            scores = []
            for v in cand:
                s = x.copy(); s[t] = v
                lp = math.log(p_cond(t, v, s))
                for u in range(t + 1, min(n, t + W + 1)):
                    lp += math.log(p_cond(u, s[u], s))
                scores.append(lp)
            # lumped "other" value: any type not in window; future terms
            # same as for a value that matches nothing
            other_mass_past = (1 - lam if t > 0 else 1.0) * (1.0 - G0[cand].sum())
            s = x.copy(); s[t] = -1
            lpo = math.log(max(other_mass_past, 1e-300))
            for u in range(t + 1, min(n, t + W + 1)):
                lpo += math.log(p_cond(u, s[u], s))
            allsc = np.array(scores + [lpo])
            mx = allsc.max()
            Z = mx + math.log(np.exp(allsc - mx).sum())
            post = math.exp(scores[cand.index(int(x[t]))] - Z)
            B += (-math.log2(past_p)) - (-math.log2(post))
        Bs[r] = B
    return Bs.mean(), Ds.mean(), np.percentile(Ds, [25, 50, 75])

# ------------------------------------------------- multiplicative weight
def weight_model_D(N, w, n=16, G0=None):
    """Engine-like rule: each new bar picks among N candidates; the k
    already sung get weight w. P(reuse|k) = k w / (k w + N - k).
    Returns E[D] by dynamic programming over k."""
    dist = np.zeros(n + 2); dist[0] = 1.0
    for t in range(n):
        new = np.zeros(n + 2)
        for k in range(n + 1):
            if dist[k] == 0: continue
            pr = (k * w / (k * w + N - k)) if k > 0 else 0.0
            new[k] += dist[k] * pr
            new[k + 1] += dist[k] * (1 - pr)
        dist = new
    return (np.arange(n + 2) * dist).sum()

def iid_D(G0, n=16):
    return float((1 - (1 - G0) ** n).sum())

def main():
    out = {}
    out["N_bar_rhythms_eighth_grid"] = count_bar_rhythms(6)
    print("N on a 6-eighth grid:", out["N_bar_rhythms_eighth_grid"])

    n = 16
    quick = "--quick" in sys.argv
    reps = 300 if quick else 1500

    # 1. exchangeable DP, ideal (whole-section) memory and W = 4
    res = []
    for N, s in [(16, 0.0), (32, 0.0), (64, 0.0), (64, 1.0), (300, 0.0)]:
        G0 = base_probs(N, s)
        for alpha in [0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 20, 50]:
            h, ED, q = sample_h_curve(alpha, 0.0, G0, n, reps)
            row = dict(N=N, zipf=s, perplexity=round(perplexity(G0), 1), alpha=alpha,
                       ED=round(ED, 2), D_quart=q.tolist(),
                       B_full=round(binding_windowed(h, n, n), 3))
            for W in (2, 4, 8):
                row[f"B_W{W}"] = round(binding_windowed(h, n, W), 3)
            res.append(row)
            print(row)
    out["dp"] = res

    # 2. Pitman-Yor discount (Heaps-like growth), N=64 uniform
    resPY = []
    G0 = base_probs(64)
    for d in (0.25, 0.5):
        for alpha in [0.25, 0.5, 1, 2, 3, 4, 6, 8]:
            h, ED, q = sample_h_curve(alpha, d, G0, n, reps)
            row = dict(N=64, d=d, alpha=alpha, ED=round(ED, 2),
                       B_full=round(binding_windowed(h, n, n), 3),
                       B_W4=round(binding_windowed(h, n, 4), 3))
            resPY.append(row); print("PY", row)
    out["py"] = resPY

    # 3. local cache generator, W = 4 (Cowan), and W = 2, 8
    resC = []
    for N in (16, 64):
        G0 = base_probs(N)
        for W in (2, 4, 8):
            for lam in [0.0, 0.2, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 0.97]:
                B, ED, q = cache_binding(lam, G0, n, W, 150 if quick else 400)
                row = dict(N=N, W=W, lam=lam, B=round(B, 3), ED=round(ED, 2), D_quart=q.tolist())
                resC.append(row); print("cache", row)
    out["cache"] = resC

    # 4. weight arithmetic
    resW = []
    for N in (16, 64, 300):
        for w in (1, 2, 5, 10, 30, 100, 300, 1000):
            resW.append(dict(N=N, w=w, ED=round(weight_model_D(N, w), 2)))
    out["weight"] = resW
    for r in resW: print("weight", r)
    out["iid_D"] = {N: round(iid_D(base_probs(N)), 2) for N in (8, 12, 15, 16, 20, 32, 64, 300)}
    print("iid D:", out["iid_D"])
    with open("/home/claude/fp_sims/information/q3_results.json", "w") as f:
        json.dump(out, f, indent=1)

if __name__ == "__main__":
    main()
