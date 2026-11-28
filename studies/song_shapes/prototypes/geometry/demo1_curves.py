"""Demo 1: one-channel curves. OUR INFERENCE throughout (synthetic demonstration).

1a. k-means on smooth, structureless random curves returns the classic
    descending / ascending / arch / U centroids; the clusterability tests say
    "no clusters".
1b. One shape with random timing (pure phase variation): L2 k-means splits it
    into "early-peak" and "late-peak" types; the elastic split shows one
    amplitude shape plus a continuous phase coordinate.
1c. Three planted shapes with random timing: elastic distance recovers them
    better than L2, and the dist-dip test detects them (positive control).
1d. Type I error: repeat 1a with elastic distances.
"""
import time
import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score
import common as C

rng = np.random.default_rng(1)
M = 50
t = np.linspace(0, 1, M)
cos1, cos2 = np.cos(np.pi * t), np.cos(2 * np.pi * t)


def corr(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def name_centroid(c):
    r1, r2 = corr(c, cos1), corr(c, cos2)
    if abs(r1) >= abs(r2):
        return ('descending' if r1 > 0 else 'ascending'), r1, r2
    return ('U (concave-up)' if r2 > 0 else 'arch'), r1, r2


print('=== 1a. k-means on smooth GP curves (N=300, M=50, length-scale 0.2) ===')
_, Xraw = C.gp_curves(300, M, 1, length=0.2, rng=rng)
Xraw = Xraw[:, :, 0]
X = C.centre_scale(Xraw)
km = KMeans(4, n_init=20, random_state=0).fit(X)
for c in km.cluster_centers_:
    nm, r1, r2 = name_centroid(c)
    print(f'  centroid ~ {nm:15s} corr with cos(pi t) {r1:+.2f}, cos(2 pi t) {r2:+.2f}')
U, S, Vt = np.linalg.svd(X - X.mean(0), full_matrices=False)
print('  first 3 principal components vs cosines: ',
      [round(abs(corr(Vt[k], np.cos((k + 1) * np.pi * t))), 2) for k in range(3)])
print('  variance share of first 3 PCs:', np.round(S[:3] ** 2 / (S ** 2).sum(), 3))
D = C.pdist_euclid(X)
print('  dist-dip (raw p-value) on L2 distances: dip=%.4f p=%.3f' % C.dist_dip(D))
s = time.time()
obs, p = C.gaussian_null(X[:, ::2], n_sim=99, rng=rng)
print('  NAIVE Gaussian null fitted to the normalised curves: cluster index p=%.2f, best silhouette p=%.2f, dip p=%.2f'
      % (p['ci'], p['sil'], p['dip']), f'({time.time() - s:.1f}s)')
obs, p = C.gaussian_null(Xraw[:, ::2], n_sim=99, rng=rng, post=C.centre_scale)
print('  CORRECT Gaussian null fitted to raw curves, same normalisation applied: cluster index p=%.2f, best silhouette p=%.2f, dip p=%.2f'
      % (p['ci'], p['sil'], p['dip']))
print('  -> k-means still returns 4 named shapes, but no test finds clusters.')

print('\n=== 1b. One late-peak shape, random timing only (N=120) ===')
proto = np.exp(-0.5 * ((t - 0.7) / 0.12) ** 2)
A = rng.normal(0, 2.0, 120)                       # warp strength, continuous
F = np.array([np.interp(C.random_warp(M, a), t, proto) for a in A])
F += rng.normal(0, 0.01, F.shape)
peak = t[F.argmax(1)]
lab = KMeans(2, n_init=20, random_state=0).fit_predict(C.centre_scale(F))
print('  L2 k-means (k=2) mean peak position per "type":',
      [round(float(peak[lab == k].mean()), 2) for k in range(2)])
paths = [f[:, None] for f in F]
s = time.time()
DA, DP = C.elastic_matrix(paths)
el = time.time() - s
DL2 = C.pdist_euclid(F)
print(f'  elastic matrix for 120 curves: {el:.1f}s ({el / (120 * 119 / 2) * 1000:.1f} ms per pair)')
print('  median L2 distance %.3f; median elastic amplitude distance %.3f; median phase distance %.3f'
      % (np.median(C.upper(DL2)), np.median(C.upper(DA)), np.median(C.upper(DP))))
# phase coordinate
QA, G, mu = C.karcher_align(paths, iters=4)
V = C.warp_tangent(G)
pc1 = np.linalg.svd(V - V.mean(0), full_matrices=False)[0][:, 0]
print('  |corr| of first phase-PC score with the true warp parameter: %.2f'
      % abs(np.corrcoef(pc1, A)[0, 1]))
amp_res = np.sqrt(((QA - QA.mean(0)) ** 2).sum(axis=(1, 2)).mean())
raw_res = np.sqrt(((np.array([C.srvf(p) for p in paths]) - mu) ** 2).sum(axis=(1, 2)).mean())
print('  SRVF spread before alignment %.3f -> after alignment %.3f (one amplitude shape)' % (raw_res, amp_res))
print('  dist-dip p on L2 distances %.3f; on elastic amplitude distances %.3f'
      % (C.dist_dip(DL2)[1], C.dist_dip(DA)[1]))

print('\n=== 1c. Three planted shapes + random timing (N=120): positive control ===')
protos = [np.exp(-0.5 * ((t - 0.7) / 0.12) ** 2),                       # late peak
          np.exp(-0.5 * ((t - 0.3) / 0.08) ** 2) + np.exp(-0.5 * ((t - 0.75) / 0.08) ** 2),  # two peaks
          t - 0.8 * np.exp(-0.5 * ((t - 0.5) / 0.1) ** 2)]                # ramp with a dip
truth = np.repeat([0, 1, 2], 40)
F3 = np.array([np.interp(C.random_warp(M, rng.normal(0, 1.2)), t, protos[k]) * rng.uniform(0.8, 1.2)
               for k in truth]) + rng.normal(0, 0.03, (120, M))
paths3 = [f[:, None] for f in F3]
DA3, DP3 = C.elastic_matrix(paths3)
DL3 = C.pdist_euclid(F3)
ari_l2 = adjusted_rand_score(truth, KMeans(3, n_init=20, random_state=0).fit_predict(F3))
ari_el = adjusted_rand_score(truth, AgglomerativeClustering(3, metric='precomputed', linkage='average').fit_predict(DA3))
ari_l2h = adjusted_rand_score(truth, AgglomerativeClustering(3, metric='precomputed', linkage='average').fit_predict(DL3))
print(f'  ARI: L2 k-means {ari_l2:.2f}; L2 average-linkage {ari_l2h:.2f}; elastic average-linkage {ari_el:.2f}')
print('  dist-dip p: L2 %.4f ; elastic amplitude %.4f' % (C.dist_dip(DL3)[1], C.dist_dip(DA3)[1]))

print('\n=== 1d. Type I error of dist-dip on elastic distances (null GP curves, N=60, 20 replicates) ===')
ps_el, ps_l2 = [], []
s = time.time()
for r in range(20):
    _, Xn = C.gp_curves(60, M, 1, length=0.2, rng=rng)
    Xn = Xn[:, :, 0]
    DAn, _ = C.elastic_matrix([x[:, None] for x in Xn])
    ps_el.append(C.dist_dip(DAn)[1]); ps_l2.append(C.dist_dip(C.pdist_euclid(Xn))[1])
print('  share of replicates with p < .05: elastic %.2f, L2 %.2f  (%.0fs)'
      % (np.mean(np.array(ps_el) < .05), np.mean(np.array(ps_l2) < .05), time.time() - s))
print('  median p: elastic %.2f, L2 %.2f' % (np.median(ps_el), np.median(ps_l2)))
