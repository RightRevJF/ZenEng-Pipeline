# The mathematics of bar rhythm in 3/4 and 6/8: enumeration, ranking, and what follows for beat strength, early arrival and repetition

Pass date 28 November 2026. This is a derivation pass, not a survey. Every number marked OUR INFERENCE was computed by the code in `/home/claude/fp_sims/rhythm_math/` (`rhythm_core.py` holds the definitions, `derive.py` prints every table and writes `results.json`; `out_full.txt` is the printed run). Rerun with `cd /home/claude/fp_sims/rhythm_math && python3 derive.py` (about 50 s; `--quick` skips the Monte Carlo repetition part, about 20 s). Nothing in the code reads a corpus. Measured figures appear only as checks, never as inputs, and are marked as such.

Labels: **MEASURED** (a study or a team count reports data), **THEORY ONLY** (a published model states it), **OUR INFERENCE** (derived or computed here; no source states it). No TheSession data and no figure from the withdrawn studies were used. Earlier passes' figures are cited back to their reports (`reports/world_music/1_rhythm_and_metre.md`, `3_form_and_repetition.md`) where they were first read.

**Modelling assumptions used throughout (OUR INFERENCE, stated once):**
- A bar rhythm is a binary onset vector on a grid: 6 eighth-slots per bar, or 12 sixteenth-slots. Notes are held to the next onset. The representation can't tell a rest from a held note, so "slot 1 empty" means a tie or rest over the downbeat. The bar is treated as cyclic, as in the circle treatments of Toussaint and Milne; two-bar windows were also run as a check.
- Metric trees: 3/4 = bar → 3 beats → 2 eighths (weights 0, −2, −1, −2, −1, −2). 6/8 = bar → 2 beats → 3 eighths (weights 0, −2, −2, −1, −2, −2). Weights follow the Longuet-Higgins and Lee convention.
- Density (notes per bar, *d*, or exact onset count *K*) is an input. In the engine it comes from the lyric's syllables, so it is conditioned on, never predicted.
- The prior over patterns is the maximum-entropy (Gibbs) form P(x) ∝ exp(−β·C(x) − μ·K(x)), with μ solved so that E[K] = *d*. This is the least-committal distribution that fixes only the mean cost and the mean density. It is our modelling choice; the maximum-entropy literature was not fetched this pass.
- Free parameters: β (how strongly metric misfit is avoided, the one "style" knob), γ (the weight on a length-against-metre term, 0 or 1), q (the displacement rate in model D), and ρ (the repetition rate in the repetition models). None was fitted to data.

## Q0. How many bar rhythms are well-formed in 3/4 and 6/8?

### Takeaway
At eighth resolution there are 64 onset patterns. 32 of them start on the downbeat, and those 32 are exactly the 2^5 compositions of 6. Under explicit rules (no LHL syncopation, no note held through a beat of its own level, and adjacent duration ratios within 1:1, 2:1 or 3:1), **12 bars are well-formed in 3/4 and 9 in 6/8. Only 4 bars are well-formed in both, and 15 of the 32 downbeat bars are well-formed in neither.** At sixteenth resolution the counts are 141 (3/4) and 118 (6/8) of 4,095. The 3/4 tree loads its metric fit on the third Fourier component (the quarter pulse) and the 6/8 tree on the second (the dotted-quarter pulse).

