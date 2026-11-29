# Run 16 brainstorm (29 Nov 2026, the 02:17 ET pass; notes first, no paper)

Three imaginers and the Skeptic, from the notes (brief: brief_for_agents.md). No outcome was read by any of them. The rounds are below verbatim (each was written to its own file and is kept beside this one).

| Who | Proposal | After the Skeptic | Where it went (chair.md) |
|---|---|---|---|
| Geometer | 1. Repeat geometry rp_ (how repeated notes are placed: on an even pulse, ending long, leaving by step) | kept, with a value everywhere (add-one counts); merged with the Listener's Law 1 into one chant score | rp_ioi_same, rp_end_long, rp_exit_step in the search grammar; the chant score counted (chant16) |
| Geometer | 2. Fifths-circle phase motion fz_ (key-free phase drift of Fourier coefficient 5) | fz_dom5 dropped (≈ dft1); fz_drift5 kept as a grammar feature | search grammar, with the Z12 Fourier magnitudes z12_1..6 |
| Geometer | 3. Contour barcode ph_ (persistence of the contour's valleys) | ph_sig3 dropped (a note count); ph_jitter kept as a grammar feature | search grammar |
| Listener | L1. Repeated notes are chanted (+0.15 on hits; +0.02 within artist) | merged with rp_ioi_same; the hit level was partly seen | universals16 (notes) and chant16 (counted) |
| Listener | L2. A figure returns within a memory span (2.4 s; the lag in seconds, not bars) | the 2.4 s was fitted to the seen 2.3 s; only the tempo slope is a prediction | universals16 (notes) |
| Listener | L3. Repeats sit at the head of a phrase; the end moves | word-setting caveat accepted | universals16 (notes) |
| Inventor | I1. Self-cloze peak: every note implied by the rest of the song | renaming accepted (≈ joint repetition); the residual is the unseen prediction | peak16 (notes) |
| Inventor | I2. A rhythm peak (adjacent duration swaps) | folded into I1 as a reading | peak16 (notes, reading) |
| Inventor | I3. Form as a peak of predictive information (P11-2 as an objective), phrase swaps | phrase cut by rests follows the engine's lyric lines: cut every 8 notes instead; the counted test against covers dropped | peak16 (notes) |
| Skeptic | The lead is ρ −0.75 with inf_Hpc; cheapest kill: Hooktheory alone with inf_Hpc and tempo added; the non-4/4 clips are untouched | | lead16 readings |


---

## Round 1: the Geometer (run 16)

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

---

## Round 1, the Listener: three numeric laws about where repeats go

**What I looked at.** Only the engine builds (run16 b_50 to b_62, 60 builds each, about 450). No hit or Lakh values. The 2.3 s phrase and 8.9 bits/s were seen in run 15. Law 2 explains them after the fact, so they are not predictions. Window: the first 60 notes. Phrases are cut as in run 15 L1. Beat_sec must be 0.3 to 1.2 s.

**Law 1. Repeated notes are chanted (notes, plus uptake).**
A sung line repeats a pitch to carry syllables on one tone, as in recitation. So repeats should come on an even pulse. For each step from note i to i+1, call it even if the two IOIs (i to i+1, i+1 to i+2) are within 1.15 of each other. Quantity: share even among same-pitch steps minus share even among other steps. Hits: **+0.15 ± 0.08**, in both sources. Engine reading: +0.02 (0.34 against 0.32), so its repeats are filler.
Kill: below +0.07 on Hooktheory.
Uptake within artist: chanted repeats per note should beat plain unison_share. I predict **+0.02 log-odds per SD** above it, positive in both sources. Kill: zero or below on the fresh third.

**Law 2. A repeat comes back while the first copy is still in memory (notes only).**
Working memory holds about 4 chunks, and a comfortable beat is 0.6 s, so the span is 4 × 0.6 = **2.4 s**. That would explain the seen 2.3 s phrase. Also seen: 8.9 × 2.3 ≈ 20 bits a phrase, about 7 items of log2 7 bits. To be learned by ear, a figure must return within about one span.
Figure: 3 intervals plus 2 IOI ratios (rounded to 0.01), so it does not depend on key or metre. Lag: seconds back to its most recent earlier exact copy.
Hits: the median lag is **2.4 s, ±25% (1.8 to 3.0)**, and **at least 50% of copies come within 4.8 s**. The law is in seconds, so across songs the slope of ln(lag) on ln(beat_sec) is **below 0.5**. A bar law would give 1.
Engine reading: 10 s median, 14% within 4.8 s. It copies whole lines, not figures.
Kill: the median lies outside 1.8 to 3.0 s, or fewer than 50% of copies come within 4.8 s, or the slope is 0.5 or more.

**Law 3. Repeats sit at the head; the end moves (notes only).**
We recognise a figure from its start, as we do a word, so a returning phrase should keep its opening and change its close.
Quantity 1: for each pair of consecutive phrases of 4 or more notes, does the first pair of intervals match? Does the last pair? Pooled head-match divided by tail-match: **at least 1.5**.
Quantity 2: the mean position of same-pitch steps within a phrase (0 = start, 1 = end): **0.45 or less**.
Engine reading: ratio 0.81 (it rhymes tails) and position 0.50.
Kill: a ratio below 1.2, or a position above 0.47, on Hooktheory.

Lakh is a replication for all three laws and has no vote on any of them.

---

## Round 1, the Inventor: three intrinsic peaks

Objectives read only the song itself. Prototype (no outcome, 3 CPU minutes): 200 Hooktheory clips, 200 engine builds.

**Shared.** Interval i = clip(Δpitch, ±12). Rhythm r = clip(round(2·log2(IOI / median IOI)), ±6); the last IOI is the last note's duration. Percentile = share of neighbours scoring strictly worse, ties half.

**I1. Self-cloze: every note implied by the rest of the song.** f is the mean of log2 P(x_k | both neighbours) − log2 P(x_k), counted from the same song with note k left out. Constant and random melodies both score about 0, so the floor against blandness is built in, with no target value.
```
x = intervals, first 60 notes (at least 24)
P(x)     = (U−1+0.5)/(L−1+0.5·25)
P(x|a)   = (B−1+P(x))/(Bc−1+1)
P(x|a,b) = (T−1+P(x|a))/(C−1+1)
neighbours: every note ±1, ±2 semitones
```
Prototype: real 0.845, engine 0.762; real with shuffled pitches 0.55.
**Prediction: the real median beats the engine's by at least 6 points.**

**I2. A rhythm peak, the chant.** Same f on the joint symbol (i, r), alphabet 325. Neighbours: every swap of two adjacent unequal IOIs, with pitches fixed.
Prototype: real 0.833, engine 0.795. Rhythm alone: 0.867 against 0.841.
**Prediction: real minus engine is at least 3 points, and at least 3 points below I1's gap.** Then the engine's miss is pitch placement inside repeated rhythms, not the rhythms.

**I3 (the strange idea; P11-2 as an objective). Form as a peak of predictive information.**
```
phrases: first 80 notes; break at rest >= 0.5 median IOI or IOI >= 2.5 median
         phrases >= 3 notes; keep songs with 4 to 10 phrases
         each phrase's first interval -> start marker (swaps keep content)
f = sum over boundaries of LZ76(future) − LZ76(future | past)
neighbours: every swap of two phrases
```
Content is fixed, so no floor is needed. P11-2 died as a feature (run 12), never tried as a form peak.
Prototype: real 0.60, its shuffled orders 0.48. Engine 0.375, below its own shuffles (0.47): it repeats lines back to back.
**Predictions:**
- (a) Real minus engine is at least 15 points, with phrase count partialled out (engine 9.4 phrases, real 6.5).
- (b) Counted within artist (chair.md model): β = +0.02 per SD.

**Cost.** About 0.03 s per song each in pure Python; all three on 15,000 songs plus 1,200 builds take about 10 minutes on 2 cores. Scripts: scratchpad inv16/proto.py, proto2.py.

---

## Round 1, the Skeptic (run 16)

2,237 random 4/4 Hooktheory clips, 20 CPU seconds, no outcome read, law medians unprinted (scratchpad skep16.py).

**The lead first.** Repeated notes minus information a note correlates −0.75 with inf_Hpc and −0.65 with pc_entropy. The Hooktheory model holds neither, nor era, nor tempo.

**Geometer.**
- rp_ioi_same is not a renaming (+0.06 unison_share, +0.38 rhythm_rep4). Missing on 21% of clips (those without repeats): it selects on the lead's variable.
- fz_dom5 is nearly dft1 (−0.68). fz_drift5 tracks bar repetition (−0.44) and modulation, which follows era. ph_sig3 is a note count (+0.65).
- Add rp_, fz_drift5, ph_jitter to the grammar; count none.

**Listener.**
- Law 1's hit level was already seen: the Geometer measured repeat evenness on 4,000 real clips (0.50 vs 0.33). It is partly the lead (+0.36) and the same idea as rp_ioi_same (+0.31). Merge the two. Even repeats may be syllables in patter: control notes per beat.
- Law 2's 2.4 s was fitted to the seen 2.3 s. Half/double tempo entries add noise to beat_sec, pulling the slope toward 0: "below 0.5" passes too easily. Require the slope's CI to exclude 1 on both tempo halves.
- Law 3: "and the" pickups favour heads; the engine's rhymed line ends favour tails. Word setting. Notes-only.

**Inventor.**
- I1 is mostly joint repetition (+0.60 joint_rep4).
- All four notes-side predictions sit below numbers the prototype already showed: 8.3 ≥ 6, 3.8 ≥ 3, 4.5 ≥ 3, 22.5 ≥ 15.
- I3 cuts phrases at rests, the engine's lyric lines; Lakh phrases are band parts. Keep I3a notes-only, phrase count partialled.

**Budget.** A third gives power 0.26 for an effect of 0.02, even at K = 1. A pre-stated formula needs no discovery split: on all ~14,000 songs, 0.02 has power 0.48 at K = 2.

**K = 2** (bar .025):
1. The lead on the run 16 third, +0.03 (power 0.39).
2. The merged chant score on all songs, +0.02, holding unison_share, notes per beat and beat_sec; Lakh no vote.

Search picks stay estimates below 0.03 predicted. Drop I3b; the rest is notes-only.

**Cheapest kill of the lead.** Two thirds of the run 16 third were in run 15's discovery, so a pass is weak. One fit: Hooktheory alone, adding inf_Hpc and beat_sec. Kill if +0.03 lies outside the CI (β < +0.0006), or if β ≤ 0. Never-touched sample: 1,946 non-4/4 clips (sign only).

---

## Round 2: the Geometer replies

- **rp_ioi_same: keep it, give it a value everywhere, and merge it with the Listener's evenness score.** The Skeptic is right that leaving out clips without repeats selects on the lead. The new recipe adds one to each count, which pulls the share toward 0.5. A window with fewer than two repeated-note steps then gets the neutral 0.5 instead of a gap. Rechecked on the same 4,000 real clips and the engine windows: 0% missing (it was 24%), real 0.50 against engine 0.36, AUC 0.69. Spearman with unison_share is +0.05, with rhythm_rep4 +0.34 and with inf_Hjoint −0.29.
```
U = IOIs of repeated-note steps, in order; pairs = max(len(U)-1, 0)
same = count(isclose(U[k+1], U[k]))   # rtol 1e-5
rp_ioi_same = (same + 1) / (pairs + 2)
```
- **Drop:** fz_dom5 (≈ dft1), ph_sig3 (a note count), and rp_ioi_cv (overlaps rp_ioi_same).
- **Add as base features only:** fz_drift5 and ph_jitter, plus rp_end_long and rp_exit_step, each with the same +1/+2 adjustment. None of them gets a vote of its own.

---

## Round 2, the Listener: reply to the Skeptic

**Merge.** Law 1 and the Geometer's rp_ioi_same become one chant score. Let U be the IOIs of the same-pitch steps and V the IOIs of the other steps, each in order. Count su (adjacent U pairs that are equal, rtol 1e-5) and sv (the same for V).

chant = (su+1)/(max(len U−1,0)+2) − (sv+1)/(max(len V−1,0)+2), on the first 60 notes.

The first term is rp_ioi_same. Subtracting the second takes out general evenness (patter). Songs with few repeats score near 0.5 minus the second term, so every song has a value.

rp_ioi_same was seen on hits (0.50 against the engine's 0.33). The second term was not.

- Hits: **+0.12 ± 0.08**. Kill: below +0.04.
- Engine reading: +0.02.
- Within artist, on all songs, controlling for unison_share, notes per beat and beat_sec: **+0.02 log-odds per SD**. Kill: β ≤ 0.

**Law 2:** I keep it. The 2.4 s was fitted to the 2.3 s already seen, so only the slope is a prediction. Kill unless the slope's confidence interval excludes 1 in both tempo halves.

**Law 3:** I keep it as a reading of the notes only, with the word-setting caveat (pickup words favour phrase starts, rhymed line ends favour phrase ends).

---

## Round 2, the Inventor

**Kept as the pass's peak test: I1**, with joint_rep4 partialled out. I2 is folded into I1 as a reading, and I3b (the counted β) is dropped.

**Renaming.** Accepted: I1 alone is largely joint repetition (ρ +0.60). The test is the residual: I1's percentile regressed on joint_rep4 and note count, pooled over real and engine, then compared by group.

**Predictions already seen.** Yes, all four floors sat below prototype numbers. Instead:
- The seen gaps are now point predictions with a band. I1 is 8 ± 3 points (killed outside 5 to 11); I2 is 4 ± 2.
- Unseen: the I1 residual, real minus engine, is at least +3 points.

**I3's cut.** Rests follow the engine's lyric lines, so I now cut at every 8 notes, with no rests, words or bars. This is unseen. Notes-only, phrase count fixed: real minus engine is at least 8 points.
