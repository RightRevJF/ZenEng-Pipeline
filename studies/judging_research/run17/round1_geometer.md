# Round 1: the Geometer (run 17)

Checked on 3,477 random 4/4 Hooktheory clips (raw notes, 8-bar window) against 2,400 engine section windows (songs 50 to 61, 60 builds each; 62 and 66 not built yet). About 1 CPU minute; no outcome read. AUC: real against engine (below 0.5, the engine is higher). ρ: Spearman with inf_Hpc, unison_share and N on real clips. CV: 5-fold logistic AUC for real against engine, over a base of inf_Hpc, unison_share, N, turn_share, step_share, ioi_cv and rhythm_rep3 (0.891).

Dropped: the raw graph gap (ρ −0.76 with distinct pitches), self-similarity effective rank (−0.91 with pitch_rep2), ordinal patterns, a hyperbolic pitch-duration distance (+0.95 with leap_share), rhythm dilation, pitch-rhythm kernel alignment.

## 1. The pitch-transition graph (gr_), new to the grammar
The nodes are pitches and the edges are moves; transposing does not change the graph. The family asks whether the line shuttles over one edge (a-b-a) or moves on and comes back another way.
- `gr_recip`: real 0.62, engine 0.76, AUC 0.352 (0.30 to 0.40 by song). ρ is −0.29, +0.06 and +0.19 (+0.23 with turn_share). The engine shuttles between neighbouring notes.
- `gr_gapV`, mixing speed relative to a straight line: real 2.69, engine 2.25, AUC 0.588. ρ is +0.47, −0.28 and +0.28.
- Family CV: 0.891 to 0.903.

## 2. The 1/f slope of the pitch line (sp_), Fourier over time
Fourier over the note sequence, not pitch classes. A power spectrum ignores shifts in time and transposition, so beat position and key cannot enter. Low β: noise-like wiggle; high β: slow drifts.
- `sp_beta`: real 0.90, engine 0.47, AUC 0.655 (0.59 to 0.73). ρ is +0.31, +0.10 and −0.10 (−0.40 with turn_share). CV: 0.891 to 0.900. The engine's lines wiggle without travelling.
- `sp_beta_t`, sampled every quarter beat: real 1.61, engine 1.51, AUC 0.615 (ρ −0.42 with N).

## 3. Smoothness on the self-similarity graph (gs_), a spectral reading of the matrix
Each pair of 4-note figures is linked by how alike their pitch shapes are. The measure is how much the rhythm changes across those links (a Laplacian quadratic form; 1 means shape and rhythm are unrelated). It asks whether a returning shape brings its rhythm back with it.
- `gs_r_on_p`: real 0.90, engine 0.95, AUC 0.398 (0.34 to 0.47). ρ is +0.07, +0.13 and −0.17 (−0.42 with joint_rep3).
- CV 0.892: it adds nothing to realness, so its case rests on the uptake search.

```python
# probe: /tmp/claude-0/-home-claude-zeneng-pipeline/b767866a-3503-598e-b6d3-7c3e0253dddd/scratchpad/geo17final.py
# missing values on real clips: gr_recip 0.1%, gr_gapV 0.7%, sp_beta 1.1% (one-pitch windows), gs_ 0%
# shared: w = F13.window(notes) (4 beats a bar); skip the window if len(w) < 12 (as in the grammar)
# on, du, p = arrays of onset (beats), duration (beats), MIDI pitch, sorted by (on, p); N = len(w)
# ioi_full[i] = on[i+1]-on[i] for i < N-1, last = du[-1]; any value <= 0 is replaced by max(du[i], 1e-3)

# 1. gr_  (T = [(p[i], p[i+1]) for i in range(N-1) if p[i] != p[i+1]]; if T is empty, all gr_ = NaN)
cnt = Counter(T)
gr_recip = sum(c for (a,b),c in cnt.items() if (b,a) in cnt) / len(T)
nodes = set of pitches in T; V = len(nodes); und = {(min(a,b),max(a,b)) for a,b in T}
gr_cyc  = (len(und) - V + 1) / V                       # independent loops per pitch
if V >= 3:                                              # else gr_gapV = NaN
    W[a,b] += c; W[b,a] += c for each (a,b),c in cnt    # symmetric V x V move counts
    ev = sorted(eigvalsh(D^-1/2 W D^-1/2), reverse=True)  # D = diag(row sums of W)
    gr_gapV = (1 - ev[1]) / (1 - cos(pi/(V-1)))         # spectral gap / the gap of a path on V nodes

# 2. sp_  (if max(p) == min(p): NaN)
def beta(x):
    x = x - mean(x); P = abs(rfft(x))**2; k = arange(len(P)); m = (k >= 1) & (P > 1e-12)
    return NaN if m.sum() < 4 else -polyfit(log(k[m]), log(P[m]), 1)[0]
sp_beta   = beta(p)                                     # over note index
g = arange(0, 32, 0.25); idx = searchsorted(on, g, 'right') - 1
sp_beta_t = beta(where(idx >= 0, p[clip(idx, 0, None)], p[0]))   # sounding (or last-sounded) pitch, 128 samples

# 3. gs_  (M = N - 3 >= 9 always)
li = log2(ioi_full); iv = diff(p)
A[i] = iv[i:i+3]; B[i] = li[i:i+3]  for i in range(M)
Sp[i,j] = exp(-mean|A[i]-A[j]| / 2); Sp[i,i] = 0       # pitch-shape similarity of figures
Sr[i,j] = exp(-mean|B[i]-B[j]|);     Sr[i,i] = 0       # rhythm similarity (log IOI)
y = li[1:1+M]; x = iv[1:1+M]
gs_r_on_p = sum(Sp*(y[:,None]-y[None,:])**2) / sum(Sp) / (2*var(y))   # var(y) == 0 -> 0.0
gs_p_on_r = sum(Sr*(x[:,None]-x[None,:])**2) / sum(Sr) / (2*var(x))   # (reading; AUC 0.51)  var(x) == 0 -> 0.0
```
