# Information theory, statistical learning and memory: how much a section should repeat, and how much a melody should lean on one pitch

Derivation pass for Luthier (Q3 and Q4 mainly; side results for Q1). Labels on every claim: **MEASURED** (a study reports data), **THEORY ONLY** (a published model states it), **OUR INFERENCE** (our derivation or simulation; no source states it). Project figures (pop 3/4 D = 6, engine D = 10, Essen 0.28, the engine's 0.39 to 0.42, lead-sheet percentiles) appear only as checks, never as inputs. No TheSession data and no figure from the withdrawn studies was used. The earlier passes (SUMMARY.md, reports 2 and 3) are not repeated here; in particular report 3 already did the one-line k·w arithmetic, and this pass derives it, generalises it and gives the optimum it should be aimed at.

Simulations (all OUR INFERENCE) are in `/home/claude/fp_sims/information/`. They read no song data. Rerun each with `python3 -I <script>` from any directory:
- `q3_repetition.py`: counts N, the bar rhythms on an eighth grid; exchangeable (Dirichlet / Pitman–Yor) and local-cache generators scored by binding information; the multiplicative-weight model. Writes `q3_results.json`. The saved JSON came from `--quick` (300 samples per cell); the full run uses 1,500 samples and takes a few minutes.
- `q3_optimum_vs_N.py`: where the optimum sits against the style's entropy per fresh bar (H0), section length n and memory window W. Writes `q3_optimum_vs_N.json`. About 10 s.
- `q3_cache_focus.py`: a finer λ grid for the cache generator, plus growth curves D(t). Writes `q3_cache_focus.json`. About 5 min.
- `q4_pitch_anchor.py` and `q4_extra.py`: a pitch chain with a hidden tonal anchor, scored by binding information, with and without an entropy-rate ceiling, swept over the number of pitches M. Writes `q4_results.json`, `q4_constrained.json` and `q4_extra.json`. About 1 min.
- `q1_phase_floor.py`: the smallest downbeat share at which a listener can find the bar's phase from stresses alone. Prints only.

---

## The objective: which listener quantity to maximise

### Takeaway
One published quantity peaks between "all repetition" and "no repetition" by construction: Abdallah and Plumbley's predictive information rate (PIR). Summed over a section, it is their binding information. It is used here as the single objective for both rhythm and pitch. The behavioural inverted-U studies support "intermediate is preferred" but don't test PIR as such, so choosing PIR is a modelling choice.

### Cited Findings
- THEORY ONLY: predictive information is "the mutual information between the past and the future of a time series". It "can remain finite, grow logarithmically, or grow as a fractional power law". Logarithmic growth goes with learnable finite-parameter models, and the coefficient counts the model's dimensions; power-law growth goes with nonparametric models — [Bialek, Nemenman & Tishby 2001, arXiv physics/0007070](https://arxiv.org/abs/physics/0007070) (abstract read through a summary tool).
- THEORY ONLY: PIR is I(X; Y | Z) = H(X | Z) − H(X | Y, Z), with Z the past, X the present and Y the future: "the average rate at which new information arrives about the future". Markov chains that maximise it "have intermediate entropy", between deterministic and uncorrelated sequences. A deterministic cycle has PIR zero. For N > 3 states the numerically found maximum PIR was close to, perhaps slightly below, ½ log N, which they did not prove. A link to aesthetic value is conjectured, not tested — [Abdallah & Plumbley 2009, Connection Science](https://core.ac.uk/download/30696123.pdf) (read through a summary tool; flag).
- THEORY ONLY: binding information is B(X₁..N) = H(X₁..N) − Σₜ H(Xₜ | all other X). It is "zero for sets of independent random variables". It is what you get "if the PIR rate is accumulated over successive time steps". For binary variables the maximisers are "parity" processes — [Abdallah & Plumbley, arXiv 1012.1890](https://arxiv.org/abs/1012.1890); formula from the [ar5iv full text](https://ar5iv.arxiv.org/html/1012.1890) (read through a summary tool).
- MEASURED: chord pleasure depended jointly on uncertainty and surprise. It was high for low uncertainty with high surprise, and for high uncertainty with low surprise, over 80,000 chords from US Billboard songs — [Cheung et al. 2019, Cambridge summary page](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/) (summary page only; the model is not named there; [PubMed record](https://pubmed.ncbi.nlm.nih.gov/31708393/) not readable through the tool).
- MEASURED: infants of 7 to 9 months (42 and 30) were most likely to look away from events that were very predictable or very surprising under an ideal Markov Dirichlet-multinomial learner. Their Goldilocks value was about 1.25 bits in Experiment 1 — [Kidd, Piantadosi & Aslin 2012](https://sites.socsci.uci.edu/~lpearl/courses/readings/KiddEtAl2012_GoldilocksEffectInfants.pdf) (read through a summary tool).
- MEASURED (carried from an earlier pass): musical liking follows an inverted U on information content and entropy — [Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811).
- MEASURED: "a single, central capacity limit averaging about four chunks", seen when rehearsal and recoding are blocked — [Cowan 2001, BBS](https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf) (abstract, read through a summary tool).

### Inferences
- OUR INFERENCE: binding information rewards material that is surprising when it first appears but then pays off by predicting later events. Material that never recurs (iid) binds nothing. A single repeated event binds only once. That is the mathematical form of "repeat enough to be learned, vary enough to be worth learning".
- OUR INFERENCE: for an exchangeable generator (any process whose probabilities don't depend on order, such as the Dirichlet process), every conditional entropy depends only on how many other bars are conditioned on. So H(Xₜ | j others) = h(j), and B = Σₜ [h(min(t−1, W)) − h(min(t−1, W) + min(n−t, W))] for a listener who holds W bars back and W bars ahead. This makes Cowan's capacity an exact, one-parameter part of the objective. It is the identity used in `q3_repetition.py`.
- OUR INFERENCE: Kidd's ~1.25 bits per event lies near the entropy rate of our PIR-optimal pitch chains (1.25 to 1.5 bits a note, Q4 below). That is a loose coincidence across domains, not evidence.

### Gaps
- No study has measured binding information or PIR against liking or memory for melodies. A&P state the aesthetic link as a conjecture.
- Kuhn & De Mori 1990 (cache language model) was located only by its bibliographic record ([BibSonomy](https://bibsonomy.org/bibtex/2efa23d6059ec6d9809757642b58bbb02/nlp)), and IDyOM's mix of a short-term and a long-term model only through search listings. Neither was read in this pass, so neither is used for a value. The mixture form below is derived, not borrowed.

---

## Q3: how many distinct bar rhythms a 16-bar section should use

### Takeaway
Maximising binding information over a 16-bar section gives **D\* ≈ 4 to 6 distinct bar rhythms** (repeat share 0.62 to 0.75). Bars within 10% of the optimum span roughly 3 to 7. This holds whether repetition is modelled as exchangeable reuse (Dirichlet process) or as copying from the last few bars (a cache with a Cowan-sized window), and for any well-formed bar vocabulary at eighth resolution. Even for an infinitely rich vocabulary the optimum never passes ~8.3 of 16. The engine's 10 sits outside the band at every setting and loses 35% to 53% of the attainable binding. Pop 3/4's measured 6 (4 to 8) sits inside it (a check, not a source). A small multiplicative weight is inert because it multiplies the *odds* of reuse, k/(N−k), which start near 0.01 to 0.05. The optimum needs odds of about 2.

### Cited Findings
- MEASURED (project count, check only): engine sections median D = 10 (middle half 8 to 12) against pop 3/4 clips 6 (4 to 8). Bars on a rhythm already sung: 0.375 against 0.625 — [fixlist 749.259](/home/claude/wm_context/fixlist_v54.md).
- MEASURED (project count, check only): in the pop clips a two-bar unit repeats the unit two back 0.231 of the time and the unit one back 0.156 — [fixlist 749.257](/home/claude/wm_context/fixlist_v54.md).
- THEORY ONLY: see the objective section for PIR, binding information and the ~4-chunk limit.

### Inferences

**N, the bar vocabulary (OUR INFERENCE, counted in `q3_repetition.py`).** Six eighth slots fit both a 3/4 bar and a 6/8 bar. Mark each slot Onset, Hold or Rest, with no Hold after a Rest:
- 377 patterns in all;
- 370 with at least one onset;
- **63** distinct onset patterns;
- **120** "sung bars" (rests only at the bar's end; a held slot 1 is a tie in).

So log₂N runs from 6.0 to 8.5 bits. A 4/4 bar (8 eighths) gives 255 onset patterns and 502 sung bars, about 2 bits more. **3/4 and 6/8 have the same N.** The metre changes the weights on the patterns, not their number. The style table's real entropy H0 = H(G0) ≤ log₂N. The engine's memoryless draws give D ≈ 10, which iid draws would give from an effective vocabulary of ~15 (H0 ≈ 3.9 bits; `iid_D` in `q3_results.json`). That is a diagnosis of the engine, not a target.

**Model A, exchangeable reuse (Dirichlet process, concentration α).**
- The predictive rule: p(bar = x | m bars sung) = (cₓ + α·G0(x)) / (m + α).
- Expected distinct rhythms: E[D_n] = Σᵢ₌₀ⁿ⁻¹ α/(α+i). Our simulation reproduces it: α = 2 gives 4.87 against 4.88 by formula, and α = 3 gives 5.98 against 5.99.
- When fresh draws rarely coincide, binding information has the closed form **B ≈ H0 · (E[D] − E[S₁]) − (entropy of the reuse choice)**, where E[S₁] = nα/(α+n−1) is the expected number of rhythms sung only once. **Read: binding is about H0 bits for every bar rhythm that comes back.** A rhythm sung once binds nothing.
- The leading term alone peaks at α\* = 6.3, D\* = 8.3 for n = 16. That is the ceiling as H0 → ∞.
- The entropy-of-reuse penalty pulls the optimum lower at realistic H0 (`q3_optimum_vs_N.json`, n = 16):

| H0 (bits per fresh bar) | Vocabulary it stands for | D\*, W = 4 | D\*, W = 8 | D\*, whole section | 90% band of D |
|---|---|---|---|---|---|
| 4 | ~16 equally likely bars | 2.4 | 2.4 | 3.4 | 2.4–4.2 |
| 6 | 63 onset patterns | 3.4 | 4.2 | 4.2 | 3.4–6.0 |
| 7 | 120 sung bars | 4.2 | 4.2 | 4.9 | 3.4–6.9 |
| 8 to 8.5 | 370 bars with rests | 4.2 | 4.9 | 6.0 | 3.4–7.6 |
| 10 | 1,000+ | 4.9 | 6.0 | 6.0 | 4.2–8.2 |

- With N uniform and coincidences included (`q3_results.json`): N = 64 peaks at α ≈ 1.5 (D 4.0), N = 300 at α ≈ 2 (D 4.9).
- At D ≈ 10 (α = 12) binding falls to 6.1 of 12.2 bits (N = 64) and 12.1 of 18.7 (N = 300). With W = 4 it is 8.0 of 17.0. That is a 35% to 53% loss.
- Pitman–Yor discount d = 0.25 or 0.5 (Heaps-like growth) moves D\* only to 3.6 to 4.9.

**Model B, local cache (copy one of the last W bars with probability λ, else draw fresh from the table).** Exact conditionals, 1,000 sections per cell (`q3_cache_focus.json`):

| N | W | λ\* | D\* | repeat share | λ band within 10% of best (and its D range) |
|---|---|---|---|---|---|
| 16 | 4 | 0.75 | 4.0 | 0.75 | 0.65–0.85 (2.9–5.3) |
| 64 | 4 | 0.65 | 6.0 | 0.63 | 0.60–0.80 (3.9–6.7) |
| 64 | 8 | 0.75 | 4.6 | 0.71 | 0.60–0.85 (3.2–6.6) |
| 128 | 4 | 0.65 | 6.1 | 0.62 | 0.60–0.80 (4.0–6.8) |
| 128 | 8 | 0.70 | 5.3 | 0.67 | 0.60–0.80 (4.0–6.9) |

- So **λ\* ≈ 0.65 to 0.75**: about two bars in three should be drawn from the section's own last few bars. This matches the "about 2 to 1" mixture guessed in report 3, now derived. With Cowan's W = 4 and a 63- to 120-bar vocabulary, D\* ≈ 6.

**Why a multiplicative weight barely moves D (derivation).** Suppose a bar is drawn from N admissible candidates of equal base weight, and the k already sung in the section get weight w. Then
  **P(reuse) = k·w / (k·w + N − k)**, or in odds: odds(reuse) = w · k/(N − k).
With unequal base masses and g the table mass on the sung set, P = w·g/(w·g + 1 − g). Three consequences follow:
1. The weight multiplies odds that start tiny. For N = 63 to 300 and k = 3, k/(N−k) is 0.01 to 0.05. A weight of 2 to 5 gives reuse of 2% to 20%. The DP sweep (`weight` in `q3_results.json`) shows it: N = 300 goes from 15.6 to 15.3 distinct at w = 2 and to 14.3 at w = 5; N = 64 goes from 14.3 to 13.1 and 11.0.
2. Reaching the derived λ\* ≈ 0.68 needs odds ≈ 2.1, so **w ≈ 2.1·(N − k)/k**: about 42 for N = 63, k = 3; 126 for N = 120, k = 2; 210 for N = 300, k = 3. N and k change from line to line (syllable fit and the size of the admissible window set), so **no constant w gives a constant reuse share**. Early in a section, with k small, the section stays fresh; late it locks up.
3. The DP optimum, written as a weight per already-sung rhythm, is w(x) = 1 + cₓ·N_eff/α. That is ~30 to 60 per earlier singing at N_eff 64 to 128 and α 2 to 3. It grows with how often the rhythm has been sung, which a constant weight can't do.

So the form to build is the mixture **p(bar) = λ·p_section(bar) + (1 − λ)·p_table(bar)**, with λ ≈ 0.65 to 0.75, set directly. p_section is either recency-based (cache) or count-based (DP); the growth-curve test below tells which.

**Shape of D(t) through the section (`q3_cache_focus.json`).**
- DP with α = 2: concave, log-like: 1, 1.67, 2.16, 2.56, 2.90 … 4.87. Half the section's rhythms appear by bar 4.
- Cache with λ = 0.7, W = 4: linear at about 0.29 a bar: 1, 1.30, 1.59 … 5.28.
- iid from 15 types: 1, 1.93, 2.80 … 10.0.
- Exchangeable processes (DP, iid) give the same D(t) after the bars are shuffled. A cache does not. Shuffling bars within a section is therefore a clean test of which repetition form a corpus has. The clips' lag-2 excess (0.231 against 0.156 at lag 1) already points to local, phrase-periodic reuse (check only).

**Metre and section length (OUR INFERENCE).**
- N is the same for 3/4 and 6/8, and D\* depends on the vocabulary only through log N. So the derivation predicts that **3/4 and 6/8 sections in the same style use about the same number of bar rhythms (within ±1)**. Differences come from the style's table entropy, not the metre. 4/4's extra ~2 bits per bar predicts at most about +0.8 to +1.8 distinct rhythms per 16 bars.
- Section length: D\* ≈ 2.7 to 3.7 for 8 bars, 4 to 6 for 16, 5 to 9 for 32 (`q3_optimum_vs_N.json`). Under the DP form that growth is roughly α·ln(1 + n/α).
- If listener memory is measured in seconds rather than bars, the 6/8 bar (two beats) packs more bars into W. The effect on D\* is small: W from 4 to 16 moves D\* by about 1.

### Gaps
- The style table's real H0 for Hooktheory 3/4, the lead sheets and Essen wasn't computed (no data read in this pass). It is the one style input the derivation needs.
- Whether a "chunk" is a bar, a two-bar unit or a line isn't settled by Cowan. W was varied over 2 to 16 instead. The answer moves by about 1.
- The cache generator copies single bars. Copying whole two-bar or four-bar units (the clips' lag-2 excess) wasn't modelled, so the share of exact two-bar repeats isn't predicted here.

---

## Q4: how much of a melody should sit on its commonest pitch, and its range

### Takeaway
Under the same objective, with a hidden tonal anchor the listener must learn, the PIR-optimal melody **does not lean on its anchor at all**. It moves by steps (mean about 1 scale step, unisons 3% to 11%) over as many pitches as it has. Its commonest-pitch share is the stationary maximum plus sampling inflation:
- **about 0.22 to 0.25 for a 7-pitch tune of 48 to 96 notes**;
- about 0.29 to 0.31 for 5 pitches;
- higher in short excerpts (0.31 at 16 notes, 7 pitches).

The objective is flat, so leaning costs little: within 10% of the optimum the whole-tune share can reach about 0.37 to 0.42 with 7 pitches and about 0.45 with 5. The engine's 0.39 to 0.42 on 6 pitches is therefore at the band's edge, a small loss. Its 6-pitch alphabet costs more: 12% to 21% of binding per note against 8 to 11 pitches. Heavy leaning (0.7 to 0.9, recitation) becomes optimal only when the melody's entropy budget is squeezed below ~1.3 bits a note. A speech-rate information budget puts that at **roughly 4 to 5 syllables a second**, far above sung rates.

### Cited Findings
- MEASURED: stability ratings of tones track their time-on-tone (r ≈ .82) in Indian and Western listeners hearing rags — [Castellano, Bharucha & Krumhansl 1984](https://core.ac.uk/download/191890562.pdf) (carried from report 2).
- MEASURED (summary press release): 17 languages share an information rate of about 39 bits a second, with 5 to 8 bits a syllable. Faster languages carry less per syllable. The authors suggest this "may reflect an optimal rate" of processing — [CNRS press release on Coupé et al. 2019](https://www.cnrs.fr/en/press/similar-information-rates-across-languages-despite-divergent-speech-rates) (press release only; the [paper on PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6984970) could not be read through the tool; flag).
- MEASURED: across 55 languages, song is slower in onset rate than speech (D = 1.6), higher, and more stable in pitch, while interval size is equivalent — [Ozaki et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11095461) (carried from an earlier pass; figures to check).
- MEASURED (project counts, checks only): the engine's 3/4 tunes: range 9 semitones, 6 pitches, commonest pitch 0.39 to 0.42 (by note). Essen's triple arm: 0.287 and 0.280. Lead-sheet waltzes: commonest pitch 0.167 / 0.225 / 0.313 (10th, 50th, 90th percentiles), distinct pitches 8 / 11 / 14.3. Form B, with 11 pitches, gave 0.269 — [fixlist 749.226, 749.227 and the repair readings](/home/claude/wm_context/fixlist_v54.md).

### Inferences

**Model (OUR INFERENCE).** M pitches in register order. An anchor θ is unknown to the listener (uniform prior). Pitch moves as a Markov chain:
- K_θ(i→j) ∝ k(|j−i|)·(A if j = θ else 1), with k(0) = ρ for a repeat and k(d) = e^(−(d−1)/τ) for a move of d scale steps.
- A is the pull to the anchor, τ the leap scale, ρ the weight on repeats.
- The score is binding information over n notes, by Monte Carlo with exact conditionals over every candidate pitch and anchor (`q4_pitch_anchor.py`).

**Result 1: the unconstrained optimum has A = 1.** That holds for every M and n tried (`q4_results.json`, best rows):
- M = 7, n = 16 to 32: τ = 0.5, ρ = 0.05; mean step 1.1 scale steps; unisons 2.6%; entropy rate 1.50 bits a note; binding 0.60 bits a note.
- M = 5: τ = 0.25, ρ = 0.2; mean step 0.9; unisons 11%; entropy rate 1.25; binding 0.51 bits a note.

Reason: once learnt, the anchor is worth at most log₂M bits. Sequential (step) structure binds ~0.5 to 0.6 bits on every note, and a lean on one pitch spends that sequential structure. So the objective doesn't ask for the tonal centre to be marked by note share. That fits the earlier finding that the centre is carried by time, position and finals (report 2, Castellano et al.) and suggests it should be.

**Result 2: commonest-pitch share at the optimum and its tolerance band** (`q4_extra.json`). Median share on the commonest pitch, by tune length:

| M | A (anchor pull) | binding, % of best | 16 notes | 32 notes | 48 notes | 96 notes |
|---|---|---|---|---|---|---|
| 7 | 1 (optimum) | 100 | 0.31 | 0.28 | 0.25 | 0.22 |
| 7 | 3 | 94 to 96 | 0.375 | 0.31 | 0.31 | 0.29 |
| 7 | 5 | 93 | 0.41 | 0.375 | 0.375 | 0.365 |
| 5 | 1 (optimum) | 100 | 0.375 | 0.34 | 0.31 | 0.29 |
| 5 | 3 | 96 | 0.44 | 0.41 | 0.40 | 0.40 |
| 5 | 5 | 88 | 0.50 | 0.50 | 0.50 | 0.49 |

- Across the full grid, configurations within 10% of the best reach an anchor stationary share of 0.35 to 0.42 (M = 7, n 16 to 32) and 0.41 to 0.55 (M = 5). The band narrows as n grows.
- **Predicted rule:** commonest share ≈ (stationary maximum of a stepwise walk over M pitches, about 1.2/M to 1.5/M) plus a sampling term that shrinks like 1/√n. For a 7-pitch tune of about 50 notes the optimum is ~0.25, with a soft ceiling at ~0.37.
- Checks: Essen's 0.28 and the waltz median of 0.225 (with more pitches) fit. The engine's 0.39 to 0.42 on 6 pitches is at the ceiling, and form B's 0.269 on 11 pitches is near the optimum. All are checks, not sources.

**Result 3: range has no information optimum, only diminishing returns** (`q4_extra.json`, M sweep at A = 1, n = 16). Binding per note by number of pitches:

| M | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| bits a note | 0.32 | 0.43 | 0.51 | 0.56 | 0.60 | 0.64 | 0.66 | 0.71 | 0.74 |

- The gain falls from ~0.2 bits per doubling of M near M = 4 to ~0.15 near M = 8 to 13. So the derived rule is "as many pitches as the voice comfortably allows". The ceiling is vocal, not informational.
- The engine's 6 pitches lose 12% to 21% against 8 to 11. That is a larger loss than its concentration costs, which supports fixing range (749.227) before the share (749.226/.255): the share follows from the range.
- On a 7-note scale, 8 to 9 pitches means about an octave or slightly more (12 to 14 semitones). The waltz 10th percentile of 12 is a check.

**Result 4: recitation is a budget effect, and the switch is abrupt** (`q4_constrained.json`, n = 16). Maximising binding under a ceiling on pitch entropy rate:
- **M = 7:** the optimum keeps A = 1 down to a 1.6-bit ceiling. At 1.3 it switches to A = 3 (share 0.31, sample top 0.41). At 1.0 it is A = 8 with 66% repeats (share 0.73). At 0.7 it is A = 15 (share 0.86, unisons 79%), a reciting tone.
- **M = 5:** the switch comes at 1.0 (share 0.47), and at 0.7 the share is 0.88.

**Linking the ceiling to syllable rate (OUR INFERENCE, strong assumption).** Assume sung text plus melody share the ~39 bits a second that Coupé et al. found for speech. Then the pitch budget per syllable-note is
  **h_p,max(R) = C/R − h_text − h_rhythm**,
with C ≈ 39 bits/s, h_text ≈ 5 to 8 bits a syllable (Coupé's range) and h_rhythm ≈ 1 to 1.5 bits a note (our assumption for a 2- to 3-value duration alphabet). The PIR optimum needs ~1.3 to 1.5 bits. So the budget binds only above
  **R\* = C/(h_text + h_rhythm + 1.4) ≈ 3.7 to 5.3 syllables a second.**
The budget reaches 0.7 bits (reciting-tone shares above 0.85) at about 4.0 to 5.8 syllables a second. Ordinary song (1 to 3 syllables a second, slower than speech per Ozaki et al.) is far from the threshold. So the derivation predicts:
- no dependence of the commonest share on syllable rate at song rates;
- a steep rise only near speech rates (parlando, patter, psalmody, rap).

That puts the engine's 0.39 to 0.42 at about 2 syllables a second outside any budget explanation. Its cause is the narrow alphabet.

**Section dependence (OUR INFERENCE).** At the optimum, section matters only through:
- (i) its number of distinct pitches M;
- (ii) its length n, since shorter sections read higher shares by sampling alone: 0.31 at 16 notes against 0.25 at 48 for 7 pitches;
- (iii) its syllable rate, only if that nears R\*.

So counts "by third of the song" must be compared at matched n against this sampling baseline, or a section effect will be invented. A verse and a chorus with the same M and n should differ by less than about 0.03.

### Gaps
- The anchor model gives every pitch the same prior chance of being the anchor and ignores finals, strong beats and duration, which carry the centre in real music. A positional cue would let the share stay low while the centre stays clear, which strengthens Result 1. That wasn't simulated.
- The 39 bits/s budget is a speech figure, read through a press release. Nothing read shows that sung text plus melody share one budget. R\* is a hypothesis with one free constant.
- Coupé's speech-rate range in syllables a second wasn't read (the paper was blocked), so no measured speech rate is quoted here.
- Counting by duration rather than by note (report 2's advice) wasn't modelled. The chain counts notes.

---

## Side results reached: Q1 (beat 1 in 3/4 and 6/8) and Q2

### Takeaway
For stresses that fall independently given the bar's phase, binding information rises steadily with the share on beat 1. So the information objective sets no interior optimum for Q1. It says "as many stresses on beat 1 as the words allow". A learnability floor follows from phase-finding: with stresses as the only cue, a listener needs **about 0.56 on beat 1 in 3/4** (0.64 in 6/8 felt in two) to find the downbeat in three phrases out of four from six stresses. Accompaniment and other cues lower that. Q2 (arriving early) isn't reached by this pass.

### Cited Findings
- MEASURED (project counts, check only): lead-sheet waltzes, first-beat stress by song: 25th percentile 0.583. The borrowed 3/4 line is 0.45 and the deduced pop 3/4 table gives 0.50. Mark 2 was rewritten as min(1, beats ÷ stresses) — [fixlist 749.226, 749.236 to 749.249, "K3's first-beat line is borrowed"](/home/claude/wm_context/fixlist_v54.md).

### Inferences
- OUR INFERENCE (`q1_phase_floor.py`): the smallest beat-1 share for which the most-stressed position is the true downbeat with probability ≥ 0.75 (≥ 0.9):

| Stresses heard | 3/4 (3 positions) | 6/8 felt in two (2 positions) |
|---|---|---|
| 4 | 0.61 (0.76) | 0.67 (0.81) |
| 6 | 0.56 (0.69) | 0.64 (0.75) |
| 8 | 0.53 (0.64) | 0.62 (0.72) |
| 12 | 0.50 (0.59) | 0.60 (0.68) |

  The waltz quarter-percentile of 0.583 sits on the 6-stress floor. Accompanied pop at 0.45 to 0.50 would need accompaniment to carry the phase. Both are checks.
- OUR INFERENCE: since binding information rises steadily with the beat-1 share, the rule is a ceiling, not a target: each line puts min(1, bars ÷ stresses) of its stresses on beat 1 as the words permit. Mark 2 (749.249) already has that form.
- The 6/8 eighth-slot ranking can't come from this independent-stress model. A uniform spread over the other slots can't rank them. A profile with equal weight on slots 1 and 4 would leave bar and half-bar ambiguous, which argues that slot 1 must outrank slot 4 strictly. The size of that gap isn't derived.

### Gaps
- Q2 (how often to arrive one division early) has no derivation here. In information terms an early arrival is a surprise placed where the metre is already certain, which Cheung's low-uncertainty × high-surprise cell rewards. That is only a direction (THEORY ONLY reading of [Cheung et al. 2019](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/)).

---

## (a) Derived equations and predicted values, with assumptions

### Takeaway
Two numbers come out of one objective (binding information, Abdallah & Plumbley): the bar-rhythm reuse share and the commonest-pitch share. Both are OUR INFERENCE.
- **Q3:** D\*(16 bars) ≈ 4 to 6 (band 3 to 7), reuse mixture λ\* ≈ 0.65 to 0.75, the same in 3/4 and 6/8.
- **Q4:** commonest-pitch share ≈ 0.22 to 0.25 for 7 pitches over 48 to 96 notes (soft ceiling ~0.37 to 0.42), ~0.30 for 5 pitches; range as wide as the voice allows; recitation only above ~4 to 5 syllables a second.

### Cited Findings
- See the sections above. Every number below is derived in `/home/claude/fp_sims/information/`.

### Inferences (all OUR INFERENCE)
**Q3 equations**
1. N on a 6-eighth bar (3/4 and 6/8): 63 onset patterns, 120 sung bars, 370 with rests. log₂N = 6.0 to 8.5 bits. 4/4 adds about 2 bits.
2. Binding over a section with memory W: B = Σₜ [h(min(t−1, W)) − h(min(t−1, W) + min(n−t, W))]. This is exact for exchangeable generators.
3. Dirichlet form: E[D_n] = Σᵢ α/(α+i). For large vocabularies, B ≈ H0·(E[D] − nα/(α+n−1)) − (reuse entropy): about H0 bits per rhythm that comes back. The optimum for n = 16 runs from D\* ≈ 3.4 to 6 at H0 = 6 to 10 bits, with ceiling D\* = 8.3 as H0 → ∞.
4. Cache form: p(bar) = λ·(uniform over the last W bars) + (1 − λ)·p_table, with λ\* = 0.65 to 0.75 and D\* = 4 to 6 at W = 4 to 8, N = 64 to 128.
5. Weight form: P(reuse) = k·w/(k·w + N − k); odds = w·k/(N−k). To match λ\*: w ≈ 2.1·(N − k)/k, which is tens to hundreds and not constant across lines. The DP-equivalent weight per rhythm is 1 + c·N_eff/α.
6. Predicted values: D16 ≈ 4 to 6, repeat share 0.62 to 0.75, for sung 3/4 and 6/8 alike. 8 bars: 2.7 to 3.7. 32 bars: 5 to 9.

**Q3 assumptions:**
- The listener is an ideal Bayesian learner of the style's own reuse process.
- Bars are the units of memory; W runs 2 to 16 bars, with Cowan's 4 central.
- Fresh bars are drawn from a fixed style table of entropy H0.
- Binding information is what the listener values.
- Copying of multi-bar units and lyric constraints are ignored.

**Q4 equations**
7. Anchor-chain model: K_θ(i→j) ∝ k(|j−i|)·A^[j=θ]. At the optimum A = 1, with stepwise motion (mean |step| ≈ 1 scale step, unisons 3% to 11%).
8. Commonest share ≈ stationary maximum (~1.2/M to 1.5/M) + O(1/√n):
   - 7 pitches: 0.31 / 0.28 / 0.25 / 0.22 at 16 / 32 / 48 / 96 notes, with a soft ceiling (10% binding loss) of ~0.37 to 0.42;
   - 5 pitches: 0.375 / 0.34 / 0.31 / 0.29, ceiling ~0.45.
9. Binding per note rises with M: 0.51 / 0.56 / 0.60 / 0.64 / 0.66 / 0.71 bits at M = 5 / 6 / 7 / 8 / 9 / 11. There is no interior optimum; range is set by the voice, and 8 or more pitches beat 6 by at least 14%.
10. Recitation threshold: h_p,max(R) = C/R − h_text − h_rhythm. Concentration switches on when h_p,max < ~1.3 bits, at R\* ≈ C/(h_text + h_rhythm + 1.4) ≈ 3.7 to 5.3 syllables a second (C = 39 bits/s, h_text = 5 to 8, h_rhythm = 1 to 1.5). Shares reach 0.7 to 0.9 when h_p,max ≤ 1.0 to 0.7.

**Q4 assumptions:**
- The listener doesn't know the anchor and learns it only from pitch.
- Notes are equal-weighted, not duration-weighted.
- There is one anchor.
- Every pitch has the same prior chance of being the anchor.
- The speech information rate applies to text plus melody.

**Q1 (side):**
- Binding rises steadily with beat-1 share, so the rule is a ceiling (min(1, bars ÷ stresses) per line), not a target.
- Phase-finding floor from stresses alone: 3/4 0.56 (6 stresses, P = 0.75), 6/8 in two 0.64.
- In 6/8, slot 1 must strictly outrank slot 4; the size of the gap isn't derived.

### Gaps
- H0 for each style table wasn't computed, so where in the 4 to 6 range a given style falls is open.
- Q2 is not derived.

---

## (b) FALSIFICATION table

### Takeaway
Every prediction can be checked on data the project already holds. The cheapest decisive tests are three:
1. D16 with a shuffled-bar baseline (rows 1 to 4).
2. The commonest share regressed on distinct pitches and note count (rows 7 and 8).
3. The commonest share against syllables a second (row 10).

### Cited Findings
- The data sets named are the project's own holdings, listed in [SUMMARY.md](/home/claude/zeneng-pipeline/reports/world_music/SUMMARY.md) and [fixlist v54](/home/claude/wm_context/fixlist_v54.md). No new data is needed.

### Inferences (each row OUR INFERENCE)

| # | Prediction | How to check on held data | Result that proves it wrong | 749 finding |
|---|---|---|---|---|
| 1 | D16 (distinct bar rhythms in a section's first 16 sung bars) ≈ 4 to 6, band 3 to 7; repeat share 0.62 to 0.75 | 749.259's counter on Hooktheory 3/4 and 6/4 clips, the 3/4 and 6/8 lead sheets, Essen 3/4 and 6/8, OpenScore Lieder strophic songs, sections of 16 or more bars | Median D16 ≥ 8 or ≤ 2 in most sung corpora | 749.259 |
| 2 | Same style: 3/4 and 6/8 (6/4 clips) differ by ≤ 1 in D16; style differences exceed metre differences | Compare 3/4 vs 6/4 Hooktheory clips, and 3/4 vs 6/8 within Essen and within the lead sheets | Within one style, a metre gap > 1.5 that is larger than the gap between styles | 749.233, 749.259 |
| 3 | D16 rises with the style table's entropy per bar, H0, at about 0.4 to 0.9 rhythms per bit; 4/4 sections at most about 1 to 2 more than 3/4 at equal bars | Compute each corpus's bar-rhythm entropy, regress D16 on H0 across corpora and metres | Slope ≤ 0, or > 2 per bit | 749.259, 749.256 |
| 4 | Repetition is local (cache), not exchangeable: repeats concentrate at lags 1 to 4 bars (the 2-bar lag above lag 1); shuffling bars within a section lowers early-repeat counts | Lag of each repeated bar's previous occurrence; D(t) curve original against within-section shuffle, on clips and lead sheets | Shuffled and original D(t) indistinguishable, and lag distribution flat over the section (then the DP form holds and λ should be count-based) | 749.257, 749.259 |
| 5 | D grows like α·ln(1 + n/α) (DP) or about 0.29 a bar (cache): D8 ≈ 2.7 to 3.7, D32 ≈ 5 to 9 | D at 8, 16, 32 bars in long lead-sheet sections and Lieder | D32 ≥ 2·D16 (linear growth from a fresh-draw process) or D32 = D16 (complete saturation) | 749.259, 749.258 |
| 6 | A constant multiplicative weight 2 to 5 moves engine D16 by < 1.5 when a line's admissible windows number ≥ 100; a mixture λ = 0.65 to 0.75 brings D16 into 4 to 6 | Engine runs, seen seeds only: log k and N per line, compare observed reuse odds with w·k/(N−k), then the λ mixture | Observed reuse odds off w·k/(N−k) by more than a factor of 2, or λ = 0.7 leaves D16 ≥ 8 | 749.259 |
| 7 | Commonest-pitch share (by note) ≈ 0.25 for 7-pitch tunes of about 50 notes, ~0.30 for 5 pitches; rarely above ~0.40 in sung non-recitative song | Essen (3/4, 6/8, 4/4), Lieder vocal lines, lead sheets: share binned by distinct pitch classes M and note count n, by note and by duration | Corpus medians at matched M and n above the soft ceiling (> 0.42 for 7 pitches), or below 1/M | 749.226, 749.255 |
| 8 | Share falls with M and with n (≈ stationary max + O(1/√n)); M explains more of it than metre does | Regress share on 1/M, 1/√n and metre in Essen and Lieder | Metre term larger than the M term, or no fall with M | 749.227, 749.226 |
| 9 | Optimal motion is stepwise with few unisons (3% to 11%) | Unison rate and mean scale-step size in Essen and Lieder | Unison rates above 25% in metred, non-recitative song | 749.247, 749.226 |
| 10 | The share doesn't depend on syllable rate at 1 to 3 syllables a second; it rises steeply only above about 4 to 5 | Lieder and lead sheets with tempo: syllables a second per section against commonest share | A clear rising slope within 1 to 3 syllables a second, or no rise in the fastest (patter or parlando) sections | 749.226 |
| 11 | At matched M and n, verse and chorus shares differ by < 0.03; "by third of the song" differences vanish once n is matched | Lead sheets and clips with section labels; thirds compared against a resampled baseline of equal n | A section or third effect > 0.05 that survives n- and M-matching | 749.226, 749.255 |
| 12 | Binding per note rises with pitch count, so kept tunes use as many pitches as tessitura allows (at least 8; whole-tune range about 12 semitones or more) | Distinct pitches and range against voice type in the lead sheets and Lieder | Kept tunes cluster at 5 to 6 pitches although the voice allows more | 749.227 |
| 13 | With stresses as the only phase cue, unaccompanied worded song needs a beat-1 stress share of about 0.56 or more (3/4) or 0.64 or more (6/8 in two); accompanied pop can sit lower | Lieder vocal lines (worded) against Hooktheory clips; lead sheets as a middle case | Unaccompanied worded 3/4 songs routinely below 0.45 | 749.231, 749.252, 749.253 |
| 14 | Beat-1 stress share tracks each line's ceiling min(1, bars ÷ stresses) | Line-level regression on lead sheets and Lieder | No relation between a line's ceiling and its beat-1 share | 749.249 (mark 2), 749.236 |

### Gaps
- Rows 3, 7 and 8 need a style's H0 and the pitch and duration counts, which were not computed in this pass, by design.
- Licences for Essen, the clips' source and the lead sheets are still unconfirmed (SUMMARY.md). OpenScore Lieder is CC0.
- Nothing in this pass was used as a value from a song corpus. Rows 1, 7 and 13 have project checks that already agree with the predictions (pop 3/4 D = 6; Essen 0.28; form B 0.269; waltz first-beat 0.583), but those agreements were seen before the predictions were tested and so are not independent confirmations.
