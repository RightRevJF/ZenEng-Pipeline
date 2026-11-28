"""Demo 3: Bach chorales from the music21 corpus (public-domain music; music21 BSD-3).
OUR INFERENCE throughout: a worked example of the procedure, not a finding about
songs. Three computable proxy channels stand in for the palette:
  register    soprano MIDI pitch (mean of beat start and midpoint)
  density     onsets per quarter-note beat, all four parts
  consonance  share of the beat's two sample points where the soprano-bass
              interval class is in {0, 3, 4, 7, 8, 9} semitones (mod 12)
Each chorale is binned to M = 32 equal slices of normalised time (bin means).

Questions:
  Q1 shared shape: is the corpus mean path stronger than in surrogate corpora?
  Q2 types: do the paths cluster (L2, elastic, signature) beyond a Gaussian null?
  Q3 prediction: do continuous shape coordinates predict a label (here mode,
     major/minor, a stand-in outcome) beyond level-only features, by a
     permutation test? Do cluster dummies do as well?
  Q4 lead-lag: Levy areas between channels against coupling-destroying surrogates.
Run:  .venv/bin/python demo3_chorales.py [N]   (default N = 120)
"""
import sys, time
import numpy as np
from music21 import corpus
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import roc_auc_score
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
import common as C

N_WANT = int(sys.argv[1]) if len(sys.argv) > 1 else 120
M = 32
rng = np.random.default_rng(3)
CONS = {0, 3, 4, 7, 8, 9}


def sounding(events, x):
    for on, off, m in events:
        if on <= x < off:
            return m
    return None


def features(sc):
    parts = sc.parts
    if len(parts) != 4:
        return None
    ev = []
    for p in parts:
        e = []
        for n in p.flatten().notes:
            m = max(pp.midi for pp in n.pitches)  if p is parts[0] else min(pp.midi for pp in n.pitches)
            e.append((float(n.offset), float(n.offset + n.quarterLength), m))
        ev.append(e)
    T = int(np.floor(sc.highestTime))
    if T < 16:
        return None
    onsets = np.concatenate([[o for o, _, _ in e] for e in ev])
    reg, den, con = [], [], []
    for b in range(T):
        s_pts = [sounding(ev[0], b), sounding(ev[0], b + 0.5)]
        b_pts = [sounding(ev[3], b), sounding(ev[3], b + 0.5)]
        s_ok = [x for x in s_pts if x is not None]
        reg.append(np.mean(s_ok) if s_ok else np.nan)
        den.append(np.sum((onsets >= b) & (onsets < b + 1)))
        c = [((s - bb) % 12) in CONS for s, bb in zip(s_pts, b_pts) if s is not None and bb is not None]
        con.append(np.mean(c) if c else np.nan)
    X = np.column_stack([reg, den, con]).astype(float)
    for j in range(3):  # fill rests by nearest previous value
        col = X[:, j]
        idx = np.where(~np.isnan(col), np.arange(len(col)), 0)
        np.maximum.accumulate(idx, out=idx)
        col[:] = col[idx]
        col[np.isnan(col)] = np.nanmean(col)
    edges = np.linspace(0, T, M + 1)
    centres = np.arange(T) + 0.5
    return np.array([X[(centres >= edges[i]) & (centres < edges[i + 1])].mean(0) for i in range(M)])


# ------------------------------------------------------------------ load
s = time.time()
paths, modes, names = [], [], []
for sc in corpus.chorales.Iterator(numberingSystem='riemenschneider', returnType='stream'):
    try:
        f = features(sc)
        if f is None or np.isnan(f).any():
            continue
        k = sc.analyze('key')
        paths.append(f); modes.append(1 if k.mode == 'minor' else 0)
        names.append(sc.metadata.title if sc.metadata else '?')
    except Exception:
        continue
    if len(paths) >= N_WANT:
        break
P = np.array(paths); y = np.array(modes); n = len(P)
print(f'Loaded {n} four-part chorales in {time.time() - s:.0f}s; minor = {y.sum()}, major = {n - y.sum()}')
mu_c, sd_c = P.mean(axis=(0, 1)), P.std(axis=(0, 1))
Pz = (P - mu_c) / sd_c                                  # corpus-pooled z per channel
level = Pz.mean(axis=1)                                  # (n, 3) song-level levels
Ps = Pz - Pz.mean(axis=1, keepdims=True)                # shape = level removed
chan = ['register', 'density', 'consonance']

# ------------------------------------------------------------------ Q1
print('\n=== Q1. Shared shape strength R = |mean path|^2 / mean |path|^2 ===')
R = C.shared_shape_strength(Pz)
print(f'  real corpus R = {R:.3f}')
for kind in ['shift', 'iaaft_joint', 'ar1']:
    Rs = np.array([C.shared_shape_strength(np.array([C.multichannel_surrogate(p, kind, rng) for p in Pz]))
                   for _ in range(199)])
    print(f'  {kind:12s} surrogate corpora: median R {np.median(Rs):.3f}, 95th pct {np.percentile(Rs, 95):.3f}, '
          f'p = {(1 + np.sum(Rs >= R)) / 200:.3f}')
