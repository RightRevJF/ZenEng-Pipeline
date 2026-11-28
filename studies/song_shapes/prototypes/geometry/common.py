"""Shared tools for the song-shape geometry demonstrations.

Everything here is a small, self-contained implementation meant for synthetic
curves and a few public-domain music21 chorales. Labels: every number these
scripts print is OUR INFERENCE (a demonstration), not a finding about music.

Conventions
- A "path" is an array of shape (M, d): M time samples, d channels.
- Curves are sampled on t in [0, 1] (normalised song time).
"""
import numpy as np
from scipy.interpolate import InterpolatedUnivariateSpline
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import diptest
import iisignature
import fdasrsf.curve_functions as cf
import fdasrsf.utility_functions as uf

RNG = np.random.default_rng(20261128)


# ---------------------------------------------------------------- generators
def gp_curves(n, m, d=1, length=0.2, rng=RNG, mix=None):
    """Smooth, unclustered random paths: squared-exponential Gaussian process.

    If mix (d x k matrix) is given, d channels are linear mixtures of k
    independent GP latents, which gives cross-channel correlation without
    clusters.
    """
    t = np.linspace(0, 1, m)
    K = np.exp(-0.5 * (t[:, None] - t[None, :]) ** 2 / length ** 2)
    L = np.linalg.cholesky(K + 1e-8 * np.eye(m))
    k = d if mix is None else mix.shape[1]
    z = rng.standard_normal((n, m, k))
    lat = np.einsum('ij,njk->nik', L, z)          # (n, m, k)
    if mix is not None:
        lat = lat @ mix.T                          # (n, m, d)
    return t, lat


def random_warp(m, a, t=None):
    """Monotone warp gamma(t) = (exp(a t) - 1)/(exp(a) - 1); a = 0 is identity."""
    t = np.linspace(0, 1, m) if t is None else t
    if abs(a) < 1e-9:
        return t.copy()
    return (np.exp(a * t) - 1) / (np.exp(a) - 1)


def warp_path(path, gam):
    """Compose path with warp: path(gamma(t)). path is (M, d)."""
    m = path.shape[0]
    t = np.linspace(0, 1, m)
    return np.column_stack([np.interp(gam, t, path[:, j]) for j in range(path.shape[1])])


# ------------------------------------------------------------ normalisation
def centre_scale(X, scale=True):
    """Per-curve mean removal (and unit L2 norm). X is (n, M) or (n, M, d)."""
    Xc = X - X.mean(axis=1, keepdims=True)
    if scale:
        nrm = np.sqrt((Xc ** 2).reshape(len(X), -1).sum(axis=1))
        Xc = Xc / nrm.reshape((-1,) + (1,) * (X.ndim - 1))
    return Xc


# --------------------------------------------------------------- elastic SRVF
def srvf(path):
    """Square-root velocity function q = x' / sqrt(|x'|), unscaled. path (M, d) -> q (d, M)."""
    p = np.asarray(path, float)
    v = np.gradient(p, 1.0 / (len(p) - 1), axis=0)          # (M, d)
    sp = np.sqrt(np.linalg.norm(v, axis=1))
    q = np.where(sp[:, None] > 1e-8, v / np.maximum(sp[:, None], 1e-8), 0.0)
    return np.ascontiguousarray(q.T)


def _reparam(q1, q2, lam=0.0):
    """Optimal warp aligning q2 to q1 by dynamic programming (fdasrsf)."""
    if q1.shape[0] == 1:
        t = np.linspace(0, 1, q1.shape[1])
        return uf.optimum_reparam(np.ascontiguousarray(q1[0]), t, np.ascontiguousarray(q2[0]), lam=lam)
    return cf.optimum_reparam_curve(np.ascontiguousarray(q1), np.ascontiguousarray(q2), lam)


def act(q, gam):
    """Group action (q o gamma) sqrt(gamma'), without renormalising."""
    d, T = q.shape
    t = np.linspace(0, 1, T)
    gd = np.gradient(gam, 1.0 / (T - 1))
    gd[gd < 0] = 0
    out = np.empty_like(q)
    for j in range(d):
        s = InterpolatedUnivariateSpline(t, q[j], k=3)
        out[j] = s(gam) * np.sqrt(gd)
    return out


def l2q(q1, q2):
    T = q1.shape[1]
    t = np.linspace(0, 1, T)
    return np.sqrt(np.trapezoid(((q1 - q2) ** 2).sum(axis=0), t))


