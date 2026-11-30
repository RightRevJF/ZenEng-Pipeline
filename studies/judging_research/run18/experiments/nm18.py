"""Run 18 Geometer, the family that enters the grammar: near misses (nm_). Notes only, no outcome.
feats(ns): ns = list of (onset_beats, duration_beats, midi_pitch) sorted by onset. As geo17.feats, it does NOT
window: the caller passes the grammar's window (features13.window via features14._with_bpb(4, ...)).
Each k-note figure is its (k-1) intervals (clipped to +-12; transposition removed). For each figure after the
first, d = city-block distance to the nearest EARLIER figure (overlaps allowed).
  nm_near  = share of 4-note figures with 0 < d <= 2 (back with one note nudged: neither repeated nor new)
  nm_near4 = the same on 5-note figures (4 intervals)
NaN when fewer than 12 notes (the grammar's floor)."""
import numpy as np

def _near(iv, k):
    X = np.array([iv[i:i + k] for i in range(len(iv) - k + 1)], float)
    if len(X) < 4: return np.nan
    D = np.abs(X[:, None, :] - X[None, :, :]).sum(2)
    nn = np.array([D[t, :t].min() for t in range(1, len(X))])
    return float(np.mean((nn > 0) & (nn <= 2)))

def feats(ns):
    ns = sorted([n for n in ns if n[1] > 0], key=lambda x: (x[0], x[2]))
    if len(ns) < 12: return {"nm_near": np.nan, "nm_near4": np.nan}
    p = np.array([n[2] for n in ns], int); iv = np.clip(np.diff(p), -12, 12)
    return {"nm_near": _near(iv, 3), "nm_near4": _near(iv, 4)}
