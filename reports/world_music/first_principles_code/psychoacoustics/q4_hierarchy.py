"""Q4 derivation: tonal hierarchy from a harmonic (spectral pitch class) model,
then the optimal time share per pitch under a listener objective.

Run:  python3 -I q4_hierarchy.py            (prints all tables; ~1 min)
      python3 -I q4_hierarchy.py --quick    (fewer Monte Carlo draws)

Model sources (parameters taken from the models, never from song counts):
  Milne, Laney & Sharp 2015, Music Perception 32(4): spectral pitch class (SPC)
    vectors, 12 harmonics weighted n^-rho, rho=0.67, Gaussian smoothing
    sigma=5.95 cents, tonic-triad context (root and minor third weight 1,
    other tones omega=0.5), fit = cosine similarity.  ("model c")
  Parncutt 2011 (weights from Parncutt 1988/89): root support P1=10, P5=5,
    M3=3, m7=2, M2=1, m3=0.
Krumhansl-Kessler probe-tone profiles are used ONLY as a check on the model.
"""
import sys
import numpy as np
from scipy.optimize import minimize

QUICK = "--quick" in sys.argv
RNG = np.random.default_rng(20261128)

RHO, SIGMA, OMEGA, NH = 0.67, 5.95, 0.50, 12
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]

# ---------------------------------------------------------------- SPC model
_bins = np.arange(1200)
_kern = np.exp(-0.5 * (np.minimum(_bins, 1200 - _bins) / SIGMA) ** 2)
_kern /= _kern.sum()
_KF = np.fft.rfft(_kern)


def spc(tones, rho=RHO):
    """tones: list of (pitch_class, weight). Returns smoothed 1200-bin SPC vector."""
    v = np.zeros(1200)
    for pc, w in tones:
        for n in range(1, NH + 1):
            c = int(round((100 * pc + 1200 * np.log2(n)))) % 1200
            v[c] += w * n ** (-rho)
    return np.fft.irfft(np.fft.rfft(v) * _KF, n=1200)


def cos(a, b):
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def tonic_context(t, scale=None, mode=None):
    """Tonic context of a tonic pc t: root + third + fifth (model c weights).
    mode='maj' / 'min' forces a triad; otherwise use whichever of m3/M3 and P5
    lie in `scale` (so pentatonic modes without a triad get a reduced context)."""
    ctx = [(t, 1.0)]
    if mode == "maj" or (mode is None and (t + 4) % 12 in scale):
        ctx.append(((t + 4) % 12, OMEGA))
    elif mode == "min" or (mode is None and (t + 3) % 12 in scale):
        ctx.append(((t + 3) % 12, 1.0))
    if mode in ("maj", "min") or (t + 7) % 12 in scale:
        ctx.append(((t + 7) % 12, OMEGA))
    return ctx


def profile(ctx, rho=RHO):
    c = spc(ctx, rho)
    return np.array([cos(spc([(x, 1.0)], rho), c) for x in range(12)])


KK_MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KK_MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])

SCALES = {
    "major pentatonic (C D E G A), tonic C": ([0, 2, 4, 7, 9], 0, "maj"),
    "minor pentatonic (A C D E G), tonic A": ([9, 0, 2, 4, 7], 9, "min"),
    "major (C Ionian), tonic C": ([0, 2, 4, 5, 7, 9, 11], 0, "maj"),
    "natural minor (A Aeolian), tonic A": ([9, 11, 0, 2, 4, 5, 7], 9, "min"),
    "harmonic minor (A), tonic A": ([9, 11, 0, 2, 4, 5, 8], 9, "min"),
}
ROOT_SUPPORT = {0: 10, 7: 5, 4: 3, 10: 2, 2: 1}


def deg_name(pc, tonic, scale):
    order = sorted(scale, key=lambda x: (x - tonic) % 12)
    return f"{NAMES[pc]}({order.index(pc) + 1})"