def phase_dist(gam):
    """Fisher-Rao distance of a warp from the identity: arccos <sqrt(gamma'), 1>."""
    T = len(gam)
    t = np.linspace(0, 1, T)
    psi = np.sqrt(np.clip(np.gradient(gam, 1.0 / (T - 1)), 0, None))
    return float(np.arccos(np.clip(np.trapezoid(psi, t), -1, 1)))


def elastic_pair(p1, p2, lam=0.0):
    """Amplitude (elastic) distance and phase distance between two paths.

    Common warp for all channels (one clock per song). No rotation, no
    scaling: channels have fixed meanings, so the rotation quotient used for
    planar shapes would be wrong here.
    """
    q1, q2 = srvf(p1), srvf(p2)
    g12 = _reparam(q1, q2, lam)
    g21 = _reparam(q2, q1, lam)
    d12 = l2q(q1, act(q2, g12))
    d21 = l2q(q2, act(q1, g21))
    if d12 <= d21:
        return d12, phase_dist(g12)
    return d21, phase_dist(g21)


def elastic_matrix(paths, lam=0.0):
    n = len(paths)
    DA = np.zeros((n, n)); DP = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            a, p = elastic_pair(paths[i], paths[j], lam)
            DA[i, j] = DA[j, i] = a
            DP[i, j] = DP[j, i] = p
    return DA, DP


def karcher_align(paths, iters=5, lam=0.0):
    """Align all paths to an iteratively updated template in SRVF space.

    Returns aligned SRVFs (n, d, M), warps (n, M) and the template SRVF.
    (A simple Karcher-mean style iteration; fdasrsf.fdawarp does this for 1-D.)
    """
    Q = np.array([srvf(p) for p in paths])
    mu = Q.mean(axis=0)
    for _ in range(iters):
        G = np.array([_reparam(mu, q, lam) for q in Q])
        QA = np.array([act(q, g) for q, g in zip(Q, G)])
        mu = QA.mean(axis=0)
    return QA, G, mu


def warp_tangent(G):
    """Phase coordinates: shooting vectors of sqrt(gamma') on the unit sphere at 1."""
    n, T = G.shape
    t = np.linspace(0, 1, T)
    V = np.zeros((n, T))
    for i, g in enumerate(G):
        psi = np.sqrt(np.clip(np.gradient(g, 1.0 / (T - 1)), 0, None))
        ip = np.clip(np.trapezoid(psi, t), -1, 1)
        th = np.arccos(ip)
        V[i] = 0 if th < 1e-9 else th / np.sin(th) * (psi - ip)
    return V


# ------------------------------------------------------------ path signatures
def signature(path, level=3, time_aug=True, basepoint=True):
    """Truncated path signature (iisignature).

    time_aug=True  -> appends t as a channel: sensitive to *when* things happen.
    time_aug=False -> invariant to reparametrisation: the order and geometry of
                      the path in palette space, not its timing.
    """
    p = np.asarray(path, float)
    if time_aug:
        p = np.column_stack([np.linspace(0, 1, len(p)), p])
    if basepoint:
        p = np.vstack([np.zeros(p.shape[1]), p])
    return iisignature.sig(p, level)


def levy_areas(path):
    """Signed areas A_ij = 1/2 * int (x_i dx_j - x_j dx_i), i < j (from level-2 signature).

    A_ij > 0 means channel i tends to move before channel j (i leads j).
    """
    p = np.asarray(path, float) - path[0]
    d = p.shape[1]
    s = iisignature.sig(p, 2)
    S2 = s[d:].reshape(d, d)
    return np.array([0.5 * (S2[i, j] - S2[j, i]) for i in range(d) for j in range(i + 1, d)])


def path_descriptors(path):
    """Arc length, chord, tortuosity and total turning in (z-scored) palette space."""
    v = np.diff(path, axis=0)
    seg = np.linalg.norm(v, axis=1)
    arc = seg.sum()
    chord = np.linalg.norm(path[-1] - path[0])
    cosang = [(v[i] @ v[i + 1]) / (seg[i] * seg[i + 1] + 1e-12) for i in range(len(v) - 1)]
    turning = np.sum(np.arccos(np.clip(cosang, -1, 1)))
    return dict(arc=arc, chord=chord, tortuosity=arc / (chord + 1e-12), turning=turning)


