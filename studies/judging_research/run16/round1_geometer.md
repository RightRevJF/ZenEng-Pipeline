# Round 1: the Geometer (run 16)

How I checked: 4,000 random 4/4 within-artist Hooktheory clips (raw notes, cut to the features13.window 8 bars) against 3,360 engine section windows (60 builds a song from the run 16 build files). About 1 CPU minute. No outcome was read. "AUC" means real against engine (0.5 = no difference). ρ is the Spearman correlation on real clips with inf_Hpc, unison_share and N (the notes in the window). The probe is at /tmp/claude-0/-home-claude-zeneng-pipeline/04efbb51-08ee-5630-b0a2-3c5d95906c58/scratchpad/geo16c.py.

Already there, not new: the Z12 Fourier magnitudes are features13's dft1 to dft6. They do not change with key (ρ = 1.00 with my recomputation), but they are missing from UNIV. Admitting them is a one-line choice, not a new family. dft1 is the strongest of them (AUC 0.28), but its ρ with inf_Hpc is −0.61.

## 1. Repeat geometry: how the repeated notes are placed (rp_)
The lead is about how many repeated notes a melody has. This family asks what kind they are. In a chant, the repeats move on an even pulse, and the run ends on a lengthened note or leaves by a step. Filler repeats do neither.
- `rp_ioi_same`: real 0.50, engine 0.33, AUC 0.649. ρ is −0.05, +0.02 and +0.14. It is almost independent of unison_share.
- `rp_ioi_cv`: real 0.39, engine 0.60, AUC 0.32.
- `rp_end_long`: real 0.17, engine 0.33. `rp_exit_step`: real 0.64, engine 0.50.

Added to ioi_cv and unison_share, rp_ioi_same raises the cross-validated real-against-engine AUC from 0.761 to 0.785. It is the direct test of run 15's guess that a hit's repeats chant on a steady rhythm.
```
U = [on[i+1]-on[i] for i in range(N-1) if p[i+1]==p[i]]           # IOIs of repeated-note steps, in order
rp_ioi_same = mean(isclose(U[k+1],U[k]) for k) if len(U)>=2 else NaN  # rtol 1e-5
rp_ioi_cv   = std(U)/mean(U)  (population SD; len(U)>=2)
runs = maximal i..j with p[i]==...==p[j], j>i
rp_end_long  = mean(dur[j] > median(dur[i:j]) over runs)
rp_exit_step = mean(|p[j+1]-p[j]|<=2 over runs with j+1<N)
```

## 2. Fifths-circle phase motion (fz_)
Transposing a melody turns each Fourier coefficient by the same angle, so the difference in phase between two parts of a melody does not depend on key. Read on coefficient 5, it measures how far the tonal centre moves around the circle of fifths. Run 3 tried this on chords (R03-F1). Here it is on the melody.
- `fz_drift5`: real 0.062, engine 0.093, AUC 0.41. ρ is +0.24, +0.01 and −0.19. It adds 0.016 AUC over inf_Hpc.
- `fz_dom5` (the share of the spectrum's strength that sits on coefficient 5): real 0.64, engine 0.54, AUC 0.65. But its ρ with inf_Hpc is +0.45.
```
F(a,b)[k] = FFT_12( duration-weighted pc histogram of notes a..b-1, normalised to sum 1 )[k]
h = N//2; circ(x,y) = min(|x-y| mod 2pi, 2pi-|x-y| mod 2pi)/pi
fz_drift5  = circ(angle F(0,h)[5], angle F(h,N)[5])
fz_drift5w = fz_drift5 * min(|F(0,h)[5]|, |F(h,N)[5]|)
fz_dom5    = |F[5]| / sqrt(sum_{k=1..6} |F[k]|^2)   (whole window)
```

## 3. Contour barcode (ph_)
This is the persistence of the contour's valleys, read in semitones. It separates the turns that shape a melody from small wiggles. R10-I1 took the barcode's entropy over whole songs. This family thresholds the barcode in semitones and reads it on the window.
- `ph_jitter`: real 0.09, engine 0.18, AUC 0.33. ρ is −0.08, +0.09 and −0.03, and +0.37 with turn_share. On realness it adds nothing over turn_share, so its case rests on the uptake search alone.
- `ph_top`: real 0.86, engine 1.00.
- `ph_sig3`: ρ +0.65 with N, so it is mostly a note count. It is weak.
```
x = p with consecutive repeats merged
bars = finite 0-dim sublevel persistence of x (union-find in value order; when two basins merge, the one with the higher minimum dies: bar = x[i]-its min)
ph_jitter = sum(bars<3)/sum(bars); ph_sig3 = count(bars>=3); ph_top = max(bars)/range
```
