# Beat strength in triple and compound metre, derived from coupled oscillators and neural resonance

Scope: a derivation pass for Luthier's Q1 (first-beat strength in 3/4, the ranking of the six eighths of 6/8, both as a function of tempo) and Q2 (how often, and at what level, a melody should arrive early). Q3 and Q4 are checked for reach only. Labels: **MEASURED** (a study reports data), **THEORY ONLY** (a published model states it), **OUR INFERENCE** (derived or simulated here; no source states it). Every web source was read through a summarising fetch tool, not as a full original, so every figure quoted from the literature must be checked before it is hard-coded. Two PubMed Central pages (Large, Herrera & Velasco 2015; Kim & Large 2015) returned a CAPTCHA and were read from the authors' lab PDFs instead. No TheSession.org data and no figure from the withdrawn studies is used. The project's own figures (from `fixlist_v54.md` and the earlier world-music reports) appear only as checks and are marked TEAM FIGURE.

Code: `/home/claude/fp_sims/oscillators/` (outside the repository). Rerun, from that folder:

| Script | What it does | Time |
|---|---|---|
| `python3 fixedpoint.py` | self-consistent metric weights, 3/4, 6/8, 4/4, five gain laws, eight tempi; `fixedpoint_results.json` | ~10 s |
| `python3 gamma.py` | closed form, placement-rule sensitivity, tempo tables, 4/4 check | ~5 s |
| `python3 asym.py` | beat-2 against beat-3 and 6/8 eighth ranking when expectancy leads the beat; `asym_results.json` | ~10 s |
| `python3 anticip.py` | phase-lead ceiling, cost of an early arrival by level, tolerance and tension optimum, Hopf check; `anticip_results.json` | ~10 s |
| `python3 devil.py 0.02 10` | mode-locking plateaus (Arnold tongue widths) of a spontaneously oscillating bank; `devil_results_a0.02_c10.0.json` | ~20 s |
| `python3 grfnn.py E1` (`E2`, `E3`) | time-domain critical-Hopf bank; E1 used; E2/E3 readout not used (see Gaps) | 30 s; 4 min |

---

## Q1. What beat-strength profile does oscillator physics give 3/4 and 6/8, and how does it change with tempo?

### Takeaway
The theory gives **beat 1 > beat 2 = beat 3** in 3/4 and **eighth 1 > eighth 4 > the other four** in 6/8. The equality of beats 2 and 3 is exact in any time-symmetric model. Only a phase lead of the listener's expectancy can break it, and the lead's effect lands almost entirely on the eighth just before the downbeat, not on beat 3. With beats alone, the share of on-beat stresses that falls on beat 1 has a closed form: s₁ = (1+x)/(n+x), where x³ + n·x² = g. Here n is the number of beats in the bar and g is the bar-to-beat gain ratio. With flat gain this gives **0.434 in 3/4** and **1/φ = 0.618 on the dotted-quarter beats of 6/8**. A tempo preference makes s₁ fall as the beat slows, to about 0.45 at a 300 ms beat and 0.36 at 1,200 ms in 3/4. The 0.45 the engine borrows sits at the top of the probability-matching family (γ = 1). The 3/4 lead sheets' 25th percentile (0.583) needs a sharper placement rule (γ ≈ 2), and that rule then fixes 6/8 at about 0.77.

