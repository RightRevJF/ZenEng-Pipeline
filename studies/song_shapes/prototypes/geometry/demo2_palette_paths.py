"""Demo 2: six-channel palette-like paths. OUR INFERENCE throughout (synthetic).

Channels (order): 0 intensity, 1 anticipation, 2 consonance, 3 register,
4 density, 5 surprise. Values are synthetic, not computed from music.

2a. Structureless coupled paths (6 channels mixed from 3 smooth latents):
    k-means on flattened paths or on signatures still returns "types";
    the Gaussian path-space null says there are none.
2b. Two planted lead-lag types (anticipation peaks BEFORE intensity, or
    AFTER it) under random per-song timing warps. Same channel profiles,
    different order. Lévy area (level-2 signature, no time channel) separates
    them; flattened L2 paths do not.
2c. Cost of signatures.
"""
import time
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, roc_auc_score
import common as C

rng = np.random.default_rng(2)
M, d = 48, 6
t = np.linspace(0, 1, M)

print('=== 2a. Null: 6 channels mixed from 3 smooth latents (N=200) ===')
mix = rng.normal(size=(d, 3))
_, P = C.gp_curves(200, M, d, length=0.25, rng=rng, mix=mix)      # (n, M, d)
Pz = (P - P.mean(axis=(0, 1))) / P.std(axis=(0, 1))
shape = lambda Z: Z - Z.mean(axis=1, keepdims=True)
sig3 = lambda Z: np.array([C.signature(z, 3, time_aug=True) for z in shape(Z)])
X_l2 = shape(Pz).reshape(200, -1)
S3 = sig3(Pz)
print('  signature level 3 with time channel: %d features per song' % S3.shape[1])
for name, X in [('flattened L2', X_l2), ('signature L3', S3)]:
    lab = KMeans(4, n_init=10, random_state=0).fit_predict((X - X.mean(0)) / (X.std(0) + 1e-12))
    print(f'  {name}: k-means(4) cluster sizes {np.bincount(lab).tolist()}')
s = time.time()
obs, p = C.gaussian_null(Pz[:, ::2, :], n_sim=49, rng=rng, post=lambda Z: shape(Z))
print('  Gaussian path-space null, L2 shape coordinates: cluster-index p=%.2f, silhouette p=%.2f, dip p=%.2f' % (p['ci'], p['sil'], p['dip']))
zsig = lambda Z: (lambda S: (S - S.mean(0)) / (S.std(0) + 1e-12))(sig3(Z))
obs, p = C.gaussian_null(Pz[:, ::2, :], n_sim=49, rng=rng, post=zsig)
print('  Gaussian path-space null, signature coordinates: cluster-index p=%.2f, silhouette p=%.2f, dip p=%.2f' % (p['ci'], p['sil'], p['dip']),
      f'({time.time() - s:.0f}s)')

print('\n=== 2b. Planted lead-lag types under random timing (N=160) ===')
def bump(c, w=0.10):
    return np.exp(-0.5 * ((t - c) / w) ** 2)
truth = np.repeat([0, 1], 80)
paths = []
_, bg = C.gp_curves(160, M, d, length=0.3, rng=rng)
for k in truth:
    c_int = rng.uniform(0.5, 0.8)
    lag = 0.15 if k == 0 else -0.15             # type 0: anticipation leads; type 1: lags
    base = 0.3 * bg[len(paths)]
    p = base.copy()
    p[:, 0] += 1.5 * bump(c_int)                # intensity peak
    p[:, 1] += 1.5 * bump(c_int - lag)          # anticipation peak
    p = C.warp_path(p, C.random_warp(M, rng.normal(0, 1.5)))
    paths.append(p)
paths = np.array(paths)
X = shape(paths).reshape(160, -1)
ari_l2 = adjusted_rand_score(truth, KMeans(2, n_init=20, random_state=0).fit_predict(X))
A = np.array([C.levy_areas(p) for p in paths])        # 15 channel pairs
A01 = A[:, 0]                                          # pair (intensity, anticipation)
S2 = np.array([C.signature(p - p.mean(0), 2, time_aug=False) for p in paths])
S2z = (S2 - S2.mean(0)) / (S2.std(0) + 1e-12)
ari_sig = adjusted_rand_score(truth, KMeans(2, n_init=20, random_state=0).fit_predict(S2z))
ari_area = adjusted_rand_score(truth, (A01 > np.median(A01)).astype(int))
print(f'  ARI: flattened L2 k-means {ari_l2:.2f}; signature level 2 (no time) k-means {ari_sig:.2f}; Levy area sign split {ari_area:.2f}')
print('  AUC of Levy area A(intensity, anticipation) for the type: %.2f' % roc_auc_score(truth, A01))
print('  mean A(int, ant): type "anticipation leads" %.3f, type "lags" %.3f' % (A01[truth == 0].mean(), A01[truth == 1].mean()))
print('  dist-dip p: flattened L2 %.3f ; Levy-area vector %.4f' % (C.dist_dip(C.pdist_euclid(X))[1], C.dist_dip(C.pdist_euclid(A))[1]))

print('\n=== 2c. Cost ===')
s = time.time()
for p in paths:
    C.signature(p, 3, time_aug=True)
print('  signature level 3, 7 channels incl. time, M=48: %.2f ms per song' % ((time.time() - s) / len(paths) * 1000))
