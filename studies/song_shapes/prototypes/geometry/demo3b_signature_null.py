"""Demo 3b: is the chorales' apparent signature-space clusterability real?
OUR INFERENCE. Reuses chorale_paths.npz written by demo3_chorales.py.
Compares the Gaussian path-space null with a Gaussian-copula null that keeps
each coordinate's exact (discrete, skewed) marginal; then checks outliers.
"""
import numpy as np
import common as C

rng = np.random.default_rng(33)
d = np.load('chorale_paths.npz', allow_pickle=True)
P = d['P']; n = len(P)
Pz = (P - P.mean(axis=(0, 1))) / P.std(axis=(0, 1))
shape = lambda Z: Z - Z.mean(axis=1, keepdims=True)
def sigz(Z):
    S = np.array([C.signature(z, 3, time_aug=True) for z in shape(Z)])
    return (S - S.mean(0)) / (S.std(0) + 1e-12)
def sig2z(Z):
    S = np.array([C.signature(z, 2, time_aug=True) for z in shape(Z)])
    return (S - S.mean(0)) / (S.std(0) + 1e-12)
for nm, post in [('signature level 3', sigz), ('signature level 2', sig2z), ('L2 shape', lambda Z: shape(Z))]:
    _, pg = C.gaussian_null(Pz, n_sim=99, rng=rng, post=post)
    _, pc = C.copula_null(Pz, n_sim=99, rng=rng, post=post)
    print(f'{nm:18s} Gaussian null p: ci {pg["ci"]:.2f} sil {pg["sil"]:.2f} dip {pg["dip"]:.2f} | '
          f'copula null p: ci {pc["ci"]:.2f} sil {pc["sil"]:.2f} dip {pc["dip"]:.2f}')
S = sigz(Pz)
nrm = np.linalg.norm(S, axis=1)
print('signature-L3 norms: median %.1f, max %.1f; top-5 songs carry %.0f%% of total squared norm'
      % (np.median(nrm), nrm.max(), 100 * np.sort(nrm ** 2)[-5:].sum() / (nrm ** 2).sum()))
keep = nrm < np.percentile(nrm, 95)
_, pg = C.gaussian_null(Pz[keep], n_sim=99, rng=rng, post=sigz)
print('after dropping the 5%% largest-norm songs, Gaussian null p: ci %.2f sil %.2f dip %.2f' % (pg['ci'], pg['sil'], pg['dip']))
names = d['names']
top = np.argsort(nrm)[-6:][::-1]
print('largest signature-norm songs:', [(str(names[i])[:30], round(float(nrm[i]), 1)) for i in top])
print('  their density level (z) and register level (z):',
      [(round(float(Pz[i, :, 1].mean()), 2), round(float(Pz[i, :, 0].mean()), 2)) for i in top])
print('  their within-song SD of density vs corpus median: %.2f vs %.2f'
      % (np.median([Pz[i, :, 1].std() for i in top]), np.median(Pz[:, :, 1].std(axis=1))))
S2 = sig2z(Pz); n2 = np.linalg.norm(S2, axis=1); keep2 = n2 < np.percentile(n2, 95)
_, pg = C.gaussian_null(Pz[keep2], n_sim=99, rng=rng, post=sig2z)
print('signature level 2 after dropping 5%% largest-norm songs, Gaussian null p: ci %.2f sil %.2f dip %.2f' % (pg['ci'], pg['sil'], pg['dip']))
