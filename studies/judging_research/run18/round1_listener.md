# Round 1, the Listener: three numeric laws of ease

**Looked at.** Numbers written first (scratch_lis/predictions_written_first.txt), then a feasibility check on 8,678 Hooktheory songs, 800 run 18 engine builds and 600 Lakh. Laws 1 and 2 checked; **Law 3 not looked at**. No outcome read.

**Killed while checking: a breath ceiling** (no gapless run over 8 s). Hits run a median of 11.1 s, and 63% of songs go past 8 s. Hooktheory rests do not mark breaths.

**Law 1. By-ear reproduction E (ease).**
E is the expected share of moves sung back right after one hearing.
- **Pitch:** a move is right within half a semitone with σ = 0.45 + 0.05|i|.
- **Rhythm:** the ratios 1:1, 2:1 and 1:2 (Jacoby's priors) score 0.95, any other 0.80.
- **Memory:** each recurrence of a 3-move figure is another try.

Nothing is fitted.
- **Prediction:** hits 0.73 ± 0.06; the engine at least hits + 0.03.
- **Seen:** hits 0.681 and engine 0.783, both held; Lakh 0.608.
- **Uptake (ease account):** +0.02 per SD within artist, tempo held, and monotone (quadratic ≥ −0.005). Holding E should halve inf_Hpc's slope.
- **Kill:** a slope ≤ 0, or a peak inside the IQR. A peak would mean intermediate complexity, the "quality" account.

**Law 2. The amateur octave (motor).**
An untrained voice is comfortable over about 12.5 semitones (McBride); other voices pay only above that.
- **Prediction:** a median song range of 12.5 ± 2, with at most 15% of songs above 17.
- **Seen:** **killed** on whole songs (median 15, 36% above 17; clips may sit in different octaves). On single clips the median is 12, but 25% are above 17. Hooktheory only.
- **Uptake:** a hinge at 12.5 semitones. Slope on the excess −0.03 per SD; slope below the knee within ±0.01; best knee in [10, 15].
- **Kill:** a slope of −0.015 or less below the knee (plain spread, no knee).

**Law 3. Leaps land on long notes (motor; not looked at).**
After a leap, correcting pitch by ear takes about 0.25 s (Burnett 1998), just under half of a 0.6 s beat.
- **Prediction:** R ≤ 0.5, where R compares how often leap landings and step landings last under 0.25 s. Leap/step landing time is 1.5 [1.25, 2.0]. Per-song D 0.4 ± 0.2; engine at most 0.15.
- **Kill:** R > 0.75, or a landing ratio below 1.25.
- **Uptake:** +0.01 per SD of D, tempo and inf_Hpc held.

## Recipes

```python
# Notes: (on, dur, pitch), beats. Hooktheory song = clips of one vid (hook15 within44) concatenated, each re-zeroed; cuts = first-note
# indices of clips; moves touching a cut are dropped. beat_sec = median of the clips' beat_sec. Engine: builds[:100], on/BEAT etc.
# Code: /home/claude/scratch_lis/laws18.py (ease_E, rng); Law 3 below is not yet run.

# Law 1
ioi = diff(on); iv = diff(pitch)
for j in 2..n-1 (skip if j or j-1 is a cut):
    i = iv[j-1]; r = ioi[j-1]/ioi[j-2]; move_j = (i, round(4*log2(r))/4)
fig_j = (move_{j-2}, move_{j-1}, move_j)            # None if any missing
k_j   = count of fig_j in the whole song (>= 1; 1 if None)
qp = 2*Phi(0.5/(0.45+0.05*abs(i))) - 1
qr = 0.95 if |ln(r/c)| < ln 1.1 for some c in (1, 2, 0.5) else 0.80
E  = mean_j [1 - (1 - qp*qr)**k_j]                  # need >= 6 moves

# Law 2
range = max(pitch) - min(pitch) per clip; song value = note-count-weighted mean over clips
excess = max(0, range - 12.5); model: y ~ z(excess) + z(min(range, 12.5)) + tempo + n_notes, within artist

# Law 3
for j with j-1 and j+1 in the same clip: i = pitch[j]-pitch[j-1]; tau = (on[j+1]-on[j])*beat_sec
leap: |i| >= 5; step: |i| in {1, 2}
R = P(tau < 0.25 | leap) / P(tau < 0.25 | step)      # pooled over songs
ratio = median(tau | leap) / median(tau | step)
D(song) = mean ln tau (leaps) - mean ln tau (steps); songs with >= 3 leaps and >= 5 steps
```
