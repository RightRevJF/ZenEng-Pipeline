"""Hostile reading of W (deep reading's CANDIDATE_FACT_surprise_where_he_is_sure.md,
deep-reading at 6116a00a). Judging research, 30 Dec 2026, 10:17 pass.

My own build: made-up orders of six notes only; no song opened; no data rows read.
The habit is A36's: P(x) = q**dear(x) / Z, q = 2**-theta, dear = number of rising pairs.
Run:  python3 checks_W.py > checks_W.out.txt
"""
import itertools, math
import numpy as np
from scipy.stats import spearmanr, norm

n = 6
perms = list(itertools.permutations(range(n)))
def dear(p): return sum(1 for i in range(n) for j in range(i + 1, n) if p[j] > p[i])
def climbs(p):  # Lehmer code: rises committed at each place = notes still left above it
    return [sum(1 for x in p[k + 1:] if x > p[k]) for k in range(n)]

def exact(theta):
    """Sequential predictive by brute force over all 720 orders (no Lehmer shortcut)."""
    q = 2.0 ** -theta
    w = {p: q ** dear(p) for p in perms}
    pref = {}
    for p, v in w.items():
        for k in range(n + 1):
            pref[p[:k]] = pref.get(p[:k], 0.0) + v
    U, S = {}, {}
    for p in perms:
        u, s = [], []
        for k in range(n):
            pre = p[:k]
            left = [x for x in range(n) if x not in pre]
            pr = [pref[pre + (x,)] / pref[pre] for x in left]
            u.append(-sum(a * math.log2(a) for a in pr))
            s.append(-math.log2(pref[pre + (p[k],)] / pref[pre]))
        U[p], S[p] = u, s
    return U, S

def u_closed(theta, m):  # entropy of the truncated geometric on m values
    q = 2.0 ** -theta
    pr = np.array([q ** c for c in range(m)]); pr /= pr.sum()
    return float(-(pr * np.log2(pr)).sum())

tw = [p for p in perms if dear(p) == 7]
print("twins of dear 7:", len(tw))

print("\n== 1. Section 2: unsureness tied per place, surprise sum tied (own brute force)")
store = {}
for th in (0.5, 1, 2):
    U, S = exact(th)
    store[th] = (U, S)
    per_place = [len({round(U[p][k], 10) for p in perms}) for k in range(n)]
    sums = {round(sum(S[p]), 9) for p in tw}
    closed = [round(u_closed(th, n - k), 6) for k in range(n)]
    same = all(abs(U[perms[0]][k] - u_closed(th, n - k)) < 1e-9 for k in range(n))
    W = {p: -sum(a * b for a, b in zip(U[p], S[p])) for p in tw}
    best = max(tw, key=W.get); worst = min(tw, key=W.get)
    vals = sorted(W.values()); gaps = np.diff(vals)
    print(f"theta {th}: distinct u per place {per_place}; u = {closed} (closed form matches: {same});"
          f" distinct surprise sums {len(sums)} ({sorted(sums)[0]:.4f} = theta*7+log2 Z);"
          f" distinct W {len({round(v, 9) for v in W.values()})}; best {best} worst {worst};"
          f" spread {vals[-1]-vals[0]:.3f}; least gap {gaps.min():.5f}; median gap {np.median(gaps):.4f}")

print("\n== 2. Best and worst for EVERY theta > 0 (proof by the Lehmer code, then a grid)")
print("W = -sum_k u_k (theta c_k + log2 Z_k); the second part is tied, so twins order by sum_k u_k c_k,")
print("with c the climbs committed at each place and u_k falling with k. Least sum = climbs as late as they fit.")
mono_ok, bw = True, set()
for th in np.concatenate([np.linspace(0.02, 1, 50), np.linspace(1.1, 12, 60)]):
    u = [u_closed(th, n - k) for k in range(n)]
    mono_ok &= all(u[k] > u[k + 1] for k in range(n - 1))
    key = {p: sum(a * b for a, b in zip(u, climbs(p))) for p in tw}
    bw.add((min(tw, key=key.get), max(tw, key=key.get)))
