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
