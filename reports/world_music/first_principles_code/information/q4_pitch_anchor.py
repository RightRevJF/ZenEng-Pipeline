"""Q4: how much of a melody should sit on one pitch?

Derivation pass (OUR INFERENCE). No song data is read.

Model: M scale pitches in register order 0..M-1. A tonal anchor theta,
unknown to the listener (uniform prior). Pitch moves as a Markov chain
whose kernel depends on the anchor:
    K_theta(i -> j)  propto  k(|j-i|) * (A if j == theta else 1)
    k(0) = rho (repeat),  k(d) = exp(-(d-1)/tau) for d >= 1.
So A = attraction to the anchor, tau = leap scale, rho = repeat weight.
The first note is drawn from the chain's stationary law pi_theta.

Objective: binding information over a window of n notes (Abdallah &
Plumbley; the predictive information rate summed), estimated by Monte
Carlo with exact conditionals:
    B = E[ sum_t  -log2 p(x_t | x_<t) + log2 p(x_t | x_-t) ].
We report the anchor's stationary share q = pi_theta(theta), the
expected commonest-pitch share in an n-note sample, entropy rate, and
mean |interval| in scale steps.

Second run: the same maximisation under a ceiling on the pitch entropy
rate (bits per note), standing for a text-plus-melody information budget
that shrinks as the syllable rate rises (see notes, section Q4c).

Rerun: python3 -I q4_pitch_anchor.py   (about 2-4 minutes)
"""
import numpy as np, itertools, json, math
rng = np.random.default_rng(11)

def kernels(M, A, tau, rho):
    T = np.zeros((M, M, M))      # theta, i, j
    pis = np.zeros((M, M))
    for th in range(M):
        for i in range(M):
            for j in range(M):
                d = abs(j - i)
                k = rho if d == 0 else math.exp(-(d - 1) / tau)
                T[th, i, j] = k * (A if j == th else 1.0)
            T[th, i] /= T[th, i].sum()
        w, v = np.linalg.eig(T[th].T)
        p = np.real(v[:, np.argmin(abs(w - 1))]); p /= p.sum()
        pis[th] = p
    return T, pis

def sample(T, pis, n, S):
    M = T.shape[0]
    th = rng.integers(M, size=S)
    x = np.zeros((S, n), int)
    cum0 = np.cumsum(pis[th], axis=1)
    x[:, 0] = (rng.random((S, 1)) > cum0).sum(1)
    for t in range(1, n):
        cum = np.cumsum(T[th, x[:, t - 1]], axis=1)
        x[:, t] = np.minimum((rng.random((S, 1)) > cum).sum(1), M - 1)
    return th, x

def binding(T, pis, x):
    S, n = x.shape; M = T.shape[0]
    lT = np.log(T); lpi = np.log(pis)            # (th,i,j), (th,i)
    # per-step log terms under each theta: (S, th, n)
    step = np.zeros((S, M, n))
    step[:, :, 0] = lpi[:, x[:, 0]].T
    for t in range(1, n):
        step[:, :, t] = lT[:, x[:, t - 1], x[:, t]].T
    cum = np.cumsum(step, axis=2)
    B = np.zeros(S)
    for t in range(n):
        # past predictive
        prev = cum[:, :, t - 1] if t > 0 else np.zeros((S, M))
        lw = prev - np.log(M)
        lp_past = np.logaddexp.reduce(lw + step[:, :, t], axis=1) - np.logaddexp.reduce(lw, axis=1)
        # conditional on all others: replace x_t by each v
        base = cum[:, :, -1] - step[:, :, t] - (step[:, :, t + 1] if t + 1 < n else 0)
        sc = np.zeros((S, M, M))  # S, th, v
        for v in range(M):
            s = base.copy()
            s += (lpi[:, v][None, :] if t == 0 else lT[:, x[:, t - 1], v].T)
            if t + 1 < n:
                s += lT[:, v, x[:, t + 1]].T
            sc[:, :, v] = s
        lv = np.logaddexp.reduce(sc, axis=1) - math.log(M)          # S, v
        lp_rest = lv[np.arange(S), x[:, t]] - np.logaddexp.reduce(lv, axis=1)
        B += (-lp_past + lp_rest) / math.log(2)
    return B.mean()

def stats(T, pis, x, th):
    M = T.shape[0]
    q = float(np.mean([pis[t, t] for t in range(M)]))
    # entropy rate given theta (stationary), averaged over theta
    hr = np.mean([-(pis[t][:, None] * T[t] * np.log2(T[t])).sum() for t in range(M)])
    counts = np.stack([(x == m).sum(1) for m in range(M)], 1)
    top = (counts.max(1) / x.shape[1]).mean()
    on_anchor_is_top = np.mean(counts.argmax(1) == th)
    steps = np.abs(np.diff(x, axis=1)).mean()
    rep = (np.diff(x, axis=1) == 0).mean()
    return q, hr, top, on_anchor_is_top, steps, rep

def run():
    grid = dict(A=[1, 1.5, 2, 3, 5, 8, 15], tau=[0.25, 0.5, 1.0, 2.0], rho=[0.05, 0.2, 0.5, 1.0])
    out = []
    for M in (5, 7):
        for n in (8, 16, 32):
            S = 2500 if n < 32 else 1500
            for A, tau, rho in itertools.product(grid["A"], grid["tau"], grid["rho"]):
                T, pis = kernels(M, A, tau, rho)
                th, x = sample(T, pis, n, S)
                B = binding(T, pis, x)
                q, hr, top, ok, steps, rep = stats(T, pis, x, th)
                out.append(dict(M=M, n=n, A=A, tau=tau, rho=rho, B=round(B, 3), B_per_note=round(B / n, 4),
                                anchor_share=round(q, 3), entropy_rate=round(hr, 3),
                                sample_top_share=round(top, 3), anchor_is_top=round(ok, 3),
                                mean_step=round(steps, 2), repeat_rate=round(rep, 3)))
            best = max((r for r in out if r["M"] == M and r["n"] == n), key=lambda r: r["B"])
            print("BEST", best)
    json.dump(out, open("/home/claude/fp_sims/information/q4_results.json", "w"), indent=1)
    return out

def constrained(out):
    print("\nMax B under a ceiling on pitch entropy rate (bits/note)")
    res = []
    for M in (5, 7):
        for n in (16,):
            rows = [r for r in out if r["M"] == M and r["n"] == n]
            for cap in (2.4, 2.0, 1.6, 1.3, 1.0, 0.7, 0.5, 0.3):
                ok = [r for r in rows if r["entropy_rate"] <= cap]
                if not ok: continue
                b = max(ok, key=lambda r: r["B"])
                res.append(dict(cap=cap, **b)); print(cap, b)
    json.dump(res, open("/home/claude/fp_sims/information/q4_constrained.json", "w"), indent=1)

if __name__ == "__main__":
    out = run()
    constrained(out)
    # near-optimal band: configurations within 10% of best B
    for M in (5, 7):
        for n in (8, 16, 32):
            rows = [r for r in out if r["M"] == M and r["n"] == n]
            mb = max(r["B"] for r in rows)
            band = [r for r in rows if r["B"] >= 0.9 * mb]
            a = [r["anchor_share"] for r in band]; t = [r["sample_top_share"] for r in band]
            print(f"M={M} n={n}: {len(band)} configs within 10%: anchor share {min(a):.3f}-{max(a):.3f}, sample top {min(t):.3f}-{max(t):.3f}")