# ---------------------------------------------------------------- part 1
def part1():
    print("=" * 78)
    print("PART 1. Model check against probe-tone data (check only, not a source)")
    pM = profile(tonic_context(0, mode="maj"))
    pm = profile(tonic_context(0, mode="min"))
    print(f"  r(model, KK major) = {np.corrcoef(pM, KK_MAJ)[0,1]:.3f}   "
          f"r(model, KK minor) = {np.corrcoef(pm, KK_MIN)[0,1]:.3f}")
    print("  C-major profile:", " ".join(f"{NAMES[i]}={pM[i]:.3f}" for i in range(12)))
    print("  C-minor profile:", " ".join(f"{NAMES[i]}={pm[i]:.3f}" for i in range(12)))

    print("\nPART 2. Which pitch of a bare scale is home? (no tonic assumed)")
    for nm, (sc, t, mode) in SCALES.items():
        sv = spc([(x, 1.0) for x in sc])
        milne = {}
        for r in sc:
            for m in ("maj", "min"):
                tri = [r, (r + (4 if m == "maj" else 3)) % 12, (r + 7) % 12]
                if all(x in sc for x in tri):
                    milne[f"{NAMES[r]}{'' if m=='maj' else 'm'}"] = cos(spc(tonic_context(r, mode=m)), sv)
        parn = {NAMES[r]: sum(ROOT_SUPPORT.get((x - r) % 12, 0) for x in sc) for r in range(12)}
        top_p = sorted(parn.items(), key=lambda kv: -kv[1])[:4]
        top_m = sorted(milne.items(), key=lambda kv: -kv[1])
        print(f"  {nm.split(',')[0]:<34} Milne triad fit: "
              + ", ".join(f"{k} {v:.3f}" for k, v in top_m)
              + "\n  " + " " * 34 + " Parncutt root support: "
              + ", ".join(f"{k} {v}" for k, v in top_p))


# ---------------------------------------------------------------- part 3
def templates(gamma=1.0, rho=RHO):
    """24 key hypotheses: 12 major + 12 minor triad-tonic templates, as
    probability vectors over 12 pcs, q ∝ salience^gamma."""
    base = {m: profile(tonic_context(0, mode=m), rho) for m in ("maj", "min")}
    T = {}
    for m in ("maj", "min"):
        for t in range(12):
            s = np.clip(np.roll(base[m], t), 1e-6, None) ** gamma
            T[(t, m)] = s / s.sum()
    return T


def maxent(scale, true_key, T, c):
    """max H(p) over the scale's pcs s.t. E_p[log q_true - log q_k] >= c for all k != true."""
    sc = list(scale)
    L = {k: np.log(T[true_key][sc]) - np.log(T[k][sc]) for k in T if k != true_key}
    cons = [{"type": "ineq", "fun": (lambda p, d=d: p @ d - c)} for d in L.values()]
    cons.append({"type": "eq", "fun": lambda p: p.sum() - 1})
    best = None
    for start in [np.ones(len(sc)) / len(sc)] + [RNG.dirichlet(np.ones(len(sc))) for _ in range(4)]:
        r = minimize(lambda p: np.sum(p * np.log(np.clip(p, 1e-12, None))), start,
                     constraints=cons, bounds=[(0, 1)] * len(sc), method="SLSQP",
                     options={"maxiter": 500, "ftol": 1e-12})
        if r.success and all(f["fun"](r.x) > -1e-7 for f in cons):
            if best is None or r.fun < best.fun:
                best = r
    if best is None:
        return None
    p = np.clip(best.x, 0, None)
    return p / p.sum()


def min_llr(p, scale, true_key, T):
    sc = list(scale)
    return min(p @ (np.log(T[true_key][sc]) - np.log(T[k][sc])) for k in T if k != true_key)


def p_correct(p, scale, true_key, T, N, draws):
    """Monte Carlo: share of N-note i.i.d. melodies whose MAP key (24 hyps, flat prior) is the true key."""
    sc = np.array(scale)
    keys = list(T)
    logQ = np.log(np.array([T[k] for k in keys]))  # (24,12)
    ti = keys.index(true_key)
    notes = RNG.choice(sc, size=(draws, N), p=p)
    counts = np.zeros((draws, 12))
    for j in range(12):
        counts[:, j] = (notes == j).sum(1)
    ll = counts @ logQ.T
    return float((ll.argmax(1) == ti).mean())