# -------------------------------------------------------- clusterability tests
def upper(D):
    return D[np.triu_indices(len(D), 1)]


def dist_dip(D):
    """Hartigan dip test on pairwise distances (Adolfsson et al. 2019 'dip-dist')."""
    dip, p = diptest.diptest(upper(D))
    return float(dip), float(p)


def pdist_euclid(X):
    X = X.reshape(len(X), -1)
    sq = (X ** 2).sum(1)
    D2 = sq[:, None] + sq[None, :] - 2 * X @ X.T
    return np.sqrt(np.clip(D2, 0, None))


def cluster_index(X, k=2, seed=0):
    """SigClust-style cluster index: within-SS of k-means / total SS (small = clustered)."""
    X = X.reshape(len(X), -1)
    km = KMeans(k, n_init=10, random_state=seed).fit(X)
    return km.inertia_ / ((X - X.mean(0)) ** 2).sum()


def best_silhouette(X, ks=range(2, 7), seed=0):
    X = X.reshape(len(X), -1)
    out = {}
    for k in ks:
        lab = KMeans(k, n_init=10, random_state=seed).fit_predict(X)
        out[k] = silhouette_score(X, lab)
    k = max(out, key=out.get)
    return k, out[k]


def gaussian_null(X, n_sim=99, rng=RNG, stats=('ci', 'sil', 'dip'), post=None):
    """Parametric-bootstrap null: a single Gaussian with the data's mean and covariance.

    This is the SigClust idea (Liu et al. 2008): the most structureless
    distribution with the same first two moments. It keeps any *shared* shape
    (the mean) and the covariance (smoothness, channel coupling) but has no
    clusters. Returns empirical one-sided p-values for each statistic.

    If post is given, X must be the *raw* data and post() the same transform
    (e.g. per-curve normalisation) applied to data and to every simulated set.
    Fitting the Gaussian to already-normalised curves is miscalibrated.
    """
    shp = X.shape
    X = X.reshape(len(X), -1)
    mu, C = X.mean(0), np.cov(X, rowvar=False)
    post = post or (lambda Z: Z)
    X = post(X.reshape(shp)).reshape(len(X), -1)
    obs = {}
    if 'ci' in stats: obs['ci'] = cluster_index(X)
    if 'sil' in stats: obs['sil'] = best_silhouette(X)[1]
    if 'dip' in stats: obs['dip'] = dist_dip(pdist_euclid(X))[0]
    sims = {k: [] for k in obs}
    for _ in range(n_sim):
        Y = rng.multivariate_normal(mu, C, size=len(X), method='eigh')
        Y = post(Y.reshape(shp)).reshape(len(X), -1)
        if 'ci' in obs: sims['ci'].append(cluster_index(Y))
        if 'sil' in obs: sims['sil'].append(best_silhouette(Y)[1])
        if 'dip' in obs: sims['dip'].append(dist_dip(pdist_euclid(Y))[0])
    p = {}
    for k, v in sims.items():
        v = np.array(v)
        if k == 'ci':   # smaller cluster index = more clustered
            p[k] = (1 + np.sum(v <= obs[k])) / (1 + len(v))
        else:           # larger silhouette / dip = more clustered
            p[k] = (1 + np.sum(v >= obs[k])) / (1 + len(v))
    return obs, p


def mds(D, k=5):
    """Classical MDS coordinates from a distance matrix (continuous shape coordinates)."""
    n = len(D)
    J = np.eye(n) - 1.0 / n
    B = -0.5 * J @ (D ** 2) @ J
    w, V = np.linalg.eigh(B)
    idx = np.argsort(w)[::-1][:k]
    return V[:, idx] * np.sqrt(np.clip(w[idx], 0, None))


# ---------------------------------------------------------------- surrogates
def iaaft(x, rng=RNG, n_iter=50, shared_phase=None):
    """IAAFT surrogate of a 1-D series (Schreiber & Schmitz 1996)."""
    x = np.asarray(x, float)
    amp = np.abs(np.fft.rfft(x))
    sorted_x = np.sort(x)
    if shared_phase is None:
        y = rng.permutation(x)
    else:  # start from a phase-randomised version using the given phases
        X = np.fft.rfft(x)
        y = np.fft.irfft(np.abs(X) * np.exp(1j * (np.angle(X) + shared_phase)), n=len(x))
    for _ in range(n_iter):
        Y = np.fft.rfft(y)
        y = np.fft.irfft(amp * np.exp(1j * np.angle(Y)), n=len(x))
        y = sorted_x[np.argsort(np.argsort(y))]
    return y


