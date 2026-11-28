"""Demo 4: sliding-window persistence (Perea & Harer) as a recurrence score. OUR INFERENCE.
Score = maximum H1 persistence of the sliding-window point cloud of a 1-D
channel (ripser, MIT). High = the channel returns around a loop (verse-chorus
cycling); low = no recurrence. Synthetic songs only, plus chorale density.
Null for "recurrence": per-song AR(1) surrogates (keep lag-1 smoothness, no cycle).
"""
import numpy as np
from ripser import ripser
import common as C
rng = np.random.default_rng(4)

def sw_cloud(x, dim, tau=1):
    m = len(x) - (dim - 1) * tau
    X = np.array([x[i:i + dim * tau:tau] for i in range(m)])
    X = X - X.mean(1, keepdims=True)
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)   # point-wise centring + normalisation (SW1PerS style)

def h1_score(x, dim):
    dg = ripser(sw_cloud(x, dim), maxdim=1)['dgms'][1]
    return 0.0 if len(dg) == 0 else float(np.max(dg[:, 1] - dg[:, 0]))

M = 96
t = np.linspace(0, 1, M)
def cyc_song(n_cycles):   # verse low, chorus high, repeated, plus rising trend and noise
    return np.sin(2 * np.pi * n_cycles * t - np.pi / 2) + 0.8 * t + 0.25 * rng.standard_normal(M)
_, gp = C.gp_curves(40, M, 1, length=0.08, rng=rng)
_, gp2 = C.gp_curves(40, M, 1, length=0.2, rng=rng)
for nm, xs in [('3 verse-chorus cycles', [cyc_song(3) for _ in range(40)]),
               ('smooth GP, length 0.08', list(gp[:, :, 0])),
               ('smooth GP, length 0.20', list(gp2[:, :, 0]))]:
    sc = np.array([h1_score(x, dim=M // 3) for x in xs])
    sur = np.array([h1_score(C.multichannel_surrogate(x[:, None], 'ar1', rng)[:, 0], dim=M // 3) for x in xs])
    print(f'{nm:30s} H1 max persistence median {np.median(sc):.2f}; its AR(1) surrogates {np.median(sur):.2f}; '
          f'share of songs above their surrogate: {np.mean(sc > sur):.2f}')
d = np.load('chorale_paths.npz', allow_pickle=True)
den = d['P'][:, :, 1]
sc = np.array([h1_score(x, dim=6) for x in den])
sur = np.array([h1_score(C.multichannel_surrogate(x[:, None], 'ar1', rng)[:, 0], dim=6) for x in den])
print(f'chorale density (32 bins, window 6 bins ~ one phrase): median {np.median(sc):.2f} vs AR(1) {np.median(sur):.2f}; '
      f'share above surrogate {np.mean(sc > sur):.2f}')
