# Card 1: Anglada-Tort et al., iterated singing and oral transmission

## 1. Citation
Manuel Anglada-Tort, Peter M. C. Harrison, Harin Lee, Nori Jacoby (2023). "Large-scale iterated singing experiments reveal oral transmission mechanisms underlying music evolution." *Current Biology* 33(8): 1472–1486. doi:10.1016/j.cub.2023.02.070. Open access, CC BY 4.0.

I read the author copy in the Goldsmiths repository: https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf (163k characters). The proxy blocked a direct download, so I read it through a summarising fetch tool in two chunks: the main text, and the STAR Methods with the supplementary text. Values that appear only in figure panels are not available to me. These include copying error per generation, entropy curves, contour percentages and length histograms. A 2022 bioRxiv preprint also exists (10.1101/2022.05.10.491366). I found no arXiv copy. Data and code are on OSF (10.17605/OSF.IO/UANGD). I did not open them.

## 2. What they did
- **Design.** Iterated singing chains, run online. A participant hears a melody and sings it back. The sung version is transcribed and becomes the next participant's stimulus. Every chain ran **10 generations**.
- **Seeds.** Initial melodies were random. Intervals were drawn uniformly from **[−20, 20]** semitones for three-tone melodies and **[−15, 15]** elsewhere.
- **Fixed settings.** Register centres were MIDI 49 and 61, with the reference tone roved ±2.5. Each tone lasted 550 ms with a 250 ms gap, so the inter-onset interval was a fixed **800 ms**. **Rhythm never varied.**
- **Representation.** Pitch was continuous, not rounded to 12-TET, and was transcribed with Praat. Analysis ran on intervals through a KDE (0.25-semitone bandwidth).
  - Interval entropy was measured in bits on a 0.25-semitone grid.
  - Copying error was the RMS of stimulus interval minus response interval.
- **Rejection rules.** A trial failed if the number of tones was wrong or any interval error exceeded 5.5 semitones.
- **Sample.** 1,797 participants and 3,424 chains across 12 experiments. Groups were the US and India, with similar musical expertise.
  - Exp 1: three tones, US, 590 chains.
  - Exps 2–3: five tones, and 4–12 tones.
  - Exps 4–5: slider vs voice.
  - Exp 6: 15,000 interval pleasantness ratings.
  - Exps 7–9: memory interference of 5 s, 10 s or none.
  - Exp 10: India.
  - Exps 11–12: one person re-sings their own output, US and India.

## 3. What they found (numbers)
- **Big leaps die.** In Exp 1, the share of intervals larger than 7 semitones fell from **36.4% [32.7, 40.1] to 11.9% [8.1, 15.7]** in 10 generations. Interval entropy, vocabulary size, mean |interval| and copying error all fell significantly. Lower copying error is the authors' sign that melodies became "increasingly easier to learn and transmit."
- **Attractors are not zero.** Reliable interval peaks in US social chains were **−4.85, +4.80, −7.10 and +4.19** semitones. In later analysis they were −6.94 and +4.33.
- **Culture moves the attractors.**
  - India peaks: **−2.90 and +2.47**.
  - Mean |interval|: **India 3.25 [2.93, 3.57] vs US 5.71 [5.55, 5.86]**.
  - Pre-test singing error: India 0.77 semitones, US 0.64.
  - US–India divergence (JSD) was **0.17** under social transmission against **0.05** under individual transmission. Passing melodies between people amplifies cultural bias.
- **Motor constraint.**
  - Slider chains drifted to octaves (**±12.1**).
  - Sung chains drifted to small intervals.
  - A fitted vocal "interval-size bias" model (IR = IS + c·b(IS) + noise) reproduces the singing results. Preference alone does not.
- **Memory constraint.** 5 s or 10 s of distractor tones before reproduction made intervals about **2 semitones smaller** than control. Entropy fell fastest at 10 s, then 5 s, then control. The three conditions converged by generation 10.
- **Pleasantness (Exp 6).**
  - Ratings peaked at the octave (12.09), fifths (±7.1) and fourths (±5.1), avoiding the tritone.
  - Sung melodies became "increasingly more aligned with Western melodic pleasantness." No correlation is given.
- **Contour and length.**
  - Five-tone melodies went from flat to **arch** (two clusters), with the highest pitch near tone 3.
  - In Exp 3, 10–12-tone melodies nearly vanished. Results say **6–7 tones** became most common, the Discussion says 5–6.
- **Speed.** Social chains converged faster than individual chains. No generation count to convergence is given.
- **Not reported in the text:** range narrowing, pitch-class or scale-degree counts, rhythm ratios, compressibility, and the share of unisons.