m = Ps.mean(0)
for j, c in enumerate(chan):
    print(f'  mean {c:10s} (z, level removed): first 3 bins {np.round(m[:3, j], 2).tolist()}, '
          f'middle {np.round(m[15:17, j], 2).tolist()}, last 3 bins {np.round(m[-3:, j], 2).tolist()}')

# ------------------------------------------------------------------ Q2
print('\n=== Q2. Types? Clusterability against a Gaussian null fitted in path space ===')
shape = lambda Z: Z - Z.mean(axis=1, keepdims=True)
obs, p = C.gaussian_null(Pz, n_sim=99, rng=rng, post=shape)
print('  L2 shape coordinates: cluster-index p=%.2f, best-silhouette p=%.2f, dist-dip p=%.2f' % (p['ci'], p['sil'], p['dip']))
sig = lambda Z: (lambda S: (S - S.mean(0)) / (S.std(0) + 1e-12))(
    np.array([C.signature(z, 3, time_aug=True) for z in shape(Z)]))
obs, p = C.gaussian_null(Pz, n_sim=99, rng=rng, post=sig)
print('  signature (level 3, time-augmented) coordinates: cluster-index p=%.2f, best-silhouette p=%.2f, dist-dip p=%.2f'
      % (p['ci'], p['sil'], p['dip']))
s = time.time()
DA, DP = C.elastic_matrix(list(Ps))
el = time.time() - s
print(f'  elastic distance matrix: {el:.0f}s for {n * (n - 1) // 2} pairs ({el / (n * (n - 1) / 2) * 1000:.1f} ms/pair)')
print('  dist-dip on elastic amplitude distances: dip=%.4f p=%.3f ; on phase distances p=%.3f'
      % (*C.dist_dip(DA), C.dist_dip(DP)[1]))
print('  dist-dip on L2 distances (raw p): p=%.3f' % C.dist_dip(C.pdist_euclid(Ps))[1])
np.savez('chorale_paths.npz', P=P, y=y, DA=DA, DP=DP, names=np.array(names))

# ------------------------------------------------------------------ Q3
print('\n=== Q3. Continuous coordinates vs cluster dummies, permutation-tested (label: minor mode) ===')
cv = StratifiedKFold(5, shuffle=True, random_state=0)
clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.5, max_iter=2000))
U, S, Vt = np.linalg.svd(Ps.reshape(n, -1) - Ps.reshape(n, -1).mean(0), full_matrices=False)
pcs = U[:, :5] * S[:5]
el_coords = C.mds(DA, 5)
ph_coords = C.mds(DP, 3)
lev = C.signature  # placeholder to keep names short
S2 = np.array([C.signature(z, 2, time_aug=True) for z in Ps])
km = KMeans(4, n_init=20, random_state=0).fit_predict(Ps.reshape(n, -1))
dummies = np.eye(4)[km]
sets = {
    'level only (3 channel means)': level,
    'L2 shape PCs (5)': pcs,
    'elastic amplitude MDS (5)': el_coords,
    'elastic phase MDS (3)': ph_coords,
    'signature L2, time-aug (%d)' % S2.shape[1]: S2,
    'k-means(4) cluster dummies': dummies,
    'level + elastic amplitude + phase': np.column_stack([level, el_coords, ph_coords]),
}


def cv_auc(X, lab):
    pr = cross_val_predict(clf, X, lab, cv=cv, method='predict_proba')[:, 1]
    return roc_auc_score(lab, pr)


NPERM = 199
for nm, X in sets.items():
    a = cv_auc(X, y)
    null = np.array([cv_auc(X, rng.permutation(y)) for _ in range(NPERM)])
    print(f'  {nm:38s} CV AUC {a:.2f}; permutation p = {(1 + np.sum(null >= a)) / (NPERM + 1):.3f}')
yr = rng.permutation(y)
print('  negative control (shuffled label), elastic amplitude: CV AUC %.2f' % cv_auc(el_coords, yr))

# ------------------------------------------------------------------ Q4
print('\n=== Q4. Lead-lag (Levy areas) between channels ===')
pairs = [(0, 1), (0, 2), (1, 2)]
A = np.array([C.levy_areas(p) for p in Ps])
for kind in ['iaaft_indep', 'iaaft_joint', 'shift']:
    Asur = np.array([np.mean([C.levy_areas(C.multichannel_surrogate(p, kind, rng)) for p in Ps], axis=0)
                     for _ in range(99)])
    for k, (i, j) in enumerate(pairs):
        obs_m = A[:, k].mean()
        pv = (1 + np.sum(np.abs(Asur[:, k]) >= abs(obs_m))) / 100
        print(f'  A({chan[i]}, {chan[j]}) mean {obs_m:+.3f} vs {kind:11s} surrogates: two-sided p = {pv:.2f}')