### Cited Findings
- **THEORY ONLY.** The canonical oscillator is ż = z(α + iω + β₁|z|² + εβ₂|z|⁴/(1 − ε|z|²)) + input. Each resonant term "can be expressed as" ε^((k+m−2)/2) x^k z̄^(m−1), so a k:m resonance is weighted by ε to the power (k+m−2)/2 — [Kim & Large 2019, PRE accepted version](https://link.aps.org/accepted/10.1103/PhysRevE.99.022421)
- **THEORY ONLY.** "Low-order mode locking is more stable than high-order mode locking." For subharmonic locking the coupling factor is γ = (√ε F)^k (√ε r_s)^(m−2), where r_s is the oscillator's spontaneous amplitude, and "γ decreases as k and m increase." Their figures show only tongues with k + m ≤ 5. The summary tool notes that the paper does not rank 1:2 against 1:3 directly — [Kim & Large 2019](https://link.aps.org/accepted/10.1103/PhysRevE.99.022421)
- **THEORY ONLY.** Their parameter sets: critical Hopf α = 0, β₁ = −0.5, β₂ = −1, ε = 1. GrFNN: α = 0.9, β₁ = −3, β₂ = −3, ε = 1, c = 3, 2,001 oscillators from 0.23 to 4.4 Hz — [Kim & Large 2019](https://link.aps.org/accepted/10.1103/PhysRevE.99.022421)
- **THEORY ONLY.** For a forced critical Hopf oscillator, the relative phase ψ* is 0 at zero detuning and approaches ±π/2 as detuning grows, while amplitude falls toward zero. The paper also gives four regimes: critical Hopf, supercritical Hopf, and supercritical and subcritical double limit cycle — [Kim & Large 2015, lab PDF](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2016/02/Kim2015Frontiers-in-Computational-Neuroscience-11.pdf)
- **THEORY ONLY.** In the beat model the input enters through P(ε,x)·A(ε,z̄), with P = x/(1 − √ε x) and A = 1/(1 − √ε z̄). The sensory network is tuned near a Hopf bifurcation and the motor network near a double-limit-cycle bifurcation. The motor network's "strongest response is found at the pulse frequency" even where the rhythm has no spectral energy there. No numeric parameters were given in the text read — [Large, Herrera & Velasco 2015, lab PDF](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2016/02/Large2015Front.-Syst.-NeurosciPubsAHEdits.pdf)
- **MEASURED.** In the same paper, 14 listeners tapped to "missing pulse" rhythms. Synchronisation (r > 0.5) fell from 97% at complexity level 0 to 55% at level 4, and the main tapping peak stayed at the predicted 2 Hz pulse — [Large, Herrera & Velasco 2015](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2016/02/Large2015Front.-Syst.-NeurosciPubsAHEdits.pdf)
- **THEORY ONLY.** When ω₁ = 2ω₂ the coupling terms carry √ε; with a sinusoidal input the networks respond "at harmonics (2:1, 3:1) and subharmonics (1:2)" — [Large, Almonte & Velasco 2010, lab PDF](https://musicdynamicslab.uconn.edu/wp-content/uploads/sites/433/2016/03/LargeAlmonteVelasco2010PubsAHEdits.pdf)
- **THEORY ONLY / MEASURED, via a review.** Beats are perceived over about 0.5–8 Hz, with beat perception optimal "around 2 Hz". Adults synchronise in phase from about 5 Hz (200 ms) down to 0.3 Hz (3,333 ms). The lowest-order modes are 2:1, 3:1, 1:2 and 1:3. Mode-locking is said to model "the perception of beat, meter, and phrasing" — [Large et al. 2023, Frontiers review](https://www.frontiersin.org/articles/10.3389/fncom.2023.1151895/full)
- **THEORY ONLY, fitted by its authors.** The van Noorden & Moelants resonance curve: effective resonance = 1/√((f₀² − f²)² + b·f²) − 1/√(f₀⁴ ± f⁴). The secondary source prints a minus sign inside the second root, which is undefined above f₀, so the plus sign is taken here. The perceptual resonance is "close to 125 BPM", with weaker damping than the locomotion fit (locomotion: f₀ = 147.1 steps/min, b = 0.97). No perceptual damping value was recovered — [Styns, van Noorden, Moelants & Leman 2007, relaying van Noorden & Moelants 1999](https://core.ac.uk/download/55699008.pdf)
- **MEASURED.** Listeners (N = 8) imagined metre over a 2.4 Hz beat (417 ms). The EEG peaks (median μV, noise-subtracted) were: beat 0.20–0.23 in every condition; f/2 = 0.12 under march imagery, against 0.004 in the control; f/3 = 0.18 and 2f/3 = 0.08 under waltz imagery, against −0.02 and 0.02 in the control. The authors say the 1.6 Hz ternary peak could be an involuntary binary level or a cross-modulation product — [Nozaradan et al. 2011, J Neurosci](https://pmc.ncbi.nlm.nih.gov/articles/PMC6623069)
- **MEASURED, relayed by the project's rhythm report and not re-read this pass.** Essen 4/4 onsets: beat 1 19,221, beat 2 10,226, beat 3 14,280, beat 4 13,458 — [Murphy 2020](https://musmat.org/wp-content/uploads/2020/06/05-Scott.pdf). That gives beat 1 = 0.336 of on-beat onsets, beat 1/beat 2 = 1.88, beat 1/beat 3 = 1.35, beat 4/beat 2 = 1.32 (the report's arithmetic).
- **MEASURED, relayed.** In 6/8 the fourth eighth is a second landmark and the second and fifth are the weakest (small samples), per `reports/world_music/SUMMARY.md` finding 5 and its sources.
- **TEAM FIGURES (checks only, from `fixlist_v54.md`).** K3's 0.45 first-beat line was cut from the 3/4 lead sheets (standards). The kept 3/4 lead sheets' by-song 25th of first-beat stress is 0.583 (749.231). The deduced pop 3/4 stress table is 0.50 first beat, 0.29 another beat, 0.21 off the beat. The 6/8 lead sheets' first-beat stress has a by-song median of 0.509 (10th percentile 0.324), against the engine's 0.261 (749.231).

### Inferences
All OUR INFERENCE unless marked.

**1. The model.** The derivation chains published pieces with two choices of ours.
- A bar is a grid of slots. Metric level L (eighth, beat, bar; plus half-bar in 4/4) has period P_L slots.
- Each level is driven 1:1 by the Fourier component of the bar's accent pattern at its own rate: C_L = |Σⱼ mⱼ e^(−2πi hⱼ/n)|, with h = n/P_L and mⱼ the share of stressed syllables on slot j.
- The critical Hopf steady state follows from the published equation (α = 0, at resonance): β₁r³ + F = 0, so r = (F/|β₁|)^(1/3). Responses are compressive, and the response to a weak input has infinite slope.
- A level's amplitude is A_L = (G(f_L)·C_L)^(1/3), where G is a tempo gain.
- The listener's expectancy at slot j is W_j = Σ_L A_L·κ_L(j). κ is the attentional pulse exp(κ(cos 2πt/P_L − 1)); κ → ∞ is Lerdahl–Jackendoff dot counting.
- Our choice 1: stresses are placed with probability ∝ W_j^γ. γ = 1 is probability matching.
- Our choice 2: iterate song → listener → song to a fixed point, so the metre is the one a population of writers and listeners would settle on.

**2. Metre is a broken symmetry.** The uniform state (no metre) is a fixed point. But the cube root's infinite slope at zero input makes it unstable, so any small downbeat bias grows into a metre. Isochronous beats alone don't choose between 3/4 and 2/4. The bar must be carried by accent, and the system amplifies even a faint one.

**3. Closed form (beats only, κ = ∞, γ = 1).** Let x = A_bar/A_beat and g = G_bar/G_beat. Then

  **x³ + n·x² − g = 0,  s₁ = (1+x)/(n+x)**

where s₁ is beat 1's share of on-beat stresses.
- n = 3 (3/4), g = 1: x = 2cos(2π/9) − 1 = 0.532, s₁ = 0.434.
- n = 2 (the two dotted-quarter beats of 6/8), g = 1: x = 1/φ = 0.618 and s₁ = 1/φ = 0.618, from (x+1)(x²+x−1) = 0.
- 4/4 with a half-bar level, flat gain: beat 1 = 0.363, beat 3 = 0.290, beats 2 and 4 = 0.174 each; b1/b2 = 2.09, b1/b3 = 1.25.
- The general γ form: s₁ = (1+x)^γ/((1+x)^γ + n − 1), with x³ = g(n·s₁ − 1)/(n − 1).

**4. Check on 4/4.** The same model, with nothing fitted, predicts Essen's 4/4 onset profile to within about 10%: share 0.363 against 0.336, b1/b2 2.09 against 1.88, b1/b3 1.25 against 1.35. That supports γ = 1 for onsets. It does not explain Essen's beat-4 surplus over beat 2 (1.32×); see point 7.

**5. Check on Nozaradan.** If EEG peak amplitude is proportional to oscillator amplitude (an assumption), the imagery data give x(duple) = 0.12/0.20 = 0.60, against the model's 0.618 (flat) or about 0.62 (log-Gaussian gain at a 417 ms beat): a close match. They give x(triple) = 0.18/0.22 = 0.82, against the model's 0.43–0.53, so the model under-predicts the triple bar response. Taking x = 0.82 would give s₁ = 0.476. So K3's 0.45 lies between the model (0.434) and the EEG-implied value (0.476). Imagery is a deliberate accent, so this is a check, not a source.

**6. Tempo** (`gamma.py`, beats only; T = crotchet in 3/4, dotted crotchet in 6/8). Beat 1's share of on-beat stresses:

| Gain law | γ | 300 ms | 400 | 500 | 600 | 700 | 800 | 1,000 | 1,200 |
|---|---|---|---|---|---|---|---|---|---|
| 3/4, flat (scale-free critical bank) | 1 | 0.434 | 0.434 | 0.434 | 0.434 | 0.434 | 0.434 | 0.434 | 0.434 |
| 3/4, log-Gaussian (600 ms, sd 1 octave) | 1 | 0.447 | 0.421 | 0.405 | 0.393 | 0.384 | 0.378 | 0.369 | 0.362 |
| 3/4, van Noorden–Moelants (b = 1) | 1 | 0.456 | 0.386 | 0.366 | 0.364 | 0.365 | 0.366 | 0.368 | 0.369 |
| 3/4, log-Gaussian | 2 | 0.632 | 0.573 | 0.531 | 0.500 | 0.477 | 0.459 | 0.433 | 0.416 |
| 6/8 (eighth 1 against eighth 4), flat | 1 | 0.618 | 0.618 | 0.618 | 0.618 | 0.618 | 0.618 | 0.618 | 0.618 |
| 6/8, log-Gaussian | 1 | 0.639 | 0.621 | 0.609 | 0.599 | 0.591 | 0.585 | 0.575 | 0.567 |
| 6/8, log-Gaussian | 2 | 0.799 | 0.772 | 0.750 | 0.733 | 0.718 | 0.706 | 0.685 | 0.669 |

- The direction is robust under any gain that peaks near 500–700 ms: beat 1 matters more the faster the music, because the bar period moves toward the gain peak. The size of the effect is not: it depends on a gain law we couldn't recover from the literature.
- Applying the published resonance curve to the response instead of the input (`vnm_out`) wipes out the bar level at 400–1,200 ms beats (s₁ → 1/3). That contradicts the Nozaradan peaks and the Essen counts, so the gain must act on the input, where the critical oscillator compresses it.
- Pop 6/8's dotted crotchet of 940–1,200 ms (de Clercq, relayed by the rhythm report) predicts 0.57 (γ = 1) or about 0.67 (γ = 2).

**7. Beat 2 against beat 3.**
- **Theorem:** with a kernel symmetric in time and a grid symmetric about the downbeat, W(beat 2) = W(beat 3) exactly. The Fourier components at f/3 and 2f/3 are cosines about beat 1, and cos(2π/3) = cos(4π/3).
- A difference needs an odd (sine) component, which arises only from a phase lead or lag. The Adler result says a locked oscillator whose natural frequency is above the drive leads it.
- In `asym.py` every level's expectancy leads its grid by 15–60 ms. Beat 3 then exceeds beat 2 by only +0.0000 to +0.015 of all stresses. The eighth before the downbeat ("and" of 3) gains far more: for example 0.199 against 0.027 and 0.005 for the other off-beats, at a 400 ms beat, κ = 4, 60 ms lead.
- So the theory gives **beat 1 > beat 3 ≳ beat 2, effectively beat 2 = beat 3.** A measured beat-3 surplus of Essen-4/4 size (1.3×) must come from grouping or anacrusis (phrases that start on a pickup), not from metric resonance. That fits Jacoby's long-last bias in the rhythm report, which is a grouping effect.

**8. The six eighths of 6/8** (`asym.py`, κ = 2 or 4).
- No lead: 1 > 4 > 2 = 6 > 3 = 5.
- Lead of 15–30 ms: **1 > 4 > 6 > 2 > 3 > 5.**
- Lead of about 0.4 of an eighth or more (for example 60 ms at a 400 ms dotted crotchet): 1 > 6 > 4 > 3 > 2 > 5.
- Eighth 5 is the weakest whenever there is any lead. Whether 2 or 3 is next-weakest depends on the lead as a fraction of the eighth. The measured "2 and 5 weakest" matches the larger-lead ordering. That would mean the expectancy leads by an appreciable share of the eighth, which a fixed lead of tens of ms (point 2 of Q2) gives at faster 6/8 tempi.

**9. Competing readings, and the ratios that resonate** (`devil.py`, supercritical bank, α = 0.02, β₁ = −1, C = 10, beat 600 ms). Tongue widths in octaves of natural frequency:
- Isochronous beats: 2:1 0.42, 3:1 0.40, 1:1 0.38, 1:2 0.044, 3:2 0.044, 1:3 0.022, 2:3 0.
- 3/4 accent (1, .6, .6): 1:3 (bar) rises to 0.044 and 1:2 falls to 0.022.
- 6/8 eighths (accents 1 .5 .5 .8 .5 .5): eighth 0.55, crotchet (the 3/4 reading, 3:2 of the dotted crotchet) 0.089, bar 0.067.
- So harmonics lock far more widely than subharmonics, 1:2 beats 1:3 on equal beats (a duple default), and accent swaps the order. In 6/8 the hemiola (crotchet) reading is a live competitor, fed by stresses on eighths 3 and 5.
- Resolution is one oscillator per 0.022 octave, so the subharmonic comparisons rest on one to three oscillators: weak evidence.
- In the critical regime (`grfnn.py E1`, α = 0) equal beats give no subharmonic response at all. Amplitude at f/2 and f/3 was 0.002–0.005, against 0.17–0.27 at f. That matches Nozaradan's control, which showed no f/2 or f/3 peak without imagery.

**10. Off-beat stresses aren't derivable here.** With the eighth level included, every stress drives the eighth oscillator in phase (C_eighth = 1 always), so the model gives off-beats 0.29–0.44 of stresses. That is a known defect of a model with no stress-clash constraint: English rarely puts stresses on adjacent eighths. Off-beat share q is a language/style input. Convert by s₁(all stresses) = s₁(on-beat)·(1 − q).

### Gaps
- The perceptual damping of the van Noorden–Moelants curve, and Parncutt's pulse-salience width, were not recovered. The tempo column rests on assumed gain laws, though its direction does not.
- Large & Kolen 1994, Large & Palmer 2002 (the attentional pulse and its κ), Tichko & Large 2019, Snyder & Large 2005 and Doelling/Poeppel were not read this pass. No measured κ is available, so κ was swept (2, 4, ∞).
- The Prince & Schmuckler and Palmer & Krumhansl per-position 3/4 and 6/8 values exist only in figures (rhythm report). They are the best external check on the 3/4 and 6/8 rows and are still not digitised.
- `grfnn.py` E2/E3 (time-domain bank driven by 3/4 and 6/8 accents) was run. Its mean-field readout (Σ Re z just before each slot) was dominated by detuned oscillators: beat 1 was not even the maximum. Its numbers are not used. The bar-rate sub-bank's phase led the downbeat by +10 to +130 ms in 5 of 6 tempi under strong accent, consistent with point 7 in sign but not robust.
- Placement exponent γ: γ = 1 (listener-side matching) fits Essen onsets. γ = 2 can be argued as a joint production × perception rule (a stress "works" only where the writer puts it and the listener expects it, each ∝ W). That argument is ours and untested.

---

## Q2. What early arrival (anticipation) does the physics make natural, of what size, and at which level?

### Takeaway
Oscillator physics predicts anticipation of **tens of milliseconds**, growing with the beat period. It does **not** predict a notated one-division-early arrival. Arriving an eighth early would need a locked phase lead of 180° at the 3/4 beat and 120° at the 6/8 beat, beyond the 90° ceiling of any locked oscillator. It needs 60° at the bar level, which is possible only near the edge of the tongue. Notated anticipation is therefore a displacement the listener must absorb, and the theory prices it. In 3/4, anticipating the downbeat by a crotchet costs about a fifth as much drive as anticipating it by an eighth. In 6/8, the eighth is the natural unit and a two-eighth (crotchet) shift is the worst. The rate has a hard ceiling: an anticipated level flips once more than (1 + B)/2 of its events come early, where B is the accompaniment's drive on the beat. A tension-optimum argument gives ρ* = (1 + B)/(2(1 + p)) for half-beat anticipations: 0.375 for a melody alone. It does not predict the near-zero rates of nineteenth-century song, so the rate itself remains a style weight under that ceiling.

### Cited Findings
- **MEASURED.** At an 800 ms IOI, drummers showed the smallest negative mean asynchrony (NMA, about −20 ms) and others about −50 ms. Professional drummers ranged from −13 to 0 ms depending on instrument and tempo. Musicians playing their own instruments showed "a negligible NMA (−2 ms)" against −13 ms when tapping. NMA "typically increases as the metronome IOI increases": nonmusicians' NMA rose linearly over 1,000–3,500 ms while musicians' stayed small and nearly constant. Tap distributions turn bimodal above about 1,800 ms — [Repp & Su 2013, Psychon Bull Rev](https://link.springer.com/article/10.3758/s13423-012-0371-2)
- **THEORY ONLY (model fitted to MEASURED data).** A Hopf oscillator with delayed self-feedback (τ = 0.222 s; delay gain D = 0.05 for musicians, 0.36 for nonmusicians; non-delayed gain A = −0.5) produces anticipation that becomes more negative as the stimulus period lengthens. "Asynchronies become smaller when the length of the recurrent feedback delay is shortened." The model cannot produce the positive asynchronies seen at long IOIs. Exact ms values are only in the figures, which were not read — [Roman et al. 2019, PLoS Comput Biol](https://ccrma.stanford.edu/~iran/papers/Roman_et_al_PLoSCB_2019.pdf)
- **MEASURED (as cited in Roman et al.).** Clapping duets with transmission delays of 3–78 ms drifted later above 20 ms of delay and earlier below 10 ms — [Roman et al. 2019](https://ccrma.stanford.edu/~iran/papers/Roman_et_al_PLoSCB_2019.pdf)
- **THEORY ONLY / MEASURED, via a review.** Taps come "tens of milliseconds before the beat". The Loehr, Large & Palmer period-adaptive oscillator predicts an asymmetry between speeding up and slowing down that matches data, unlike linear timekeepers. "Syncopation becomes difficult as the stimulus tempo increases"; PIPPET predicts that phase tracking fails under excessive syncopation — [Large et al. 2023](https://www.frontiersin.org/articles/10.3389/fncom.2023.1151895/full)
- **MEASURED, relayed by the project's rhythm report and not re-read.** Rock melodies anticipate stressed targets at 0.504 (beat 1), 0.554 (beat 3), 0.439 (beat 2) and 0.351 (beat 4); 0.772 of quaver-level syncopations are early — [Tan, Lustig & Temperley 2019](https://davidtemperley.com/wp-content/uploads/2019/04/tan-lustig-temperley.pdf). "Fourth-position" syncopation is absent from published nineteenth-century vocal music — [Temperley 2021](https://cambridge.org/core/journals/popular-music/article/origins-of-syncopation-in-american-popular-music/941F3ADA4C6254F1D26025152F4806F3). In 4/4 melodies, anticipating only the phrase-final note scored as well as many weak-beat anticipations (0.601 against 0.597), and anticipating every note scored lower (0.439) — [Sioros et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01036/full)
- **THEORY ONLY.** A critical Hopf oscillator's locked phase approaches ±π/2 as detuning grows (the locking edge) — [Kim & Large 2015](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2016/02/Kim2015Frontiers-in-Computational-Neuroscience-11.pdf)
- **TEAM FIGURES (checks).** The engine's early entry (834) sings a line "an eighth or a quarter early" at 4/4's share of 0.2, and outside 4/4 now fires only at the metre table's own share (749.253).

### Inferences
All OUR INFERENCE.

**1. The ceiling on a locked lead.** In the phase limit, dφ/dt = Δω − K sin φ locks at φ* = arcsin(Δω/K), so |φ*| ≤ 90°: a quarter of the oscillator's own cycle, reached only at the tongue edge. One eighth early is, as a phase of each level (`anticip.py` Part A):

| Metre and level | One eighth early | As a locked lead |
|---|---|---|
| 3/4 beat | 180° | impossible |
| 6/8 beat | 120° | impossible |
| 4/4 beat | 180° | impossible |
| 4/4 half-bar | 90° | edge only |
| 3/4 or 6/8 bar | 60° | needs Δω/K = 0.87 (near the edge) |
| 4/4 bar | 45° | needs Δω/K = 0.71 |

So a notated eighth-early arrival can never be the steady timing of the beat oscillator itself. At most the bar oscillator could carry it, marginally.

**2. The size of the natural lead.** The measured NMA (−2 to −50 ms) is 0.01–0.17 of an eighth at a 600 ms crotchet (300 ms eighth). It is about 0.04–0.15 of an eighth in pop 6/8 (eighth 313–400 ms at a dotted crotchet of 940–1,200 ms). It is never close to one division. The engine's notes-only grid should not render it. It belongs to the performance (demo) layer, if anywhere, as a lead of a few tens of ms that grows with the period.

**3. What a notated early arrival costs, by level** (`anticip.py` Part B). Moving an accent from slot t₀ to t₀ − d changes each level's drive by A_L[cos(2πt₀/P_L) − cos(2π(t₀ − d)/P_L)]. Loss as a share of total level amplitude (log-Gaussian gain, beat 600 ms):

| Metre | Early arrival | Loss |
|---|---|---|
| 3/4 | beat 1 by an eighth | 0.84 |
| 3/4 | beat 1 by a crotchet (onto beat 3, tied) | 0.17 |
| 3/4 | beat 2 by an eighth | 0.67 |
| 3/4 | beat 3 by an eighth | 0.84 |
| 6/8 | eighth 1 by an eighth | 0.70 |
| 6/8 | eighth 1 by two eighths | 0.90 |
| 6/8 | eighth 1 by a dotted crotchet | 0.40 |
| 6/8 | eighth 4 by an eighth | 0.505 |
| 4/4 | beat 1 by an eighth | 0.89 |
| 4/4 | beat 1 by a crotchet | 0.42 |

Hence:
- In 3/4, the cheap early arrival of the downbeat is at the beat level: the crotchet, a stress on beat 3 held over the bar line. An eighth is about 5× costlier, because half a beat is antiphase for the beat oscillator.
- In 6/8, the eighth is the cheap unit: it is in phase for the eighth level and 120° at the beat. Two eighths is the worst, because it lands on the competing crotchet (3/4) grid of Q1 point 9.

**4. How many early arrivals a level tolerates** (`anticip.py` Part C). Let a fraction ρ of a level's events come early by phase θ, and let B be accompaniment drive on the beat. The drive phasor is then D = (1 + B − ρ) + ρe^(−iθ), and the beat flips to the early position once ρ > (1 + B)/2.
- **Check:** one critical Hopf oscillator at a 600 ms beat, driven by pulses of which a random fraction ρ were moved half a beat early, kept its phase (0°) and lost amplitude: relative amplitude 0.96, 0.90, 0.79, 0.64 and 0.30 at ρ = 0.1–0.5, against |1 − 2ρ|^(1/3) = 0.93, 0.84, 0.74, 0.59, 0.00. At ρ = 0.6 it flipped by 180°.
- For third-beat shifts (6/8 eighths), the perceived beat drifted early: 5°, 26°, 52° and 84° at ρ = 0.2, 0.4, 0.5, 0.6 (8–140 ms at 600 ms), against an analytic 14°, 41°, 60°, 79°.
- So a melody's notated anticipations also move the listener's beat early by milliseconds. Notated and millisecond anticipation are linked, but not the same thing.

**5. A tension optimum.** Suppose groove-like tension equals the number of syncopations weighted by the strength of the expectation each one violates. Then J(ρ) = ρ·|D(ρ)|^p, and for θ = π (half-beat anticipations: eighths in 3/4 and 4/4), **ρ* = (1 + B)/(2(1 + p))**.

| Response law | Melody alone (B = 0) | Accompaniment half as strong (B = 0.5) | Accompaniment as strong as the melody (B = 1) |
|---|---|---|---|
| Critical Hopf (p = 1/3) | 0.375 | 0.56 | 0.75 |
| Linear oscillator (p = 1) | 0.25 | 0.375 | 0.5 |

- For θ = 2π/3 or π/3 there is no interior optimum: J rises up to the flip at (1 + B)/2. So in 6/8 only the flip ceiling binds.
- Checks:
  - Rock's 0.35–0.55 on strong targets sits inside the accompanied range, and it anticipates strong beats more than weak ones. That is the tension term at work, not the cost term, which alone would predict the reverse.
  - Sioros's "every note anticipated scores lower" matches the flip.
  - Nineteenth-century song's near-zero rate is not predicted. So the theory sets ceilings and an upper "tension-optimal" rate, and the actual rate is a style weight below them. The J objective is our assumption.

### Gaps
- Loehr, Large & Palmer 2011 and Tichko & Large 2019 were not read directly. The Roman et al. ms values are in figures not read. No source gives an anticipation rate for 3/4 or 6/8 melodies (also the rhythm report's finding).
- B, the accompaniment's beat drive, is not measured for any corpus. The notes-only engine would need a stated B for its chord layer.

---

## Q3 and Q4. Does the theory reach distinct bar rhythms per section, or time on the commonest pitch?

### Takeaway
Not reached. Entrainment holds periods up to about 1.8–3.3 s. A two-bar 3/4 unit at a 600 ms beat is 3.6 s, so repetition at the phrase level is a memory phenomenon outside this theory. The theory says nothing about pitch distribution in melody.

### Cited Findings
- **MEASURED.** In-phase synchronisation runs from about 5 Hz to 0.3 Hz (3,333 ms) — [Large et al. 2023](https://www.frontiersin.org/articles/10.3389/fncom.2023.1151895/full). Synchronisation turns bimodal and subjectively difficult above about 1,800 ms — [Repp & Su 2013](https://link.springer.com/article/10.3758/s13423-012-0371-2)
- **THEORY ONLY.** Mode-locking has been proposed as a basis for harmony and tonality as well as rhythm, without a melody-level pitch-share prediction in the text read — [Kim & Large 2019](https://link.aps.org/accepted/10.1103/PhysRevE.99.022421)

### Inferences
- OUR INFERENCE: in 3/4 a two-bar unit is entrainable only when the beat is at most about 550 ms (6 beats ≤ 3.3 s); at the 1,800 ms limit, never above 300 ms. So for most sung 3/4 the "rhythm memory" missing in 749.259 cannot be supplied by resonance. It needs an explicit repetition mechanism, which is what 749.259 proposes.
- OUR INFERENCE: one weak, untested link. Exact repetition of bar rhythms creates spectral lines at the bar and two-bar rates. Only the bar line is within resonance range at most tempi, so the theory favours repeating whole bars (bar-level identity) over longer patterns. It sets no value for D (distinct rhythms per 16 bars).

### Gaps
- No derivation of Q3 or Q4 from this field. Hebbian learning in GrFNNs (Tichko & Large) might bear on exposure-driven repetition but was not read.

---

## Derived rules and how to falsify them

### Takeaway
Two equations and two tables carry the result. They make sharp predictions that the project's own data can check: beat 2 = beat 3 for stresses; a same-γ link between 3/4 and 6/8; first-beat strength falling with slower tempo; crotchet-level early arrival in 3/4 against eighth-level in 6/8; and an early-arrival ceiling.

### Cited Findings
- All literature inputs are cited in the three sections above. No new sources.

### Inferences

#### (a) Derived equations and predicted values (all OUR INFERENCE)

**Q1, first-beat share.**
- Equations: x³ + n·x² = g(T); s₁(on-beat) = (1+x)^γ/((1+x)^γ + n − 1) for γ = 1 (the γ-general form couples x to s₁ through x³ = g(n·s₁ − 1)/(n − 1)); s₁(all stresses) = s₁(on-beat)·(1 − q).
- Here n = 3 (3/4 beats) or 2 (6/8 dotted-crotchet beats); g = G(bar rate)/G(beat rate); q is the off-beat stress share, a style input.
- Assumptions:
  1. Critical-Hopf cube-root response.
  2. Each level driven 1:1 by its own Fourier component.
  3. Expectancy is a sum over levels.
  4. Stresses placed ∝ W^γ.
  5. Song–listener fixed point.
  6. No hypermetre and no accompaniment drive.
- Predicted values:
  - 3/4, γ = 1: 0.434 with flat gain. With a tempo gain peaked at 600 ms: 0.45 (beat 300 ms), 0.42 (400), 0.39 (600), 0.38 (800), 0.36 (1,200).
  - 3/4, γ = 2: 0.60 flat; 0.63 to 0.42 over the same tempi.
  - 6/8, eighth 1's share of the two beat positions, γ = 1: 0.618 = 1/φ flat; 0.64 to 0.57 over 300–1,200 ms. γ = 2: 0.77 flat; 0.80 to 0.67.
  - Engine form at the engine's present off-beat share (q ≈ 0.12–0.13): 3/4 ≈ 0.38 (γ = 1) or ≈ 0.52 (γ = 2), against the 0.45 line.
  - K3's 0.45 needs γ = 1 with g ≈ 1.5 (a fast waltz, bar near the gain peak), or γ between 1 and 2 at moderate tempi.
  - 4/4 check (γ = 1, flat): beat 1 0.363, b1/b2 2.09, b1/b3 1.25.
- Weights per position (relative, γ = 1, flat, beats only):
  - 3/4: beat 1 = 1 + x = 1.53; beat 2 = beat 3 = 1.00.
  - 6/8 beats: eighth 1 = 1.62, eighth 4 = 1.00.
  - 6/8 weak eighths, from `asym.py` with κ = 4 and a 15–30 ms lead: 6 > 2 > 3 > 5. Eighth 5 is the weakest; 3 rises above 2 when the lead exceeds about 0.4 of an eighth.
- Size of a phase lead's effect: beat 3 − beat 2 ≤ 0.015 of stresses at leads ≤ 60 ms.

**Q2, early arrival.**
- Equations: phase-lead ceiling |φ*| ≤ 90°; cost of an early arrival ΔW = Σ_L A_L[cos(2πt₀/P_L) − cos(2π(t₀ − d)/P_L)]; flip at ρ > (1 + B)/2; tension optimum ρ* = (1 + B)/(2(1 + p)) for half-beat shifts.
- Assumptions:
  1. Phase-oscillator locking.
  2. Level amplitudes from the Q1 fixed point at a 600 ms beat.
  3. Tension ∝ count × expectation strength.
  4. B is the accompaniment's beat drive, relative to the melody's.
- Predicted values:
  - Timing lead: tens of ms, growing with period. Never a notated division.
  - Level: 3/4 by a crotchet (cost 0.17) rather than an eighth (0.84); 6/8 by an eighth (0.70 at eighth 1, 0.505 at eighth 4), never by two eighths (0.90).
  - Rate ceiling, melody alone: eighth anticipations of beats in 3/4 at most 0.375 (tension optimum) and below 0.5 (flip). With chords sounding the beat (B ≈ 0.5–1): up to 0.56–0.75.
  - 6/8 eighth anticipations: below (1 + B)/2.
  - The actual rate is a style weight under these ceilings, possibly zero.

**Q3 and Q4.** No value derived.

#### (b) FALSIFICATION table

| # | Prediction | How to check on data the project holds | Result that proves it wrong | 749 finding |
|---|---|---|---|---|
| F1 | 3/4: stressed syllables on beat 2 = beat 3, to within about 0.015 of all stresses, once phrase-initial pickups are excluded | Count stresses by beat in the 3/4 lead sheets and the Hooktheory 3/4 and 6/4 clips; split out the first stressed syllable of each line | Beat 3 or beat 2 exceeds the other by more than 0.03 of stresses, with tight bootstrap intervals, after the pickup exclusion | 749.231, .252 (rhythm report's open beat-2/beat-3 split) |
| F2 | Onsets follow γ = 1: Essen 3/4 beat 1 ≈ 0.43 of on-beat onsets (0.39–0.45 by tempo); Essen 6/8 eighth 1 ≈ 0.60 of onsets on eighths 1 and 4 | Essen 3/4 and 6/8 onset counts by slot (no words needed) | Essen 3/4 beat-1 share outside 0.36–0.50, or 6/8 outside 0.53–0.70 | 749.231 (6/8 can't be read from Essen for stresses; onsets can) |
| F3 | One γ serves both metres: the pair (3/4 s₁, 6/8 s₁) for stresses lies on the curve (0.434, 0.618), (0.514, 0.695), (0.602, 0.766), (0.764, 0.874) | Worded 3/4 lead sheets against the 99 worded 6/8 lead sheets (and Lieder when counted): beat-1 share of on-beat stresses in each | The γ fitted on 3/4 predicts the 6/8 share off by more than 0.08 | 749.231, K3 (0.45 borrowed) |
| F4 | First-beat share falls as the beat slows: about −0.08 (γ = 1) to −0.2 (γ = 2) from 300 to 1,200 ms crotchets in 3/4 | Regress per-song beat-1 stress share on tempo (lead sheets with tempo marks; Hooktheory clips' BPM) | Flat or rising slope with tight intervals across at least 300–900 ms | K3; 749.226 (tempo in seconds) |
| F5 | 6/8 weak eighths: eighth 5 is the weakest; 6 > 2; 3 and 5 (the crotchet grid) below 2 and 6 at moderate tempi | Stresses and onsets by eighth in the 6/8 lead sheets, Essen 6/8 and Lieder 6/8 | Eighth 5 is not the weakest, or 3 or 5 exceeds 6 | 749.231, .256 (6/8 needs its own tables) |
| F6 | 3/4 anticipates the downbeat at the crotchet (stress on beat 3 tied over) more often than at the eighth (stress on "and" of 3 tied over); in 6/8, the eighth more often than two eighths | Find early arrivals (strong slot left without an onset, note tied from before) in the Hooktheory 3/4 clips and lead sheets, by shift size; the same in 6/8 lead sheets | 3/4 eighth early arrivals at least as common as crotchet ones, or 6/8 two-eighth shifts at least as common as one-eighth ones | 749.253 (834 fires "an eighth or a quarter early") |
| F7 | Early-arrival ceiling: in any corpus, the share of beat-level targets arriving half a beat early stays below 0.5 (melody alone); unaccompanied or lightly accompanied songs stay below about 0.375 | Beat-empty test by target beat in Essen 3/4 (unaccompanied), lead sheets and Hooktheory 3/4 | Any style above 0.5 without a sounding beat in the accompaniment, or Essen above 0.375 | 749.253, .236 |
| F8 | The engine's 6/8 first-beat stress (0.261) is below every γ ≥ 1 prediction (eighth 1 ≥ 0.57 of beat-level stresses): the physics backs the 749.231 pull | Already measured: lead sheets' median 0.509 of all stresses; check q (off-beat share) in the lead sheets to convert | Lead sheets' beat-level share below 0.53 (that is, s₁ on beat positions ≤ 0.5): metre resonance then plays no part in 6/8 stress placement | 749.231 |
| F9 | Millisecond lead only: no notated rule follows from NMA | Not a corpus test; check the demo renderer: a 10–50 ms early bias at the performance layer should be heard as tighter, not as syncopated | A listening panel hears a 30 ms lead as syncopation | none (demo layer) |
| F10 | Duple default: equal beats with no accent favour 2-groupings (1:2 tongue wider than 1:3); a 3/4 melody whose bar accent is weak drifts toward a 2/4 reading | Hooktheory 3/4 clips: songs whose beat-1 stress share is near 1/3 should show more two-beat rhythmic repetition (hemiola) | Low-beat-1 songs show no more two-beat periodicity than high-beat-1 songs | 749.231 (why the pull is needed) |

### Gaps
- Every prediction above depends on γ and on the gain law; F3 and F4 are the tests that pin them. Nothing here should be built into the engine before the maintainer states the rule and runs the corresponding count.
- Not read this pass: Large & Kolen 1994, Large & Palmer 2002, Loehr, Large & Palmer 2011, Tichko & Large 2019, Snyder & Large 2005, Doelling/Poeppel entrainment, Eguíluz et al. 2000 (the Hopf cube root is derived here directly from the published canonical equation instead).
