# Round 1: the Geometer (run 18)

6,500 Hooktheory clips (4,000 songs) against 2,240 engine section windows (run 18 builds, 40 a song). The grammar's 8-bar window; no feature reads beat position. ρ: Spearman with inf_Hpc, unison_share, ln N, one clip a song. Stability: Spearman between two clips of one song (2,500 songs); for comparison inf_Hpc 0.41, unison_share 0.39, ln N 0.32, pitch_rep3 0.28, gr_recip 0.13. No outcome read.

Dropped: shuffle-normalised LZ compression (ρ +0.83 with pitch_rep3), a pitch–duration Lévy area (noise), similarity-weighted pitch diversity (+0.87 with range).

## 1. Near misses (a metric neighbourhood of figures): the "simpler pitch" candidate
Each 4-note figure is a point (its three intervals). `nm_near` is the share whose nearest earlier figure is 1 or 2 semitones off (city block): a figure back with one note nudged, neither repeated nor new.
- Real 0.167, engine 0.267 (median), AUC 0.29. Every engine song sits at 0.22 to 0.31.
- ρ +0.16, +0.26, +0.08 (pitch_rep3 −0.33, gr_recip +0.20). Stability 0.19.
- Pitch simplicity as **clean categories**, not few pitches: a tune learnt by ear returns a figure exactly or moves on; a near miss is the confusable variant transmission wears away. The engine overshoots hits on every count-based "simpler pitch" lead, yet makes 60% more near misses: crowded, not clean. Within artist I expect fewer near misses with more uptake (about −0.010 per SD; a guess).

## 2. Topology: H0 persistence of the pitch-state cloud
Points are the 3-note states (p_t, p_t+1, p_t+2); `tp_h0` is the mean minimum-spanning-tree edge (total 0-dimensional persistence per state; key-free). How far apart are the places the tune visits?
- Real 2.84, engine 2.23, AUC 0.73.
- ρ +0.20, −0.42, −0.26 (range +0.55, nm_near −0.52). Stability 0.21.
- The engine packs its states tightly: with the 1/f slope, it wiggles without travelling.

## 3. Group action: dihedral orbits of figures
Add inversion, retrograde and retrograde-inversion to transposition. `go_xform`: share of figures that recur only as a mirrored or reversed earlier one.
- Real 0.091, engine 0.133, AUC 0.37.
- ρ −0.04, +0.14, +0.05 (gr_recip +0.54: partly shuttling). Stability 0.12, weak.
- Development by transformation, which repetition counts cannot see.

All three added to a 10-feature realness base: 5-fold AUC 0.901 to 0.908. Their case rests on the uptake search.

```python
# /home/claude/scratch_geo/final_geo18.py (checked identical to the probes on 300 clips)
import math, numpy as np
from scipy.spatial.distance import pdist, squareform, cdist
from scipy.sparse.csgraph import minimum_spanning_tree

def window(notes):                      # = features13.window; skip the clip if len(window) < 12
    notes = sorted([n for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))
    if not notes: return []
    b0 = math.floor(notes[0][0] / 4) * 4
    return [(o - b0, d, p) for o, d, p in notes if o - b0 < 32]

def figures(p):                         # p = MIDI pitches of the window, in (onset, pitch) order
    iv = np.clip(np.diff(p), -12, 12)
    return np.array([iv[i:i + 3] for i in range(len(iv) - 2)])

def nm_near(p):
    X = figures(p); D = cdist(X, X, 'cityblock')
    nn = np.array([D[t, :t].min() for t in range(1, len(X))])
    return float(np.mean((nn > 0) & (nn <= 2)))

def tp_h0(p):
    X = np.array([p[i:i + 3] for i in range(len(p) - 2)], float); n = len(X)
    D = squareform(pdist(X)); D = np.where((D == 0) & ~np.eye(n, dtype=bool), 1e-9, D)
    w = minimum_spanning_tree(D).toarray(); w = w[w > 0]; w[w < 1e-6] = 0
    return float(w.sum() / (n - 1))

def go_xform(p):
    F = [tuple(int(v) for v in f) for f in figures(p)]
    orb = lambda f: frozenset({(f[0], f[1], f[2]), (-f[0], -f[1], -f[2]), (-f[2], -f[1], -f[0]), (f[2], f[1], f[0])})
    seen, seen_orb, x = set(), set(), 0
    for k, f in enumerate(F):
        o = orb(f)
        if k > 0 and f not in seen and (o & seen_orb): x += 1
        seen.add(f); seen_orb |= o
    return x / (len(F) - 1)
# engine windows: each build's notes [on, pitch, dur, section, ...] / BEAT, split by section, re-zeroed, same window
```