def multichannel_surrogate(path, kind, rng=RNG):
    """Surrogates of one song's (M, d) path.

    'shift'  : one random circular time shift for all channels (keeps every
               within-song relation, destroys alignment to the song's start/end).
    'iaaft_joint' : Prichard-Theiler shared random phases, then rank-adjust
               each channel (keeps auto- and approx. cross-spectra and values).
    'iaaft_indep' : independent IAAFT per channel (destroys channel coupling).
    'ar1'    : AR(1) per channel with the channel's lag-1 coefficient,
               rescaled to the channel's mean and SD.
    """
    M, d = path.shape
    if kind == 'shift':
        s = rng.integers(1, M)
        return np.roll(path, s, axis=0)
    if kind == 'iaaft_joint':
        ph = rng.uniform(0, 2 * np.pi, M // 2 + 1); ph[0] = 0
        if M % 2 == 0: ph[-1] = 0
        return np.column_stack([iaaft(path[:, j], rng, shared_phase=ph) for j in range(d)])
    if kind == 'iaaft_indep':
        return np.column_stack([iaaft(path[:, j], rng) for j in range(d)])
    if kind == 'ar1':
        out = np.empty_like(path, dtype=float)
        for j in range(d):
            x = path[:, j] - path[:, j].mean()
            phi = np.clip((x[:-1] @ x[1:]) / (x @ x + 1e-12), -0.99, 0.99)
            e = rng.standard_normal(M)
            y = np.empty(M); y[0] = e[0] / np.sqrt(1 - phi ** 2)
            for i in range(1, M):
                y[i] = phi * y[i - 1] + e[i]
            y = (y - y.mean()) / (y.std() + 1e-12)
            out[:, j] = path[:, j].mean() + y * path[:, j].std()
        return out
    raise ValueError(kind)


def shared_shape_strength(P):
    """R = ||mean centred path||^2 / mean ||centred path||^2  (0 = no shared shape, 1 = identical)."""
    Pc = P - P.mean(axis=1, keepdims=True)
    num = (Pc.mean(axis=0) ** 2).sum()
    den = (Pc ** 2).sum(axis=(1, 2)).mean()
    return num / den


def copula_null(X, n_sim=99, rng=RNG, stats=('ci', 'sil', 'dip'), post=None):
    """Gaussian-copula null: like gaussian_null, but every coordinate keeps its
    exact empirical marginal (e.g. integer pitches, onset counts, 0/0.5/1
    consonance shares). Latent normal scores are jointly Gaussian with the
    data's rank-correlation structure, so the null is unimodal (no types) yet
    matches the data's marginals, smoothness and channel coupling.
    """
    from scipy.stats import norm as _N
    shp = X.shape
    Xf = X.reshape(len(X), -1).astype(float)
    n, p_ = Xf.shape
    R = (np.argsort(np.argsort(Xf, axis=0), axis=0) + 0.5) / n
    Z = _N.ppf(R)
    Cz = np.cov(Z, rowvar=False)
    post = post or (lambda W: W)
    Xo = post(X).reshape(n, -1)
    obs = {}
    if 'ci' in stats: obs['ci'] = cluster_index(Xo)
    if 'sil' in stats: obs['sil'] = best_silhouette(Xo)[1]
    if 'dip' in stats: obs['dip'] = dist_dip(pdist_euclid(Xo))[0]
    sims = {k: [] for k in obs}
    for _ in range(n_sim):
        Zs = rng.multivariate_normal(np.zeros(p_), Cz, size=n, method='eigh')
        U = _N.cdf(Zs)
        Y = np.column_stack([np.quantile(Xf[:, j], U[:, j], method='inverted_cdf') for j in range(p_)])
        Y = post(Y.reshape(shp)).reshape(n, -1)
        if 'ci' in obs: sims['ci'].append(cluster_index(Y))
        if 'sil' in obs: sims['sil'].append(best_silhouette(Y)[1])
        if 'dip' in obs: sims['dip'].append(dist_dip(pdist_euclid(Y))[0])
    pv = {}
    for k, v in sims.items():
        v = np.array(v)
        pv[k] = ((1 + np.sum(v <= obs[k])) if k == 'ci' else (1 + np.sum(v >= obs[k]))) / (1 + len(v))
    return obs, pv