## 4. How it bears on our lead
**For the Skeptic.** This is a clean causal demonstration that transmission alone pushes melodies toward fewer, smaller intervals, lower interval entropy, arches and shorter length. Nothing in the setup rewards quality. Our outcome (y_foreign: another artist took the song up) is itself a transmission event: someone heard the song, kept it and reproduced it. So "less pitch information leans toward more uptake" fits a reproduction-ease bias with no aesthetic content. The amplification under social transmission (JSD 0.17 vs 0.05) also warns that uptake measures absorb a shared bias.

**Against, or limiting, the Skeptic.**
1. The attractors are **not maximal simplicity**. Intervals settle at about 2–5 semitones and fifths, not at unison. Ease predicts an interior optimum, not "fewer bits is always better." Our lead's repeated-note term has no direct support here.
2. Ease and preference partly coincide: transmitted intervals drifted toward rated pleasantness. "Easy" and "liked" are not fully separable even in this lab.
3. Cover artists work from recordings, usually as professionals. They are not limited by memory after 5 s the way these singers were. The bias may apply less to covers than to fans learning by ear.
4. Hits already sit far inside the converged region: about 80% of their intervals are 0–3 semitones (run 17). Variation within artist may lie below the range where the bias acts.

## 5. Three tests on notes (onset, dur, pitch)
In all three, "interval" means the successive pitch difference in semitones, within phrases (split at rests of 1 beat or more).

**T1: where hits sit against the attractors (descriptive, no outcome).**
- Compute the following on Hooktheory and Lakh hits and on the engine builds:
  - mean |interval|;
  - the share of intervals with |i| > 7;
  - the mode of the nonzero |i| histogram;
  - the descending/ascending share among 1–3-semitone steps.
- Prediction for hits:
  - mean |interval| **≤ 3.25** (the India end state; the US value of 5.71 is a ceiling);
  - |i| > 7 share **< 11.9%** (expect 2–5%);
  - nonzero mode at **2**, with 3–5 next;
  - descending steps more common than ascending at 2 semitones (India peak −2.17).
- Kill: mean |interval| > 5.71, or a > 7 share ≥ 11.9%. Either would mean pop sits outside the oral-transmission regime.

**T2: separating "easy to reproduce" from "better" within artist (one frozen test).**
- Build an ease block, Ease = z(−mean|i|) + z(−share|i|≥5) + z(−median phrase range), and add it to the lead model: z(inf_Hpc) and z(repeated-note share), with tempo held.
- Check collinearity on the notes first. Predict corr(Ease, −inf_Hpc) ≈ 0.3–0.5.
- **Ease account:**
  - Ease enters positive at **≥ +0.015 per SD**, matching the run 17 lead sizes.
  - The lead terms shrink by **≥ 50%** toward 0 when Ease is held.
- **"Better" account:** inf_Hpc and repeats keep **≥ 2/3** of their size while Ease sits near 0.
- Frozen in advance: the paper predicts the first account. Ease also predicts **concavity**. A quadratic in mean|i| should peak near **2–3.5 semitones**, not at 0. Repeated notes beyond about 0.3 of intervals should stop helping.

**T3: a transmission-cost operator (new family; the brief lists "reproduction cost" as unused).**
- Simulate 10 generations of re-singing on each melody's interval string, using 200 Monte Carlo runs:
  - i′ = i + c·(a(i) − i) + ε;
  - a(i) is the nearest of {±2.47, ±2.90, ±4.33, ±6.94} (paper attractors), with c = 0.15;
  - ε ~ N(0, σ), with σ = 0.7 + 0.05·|i| (0.7 is the paper's pre-test error);
  - memory term: σ goes up by 0.3 when the 3-gram containing the interval has not appeared in the previous 5 s (beat_sec from cache).
- c, the 0.05 slope and the memory step are my assumptions; the paper gives none of them.
- Score: `survive10` = mean share of intervals still within 0.5 semitones of the original after rounding.
- Predictions:
  - hits **≥ 0.6** on survive10;
  - engine builds score higher than hits, because they overshoot simplicity;
  - within artist, if uptake follows ease, z(survive10) is positive (**+0.01 to +0.02 per SD**) and absorbs the lead as in T2.
- If survive10 is null while the lead holds, transmission ease does not explain the lead.

## 6. Limits
- Rhythm was fixed at an 800 ms inter-onset interval, so the paper says nothing about rhythm ratios.
- Melodies were 3–12 tones of synthetic timbre, not songs. There were no words, harmony or repetition structure.
- Pitch was continuous; our data are 12-TET.
- Two online groups. Chains were short, one-way, and had no feedback.
- Ease, as shown here, comes from amateur memory and the voice. Covers are made by professionals working from recordings.
- The model fits are not given in the text, so the T3 parameters are mine. Figure-only numbers were not read.