print("u strictly falling at all 110 grid thetas:", mono_ok, "| (best, worst) pairs found:", bw)
u = [u_closed(-1, n - k) for k in range(n)]
key = {p: -(-1) * sum(a * b for a, b in zip(u, climbs(p))) for p in tw}  # W order = -theta*sum u c
print("theta = -1 (a singer who likes to climb): best", max(tw, key=key.get), "worst", min(tw, key=key.get))

print("\n== 3. How finely W parts the 101 (theta = 1), and the limit theta -> 0")
U, S = store[1]
W = {p: -sum(a * b for a, b in zip(U[p], S[p])) for p in tw}
vals = np.array(sorted(W.values()))
for d in (0.01, 0.05, 0.1, 0.25, 0.5, 1.0):
    classes, last = 0, None
    for v in vals:
        if last is None or v - last > d:
            classes += 1; last = v
    print(f"  tell W apart only to {d} bit^2: {classes} classes (chained, least count)")
u0 = [math.log2(n - k) for k in range(n)]
lim = {}
for p in tw:
    lim.setdefault(round(sum(a * b for a, b in zip(u0, climbs(p))), 9), []).append(p)
print("  at theta -> 0, sum u_k c_k with u_k = log2(6-k): distinct values", len(lim),
      "of 101; largest tie", max(len(v) for v in lim.values()))
for th in (0.05, 0.1, 0.2):
    Ut = [u_closed(th, n - k) for k in range(n)]
    v = sorted(-th * sum(a * b for a, b in zip(Ut, climbs(p))) for p in tw)
    print(f"  theta {th}: least gap between twins' W {np.diff(v).min():.2e}, spread {v[-1]-v[0]:.3f}")

print("\n== 4. W among twins is 'where the climbs fall': rivals that need no unsureness")
Wv = [W[p] for p in tw]
late = [sum(k * c for k, c in enumerate(climbs(p))) for p in tw]         # mean place of climbs (x7)
lin = [-sum((n - k) * c for k, c in enumerate(climbs(p))) for p in tw]   # any falling weight: 6,5,...
last = [p[-1] for p in tw]
print("  Spearman W vs mean place of the climbs:", round(spearmanr(Wv, late)[0], 4))
print("  Spearman W vs climbs weighted 6,5,4,3,2,1:", round(spearmanr(Wv, lin)[0], 4))
print("  Spearman W vs height of the last note:", round(spearmanr(Wv, last)[0], 4),
      "| Pearson:", round(np.corrcoef(Wv, last)[0, 1], 3))
agree = sum(1 for i in range(len(tw)) for j in range(i + 1, len(tw))
            if (Wv[i] - Wv[j]) * (late[i] - late[j]) > 0)
tied = sum(1 for i in range(len(tw)) for j in range(i + 1, len(tw)) if late[i] == late[j])
print(f"  pairs of twins: {len(tw)*(len(tw)-1)//2}; W and 'climbs late' agree on {agree}, "
      f"lateness tied on {tied}, disagree on {len(tw)*(len(tw)-1)//2 - agree - tied}")

print("\n== 5. Terms the page leaves out that are NOT tied among twins")
sq = [-sum(x * x for x in S[p]) for p in tw]
strain = [-sum((a + b) ** 2 for a, b in zip(U[p], S[p])) for p in tw]
print("  spread of sum s^2 among twins:", round(max(sq) - min(sq), 3), "| spread of W:", round(max(Wv) - min(Wv), 3))
print("  Spearman W vs -sum s^2 (surprise squared, note by note):", round(spearmanr(Wv, sq)[0], 4))
print("  Spearman W vs -sum (s+u)^2 (an upward-bending strain):", round(spearmanr(Wv, strain)[0], 4))
bsq = max(tw, key=lambda p: -sum(x * x for x in S[p]))
print("  best twin by -sum s^2:", bsq, "| W's best:", max(tw, key=W.get))
print("  sum s (tied):", round(sum(S[tw[0]]), 4), "; mean s x mean u, per line:",
      sorted({round(np.mean(S[p]) * np.mean(U[p]), 9) for p in tw}), "<- one value for all 101")
