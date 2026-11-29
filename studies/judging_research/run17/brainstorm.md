# Run 17 brainstorm (29 Nov 2026, the 10:17 ET pass; notes first, no paper)

Three imaginers and the Skeptic, from the notes (brief: brief_for_agents.md). No outcome was read by any of them. One slip, said plainly: the Skeptic opened formulas_ledger.json whole and saw the discovery numbers of a few early ledger formulas (numbers already in earlier reports) before reading names only; no new outcome was read. The rounds are below verbatim (each is also its own file beside this one).

| Who | Proposal | After the Skeptic | Where it went (chair.md) |
|---|---|---|---|
| Geometer | 1. Pitch-transition graph gr_ (shuttling a-b-a: gr_recip; loops gr_cyc; mixing gap gr_gapV) | gr_gapV dropped (pitch spread); gr_recip, gr_cyc kept | search17 grammar; engine_gap17 gate trial (P4, P5) |
| Geometer | 2. 1/f slope of the pitch line sp_beta (Fourier over time) | kept for the grammar by the chair (Skeptic: add all); sp_beta_t dropped (a note count) | search17 grammar; engine gap reading |
| Geometer | 3. Smoothness on the self-similarity graph gs_r_on_p | dropped by the Geometer (adds nothing to realness) | not used |
| Listener | L1. Regression to the mean (successive intervals fixed by pitch's lag-1 autocorrelation) | algebra; restated as "pitch is Markov": median ρ2 − ρ1² = 0 ± 0.05; uptake reading withdrawn | universals17 (notes) |
| Listener | L2. A phrase closes on a note twice as long (Jacoby 2024's 1:1:2) | coarse; transcribers' choice; reading only | universals17 (reading) |
| Listener | L3. Information rate is conserved: slope of ln notes/s on ln bits/note = −1 | not a renaming as a slope; reliability-corrected; uptake reading withdrawn | universals17 (the lead law) |
| Inventor | O1. The pitch attractor: bits each note's context restores against ±1, ±2 slips | not the lead family; too costly for the grammar; restated per SD | peak17 (notes) and **counted** within artist |
| Inventor | O2. The rhythm attractor (one gap doubled or halved) | a null cannot be killed at this power | notes only (not run) |
| Inventor | O3. The world's own edits: two arrangers' Lakh files (P11-5) | the share restored is repetition | notes only (not run) |
| Skeptic | The run 16 renaming test is the right control set; treat it as a kill test; budget K = 2 (it and O1) | | rename17 and peak17 counted |

---


## round1_geometer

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

## round1_listener

# Round 1, the Listener: three numeric laws, derived before any hit value

**Looked at.** Engine builds (run17 d_50 to d_61, up to 150 each) for engine readings. On hits, only clip lengths in Hooktheory.json.gz (26,175 clips, median 41 notes). No law value was computed on any hit or Lakh melody. Values come from derivations or world counts, none from runs 15 to 16. Notes are (on, dur, pitch) in beats.

**Law 1. Regression to the mean is enough.**
A voice has a home range and the ear tracks its centre, so pitch should be an AR(1) pull to the mean. Von Hippel and Huron found this explains "leap then turn back" across cultures. Then the correlation of successive intervals is fixed by pitch's lag-1 autocorrelation: **r1 = −(1 − ρ1)/2**.
Prediction: median residual **0 ± 0.05**; slope of r1 on ρ1 across songs **0.5 ± 0.15**.
Kill: either outside its range on Hooktheory. Positive means step inertia; negative, real gap-fill.
Engine: residual +0.034, slope 0.51. Meets it.
Uptake: nearer the curve, easier to learn by ear: **+0.01 per SD** of −|residual|.

**Law 2. A group closes on a note twice as long.**
All 39 groups in Jacoby et al. 2024 had rhythm priors at 1:1:1 and 1:1:2, with the long interval last most often in 31. So a breath group should end in the 2:1 category.
Prediction: the median closing ratio is **2.0**, inside **[1.41, 2.45]** (the midpoints to 3:2 and 3:1). As a ratio it is tempo-free: the slope of ln(ratio) on ln(beat_sec) lies **within ±0.3**.
Kill: either outside its range.
Engine: 2.00 (IQR 1.42 to 2.00). Meets it.
Uptake: **+0.01 per SD** of −|ln(ratio/2)|.

**Law 3. Information rate is conserved.**
A listener's channel is fixed, so notes carrying more bits must come slower. McBride et al. predict only the sign; a fixed capacity gives the value. Across songs, the slope of ln(notes per second) on ln(bits per note) is **−1 ± 0.3**.
Kill: above −0.7 (rate not conserved) or below −1.3.
Engine: −0.16 pooled, about 0 within each song (−0.03 to +0.04). **The engine misses it**: it sets tempo and note choice separately.
Uptake: within artist, bits a second nearer the artist's median, **+0.01 per SD**. Test it with inf_Hjoint held, so it is not "less information a note" renamed.

Lakh replicates with no vote. The engine passes laws 1 and 2; law 3 is the one it can learn from.

## Recipes

```python
# Law 1: first 60 notes, need >= 30 notes and non-constant pitch
p = pitch[:60]; x = p - p.mean(); g0 = (x*x).mean()
rho1 = (x[1:]*x[:-1]).sum()/len(x)/g0
d = np.diff(p); r1 = np.corrcoef(d[:-1], d[1:])[0,1]   # unisons count as 0
resid = r1 - (-(1 - rho1)/2)
# law: median(resid) in [-0.05, 0.05]; OLS slope of r1 on rho1 across songs in [0.35, 0.65]
```

```python
# Law 2: whole melody; phrase cut where next.on - (on + dur) >= 0.5 beat, or at a Hooktheory clip cut
# phrases of >= 4 notes; song needs >= 3 such phrases
ratio_phrase = dur[last] / median(dur[all but last])
song = median(ratio_phrase)
# law: median over songs in [1.41, 2.45]; slope of ln(song) on ln(beat_sec) in [-0.3, 0.3] (beat_sec 0.3 to 1.2 s)
```

```python
# Law 3: first 60 notes; songs with beat_sec 0.3 to 1.2 s
rate  = 59 / ((on[59] - on[0]) * beat_sec)                    # notes per second
bits  = H([(pitch % 12, round(dur*12)) for each note])        # plug-in joint entropy, bits per note (key-free)
b = OLS slope of ln(rate) on ln(bits) across songs
# law: b in [-1.3, -0.7]; reading: the same slope within artist (artist-demeaned)
```

## round1_inventor

# Round 1, the Inventor: the song as an attractor of singing by ear

Every culture passes songs by ear, and a mishearing is mostly a small step, one or two semitones. My objectives ask whether a melody's own context pulls each slip back. No covers, no genre values. The floor against blandness: a note earns only the bits it carries, so a drone scores 0.

**Pilot, seen (no outcome).** 300 Hooktheory 4/4 clips, 300 engine sections (24+ notes, first 60; run 17 builds, songs 50 to 61); 2.5 CPU minutes. Two candidates died:
- A leaky ear (causal self-cloze, 3 s half-life) gave +10.3 points, the same as with unlimited memory (+10.0). Memory adds nothing.
- Predictive information rate (P11-2 as a peak) is no peak: real songs score 0.435, below a coin flip.

```
shared: p = pitches (first 60 notes); edits = every note +-1, +-2 that changes an interval (clip +-12)
r = clip(round(2*log2(IOI/median IOI)), +-6); last IOI = median; percentile = share of edits strictly worse, ties half
leave-one-out cloze on a symbol x_k with neighbours a = x_{k-1}, b = x_{k+1} (ends = a marker), V = 25:
  P(x)     = (U_-k(x) + 0.5) / (L - 1 + 12.5)
  P(x|a)   = (B_-k(a,x) + P(x)) / (Bc_-k(a) + 1)
  P(x|a,b) = (T_-k(a,x,b) + P(x|a)) / (C_-k(a,b) + 1)
restored_k = 1 if P(x_k|a,b) > max over substitutes P(s|a,b), 0.5 if tied, else 0
A(x; subs) = mean_k [ -log2 P(x_k) * restored_k ]            # bits a listener's slip would get back
code: /tmp/claude-0/-home-claude-zeneng-pipeline/b767866a-3503-598e-b6d3-7c3e0253dddd/scratchpad/inv17/pilot2.py att(); pilot.py (E1, E2)
```

**O1. The pitch attractor (lead).** A(p; p_k ±1, ±2), on one-note edits. Pilot: real 0.777, engine 0.615, +16.2 points (bootstrap over engine songs 10.8 to 20.6). Every engine song sits below the real median; ρ with peak16's I1 only 0.42; +7.8 left with repetition, note count and I1 held; shuffled pitches 0.563.
- *Predictions, whole songs on peak16's sets:* real minus engine +8 ± 4 points (killed outside 4 to 12; peak16's whole-song gaps were about half its section-level ones). Residual after joint_rep4, n and I1: at least +3. Fresh clips against sections: +16 ± 5.
- *Within artist:* songs taken up by others sit at least 1.5 percentile points above their artist's other songs (artist-demeaned). Killed if the 95% upper bound is below +1.5.

**O2. The rhythm attractor.** A(r; r_k ± 2), on one-rhythm edits (one IOI doubled or halved). Pilot: real 0.593, engine 0.678. The engine's rhythms restore themselves better.
- *Predictions:* whole songs, real minus engine −5 ± 4 (killed outside −9 to −1). Within artist, no difference: killed if the 95% interval lies wholly outside ±1 point. Engine: do not tune rhythm toward self-restoration.

**O3 (strange; carries P11-5). The world's own edits.** Two arrangers' Lakh files of one song are a natural neighbourhood. Prediction: notes the second file keeps were restored in the first file's skyline more often than notes it changed, by at least 10 points (killed below +3). Within artist: the plain share restored (the mean of restored_k) is higher for covered songs by at least 1.0 point (killed if the upper bound is below 1.0).

```
O3: pairs = Lakh songs with >= 2 files (run12 canal_pilot, 159); skyline both (lakh14.skyline), best of 12 transpositions;
    align by onset (|d| <= 0.125 beat); keep pairs with >= 60% of onsets matched; 'kept' = same pitch at a matched onset
    stat = mean restored_k (file A, kept) - mean restored_k (file A, changed); both orders A/B averaged
```

## round1_skeptic

# Round 1, the Skeptic (run 17)

1,785 random 4/4 Hooktheory clips (O1 on 657), no outcome read, law medians unprinted (scratchpad skep17.py). R² = rank regression on 14 grammar features.

**Geometer.** No uptake prediction. Add all to the grammar; the search can find them.
- gr_recip R² 0.34; gr_gapV 0.39 (distinct pitches +0.54: pitch spread); sp_beta 0.34 (turn_share −0.38; sp_beta_t tracks notes a beat); gs_r_on_p 0.31 (joint_rep3 −0.42).
- Sharper: partial distinct pitches and N.

**Listener.**
- Law 1 is algebra: the residual equals −(ρ2 − ρ1²)/2(1 − ρ1) (r 0.97 on hits). It asks only whether pitch is Markov; the slope 0.5 is built in. The uptake reading follows turn_share (−0.46), beside leap_recovery. Notes-only.
- Law 2 is new (R² 0.07) but coarse: 69% of song ratios sit exactly on 1, 1.5, 2, 3 or 4; 37% of clips lack three phrases. Lengths before rests are transcribers' choices; the engine's 2.00 is its lyric-line ending. Notes-only.
- Law 3 is inf_bpb over beat_sec (r 0.94). Its uptake reading is artist-typicality of a killed number (6 bits a second), and a quarter of clips have beat_sec outside 0.4 to 0.9 s, where half/double readings live. Notes-only. Noisy 60-note entropy pulls the slope toward 0.

**Inventor.**
- O1 is not the lead (unison −0.28, inf_Hpc −0.09, joint_rep3 +0.42, R² 0.32). Too costly for the grammar: no search finds it. Transcribers snap to the scale, helping ±1 restorations. "1.5 points" is 0.09 SD: restate per SD; hold joint_rep3, N, source.
- O2's null cannot be killed at this power. Notes-only.
- O3's share restored is repetition (pitch_rep3 +0.67, R² 0.58); arrangers differ in which part is on top, not in slips. Notes-only.

**Renaming test.** Controls fit: inf_Hpc and beat_sec give R² 0.21 on unison; notes a beat, inf_Hjoint and pitch_rep3 add 0.01. Confounds lie elsewhere:
1. Every song sat in a discovery set that picked unison_share (5 of 12 ledger formulas); +0.018 was read on the run 16 third. A pass is weak: treat it as a kill test (β < −0.005).
2. Popular songs get more sections transcribed: hold log note count.
3. Skyline repeats are accompaniment: Hooktheory alone as first reading.
4. Covers accrue with age: hold year within artist.

**Budget, K = 2 (bar .025).** 1. The renaming test as frozen. 2. O1 on all songs, its per-SD prediction frozen first (power about 0.25). The rest: grammar or notes-only.

## round2_geometer

# Round 2: the Geometer (run 17)

**Accept.** The Skeptic's R² values (0.31 to 0.39 on 14 grammar features) say none of my features is a renaming, but each overlaps the grammar by about a third. gr_gapV is mostly pitch spread (ρ +0.54 with distinct pitches; mine was the same). sp_beta_t tracks note count (my ρ with N was −0.42). Both leave the proposal. Agreed: any reading of these should hold distinct pitches and N.

**Contest.** "No uptake prediction" is by design. A direction written before the search picks would be a baseless guess; the prediction belongs with any pick. gs_r_on_p does not deserve a place either way: it adds nothing to realness (CV 0.892).

**Enter this pass:** the pitch-transition graph, `gr_recip` and `gr_cyc`. It is the one family new to the grammar, and its lead feature, gr_recip, is the most independent (largest |ρ| 0.35, with pitch_sd). sp_beta waits for a later pass.

## round2_listener

# Round 2, the Listener

**Accept.**
- Law 1 is algebra. It asks only whether pitch is Markov, and its slope is built in. I drop the slope and keep one number: the median of ρ2 − ρ1² is **0 ± 0.05**.
- Law 1's uptake reading follows turn_share, so I withdraw it.
- Law 2 is coarse, and lengths before rests are the transcribers' choice.
- Law 3's uptake reading is artist-typicality of a killed number, so I withdraw it.

**Contest.** Law 3 is a slope, not inf_bpb's level, so r 0.94 with inf_bpb over beat_sec does not make it a renaming. But noisy entropy does pull the slope toward 0. Change now: keep beat_sec between 0.4 and 0.9 s. Correct the slope by the reliability of ln(bits): Spearman-Brown on notes 1 to 30 against notes 31 to 60. The prediction on the corrected slope stays **−1 ± 0.3**, and the kill stays above −0.7.

**Test this pass, notes only.** Law 3 first, since the engine misses it. Then Law 1 (Markov). Report Law 2 as a reading only: the share of phrases in the 2:1 category, with no vote.

## round2_inventor

# Round 2, the Inventor

**I accept** these points:
- The within-artist claim is restated per SD, with joint_rep3, log note count and source held.
- Snapping to the scale may help ±1 restorations within artist.
- O2 becomes notes-only.
- O3's unweighted share restored is repetition, so O3 becomes notes-only.

**I contest** two points:
- O1 was never meant as the lead. Being far from unison_share is its point.
- Its gap over the engine survives with I1 and repetition held (+7.8 points). Both sources are on the scale, so snapping cannot explain that gap.

**O1, the counted prediction.** Fit z(O1 song score) within artist on z(y_foreign). The coefficient is **+0.015 per SD** (positive), with the controls above. It is killed if +0.015 lies outside β ± 1.96 SE. I keep it small because peak_o3 gave +0.007.

```
Hooktheory: each 4/4 clip with >= 24 notes, its first 60 notes -> O1 percentile; song = mean over scored clips
Lakh: skyline cut into consecutive 32-beat (8-bar) windows from the first note; windows with >= 24 notes,
      first 60 notes each, at most the first 8 windows -> O1 percentile; song = mean over windows
O1 = att(p, [0,-1,1,-2,2]) percentile over edits ±1, ±2 (experiments/peak17/pilot2.py)
```