def cmax_lp(scale, true_key, T):
    """Largest achievable worst-competitor E[LLR] per note (LP over the simplex)."""
    from scipy.optimize import linprog
    sc = list(scale); n = len(sc)
    D = np.array([np.log(T[true_key][sc]) - np.log(T[k][sc]) for k in T if k != true_key])
    # variables p_1..p_n, t ; maximise t  s.t.  t - D p <= 0, sum p = 1
    A = np.hstack([-D, np.ones((D.shape[0], 1))])
    r = linprog(np.r_[np.zeros(n), -1], A_ub=A, b_ub=np.zeros(D.shape[0]),
                A_eq=np.r_[np.ones(n), 0][None], b_eq=[1], bounds=[(0, 1)] * n + [(None, None)])
    return -r.fun, r.x[:n]


def binding(p, scale, true_key, T):
    sc = list(scale)
    vals = {k: p @ (np.log(T[true_key][sc]) - np.log(T[k][sc])) for k in T if k != true_key}
    k = min(vals, key=vals.get)
    return f"{NAMES[k[0]]}{'' if k[1]=='maj' else 'm'}"


def part3(gamma=1.0, rho=RHO, verbose=True):
    T = templates(gamma, rho)
    draws = 3000 if QUICK else 12000
    out = {}
    for nm, (sc, t, mode) in SCALES.items():
        key = (t, mode)
        p_uni = np.ones(len(sc)) / len(sc)
        c_uni = min_llr(p_uni, sc, key, T)
        cmax, p_star = cmax_lp(sc, key, T)
        rows = []
        lo = max(c_uni, 0.0)
        for frac in np.linspace(0, 0.98, 25):
            c = lo + frac * (cmax - lo)
            p = p_uni if (frac == 0 and c_uni >= 0) else maxent(sc, key, T, c)
            if p is None:
                continue
            H = -np.sum(p[p > 0] * np.log2(p[p > 0]))
            pcs = [p_correct(p, sc, key, T, N, draws) for N in (10, 20, 40)]
            rows.append((c, p, H, pcs))
        out[nm] = rows
        if verbose:
            print(f"\n  {nm}: uniform -> worst E[LLR] {c_uni:+.4f} nats/note (binding rival {binding(p_uni, sc, key, T)}); "
                  f"P(correct) N=10/20/40 = " + "/".join(f"{x:.2f}" for x in [p_correct(p_uni, sc, key, T, N, draws) for N in (10,20,40)])
                  + f"; LP max {cmax:+.4f} at shares " + " ".join(f"{deg_name(sc[j], t, sc)}={p_star[j]:.2f}" for j in np.argsort(-p_star) if p_star[j] > 0.005))
            print("    c(nats)  commonest      share  H(bits)  P10   P20   P40   rival  full shares")
            for c, p, H, pcs in rows[::2]:
                i = int(np.argmax(p))
                print(f"    {c:+.4f}  {deg_name(sc[i], t, sc):<12} {p[i]:.3f}  {H:.2f}    "
                      + "  ".join(f"{x:.2f}" for x in pcs) + f"  {binding(p, sc, key, T):<5}  "
                      + " ".join(f"{deg_name(sc[j], t, sc)}={p[j]:.3f}" for j in np.argsort(-p)))
    return out


if __name__ == "__main__":
    part1()
    print("\n" + "=" * 78)
    print("PART 3. Max-entropy pitch distribution that still lets an ideal listener")
    print("        (24 harmonic-template keys, flat prior, i.i.d. notes) name the key.")
    print("        gamma = 1 (listener template linear in salience), rho = 0.67")
    part3(1.0)
    for g in (0.5, 2.0):
        print("\n" + "-" * 78 + f"\nSENSITIVITY: gamma = {g}")
        part3(g)
