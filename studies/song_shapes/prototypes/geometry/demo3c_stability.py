"""Demo 3c: bootstrap stability of k-means 'types' in each chorale geometry. OUR INFERENCE.
ARI between the full-data labels and labels from refits on bootstrap resamples
(compared on the resampled songs). Design threshold for 'stable types': ARI > 0.6.
"""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
import common as C
rng = np.random.default_rng(7)
d = np.load('chorale_paths.npz', allow_pickle=True)
P = d['P']; DA = d['DA']; n = len(P)
Pz = (P - P.mean(axis=(0, 1))) / P.std(axis=(0, 1))
Ps = Pz - Pz.mean(axis=1, keepdims=True)
S2 = np.array([C.signature(z, 2, time_aug=True) for z in Ps]); S2 = S2[:, S2.std(0) > 1e-9]; S2 = (S2 - S2.mean(0)) / S2.std(0)
spaces = {'L2 shape': Ps.reshape(n, -1), 'elastic amplitude MDS(5)': C.mds(DA, 5), 'signature L2 (z)': S2}
for nm, X in spaces.items():
    for k in (2, 3, 4):
        base = KMeans(k, n_init=20, random_state=0).fit(X)
        aris = []
        for b in range(50):
            idx = rng.choice(n, n, replace=True)
            kb = KMeans(k, n_init=10, random_state=b).fit(X[idx])
            aris.append(adjusted_rand_score(base.predict(X[idx]), kb.labels_))
        print(f'{nm:26s} k={k}: bootstrap ARI median {np.median(aris):.2f} (IQR {np.percentile(aris,25):.2f}-{np.percentile(aris,75):.2f})')
# reference: a structureless Gaussian with each space's own mean and covariance
for nm, X in spaces.items():
    Y = rng.multivariate_normal(X.mean(0), np.cov(X, rowvar=False), size=n, method='eigh')
    for k in (2, 3, 4):
        base = KMeans(k, n_init=20, random_state=0).fit(Y); aris = []
        for b in range(50):
            idx = rng.choice(n, n, replace=True); kb = KMeans(k, n_init=10, random_state=b).fit(Y[idx])
            aris.append(adjusted_rand_score(base.predict(Y[idx]), kb.labels_))
        print(f'GAUSSIAN NULL for {nm:26s} k={k}: bootstrap ARI median {np.median(aris):.2f}')