### Cited Findings
- LHL syncopation: weights fall by one per metric level (downbeat 0). "Syncopations occur when a rest (or tied note) is preceded by a sounded note of lesser weight." Each syncopation's strength is R − N, the rhythm's index is the sum, repeated rhythms wrap around, and an unsyncopated rhythm scores 0. THEORY ONLY (a published model's definition), read through a summary tool ([Fitch & Rosenfeld 2007](https://web.uvic.ca/~aschloss/course_mat/MUS%20511/ARTICLES%20AND%20REFS%20FOR%20320/FitchRosenfeld20071.pdf)).
- WNBD: the sum over notes of D(x) divided by the number of notes, with T(x) the distance to the nearest strong beat in beat units. D = 0 on a beat, 1/T if the note ends at or before the next beat, and 2/T if it ends after the next beat but at or before the one after. The printed third case reads 1/T, which looks garbled; this code uses 2/T. Off-beatness counts onsets at positions coprime to *n* (1, 5, 7 and 11 for *n* = 12). THEORY ONLY, read through a summary tool ([Gómez et al. 2005](https://archive.bridgesmathart.org/2005/bridges2005-73.pdf)).
- Maximal evenness (Clough & Douthett 1991): every generic interval has one or two consecutive specific sizes. Following Quinn and Amiot, "a ME set with length k has a maximal Fourier coefficient with index k". THEORY ONLY ([Wikipedia, Maximal evenness](https://en.wikipedia.org/wiki/Maximal_evenness)). Amiot applies the DFT to rhythms. In Yust's analysis the coefficient's phase says whether on-beat (φ = 0) or off-beat (φ = π) material dominates, which magnitude alone can't tell. THEORY ONLY ([Yust's review of Amiot, MTO 2017](https://mtosmt.org/issues/mto.17.23.3/mto.17.23.3.yust.html)).
- Perfectly balanced rhythms have their "centre of gravity" at the centre of the circle (the first DFT coefficient is zero). THEORY ONLY ([Milne, Bulger & Herff 2017, J. Math. & Music 11(2–3):101–133](https://researchers.mq.edu.au/en/publications/exploring-the-space-of-perfectly-balanced-rhythms-and-scales/)).
- Balance and evenness are "both obtained from the discrete Fourier transform", and 177 participants hearing 1,252 rhythms gave "very strong evidence" that balance, evenness and entropy each affect memory and liking. MEASURED, abstract only: the direction and size of each effect were not available, so they are not used as a term in the prior ([Milne & Herff 2020, EPFL record](https://infoscience.epfl.ch/record/280081?ln=en)).
- Timing bounds: inter-onset intervals above about 100 ms are needed to judge duration, and rhythm "falls apart" beyond about 1.5 to 2.0 s. THEORY ONLY with relayed measurements (London's 2006 lecture notes, read through a summary tool) ([London, "How to Talk About Musical Metre"](https://web.uvic.ca/~aschloss/course_mat/MUS%20511/ARTICLES%20AND%20REFS%20FOR%20320/Musical%20Meter.pdf)).
- Lerdahl & Jackendoff's event rule "prefers structures that allocate strong beats to pitch-events", and their length rule MPR 5a prefers longer events on stronger beats. THEORY ONLY, read only as a paraphrase, not the rules' own wording ([L&J teaching summary](https://www.midside.com/pdf/eastman/fall06/th581/lerdahl_jackendoff.pdf)).
- Across recordings from 86 societies, the duration ratios 1:1, 2:1 and 3:1 make up 86% of rhythmic bigrams and every other ratio is under 1%. MEASURED; relayed in the earlier rhythm report and not rechecked ([Mehr et al. 2019](https://stevenpinker.com/publications/universality-and-diversity-human-song)). Every one of 39 groups had prior modes at 1:1:1 and 1:1:2. MEASURED; relayed ([Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)). These are the only reasons for the ratio rule below.

### Inferences
**The rules (OUR INFERENCE: each is a published principle turned into a threshold here):**
- WF-S: LHL = 0. This implies a downbeat onset, because an empty downbeat is always a syncopation in the cyclic form.
- WF-E: no note is held through a position of the same weight as its onset. This is MPR 5a's length rule: a note on beat 2 of 3/4 held through beat 3, or an eighth-slot note held over the next eighth in 6/8.
- WF-R: adjacent within-bar duration ratios are only 1:1, 2:1 or 3:1 (Mehr; Jacoby).
- WF-T: at sixteenth resolution, the shortest IOI is at least 100 ms (London).

**Counts (OUR INFERENCE, computed):**

| Grid and metre | Non-empty | Downbeat | S = 0 | S = 0, E = 0 | Ratio rule | **WF (S0, E0, R)** | Lenient (S ≤ 1, R) |
|---|---|---|---|---|---|---|---|
| 3/4, eighths | 63 | 32 | 18 | 14 | 44 | **12** | 26 |
| 6/8, eighths | 63 | 32 | 20 | 12 | 44 | **9** | 25 |
| 4/4, eighths (reference) | 255 | 128 | 42 | 42 | 126 | 30 | 54 |
| 3/4, sixteenths | 4,095 | 2,048 | 294 | 258 | 1,144 | **141** | 328 |
| 6/8, sixteenths | 4,095 | 2,048 | 342 | 210 | 1,144 | **118** | 372 |
| 3/4 two-bar window, eighths | 4,095 | 2,048 | 342 | 210 | 1,144 | 118 | 372 |
| 6/8 two-bar window, eighths | 4,095 | 2,048 | 420 | 156 | 1,144 | 66 | 403 |

- The 12 well-formed 3/4 bars, onsets as x: `x.....`, `x...x.`, `x..xx.`, `x..xxx`, `x.x.x.`, `x.x.xx`, `x.xxx.`, `x.xxxx`, `xxx.x.`, `xxx.xx`, `xxxxx.`, `xxxxxx`. By number of onsets K = 1 to 6: 1, 1, 2, 4, 3, 1.
- The 9 well-formed 6/8 bars: `x.....`, `x..x..`, `x..xxx`, `x.xx..`, `x.xx.x`, `x.xxxx`, `xxxx..`, `xxxx.x`, `xxxxxx`. By K: 1, 1, 1, 3, 2, 1.
- Only `x.....`, `x..xxx`, `x.xxxx` and `xxxxxx` are well-formed in both metres. The crotchet line `x.x.x.` is well-formed only in 3/4, and `x..x..` and `x.xx.x` only in 6/8: these are the hemiola pivots. The quarter-then-half bar `x.x...` fails in 3/4 only through WF-E (the length rule), and `x....x` fails only on the 5:1 ratio.
- **Duple trees make the length rule vacuous.** Between two positions of equal weight in a binary tree there is always a stronger one, so any note held that far is already an LHL syncopation: in 4/4, the S = 0 and the S = 0, E = 0 counts are both 42. Equal-weight neighbours exist only at ternary levels: beats 2 and 3 of 3/4, and the eighths inside a 6/8 beat. **So 3/4 and 6/8 need one weight (γ) that 4/4 can't supply.** This bears directly on 749.256 (4/4 figures acting outside 4/4).
- **Fourier reading of the trees.** The 3/4 weight vector (shifted to non-negative) has |W_k| = 4, 1, 1, 4 for k = 0 to 3. The 6/8 vector has 3, 1, 3, 1. The metric fit ⟨x, w⟩ = (1/n) Σ_k Re(X_k · conj W_k), so the 3/4 fit is carried by Re X_3 (onsets on even against odd slots, the quarter pulse) and the 6/8 fit by Re X_2 (the dotted-quarter pulse). Both carry an equal small downbeat term k = 1. At sixteenths, 3/4 gives |W| = 10, 1, 1, 4, 1, 1, 10 and 6/8 gives 9, 1, 3, 1, 3, 1, 9. The beat layers themselves are maximally even sets: {0, 2, 4} = ME(3,6) and {0, 3} = ME(2,6). Evenness therefore can't tell the metres apart; only the phase of X_3 against X_2 can.
- **Tempo bites only at sixteenths.** Every 3/4 sixteenth pattern meets the 100 ms floor up to crotchet = 150. At crotchet = 180 the sixteenth is 83 ms: 321 patterns meet the floor and 11 well-formed ones remain. In 6/8 every pattern passes up to dotted crotchet = 96. At 120 the sixteenth is 83 ms and 8 well-formed patterns remain.
- **The Povel–Essens clock is a poor metre detector on one bar.** Per clock tick, with W = 4, the 32 downbeat bars split 17 to 6/8 and 15 to 3/4, so a single bar seldom fixes its metre. Our implementation follows the commonly stated accent rules (an isolated onset, the second of two, the first and last of longer runs). Those rules and W = 4 weren't read in a primary source this pass; the [MMM 2003 page](https://www.mcg.uva.nl/mmm-2003/papers/mmm-16/mmm-16.html) confirms only that the C-score weights ticks on silence and on unaccented events.
- A two-bar 3/4 window at eighths has the same tree as one bar of 6/8 at sixteenths ([2, 3, 2]), hence their identical counts.

### Gaps
- Pressing's cognitive-complexity measure wasn't implemented: its sub-sequence types are defined for binary divisions, and no ternary generalisation was found in what was read.
- The Shmulevich & Povel coding weights weren't rendered on the page read, so their measure isn't computed.
- London's own well-formedness constraints (in *Hearing in Time*) weren't read in the original. Only the 100 ms and 1.5 to 2 s bounds from his lecture notes are used.

## Q1. How strongly is beat 1 favoured over beats 2 and 3 in 3/4, and how do the six eighth-slots of 6/8 rank?

### Takeaway
Under the maximum-entropy prior, **beat 1 takes about 0.43 to 0.52 of on-beat onsets in 3/4 for β = 1 to 3, and beat 3 sits near one third (0.28 to 0.34) at every β and density tried. Raising β moves onsets from beat 2 to beat 1 and leaves beat 3 almost untouched.** Beat 3 > beat 2 follows only from the length rule (γ > 0). LHL alone makes beats 2 and 3 exactly equal. In 6/8 the model ranks the slots **1 > 4 > 6 > 3 > 5 > 2**: the slots just before each beat outrank the slots just after. The same model with no extra parameter reproduces Essen 4/4's measured order b1 > b3 > b4 > b2.

### Cited Findings
- Essen 4/4 onsets: of 75,242, beat 1 has 19,221, beat 2 10,226, beat 3 14,280, beat 4 13,458. On-beat shares are 0.336, 0.179, 0.250, 0.235 (b4/b2 = 1.32), and about 24% of onsets are off the beat. MEASURED; relayed through the earlier report ([Murphy 2020](https://musmat.org/wp-content/uploads/2020/06/05-Scott.pdf)). Used here only as a check.
- The same rhythms were rated more syncopated in 6/8 than in 4/4 (r = 0.81). MEASURED; relayed through the earlier report ([Song, QMUL thesis](https://core.ac.uk/download/77042192.pdf)).
- The earlier pass found the fourth eighth of 6/8 to be a second landmark and the second and fifth eighths the weakest, from small samples. MEASURED (small samples); summarised in `reports/world_music/SUMMARY.md`, finding 5.
- Team figures: the 3/4 lead sheets' first-beat stress line is 0.45 (stressed syllables, standards). The 28 November ruling made it a watched figure, not a mark, for pop 3/4. MEASURED (team count; `fixlist_v54.md`, "K3's first-beat line is borrowed").

### Inferences
**Derived equation (OUR INFERENCE).** For slot s, P(onset at s) = Σ_x x_s · exp(−β[S(x) + γE(x)] − μK(x)) / Z(β, μ), where Z sums the same weights over all 63 non-empty patterns and μ is set by E[K] = *d*. The on-beat share of beat b is P(onset at b) / Σ over beats of P(onset at b'). Conditioned on K, the partition function is a polynomial in e^(−β): Z_K(β) = Σ_c N_{K,c} e^(−βc), where N_{K,c} counts the patterns with K onsets and cost c (the tables are in `results.json`).

**3/4 on-beat onset shares (b1, b2, b3), model LE (γ = 1), density *d* (OUR INFERENCE, computed):**

| β | d = 2.0 | d = 2.5 | d = 3.0 | Off-beat share of all onsets (d = 2.5) |
|---|---|---|---|---|
| 0.5 | .404 .279 .316 | .389 .287 .323 | .377 .296 .327 | .416 |
| 1 | .465 .232 .302 | .432 .250 .318 | .407 .266 .327 | .357 |
| 2 | .555 .160 .285 | .490 .194 .317 | .443 .224 .333 | .294 |
| 3 | .602 .120 .278 | .519 .164 .318 | .460 .202 .338 | .270 |
| 5 | .630 .096 .274 | .535 .146 .319 | .470 .189 .341 | .259 |

- Model L (γ = 0) gives b2 = b3 exactly at every β and K: (0.495, 0.253, 0.253) at d = 2.5, β = 2. The equality was checked by exact counts: for every (K, S) cell, onsets at slot 2 and slot 4 are equally frequent.
- Model LER (γ = 1, plus the hard ratio rule) gives (0.465, 0.208, 0.328) at d = 2.5, β = 2.
- So beat 1's lead over beat 2 runs from ×1.7 (β = 1) to ×3.2 (β = 3) at d = 2.5, and beat 3's lead over beat 2 from ×1.3 to ×1.9.
- **The mechanism is MPR 5a in a ternary tree.** A note on beat 3 always ends by the next downbeat. A note on beat 2 is the only on-beat note that can be held through an equal beat (the crotchet–minim bar `x.x...`), so the length rule taxes beat 2 and not beat 3. This gives a mathematical reason for the earlier report's "beat 3 as lead-in" finding without borrowing from 4/4.
- **4/4 check (MEASURED counts used only as a check).** With no parameter fitted, every model and every β ≥ 0.5 at d = 3 and d = 4 gives Essen's ordering b1 > b3 > b4 > b2. Examples: L, d = 3, β = 2 gives 0.426, 0.130, 0.262, 0.182 (b4/b2 1.40, off-beat 0.269); LER, d = 3, β = 3 gives 0.406, 0.144, 0.259, 0.191 (b4/b2 1.33, off-beat 0.195); Essen is 0.336, 0.179, 0.250, 0.235 (b4/b2 1.32, off-beat 0.24). The model somewhat overweights beat 1 at matched off-beat share. In 4/4 the b4 > b2 asymmetry comes from LHL itself (a note on beat 2 held over beat 3 crosses a stronger beat). In 3/4 the same asymmetry needs γ, which is why the 3/4 count of beat 2 against beat 3 is the decisive test of γ.
- **6/8 slot shares, model LE, d = 2.5 (slots 1 to 6):**
  - β = 1: .297 .104 .137 .194 .108 .160
  - β = 2: .366 .064 .114 .203 .080 .172
  - β = 3: .389 .046 .104 .206 .072 .182
  - Order 1 > 4 > 6 > 3 > 5 > 2 at every β ≥ 1. The pre-beat slots beat the post-beat ones, about ×1.8 (slot 3 against 2) and ×2.2 (slot 6 against 5) at β = 2. The on-beat split, slot 1 against slot 4, is 0.64 : 0.36 at β = 2.
  - Model L instead gives 1 > 4 > 5 = 6 > 2 = 3 (β = 2: .368 .087 .087 .205 .127 .127). The measured "2 and 5 weakest" of the earlier pass therefore favours γ > 0 over γ = 0, on small samples.
- **Sixteenth resolution keeps the same structure.** 3/4 LE, d = 2.5, β = 2 gives on-beat shares (0.554, 0.161, 0.285), with 0.205 of onsets on sixteenth off-slots. 6/8 gives (0.695, 0.305).
- **Two-bar windows show the cyclic one-bar assumption doesn't drive the result.** 3/4 LE, d = 4, β = 2 gives on-beat shares by beat .324 .076 .128 | .211 .091 .170: beat 3 > beat 2 in both bars, with the second bar's downbeat weaker through the hypermetric level.
- The 0.45 K3 line sits inside the predicted beat-1 band (0.43 to 0.52 for β = 1 to 3, d = 2.5). That is a plausibility check only: K3 counts stressed syllables, and this model counts onsets.

### Gaps
- The model is about onsets. It says nothing directly about where stressed syllables fall. A second layer (stress placed on the highest-weight onset available) would be needed for K3 proper.
- Milne & Herff's balance and evenness effects couldn't enter the prior, because their direction wasn't readable.
- β isn't derived. It's a style parameter, and the predictions are given as curves in β (see the falsification table).

## Q2. How often should a melody arrive one division early?

### Takeaway
The mathematics doesn't fix the rate; that is a style parameter. It does fix three things.
- **Where early arrivals go.** The two principled models disagree sharply, so the data can decide between them. Surface maximum-entropy LHL (model L/LE) sends only about 5 to 20% of 3/4 anticipations to beat 1, because anticipating the downbeat costs twice as much as anticipating beat 2 or 3. A well-formed deep rhythm displaced at rate q (model D) sends about 48 to 62% to beat 1.
- **A ceiling.** For the notated metre to stay the most likely parse, q must stay under 1/2, which is about 0.24 (3/4) to 0.26 (6/8) anticipated strong beats per strong beat at d = 2.5. Metre identifiability in 3/4 halves by q ≈ 0.3.
- **The size of the shift.** An eighth early is about e^β times likelier than a sixteenth early (about ×7 at β = 2).

### Cited Findings
- Rock's by-target anticipation shares: beat 1 0.504, beat 3 0.554, beat 2 0.439, beat 4 0.351, with 0.772 of quaver-level syncopations early. MEASURED; relayed in the earlier report and not rechecked ([Tan, Lustig & Temperley 2019](https://davidtemperley.com/wp-content/uploads/2019/04/tan-lustig-temperley.pdf)).
- "Fourth-position" syncopation appears to be absent from published 19th-century vocal music. MEASURED; abstract only, relayed ([Temperley 2021](https://cambridge.org/core/journals/popular-music/article/origins-of-syncopation-in-american-popular-music/941F3ADA4C6254F1D26025152F4806F3)).
- In 4/4 melodies, anticipating only the phrase-final note scored as well as many weak-beat anticipations (0.601 against 0.597), and anticipating every note scored lower (0.439). MEASURED; relayed ([Sioros et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01036/full)).
- Team figure: outside 4/4, rule 834's early entry fired at 4/4's 0.2 until 749.253 restricted it to the metre table's own share. MEASURED (team; `fixlist_v54.md` 749.253).

### Inferences
**Model L/LE (surface maximum entropy).** An early arrival at beat b is "slot b empty and slot b−1 sounding". Its LHL cost is w(b) − w(b−1). In 3/4 that is 2 for beat 1 (−2 → 0) and 1 for beats 2 and 3 (−2 → −1). In 6/8 it is 2 for beat 1 and 1 for beat 4. At sixteenths, the costs are 3 for beat 1 and 2 for beats 2 and 3 when a sixteenth early, and 2 and 1 when an eighth early. So, to first order, P(early at b) ∝ e^(−β·[w(b) − w(b−1)]). OUR INFERENCE.

| 3/4, LE, d = 2.5 | β = 1 | β = 2 | β = 3 |
|---|---|---|---|
| Early arrivals per bar at b1, b2, b3 | .059, .119, .119 | .010, .049, .049 | .002, .019, .019 |
| Per strong beat | .099 | .036 | .013 |
| Beat 1's share of early arrivals | .20 | .09 | .05 |

- With the ratio rule (LER, β = 2), beat 3 is anticipated more than beat 2 (0.050 against 0.025 per bar).
- 6/8, LE, d = 2.5: early arrivals per bar (b1, b4) are .074 and .131 at β = 1, and .013 and .055 at β = 2. Beat 1's share is 0.36 and then 0.19.
- 3/4 at sixteenths, LE, d = 2.5, β = 2: an eighth early, per bar (b1, b2, b3), .011 .041 .041; a sixteenth early, .002 .006 .006. OUR INFERENCE.

**Model D (deep well-formed rhythm plus displacement).** Draw a well-formed bar (WF-S, E, R) at density *d*. Each strong-beat onset whose preceding slot is empty moves one slot early with probability q. Then P(early at b) = q · P_deep(onset at b, slot b−1 empty). This turns the idea that syncopation is a surface displacement of an unsyncopated rhythm into a formula. The early-arrival rate is linear in q, about 0.48q per strong beat in 3/4 and 0.52q in 6/8 at d = 2.5. Target shares by beat (OUR INFERENCE):
- 3/4: d = 2.0, b1 .620, b2 .117, b3 .263; d = 2.5, .543, .163, .294; d = 3.0, .483, .203, .314.
- 6/8: d = 2.5, b1 .693, b4 .307.

Model D's ordering (b1 most anticipated) agrees in direction with rock's measured by-target shares, where beat 1 and beat 3 lead. That supports D over L for styles with syncopation. It is only a check: rock is 4/4 and its figures were relayed.

**Ceiling from metre identifiability (OUR INFERENCE).** A listener's posterior over 12 parses (3/4 or 6/8 tree × 6 rotations) is P(x | parse) = exp(−β_L·C)/Z_parse, with β_L = 2. Displacing every eligible beat (q → 1) turns a deep bar into a rotated copy of itself, so for q > 1/2 a phase-shifted parse becomes likelier than the true one. **q < 1/2 is therefore a necessary condition for a notes-only melody to keep its notated metre.**

| q | 3/4: P(MAP parse = true) | 3/4: E[posterior of true] | 3/4: early per strong beat | 6/8: P(MAP = true) | 6/8: E[posterior] | 6/8: early per strong beat |
|---|---|---|---|---|---|---|
| 0 | .513 | .386 | 0 | 1.000 | .379 | 0 |
| 0.1 | .417 | .333 | .048 | .898 | .340 | .052 |
| 0.2 | .332 | .283 | .097 | .801 | .302 | .104 |
| 0.3 | .257 | .238 | .145 | .708 | .266 | .156 |
| 0.4 | .194 | .196 | .194 | .618 | .232 | .207 |
| 0.5 | .140 | .158 | .242 | .533 | .198 | .259 |

(d = 2.5. Chance on 12 parses is 0.083. A single bar can't fully fix its metre, so even q = 0 leaves 3/4 at 0.51.)

- **3/4 is more fragile than 6/8.** Its MAP identifiability halves by q ≈ 0.3, about 0.15 anticipated strong beats per strong beat; 6/8's halves only near q ≈ 0.6.
- **Accompaniment changes the ceiling.** Where drums or chords carry the metre, the melody's ceiling doesn't apply. That fits rock's 0.35 to 0.55, which is above this notes-only ceiling, and the earlier finding that pop 3/4 has no external cycle, so its melody must carry the metre itself.

### Gaps
- No measured early-arrival rate exists for 3/4 or 6/8 melodies (earlier pass). Both models' q and β are open.
- The identifiability analysis uses single cyclic bars. Over several bars, identifiability rises and the ceiling would loosen somewhat; that wasn't computed.
- Which model holds (L or D) is the main open question, and the project's own corpora can settle it (falsification table).

## Q3. How many distinct bar rhythms should a 16-bar section use, and why 10 against 6?

### Takeaway
"Distinct rhythms in 16 bars" (D) and "bars on a rhythm already sung" (r) are one number: **r = 1 − D/16** exactly. That is why 10 ↔ 0.375 and 6 ↔ 0.625 in 749.259.
- **10 is what no memory produces.** Independent draws from a maximum-entropy vocabulary at β = 2 to 3 (an effective vocabulary of about 15 to 23 bar rhythms) give E[D] ≈ 9 to 10.6. Even the 12 strictly well-formed 3/4 bars, drawn uniformly, give 9.0.
- **6 can't come from vocabulary alone.** A memoryless draw would need an effective vocabulary of about 6.5, smaller than the strictly well-formed set. It needs a repetition process: about half of all bars copying an earlier bar (copy model ρ ≈ 0.55), or each binary span repeating its first half with ρ ≈ 0.3 (tree model).
- **The canonical AABA form gives 6 exactly.** Phrases built x y x z, with a fresh B phrase, give D = 6 by counting alone.

### Cited Findings
- Team figures. In a section's first 16 sung bars, the engine uses a median of 10 bar rhythms (middle half 8 to 12) and pop 3/4 clips use 6 (4 to 8). Bars on a rhythm already sung are 0.375 against 0.625. MEASURED (team; `fixlist_v54.md` 749.259).
- In the pop clips, a two-bar unit repeats the unit two back exactly 0.231 of the time and the unit one back 0.156. In the engine's pool the rate is 0.012 to 0.014. MEASURED (team; `fixlist_v54.md` 749.257).
- Across about 36,000 melodies, rhythm sequences repeat more than pitch sequences (about 71% against 51%). MEASURED, flagged: the main source's song list hasn't been screened for TheSession data, so this is used only as a direction check (`reports/world_music/SUMMARY.md` finding 7; `3_form_and_repetition.md`).

### Inferences
**Equations (OUR INFERENCE).**
- No memory: E[D_m] = Σ_x [1 − (1 − p_x)^m]. For a uniform vocabulary of N, E[D_16] = N(1 − (1 − 1/N)^16). That gives 10.0 at N = 15, 9.0 at N = 12, 7.6 at N = 9, 6.4 at N = 7 and 5.7 at N = 6. The effective vocabulary is N_eff = exp(H(p)).
- Copy model (each bar, with probability ρ, copies a uniformly chosen earlier bar): E[D_16] ≈ 1 + 15(1 − ρ) before collisions. D = 10 needs ρ ≈ 0.40 and D = 6 needs ρ ≈ 0.67.
- Tree model (16 = 2·2·2·2 bars; the second half of each span copies the first with probability ρ): E[D_16] = (2 − ρ)^4 before collisions. D = 10 needs ρ = 0.222 and D = 6 needs ρ = 0.435.
- Collisions with a finite vocabulary lower the ρ needed.

**Monte Carlo (3,000 to 20,000 runs per cell; base distribution model LE; OUR INFERENCE):**

| Metre, d, β | N_eff | No memory: E[D] (IQR) | Copy E[D] at ρ = .2 / .4 / .5 / .6 | Tree E[D] at ρ = .2 / .4 / .5 / .6 |
|---|---|---|---|---|
| 3/4, 2.5, 1 | 39.8 | 12.6 (12–14) | 10.6 / 8.6 / 7.5 / 6.2 | 8.9 / 5.8 / 4.7 / 3.5 |
| 3/4, 2.5, 2 | 22.8 | 10.6 (9–12) | 9.1 / 7.5 / 6.6 / 5.7 | 7.7 / 5.3 / 4.3 / 3.3 |
| 3/4, 2.5, 3 | 15.1 | 9.1 (8–10) | 8.0 / 6.7 / 6.0 / 5.2 | 6.9 / 4.8 / 4.0 / 3.1 |
| 3/4, 2.0, 2 | 15.9 | 9.1 (8–10) | 7.9 / 6.6 / 5.8 / 5.1 | 6.7 / 4.7 / 3.9 / 3.2 |
| 3/4, 3.0, 2 | 27.0 | 11.4 (10–12) | 9.8 / 8.0 / 7.1 / 6.0 | 8.2 / 5.5 / 4.4 / 3.5 |
| 6/8, 2.5, 2 | 19.2 | 9.9 (9–11) | 8.6 / 7.2 / 6.4 / 5.5 | 7.3 / 5.2 / 4.1 / 3.2 |
| 6/8, 2.5, 3 | 12.9 | 8.6 (8–9) | 7.6 / 6.4 / 5.8 / 5.1 | 6.6 / 4.7 / 3.8 / 3.2 |

- At sixteenths, N_eff rises to about 35 to 180 and memoryless E[D] to about 10 to 14 (section 7 of the output). A finer grid makes the "no memory gives 10 or more" conclusion stronger.

**Deterministic forms, 4 phrases × 4 bars (letters are bar rhythms; OUR INFERENCE, counting):**

| Form | Letters | D | r |
|---|---|---|---|
| No repetition | abcd efgh ijkl mnop | 16 | 0 |
| AABA, phrases all-new bars | abcd abcd efgh abcd | 8 | .50 |
| **AABA, phrases x y x z** | **abac abac dfdg abac** | **6** | **.625** |
| AABA, phrases x x y z | aabc aabc ddef aabc | 6 | .625 |
| AABA, x y x z, B shares A's cadence bar | abac abac dfdc abac | 5 | .69 |
| ABAB′ (period x y x z) | abac dfdg abac dfdh | 7 | .56 |
| ABAC, x y x z | abac dfdg abac hjhk | 9 | .44 |
| Two 8-bar periods | abac abad abac abad | 4 | .75 |

So 6 = 2 phrase types × 3 bar rhythms per phrase. That is the minimal "a phrase repeats, and inside a phrase one bar returns" structure.

**Lag check (OUR INFERENCE; the clips' lag figures weren't used to set anything).** The tree model at ρ = 0.3 (3/4, d = 2.5, β = 2) gives E[D] = 6.43, a one-back two-bar repeat rate of 0.213 and a two-back rate of 0.237. Memoryless draws give 0.005 and 0.006. The clips give D = 6, 0.156 and 0.231. The two-back rate and D match the equal-ρ tree. The clips' lower one-back rate (two-back ÷ one-back = 1.48, against the equal-ρ model's 1.11) says repetition is stronger at the phrase level (4 bars back) than between adjacent two-bar units. A phrase-level-only variant (ρ = 0.3 for adjacent bars, 0 between adjacent two-bar units, 0.7 at the 8- and 16-bar levels) overshoots: one-back 0.013, two-back 0.625, D 4.67. The truth lies between.

**Why 6 and not 10, in one line.** D is set by the repetition process, not by the vocabulary. Any well-formed vocabulary large enough to set varied lyrics (N_eff ≥ 12) gives D ≥ 9 without memory. So the engine's missing rhythm memory (749.259) is structural, and a repeat weight must act on phrase-parallel bars (4 bars back) more than on any earlier bar.

### Gaps
- The repetition rate ρ isn't derived from first principles. It's the form-level style parameter. The deterministic forms show what common forms imply, but nothing here says which form a style prefers.
- Syllable-count variation across lines (749.257: only 0.294 of repeated lines keep their source's count) forces distinct rhythms. That isn't modelled; it raises D for any ρ.
- **Q4 (sitting on one pitch)** isn't addressed. The rhythm mathematics here has no pitch variable. The only connection is that a long-note bar (`x.....`, K = 1) is the most probable bar at high β and contributes repeated durations, not repeated pitches.

## Derived equations, predicted values and falsification

### Takeaway
Three predictions don't depend on any free parameter, and each can be checked against data the project already holds:
- In 3/4, onsets on beat 3 exceed beat 2 if and only if the length rule acts (γ > 0).
- In 6/8 the slot order is 1 > 4 > 6 > 3 > 5 > 2.
- r = 1 − D/16, and a memoryless draw from any well-formed vocabulary gives D ≥ 9.

The rest are one-parameter curves in β, q or ρ that the corpora must lie on.

### Cited Findings
- The checks rely only on the sources cited above. The only measured figures compared against model output are: Essen 4/4 ([Murphy 2020](https://musmat.org/wp-content/uploads/2020/06/05-Scott.pdf)); rock anticipation shares ([Tan, Lustig & Temperley 2019](https://davidtemperley.com/wp-content/uploads/2019/04/tan-lustig-temperley.pdf)); and the team counts in `fixlist_v54.md` (749.257, 749.259).

### Inferences

#### (a) Equations, enumeration results and predicted values (all OUR INFERENCE)

**Prior.** P(x) = exp(−β[S_LHL(x) + γE(x)] − μK(x)) / Z, over the 63 non-empty 6-slot patterns (4,095 at sixteenths). μ is set by E[K] = *d*, the syllables per bar, which are an input. Free parameters: β > 0 (style: how strictly metric misfit is avoided) and γ ∈ {0, 1} (whether a note may be held through a beat of its own level). Assumptions: onset-only patterns with notes held, a cyclic bar, a uniform base measure, and the trees 3/4 = [3, 2] and 6/8 = [2, 3].

**Enumeration.**
- Eighths: 32 downbeat bars (the compositions of 6, from 11 partitions).
- Well-formed: 12 in 3/4 and 9 in 6/8; 4 in both; 15 in neither.
- Lenient (S ≤ 1): 26 in 3/4 and 25 in 6/8.
- Sixteenths: 141 and 118.
- The length term is vacuous in duple trees and active only at ternary levels.

**Q1 predictions.**
- 3/4 beat 1 share of on-beat onsets = f₁(β; d): 0.43, 0.49 and 0.52 at β = 1, 2, 3 (d = 2.5).
- Beat 3 ≈ 0.32 (range 0.27 to 0.34 over β 0.5 to 5 and d 2 to 3), almost independent of β.
- Beat 2 = 1 − b1 − b3.
- b3/b2 = 1.3 to 1.9 (β 1 to 3) if γ = 1; exactly 1 if γ = 0.
- 6/8 order 1 > 4 > 6 > 3 > 5 > 2 (γ = 1), with slot 1 : slot 4 ≈ 0.6 to 0.67 : 0.4 to 0.33.

**Q2 predictions.**
- Model L/LE: early-arrival cost = w(b) − w(b−1), so P(early at b) ∝ e^(−β·Δw). Beat 1 takes 5 to 20% of 3/4 early arrivals and an eighth early is about e^β times likelier than a sixteenth early.
- Model D: P(early at b) = q · P_deep(onset at b, slot b−1 empty). Beat 1 takes about 0.48 to 0.62 of 3/4 early arrivals (0.69 in 6/8), at a rate of about 0.48q per strong beat (3/4) and 0.52q (6/8).
- Ceiling for notes-only melody: q < 1/2, which is ≤ about 0.24 (3/4) to 0.26 (6/8) early strong beats per strong beat. A practical 3/4 limit, where identifiability halves, is q ≈ 0.3, about 0.15 per strong beat.
- Free parameter: q (or β).

**Q3 predictions.**
- r = 1 − D/16 (an identity).
- Memoryless: E[D_16] = Σ_x[1 − (1 − p_x)^16] ≈ 9 to 10.6 for β = 2 to 3 and d = 2 to 3.
- With repetition: copy model E[D] ≈ 1 + 15(1 − ρ); tree model (2 − ρ)^4.
- D = 6 needs ρ ≈ 0.55 (copy) or ρ ≈ 0.3 (tree).
- AABA with x y x z phrases gives D = 6 exactly.
- At ρ = 0.3 the tree model predicts one-back about 0.21 and two-back about 0.24.
- Free parameter: ρ, the form-level style weight.

#### (b) Falsification table

| # | Prediction | How to check on data the project holds | Result that would prove it wrong | Bears on |
|---|---|---|---|---|
| 1 | In 3/4, beat 3 gets more onsets than beat 2 (γ > 0). LHL alone predicts equality. | Count onsets at beats 2 and 3 (not stressed syllables) in Essen 3/4, the 3/4 lead sheets, the Hooktheory 3/4 and 6/4 clips, and OpenScore Lieder 3/4 | b2 ≥ b3 with confidence intervals excluding b3 > b2 in the folk and lead-sheet sets: then γ = 0, and the length rule is not part of the metre | 749.252, 749.231; K3 |
| 2 | Beat 3's on-beat share stays near 0.32 (0.27 to 0.34) across styles. Style moves onsets between beat 1 and beat 2 only. | Same counts, by corpus and style (folk, standards, pop, Lieder) | Beat 3 share outside 0.25 to 0.36 in any large corpus, or beat 3 varying with beat 1 more than beat 2 does across corpora | 749.256; K3 |
| 3 | The (off-beat share, beat-1 share) pair lies on the model-LE curve for its density. At d = 2.5: (0.357, 0.43), (0.294, 0.49), (0.270, 0.52). | Per-corpus off-beat share and beat-1 onset share, with notes per bar, in all four 3/4 sources | Corpora far off the curve (for example beat 1 above 0.55 with an off-beat share above 0.30, or beat 1 below 0.40 with an off-beat share below 0.25), meaning one β can't describe both | K3 first-beat line 0.45; off-beat mark 0.26 |
| 4 | 6/8 slot order 1 > 4 > 6 > 3 > 5 > 2. Pre-beat slots beat post-beat ones, about ×1.8 to ×2.2 at β = 2. | Onset counts by eighth in the 6/8 lead sheets, Essen 6/8 and Lieder 6/8 | Slot 3 ≤ slot 2 or slot 6 ≤ slot 5 (γ = 0); or slot 4 ≤ slot 6 | 749.231, 749.256 |
| 5 | Model D: beat 1 receives about half (0.48 to 0.62) of 3/4 early arrivals. Model L: only 5 to 20%. | Count "strong beat empty, onset one eighth before, held through" by target beat, in the Hooktheory 3/4 clips and 3/4 lead sheets (and 6/8 by beat 1 against beat 4) | A beat-1 share between 0.25 and 0.40 (neither model). A share above 0.45 rejects L; below 0.25 rejects D. | 749.253 (834's early entry) |
| 6 | Notes-only melody keeps early strong beats ≤ about 0.24 per strong beat in 3/4 (about 0.26 in 6/8), and typically ≤ about 0.15 in 3/4. 3/4 tolerates fewer than 6/8. | Early-arrival rate per strong beat in Essen (unaccompanied) and Lieder vocal lines, against Hooktheory clips (accompanied pop) | Unaccompanied corpora above 0.25 per strong beat, or 3/4 rates above 6/8 rates in the same tradition | 749.253 |
| 7 | At sixteenth resolution, early by an eighth is about e^β (≈ ×7 at β = 2) more frequent than early by a sixteenth in 3/4 | Hooktheory 3/4 clips at sixteenth resolution | A sixteenth-early rate equal to or above the eighth-early rate | 749.253 |
| 8 | Memoryless draws give D ≈ 9 to 11. Pop's 6 comes from order (repetition), not from a small vocabulary. | Shuffle bars across sections within each corpus (Hooktheory 3/4 clips, lead sheets) and recount D in 16-bar windows; compute N_eff = exp(H) of each corpus's bar-rhythm distribution | Shuffled pop sections still give D ≈ 6, or N_eff ≤ about 7: then pop's vocabulary is small, and the fix is a narrower table, not a memory | 749.259 |
| 9 | r = 1 − D/16 (identity). The engine's 10 and 0.375, and the clips' 6 and 0.625, must satisfy it exactly. | Recompute both from the same bars | Any mismatch means the two counts use different bars or windows (a bookkeeping error, not a musical one) | 749.259 |
| 10 | Repetition acts at the phrase level: two-back (4 bars) ≥ one-back (2 bars). An equal-ρ tree at ρ ≈ 0.3 gives D ≈ 6.4, one-back ≈ 0.21, two-back ≈ 0.24. | Lag-1 and lag-2 exact two-bar repeat rates and D in the lead sheets and Lieder, as already done for the clips (0.156, 0.231) | Lead sheets or Lieder with one-back > two-back; or D ≈ 6 with two-back below 0.1. Either would mean repetition is local, so a weight on "any bar already sung" (749.259's fix) would be the right form after all | 749.259, 749.257 |
| 11 | AABA sections with x y x z phrases give D = 6. More generally, D falls in steps set by phrase types × bars per phrase type. | Classify the Hooktheory sections and lead-sheet choruses by phrase form (rhythm only) and tabulate D by form | Sections whose phrase-level form predicts D = 6 regularly showing D ≥ 9, or the reverse | 749.259 |
| 12 | In sung 6/8 above dotted crotchet ≈ 100, sixteenths should almost vanish (the 100 ms floor). In 3/4 they should do so only above crotchet ≈ 150. | Sixteenth onset share by tempo marking in the 6/8 and 3/4 lead sheets (where tempo is marked) | Sung sixteenths common at 6/8 dotted crotchet ≥ 110 | 749.256 (tempo-free 4/4 figures) |
| 13 | 4/4 check, already passed: the same model gives Essen's b1 > b3 > b4 > b2 with b4/b2 ≈ 1.2 to 1.6. | Done here against Murphy's relayed Essen counts | (Passed. A recount of Essen 4/4 on the project's copy showing b2 ≥ b4 would undermine the LHL base.) | 749.256 |

### Gaps
- β, q and ρ are style parameters. The mathematics constrains their consequences and couplings but not their values.
- Stressed-syllable placement, as opposed to onsets, isn't modelled.
- Milne & Herff's balance and evenness effects couldn't be added as prior terms, because their direction wasn't read.
- Multi-bar metre identifiability wasn't computed.
- Sixteenth-resolution two-bar windows (2^24 patterns) weren't enumerated.
- Figures marked "read through a summary tool" or "relayed" (Fitch & Rosenfeld, Gómez et al., London, Murphy's Essen counts, Tan et al.) should be checked against the primary texts before anything is built on them.