p0 = tw[0]
cov = sum(a * b for a, b in zip(U[p0], S[p0])) - n * np.mean(U[p0]) * np.mean(S[p0])
print("  identity: sum u s = n*mean(u)*mean(s) + n*cov_within(u,s); e.g.", p0,
      round(sum(a * b for a, b in zip(U[p0], S[p0])), 4), "=", round(n * np.mean(U[p0]) * np.mean(S[p0]), 4), "+", round(cov, 4))

print("\n== 6. The page's small figures")
for a in ((8, 1, 3, 5), (1, 8, 5, 3)):
    r = sorted(a); rk = [r.index(x) for x in a]
    print("  ", a, "rising pairs", sum(1 for i in range(4) for j in range(i + 1, 4) if rk[j] > rk[i]),
          "climbs per place", [sum(1 for x in rk[k + 1:] if x > rk[k]) for k in range(4)])
for a in ((4, 5, 0, 1, 2, 3), (4, 2, 1, 0, 5, 3)):
    print("  ", a, "dear", dear(a), "W(theta=1)", round(W[a], 3))
z = -0.32 / 0.12
print(f"  section 10.4: liking stops falling with surprise at u = -0.32/0.12 = {z:.3f} widths; "
      f"share of times surer than that = {norm.cdf(z):.4f}")

print("\n== 7. Can a curvature the model leaves out make a crossing? (made-up hearers, made-up design)")
print("True liking = -a*s^2 - b*u^2 + g*s*u, s and u standard normal with correlation rho;")
print("fitted with s, u and s*u only (no squares). Fitted crossing = g + bias:")
rng = np.random.default_rng(20261230)
N = 2_000_000
for (a, b, g) in ((0.09, 0.06, 0.0), (0.18, 0.25, 0.0), (0.09, 0.06, 0.10)):
    for rho in (0.0, 0.02, 0.44, 0.7):
        z1 = rng.standard_normal(N); z2 = rng.standard_normal(N)
        s = z1; uu = rho * z1 + math.sqrt(1 - rho * rho) * z2
        y = -a * s * s - b * uu * uu + g * s * uu
        X = np.column_stack([np.ones(N), s, uu, s * uu])
        coef = np.linalg.lstsq(X, y, rcond=None)[0]
        print(f"  a={a} b={b} true crossing {g:+.2f}, rho={rho}: fitted crossing {coef[3]:+.3f}"
              f" (theory -2*(a+b)*rho/(1+rho^2) + g = {-2*(a+b)*rho/(1+rho*rho)+g:+.3f})")

print("\n== 8. A pair of twins on which W and 'climbs late' disagree most (same first and last note if any)")
best_pair, best_score = None, -1
for i in range(len(tw)):
    for j in range(len(tw)):
        a, b = tw[i], tw[j]
        if W[a] > W[b] and late[i] < late[j]:   # W prefers a, lateness prefers b
            same_ends = (a[0] == b[0] and a[-1] == b[-1])
            sc = (W[a] - W[b]) * (late[j] - late[i]) + (100 if same_ends else 0)
            if sc > best_score: best_score, best_pair = sc, (a, b, same_ends)
a, b, se = best_pair
print("  W prefers", a, f"(W {W[a]:.3f}, climbs per place {climbs(a)})")
print("  lateness prefers", b, f"(W {W[b]:.3f}, climbs per place {climbs(b)}); same first and last note: {se}")
