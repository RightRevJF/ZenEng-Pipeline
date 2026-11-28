# A notes-only "palette path": turning a song into a shape over the neurochemical channels

**Scope and reading route.** These notes build on, and do not repeat, four project reports: the neurochemical palette ([1_palette.md](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md); its equations (1) to (11) are cited by number), [Shapes of music like story arcs.md](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md), [Grammar of great music.md](../../zeneng-pipeline/reports/Grammar%20of%20great%20music.md) (Study 1, "the tune that teaches itself") and [world_music/6_first_principles.md](../../zeneng-pipeline/reports/world_music/6_first_principles.md).

**Labels.** MEASURED means a study reports data. THEORY ONLY means a published model states it. OUR INFERENCE means a derivation made here. Outputs of the prototype are OUR INFERENCE (simulation): they come from a model whose parameters are mostly placeholders. They are not results for the engine.

**How sources were read.** Sources opened in this pass were read through a summarising fetch tool, never line by line:
- Farbood & Upham 2013, Lehne et al. 2013, Herremans & Chew 2016 and Egermann et al. 2013 were read as full texts through that tool.
- Navarro-Cáceres et al. 2020, Hansen & Pearce 2014 and Harrison et al. 2020 were read only in part, because the tool truncated each page.
- Pearce et al. 2010 was read as an abstract only.

Sources marked "relayed" were read in an earlier project pass and were not reopened. **Every figure must be checked against the original before it enters a rule file.**

**Data rules.** No TheSession.org data was opened. No figure comes from the project's withdrawn studies. Nothing was downloaded except the `partitura` Python package (about 1 MB, Apache-2.0). The prototype uses only corpora that ship inside music21.

**Listening.** No step asks Jason to judge music by listening to rendered audio.

## Q1. Which symbolic-only measures can stand in for each palette channel, and how well are they validated?

### Takeaway
Every channel can be computed from notes, per beat or per 0.25 s. But only three kinds of measure have been checked against listener curves:
- notated or symbolic intensity cues: pitch height, onset rate, and harmony as a weak term;
- IDyOM-style information content, checked against expectedness, arousal and skin conductance;
- consonance, checked for single chords only.

Wanting, joinability, and the tear and chill hazards have no continuous validation from notes at all. The spiral-array "tension ribbons" in `partitura` have no correlational validation. The Lerdahl–Krumhansl model cannot be automated without hand-built trees.

### Cited Findings

**Intensity and tension (the backbone for arousal and the build drive)**
- Farbood's parametric model weights dynamics and melodic pitch height 3, tempo and onset frequency 2, and harmony and lower-voice height 1. It fits mean continuous tension at r = .67 to .99, while inter-subject agreement is only r = .47. A melodic-expectation component was dropped because it "did not correlate in a clear directional way". MEASURED, relayed — [Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf), via [Shapes report](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md)
- Schubert's "Morgengruss" was tested with 25 listeners, all correlations taken at a 2 s response lag. Correlations with mean tension (Spearman ρ):

  | Feature | ρ | Memory / attention window |
  |---|---|---|
  | Loudness | .52 | 0 s / 2 s |
  | Harmony | .58 | 13 s / 8.5 s |
  | Onset frequency | .21 | |
  | Bass pitch | .43 | |
  | Melodic pitch | −.17 | |
  | Tempo | −.07 | |

  The fitted model reached ρ = .86 in training and .79 on test. No significance tests were reported. MEASURED — [Farbood & Upham 2013](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00998/full)
- Lehne et al. tested 28 listeners on a Mendelssohn and a Mozart piano piece, using reduced versions of each. Spearman correlations with the original's tension profile:

  | Version | Mendelssohn | Mozart |
  |---|---|---|
  | No dynamics | .83 | .71 |
  | "Deadpan" (no dynamics or agogics, the closest to a notes-only rendering) | .70 | .59 |
  | Outer voices | .71 | .73 |
  | Melody only | .54 | .25 (n.s.) |
  | Harmony only | −.41 | .85 |

  Test–retest reliability for the Mozart original averaged .52, and the response lag was 3.2 s and 2.0 s. Lerdahl's model was not computed. MEASURED — [Lehne et al. 2013](https://www.stefan-koelsch.de/papers/Lehne_2013_THE%20INFLUENCE%20OF%20DIFFERENT%20STRUCTURAL%20FEATURES%20ON%20FELT%20MUSICAL%20TENSION%20IN%20TWO%20PIANO%20PIECES%20BY%20MOZART%20AND%20MENDELSSOHN.pdf)
- TenseMusic (audio) reached cross-validated r = .61. Loudness carried the most weight, and "the predictive power of tonal tension was small". Granot & Eitan found that parameters interact rather than add, and that a lower register is tenser overall. MEASURED, relayed — [Barchet et al. 2024](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296385); [Granot & Eitan 2011](https://cris.huji.ac.il/en/publications/musical-tension-and-the-interaction-of-dynamic-auditory-parameter/)
- Listeners agree on arousal and intensity curves, but not on valence. MEASURED, relayed — [Heng et al. 2025](https://www.mcgill.ca/mpcl/files/mpcl/heng_2026_muspercept.pdf)

**Harmonic tension models**
- Lerdahl–Krumhansl. Automated as AuToTen, it fits judgements at a mean adjusted R² of .72, but it needs GTTM prolongational trees as input. MEASURED, relayed — [Ruiz-Marcos et al. 2020](https://core.ac.uk/download/337616552.pdf)
  - "The trees that Lerdahl's uses … are manually constructed", and no automated procedure exists. A re-fit of Lerdahl's features on 12 chord progressions (15 trained listeners) reached ρ = .64 to .68. The authors' Tonal Interval Space model reached ρ = .75 (R² = .56). MEASURED; read in part — [Navarro-Cáceres et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7712964)
- Herremans & Chew tension ribbons (cloud diameter, cloud momentum, tensile strain) were checked only qualitatively. Ribbon shapes were matched by eye against the six-shape choices of 2,661 participants in Farbood's online study, and they "captured" 30% to 60% of responses per snippet. **No correlation coefficients or tests were reported**, and the authors list empirical validation as future work. MEASURED (absence) — [Herremans & Chew 2016](https://www.dorienherremans.com/sites/default/files/paper_tenor_dh_preprint_small.pdf)
- `partitura` (Apache-2.0) exposes the ribbons as one call, `estimate_tonaltension`. MEASURED (tool) — [partitura source](https://partitura.readthedocs.io/en/latest/_modules/partitura/musicanalysis/tonal_tension.html); the licence was confirmed from the installed package's metadata in this pass.

**Expectation (IC and entropy): wanting, liking, arousal impulses and the self-teaching path**
- In a live flute concert (50 listeners, 6 pieces, 183 segments averaging 3.7 s), segments with high IDyOM information content (pitch only) raised:
  - rated unexpectedness (interaction F = 19.87, p < .001);
  - subjective arousal (F = 16.27);
  - skin conductance (F = 9.38).

  They lowered valence (F = 4.88). Heart rate *fell*, most in seconds 1 to 4 (F = 8.42), which the authors read as an orienting response. Facial EMG showed nothing. Entropy was not analysed. MEASURED — [Egermann et al. 2013](https://scispace.com/pdf/probabilistic-models-of-expectation-violation-predict-bj50k5lug1.pdf)
- Model probability correlates strongly and negatively with perceived expectedness, and low-probability notes evoke larger ERPs and beta-band activity. No coefficient appears in the abstract. MEASURED; abstract only — [Pearce et al. 2010](https://research.gold.ac.uk/id/eprint/5967)
- Hansen & Pearce tested 34 listeners on hymn and Schubert contexts:
  - Model entropy did **not** correlate with explicitly rated uncertainty (r_s(22) = .199, p = .35).
  - It did correlate with uncertainty inferred from probe-tone ratings (r_s = .466, p = .02).
  - The long-term model fitted far better than the short-term one. The short-term model alone was not significant, and combining them gave no advantage.

  MEASURED; read in part — [Hansen & Pearce 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01052/full)
- Cortical surprise follows the long-term model far better than the short-term one (d = 2.19 against 0.97), and the effective context is about 7 to 8 notes. MEASURED, relayed — [Kern et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9836393)
- Long-term IDyOM surprisal tracked continuous tension in most pieces, and within-piece surprisal did not. MEASURED, relayed (preprint) — [bioRxiv 2026](https://www.biorxiv.org/content/10.64898/2026.01.15.699693v1.full)
- PPM-Decay (memory decay added to PPM) fitted better than classic PPM:
  - synthetic sequences: median accuracy 48.8% → 62.2%;
  - popular-music chords: about 1.9 bits;
  - jazz and Bach: a gain only once a non-zero asymptote was added.

  The `ppm` R package is MIT-licensed. The article has a 2021 correction to check. MEASURED; read in part — [Harrison et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668605)
- IDyOM itself needs a Lisp toolchain and has no stated licence. Relayed — [Shapes report](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md)

**Liking, consonance, peaks and calm**
- The IC × entropy pleasure surface and the consonance composite (r = .88, single chords only) are in the palette. They were not re-read here. MEASURED, relayed — [palette, Liking](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)
- Chill onsets: melodic entropy was the top predictor, but AUC was only 0.597. MEASURED, relayed — [de Fleurian et al. 2024](https://www.biorxiv.org/content/10.1101/2024.10.02.616280.full.pdf)
- Tears: placement rests on appoggiaturas, from self-report only. MEASURED, relayed — [Sloboda 1991 via summary](https://musicbrainerblogger.blogspot.com/2008/12/music-structure-and-emotional-response.html)
- Calm: tempo and pauses move heart rate and breathing. MEASURED, relayed — [Bernardi et al. 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1860846)
- Groove from syncopation explains R² ≈ .01 within real drum patterns. MEASURED, relayed — [Senn et al. 2018](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199604)

### Inferences
- **Channel-by-channel proxies (OUR INFERENCE):**

  | Channel | Symbolic proxy | Validation against listener curves |
  |---|---|---|
  | Wanting | Anticipation A from build drive b (pitch slope, onset-rate slope, rectified tension, rhythmic intensification, rhythm-model entropy H_when), spent at cadence and peak arrivals | None continuous. Timing priors only (τ_A 10 to 15 s, MEASURED) |
  | Liking | Expectation surface v_k (IC, H), tension released ΔT, consonance level, groove, minus unresolved roughness | Surface MEASURED for chords and melodies, event-level. Consonance for single chords. No continuous liking curve from notes |
  | Arousal | Fast IC/pickup impulses plus slow drive u (log event rate, accent contrast, local range, rising share, pauses, repetition) | IC raises arousal and SCR (Egermann, MEASURED). Intensity cues (Farbood; Farbood & Upham; Lehne deadpan ρ .59 to .70) |
  | Calm | Negative 45 s low-pass of the same u | Tempo and pause on HR, MEASURED. **No continuous notes-only validation** |
  | Joinability | Per-phrase geometric mean of entry terms (palette eq. 8) | None |
  | Chill hazard | Entropy, ΔIC, tension slope, A, R_k, UNPREP/REG/ENTRY, closure | AUC ≈ 0.6 at best from audio-extracted melody |
  | Tear hazard | APP on strong beat, minor, slow, tension, closure | Self-report placement only |

- **Measures that fail or must be handled with care (OUR INFERENCE from the findings above):**
  - Melody-only tension (Lehne: ρ = .25 n.s. for Mozart).
  - Harmony as a fixed-sign term. It flipped sign between pieces (−.41 against .85).
  - Melodic expectation as a tension term (dropped by Farbood).
  - Entropy as a proxy for felt uncertainty (n.s. for explicit ratings).
  - The short-term model alone.
  - Tension ribbons, which have no validation.
  - Lerdahl–Krumhansl without trees.
  - Any arousal read-out that maps IC onto *rising* heart rate. The measured sign is a fall.
- A notes-only arousal or tension curve should be expected to recover about ρ .6 to .7 of what listeners report for an expressive performance, the "deadpan" figure, before performance adds the rest. That is an upper reference from two piano pieces, not a guarantee (OUR INFERENCE from Lehne).
- Harmony integrates over much longer windows (memory 13 s, attention 8.5 s) than loudness and pitch (0 to 2 s). So harmonic tension belongs on the phrase-pair rung of the palette's ladder, not the event rung. Our prototype's 1.5 s smoothing of the composite is too short for its harmonic part (OUR INFERENCE from Farbood & Upham).

### Gaps
- No open dataset pairs continuous listener curves with symbolic scores under a confirmed machine-processing licence. That was the palette's main gap, and this pass found nothing that closes it.
- Herremans & Chew's later work, and any listener test of `partitura`'s ribbons, were not found.
- Farbood 2012's own PDF could not be read in this pass (the fetch returned binary data). Its weights are relayed only.
- No validation was found for any wanting, joinability or tear proxy computed from notes.

## Q2. How should the channels combine into one trajectory: dimensions, normalisation, time axis, smoothing and the self-teaching path?

### Takeaway
Keep the shape vector-valued, one curve per channel. Store each channel's absolute level separately from its scale-free form. Compute on seconds at a stated tempo, and only then resample to normalised position. Treat a stanza and a whole strophic song as two different objects.

For smoothing, the Schmidt test run here shows the following:
- DCT-II with few coefficients passes a ramp, but rings on steps and on late peaks.
- Fourier low-pass wraps, so it fails.
- Loess (span 0.3) passed every synthetic case.

So use loess for peaks, and use DCT coefficients only as continuous descriptors.

The self-teaching path should be reported as two IC curves, long-term against short-term model. Report the crossover and the per-phrase gap with bar-shuffle nulls, and report the LTM and STM components separately, because their difference is confounded.

### Cited Findings
- Listener agreement favours intensity or arousal axes over valence. MEASURED, relayed — [Heng et al. 2025](https://www.mcgill.ca/mpcl/files/mpcl/heng_2026_muspercept.pdf)
- Remembered intensity follows the mean (β ≈ .58) plus a peak-end term (β ≈ .25), and correlates with liking at r = .63. MEASURED, relayed — [Schäfer et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00911/full)
- Fourier low-pass smoothing assumes periodicity and creates phantom humps. Loess does not. MEASURED (demonstration), relayed — [Schmidt 2015](https://benschmidt.org/2015/04/03/commodius-vici-of-recirculation-the-real-problem-with-syuzhet/)
- Melodic contours form a continuum, and k-means on smooth unclustered curves returns the four classic shapes for mathematical reasons. MEASURED, relayed — [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)
- Whole-song contour needs 61 dimensions to capture 95% of variance, against 9 for phrases. MEASURED, relayed — [Cornelissen et al. 2021](https://archives.ismir.net/ismir2021/paper/000016.pdf)
- IDyOM's short-term model "learns the current piece and is reset before each new piece". THEORY ONLY (model design), relayed — [Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749)
- No study has plotted surprise against the culture versus surprise against the song over time. MEASURED (absence), relayed — [Grammar report, Study 1](../../zeneng-pipeline/reports/Grammar%20of%20great%20music.md)

### Inferences
**Dimensions (OUR INFERENCE).** The trajectory has eight curves on a 0.25 s grid:

| Group | Curves |
|---|---|
| Intensity backbone | T (Farbood-weighted composite) |
| Fast and medium channels | wanting W, liking L, arousal X_s + X_f |
| Slow channels | calm, joinability B (per phrase) |
| Peak hazards | chill rate, tear rate (Monte Carlo population, per minute) |

The self-teaching path (IC_LTM, IC_STM per note) is a ninth, note-indexed pair.
- No scalar sum is formed, because the channels run on different clocks and the palette's judge scores them separately (shape fit, level fit, placement).
- In notes-only form, calm and arousal are not independent. Equations (5) and (6) drive both from the same slow input u, so calm is a slower mirror of arousal. They should be reported as one activation dimension seen on two clocks. Calm's own content is the pause and undershoot terms and the post-music rise.

**Normalisation (OUR INFERENCE).**
- *Level*: the mean of the raw channel. It is comparable across songs only for channels in absolute units (u, X_s, calm, B, hazards).
- *Shape*: z-scored within the song, then resampled to 100 points. The judge uses correlation on the shape, as the palette prescribes.
- Channels z-scored inside the model (T, b) carry no cross-song level.

**Time axis (OUR INFERENCE, with simulation evidence).** Seconds at the notated tempo come first, because τ_A, τ_L, τ_s, the refractory periods and the closure windows are all in seconds. In the prototype, changing only the assumed tempo of bwv269 changed several outputs:

| Output | 60 crotchets/min | 80 crotchets/min | 100 crotchets/min |
|---|---|---|---|
| Position of the wanting peak | 0.76 | 0.76 | 0.15 |
| Song-level joinability B | 0.32 | 0.55 | 0.74 |

A score without a tempo therefore does not have a single shape. Tempo must be an input of the shape, and the engine must not guess it silently.

**Stanza against whole song (OUR INFERENCE).** For strophic songs, compute the stanza shape, then the song as stanzas concatenated with the STM not reset. In the prototype, the self-teaching crossover appears only across stanzas (results under Q4). A single stanza is the wrong unit for that path.

**Smoothing: the Schmidt test run here (OUR INFERENCE, simulation).** Synthetic curves had 100 points, and peaks were counted at prominence ≥ 5% of range (full table in `out/schmidt_test.txt`).

| Signal (true peaks) | DCT-II k=4 | DCT-II k=6 | DCT-II k=10 | Fourier k=3 | loess 0.3 | Gaussian σ=5 |
|---|---|---|---|---|---|---|
| Ramp −5..+5 (0) | 0 | 0 | 0 | **1 peak, 1 trough; end error 0.48** | 0 | 0 |
| Step at 0.7 (0) | 0 (1 trough) | **2** | **2** | **2** | 0 | 0 |
| Late peak at 0.8 (1) | **0; end error 0.46** | **2** | 1 | 2 | 1 | 1 |
| Ramp + noise (0) | 0 | 0 | 0 | 1 | 0 | 0 |
| Two peaks at 0.3 and 0.75 (2) | 1 (**argmax moved to 0.41**) | 2 | 2 | 2 | 2 | 2 |

- DCT-II has no wrap-around, because its extension is even-symmetric. It still rings (Gibbs) on steps and on narrow late peaks.
- With few coefficients, DCT-II can also merge a late climax into an earlier hump.
- Recommendations:
  - Loess (span 0.3) or the channel's own causal first-order read-out kernel for display and for reading peak position. A first-order low-pass of a monotone signal stays monotone, so it cannot invent humps.
  - DCT-II coefficients 1 to 4 as continuous shape coordinates only, never as a source of peaks.
  - Never a Fourier low-pass.

**The self-teaching path (OUR INFERENCE).** For each note k:
- Compute IC_LTM (corpus model with the song and its same-melody variants removed) and IC_STM (reset per song, updated note by note).
- Cap each at 8 bits. One varied note after a learned repeat costs the STM up to 10.9 bits, because the escape probabilities multiply across orders.
- Smooth causally with a half-life of 4 notes, the motif scale implied by Kern's 7 to 8 note context.

Summaries:
- the crossover note: first point after which the smoothed STM stays below the smoothed LTM for 6 notes;
- its time and normalised position;
- the mean gap (LTM − STM);
- the per-phrase gaps.

The null is bar shuffles that keep the first and last bars, with 150 shuffles. Report three statistics against the shuffles, because the gap alone is confounded:
- the real LTM IC (does the real order fit the culture better?);
- the real STM IC (does the real order teach itself faster?);
- the gap.

Shuffling also creates new junction intervals, which raises both ICs. The STM comparison is therefore biased in favour of the real order. A fairer null keeps junction intervals, for example by shuffling within phrase-parallel bars only.

### Gaps
- No listener data exist to choose the smoothing span or the half-life empirically.
- The bias parameter for entropy-weighted combination (b = 2 here) is not fitted. With b = 2, a confident STM dominates the mix, and that effect is worth testing against PPM-Decay-style decay.

## Q3. What should a "good shape" look like, derived from the palette's mechanisms before any outcome is seen?

### Takeaway
The derivation below turns the palette's clocks and gates into a dozen directional, refutable predictions about a good shape. They cover:
- builds that charge for about one τ_A before arrivals;
- arrivals that are predictable after uncertainty;
- a wanting and intensity peak in the last third;
- a mean activation kept up, with a post-climax pause;
- tears and chills placed at closures and spaced beyond their refractory periods;
- a self-teaching crossover early in the song, by the end of the first stanza or its first repeat;
- a final stanza or chorus that varies enough to counter habituation.

Several had to be sharpened after the prototype showed that the palette's equations, as written, satisfy them trivially or violate them by artefact (Q4).

### Cited Findings
- Caudate and NAcc wanting ramps over about 10 to 15 s before peaks, and an arrival spends it. MEASURED, relayed — [Salimpoor et al. 2011](https://www.zlab.mcgill.ca/publications/docs/salimpoor_2011_nn.pdf); [Mas-Herrero et al. 2021](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- Strong cadence arrivals are less surprising than other events. MEASURED, relayed — [Sears et al. 2018](https://www.music.mcgill.ca/~caplin/sears-simulating-melodic.pdf)
- Among hits, surprise that drops into the chorus marks larger success (d = 0.96 in that subset). MEASURED, relayed — [Miles et al. 2017](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2017.00263/pdf)
- Pop arousal peaks at about 0.73 to 0.78 of duration, and repeated sections escalate. MEASURED (model-estimated arousal), relayed — [Lyu 2026](https://arxiv.org/abs/2609.15675)
- Mozart section endings coincide with tension peaks. MEASURED, relayed — [Krumhansl 1996](https://scilit.com/publications/8d3965b5bfb58299a82af9527b9bf04c)
- Chills to poems cluster at closures (Poisson coefficients 0.16 line, 0.18 stanza, 1.28 poem end). MEASURED, relayed — [Wassiliwizky et al. 2017](https://refubium.fu-berlin.de/bitstream/fub188/20311/1/nsx069.pdf)
- Chill phasic skin conductance falls at 0.6 to 2.7 s, and tear breathing at 5.9 to 7.5 s. MEASURED, relayed — [Mori & Iwanaga 2017](https://www.nature.com/articles/srep46063)
- Remembered intensity follows the mean plus peak and end. MEASURED, relayed — [Schäfer et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00911/full)
- Seven massed repeats lowered liking, with no IC × repetition interaction. MEASURED, relayed — [Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811)
- Recognisability rises with typicality and with recurrence within the song (marginal R² .07 to .10). MEASURED, relayed — [Van Balen et al. 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- A pause after music drops heart rate below the pre-music baseline. MEASURED, relayed — [Bernardi et al. 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1860846)
- Prediction-driven liking survives an invented scale in two cultures, and liking rises then falls over 16 hearings. MEASURED, relayed — [Kathios et al. 2024](https://par.nsf.gov/servlets/purl/10516817)

### Inferences
All OUR INFERENCE. The formal list with refutation criteria is in section (b). The derivation logic for each is as follows.
- **Build timing.** A leaky integrator with τ_A ≈ 12.5 s, spent at arrivals, delivers most payoff when the drive is above the song's median for about 1 to 2 τ_A before an arrival, and when arrivals are spaced at least about τ_A apart. Closer arrivals start each build already part-charged and part-spent.
- **Arrival content.** Equation (2)'s negative β3 rewards low IC after high entropy. A good shape therefore has an IC dip at arrivals that deepens with the preceding entropy.
- **Peak placement.** Remembered intensity weights peak and end. Wanting saturates at about 3τ_A, so a good climax sits late, in the last third, but not at the last note: the end needs a short release, and the closure tear multiplier sits there.
- **Mean kept up.** The mean β (≈ .58) is more than twice the peak-end β (≈ .25). A good shape keeps activation near its band and avoids troughs longer than one phrase. The one sanctioned trough is a post-climax or final pause, which the calm channel rewards.
- **Peaks.** Equation (9)'s closure multipliers and refractory traces imply that peak hazard mass concentrates at closing notes, beyond their share of time. Successive high-hazard moments are spaced by more than 5 s (chills) and more than 15 s (tears), with 1 to 3 strong stacks per 3 to 4 minutes.
- **Self-teaching.** The culture-neutral route to reward is in-piece learning. A good tune makes the STM beat the LTM early. In a single short stanza this almost never happens under PPM (Q4), so the prediction is placed at the first repeat: inside or immediately after stanza 1, or after the first chorus. It is stated relative to bar-shuffled orders of the same material.
- **Counter-habituation.** Equations (3) and (11) imply that identical stanzas lose arrival payoff, through G(n) and falling fast arousal. A good strophic setting varies its final stanza (harmony, descant, register) enough to raise its LTM novelty above the middle stanzas.

### Gaps
- None of these has been tested on outcomes.
- The project holds outcome labels only through Hymnary.org adoption counts. Hymnary's terms are unverified, and its effect sizes are expected to be small (the Shapes report's power analysis).

## Q4. What does a working prototype show?

### Takeaway
A roughly 1,500-line Python prototype runs the palette's equations (1) to (9) from scores in about 2 minutes. It ran on three Bach chorales and three Essen folk songs, plus three-stanza versions of two of them, and produces all nine curves. It shows four things:
- Arrivals come out predictable in the expected direction: 73% of phrase-final notes are below the song's mean IC.
- Builds are near the low end of τ_A: median 8.9 s.
- The self-teaching crossover appears across stanzas, at 0.29 and 0.40 of the song, but not within one stanza.
- Three defects in the equations as written, each now patched: an opening-entropy artefact that front-loads chills; a closure window that swamps short phrases; and liking that *rises* across identical stanzas because habituation acts only at arrivals.

### Cited Findings
- German folk songs are more surprising under a Chinese-trained model (1.72 against 1.34 bits per note). MEASURED, relayed — [Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749)
- Cadence arrivals are less surprising. MEASURED, relayed — [Sears et al. 2018](https://www.music.mcgill.ca/~caplin/sears-simulating-melodic.pdf)
- The "tune that teaches itself" study design is MTC tune families with a teaching gap and crossover. THEORY ONLY (study plan) — [Grammar report, Study 1](../../zeneng-pipeline/reports/Grammar%20of%20great%20music.md)

### Inferences
**What the code does (OUR INFERENCE: implementation choices).** The code is in `/home/claude/shape_sims/palette_path/`.

| File | Purpose |
|---|---|
| `corpora.py` | Caches the 406 music21 Bach chorales and 8,309 Essen tunes. Has its own Essen ABC parser that keeps bar-scoped accidentals (the ABC standard) and reads EsAC phrase ends from line ends. music21's ABC reader disagreed on accidental carry-over in 39 of 143 checked tunes. |
| `ppm.py` | IDyOM-like variable-order Markov model. Order 5, interpolated, escape method C. Viewpoints: cpint and cpintfref for pitch, ioi-ratio for rhythm. Entropy-weighted geometric combination, b = 2. Separate LTM and STM. |
| `channels.py` | Palette equations (1) to (9) on a 0.25 s grid. Chorales use Sethares roughness and `partitura` tensile strain. Hazards come from 4,000 Monte Carlo listeners with refractory traces. |
| `smoothing.py` | The Schmidt test. |
| `run.py` | Driver, nulls, tempo sensitivity, strophic runs, plots. |

Assumptions:
- Tempo: crotchet = 80 (chorales) and 100 (Essen). Neither corpus has tempo marks.
- A fermata adds one beat.
- The tonic is the final bass note (chorales) or the final melody note (Essen).
- Mode comes from a Krumhansl–Kessler profile at that tonic.

**Songs.**

| Label | Song | Metre | Duration at assumed tempo |
|---|---|---|---|
| C1 | bwv269 | 3/4 | 51.8 s |
| C2 | bwv66.6 | 4/4, minor | 31.5 s |
| C3 | bwv244.62 | 4/4, minor | 40.5 s |
| E1 | "Schlaf Kindlein schlaf" (Essen B0619) | 2/4 | 11.4 s |
| E2 | "Das Hildebrandslied" (A0001) | 4/2, modal | 100.8 s |
| E3 | "Eia popeia was rasselt im Stroh" (K0050) | 3/8 | 14.4 s |

**Results.** All are OUR INFERENCE (simulation, placeholder parameters).

1. **Expectation and culture.** Mean LTM IC was 1.43 to 2.65 bits per note for the chorales and 1.91 to 3.16 for the Essen songs.
   - Scored by a Han-Chinese Essen LTM, the German songs rose to 5.38, 4.68 and 3.54 bits, against 1.91, 2.69 and 3.16. That is the direction of Pearce 2018's culture effect.
   - Chorale melodies scored by the (15× larger) German-folk LTM were *as predictable or more* (1.79 against 2.65 for C1). Corpus size confounds culture comparisons, so LTMs must be size-matched.
2. **Arrivals.** Across 30 phrase-final arrivals (first phrase excluded):
   - 73% had below-mean IC;
   - 67% dipped below the mean IC of the preceding 8 notes.

   The correlation between preceding entropy and dip depth was −0.16 (n = 36, the expected direction, far too few to test).
3. **Builds.** Seconds of rising A before each arrival: median 8.9 s (IQR 5.8 to 11.9). 40% fell in the 8 to 20 s band.
   - **Caveat:** in the palette's form, b contains rectified tension and H_when, which are positive about half of the time. A therefore charges almost continuously, and build length largely restates phrase length.
   - The fix adopted for the spec is to drive A by b minus the song's median b. The test must compare arrivals with matched non-arrival windows (palette A1).
4. **Peaks in the last third.**

   | Channel | Songs peaking in the last third |
   |---|---|
   | Wanting | 3 of 6 (C1 .76, C3 .76, E3 .85; C2 .66) |
   | Liking | 2 of 6 |
   | Intensity T | 1 of 6 |
   | Tear hazard | 5 of 6, by construction through the song-end closure multiplier |

   The intensity composite peaked mid-song in the chorales (.46 to .60). That is consistent with chorales' arch phrasing, and a reminder that a "climax in the last third" is a song-form prediction, not a chorale one.
5. **Chill hazard artefacts and fixes.** With the palette's equation (9) as written, the chill hazard peaked in the first 15% of every chorale. Taking the terms apart showed three causes:
   - **Entropy is high at every opening** because the context is short. The corpus mean falls from 3.9 bits at notes 1 and 2 to 1.3 by note 7 in chorales, and from 4.1 to 2.0 in Essen songs.
   - The tension slope is positive early.
   - The 12 s windows computed on 1 to 2 s of music gave a spike near 50 chills per minute at 2 s.

   Fixes and their effect on the share of chill mass in the last third (uniform = 0.33):

   | Version | Chorales | Essen songs |
   |---|---|---|
   | Burn-in only (window terms weighted by min(1, t/12 s)) | 0.22 to 0.27 | 0.37 to 0.51 |
   | Burn-in plus entropy as a residual against the corpus mean at the same note index | 0.25 to 0.35 | 0.36 to 0.56 |

   With the residual, the chill peak moved to the end in two chorales. Even so, the chorales do not reach the closure-heavy profile that the poetry data imply. The palette's closure multipliers are small except at the song's end.
6. **Closure windows.** The palette's "last 2 s of a phrase" covered 100% of the lullaby's 11.4 s. It was replaced by the closing note itself, or at least its last 1 s.
   - Chill mass at closures then ran 0.36 to 0.83 against closure time shares of 0.31 to 0.80.
   - Ratios were near 1 in most songs, so in these songs the closure multipliers barely concentrate chills.
7. **Self-teaching.**
   - **Within one stanza**, the smoothed STM never stayed below the LTM in 4 of 6 songs. C1 crossed at 0.87 and E3 at 0.33. Per-phrase gaps were mostly negative (−1.5 to −3 bits).
   - **Over three stanzas** sung through with the STM not reset, the crossover came at 0.29 of the song for C1×3 (note 41 of 138, inside the last phrase of stanza 1) and 0.40 for E1×3. After that, the gaps stayed at +1.2 to +3.0 bits.
   - Against 150 bar shuffles:
     - the real order had lower LTM IC than 95% to 100% of shuffles in every song, a sanity check that the culture model works;
     - it had lower STM IC than 81% to 100% of shuffles, which supports "the real order teaches itself", subject to the junction bias in Q2;
     - the real gap was *smaller* than in most shuffles in 5 of 6 songs, because shuffles raise LTM IC more than STM IC.

     So the gap statistic on its own is misleading, and the components must be reported.
8. **Strophic dynamics.**
   - Fast arousal impulses fade after stanza 1 as IC falls.
   - The wanting sawtooth repeats at the same height.
   - Liking *rises* across identical stanzas, from dips of −2 to −3 in stanza 1 (at high-IC notes) to a plateau near +0.9 by stanza 3. Equation (3) habituates only arrival signatures, so lower IC alone raises v_k.

   That contradicts the measured decline of liking under massed repetition (Gold 2019). The spec below therefore adds a general habituation factor on repeated material.
9. **Joinability.** Song-level B was 0.36 (E2, long 10 s phrases at the assumed tempo) to 0.60, and 0.73 for the three-stanza lullaby.

**How to rerun.**
- `cd /home/claude/shape_sims/palette_path && python3 run.py` takes about 2 minutes. The first run builds the caches (about 45 s).
- Options: `--quick`, and `--kappa0` (the null that builds add nothing).
- Outputs go to `out/`:
  - one PNG per song: nine stacked panels, arrivals in grey;
  - `C1x3_strophic.png` and `E1x3_strophic.png`;
  - `overview.png`: loess curves on normalised time across songs;
  - `summary.txt`, `shapes.json`, `schmidt_test.txt`, `entropy_baseline.json`.
- `python3 smoothing.py` reruns the Schmidt test alone.
- Run the scripts from their folder, without `-I`, because they import their sibling modules.

**Tools and data, with licences.**

| Item | Licence | Machine processing |
|---|---|---|
| music21 10.5.2 | BSD-3-Clause (package metadata, checked) | Yes |
| music21 Bach chorale encodings | Music public domain; encodings carry no separate statement (licence unconfirmed) | Internal research only |
| Essen Folksong Collection (music21 copy) | "Legal status … unclear"; permission for non-commercial distribution and use in music21 (licence file read) | Non-commercial internal only |
| partitura 1.9.0 | Apache-2.0 (metadata, checked) | Yes |
| numpy, scipy, statsmodels | BSD (metadata) | Yes |
| matplotlib | PSF-style matplotlib licence (metadata) | Yes |
| IDyOM | No stated licence (relayed); not used | Licence unconfirmed |
| `ppm` R package (PPM-Decay) | MIT (stated in the article); not used | Yes |
| Open Hymnal, Hymnary.org | Not used here; licence unconfirmed | Licence unconfirmed |
| TheSession.org | Terms bar AI processing | **Not used** |

### Gaps
- Parameters are placeholders. Heights (expected chills 0.41 to 1.74 per hearing, for example) mean nothing until fitted.
- No real chorus or verse forms were tested. Hooktheory and Lieder were not run, so "last third" was tested only on hymn-like and folk forms.
- The appoggiatura detector, and all of harmony, exist only for the chorales. Monophonic songs carry no APP, UNPREP-by-chord or consonance terms, so their liking and tear channels are thinner.
- SEQ, DELAY and ENTRY were not implemented.

## (a) Full model specification

Every functional form below is OUR INFERENCE, built on the palette's equations. Each parameter's value and source tag is in `channels.py` (`PAR`) and in the palette's parameter table.

**Inputs.**
- A score: melody, plus accompaniment if present.
- A **stated tempo**: seconds per crotchet. It is required, because the shape is not tempo-invariant.
- A fermata convention.
- A style corpus for the LTM, with the song and its same-melody variants removed. It should be size-matched when cultures are compared.
- A corpus positional entropy baseline: mean combined entropy by note index.
- The strophic structure: number of stanzas, and whether stanzas are identical.

**Per-note streams.**
- IC_k, H_k from LTM ⊕ STM, entropy-weighted geometric combination with b = 2.
- IC_LTM, IC_STM separately; IC capped at 8 bits for summaries.
- H_when from the ioi-ratio model.
- Metric weight from the metre's level tree.
- Event flags:
  - PICK: a weak note one sub-beat before a beat;
  - UNPREP: a chromatic sonority after at least 4 diatonic bars;
  - REG: a new song-high after the first phrase;
  - APP: a note on a beat that is dissonant with the bass and resolves by step to a consonance;
  - phrase ends: fermatas or EsAC lines;
  - arrivals: phrase ends plus the first global melodic peak.

**Grid streams (Δt = 0.25 s).**
- Held melody pitch, onset rate (distinct onset times, all parts) over 2 s and 4 s, Sethares roughness, tensile strain (where a score file exists), and bass pitch.
- Accent contrast K over 4 s, local range over 8 s, rising share c⁺ over 4 s, pause share π over 4 s (rests plus held phrase-final notes), and bar repetition q.

**Channel equations (changes from the palette marked "new").**
- **Intensity T** = Σ w·z(feature) / Σ w. Weights: melody pitch 3, notated dynamics 3 (when present), onset rate (2 s) 2, tempo 2 (when it varies), harmony 1 (mean of z roughness and z tensile strain), bass pitch 1.
  - Smoothing: a causal EMA, τ = 1.5 s for the pitch, onset and dynamics part.
  - *New:* the harmonic part should be smoothed on its own longer window, about 8 to 13 s, per Farbood & Upham. The prototype does not yet do this.
- **Build drive.** b = mean of rescaled [pitch slope]₊, [onset-rate slope]₊, [T]₊, [log₂ IOI shortening]₊ and [z H_when]₊.
  - *New:* drive A with b − median(b) over the song, so that A charges only on above-typical drive.
- **Wanting.** Equation (1): τ_A = 12.5 s, ρ_a = 0.8, W = A.
- **Liking.** Equations (2) to (4) with the palette's priors, κ ∈ {0, 0.5}.
  - The gate P uses the running mean of L over 8 s.
  - *New:* a general habituation factor G_rep(k) = exp(−r_k / N_hab) on v_k, where r_k counts earlier occurrences of the same 4-note pitch-and-rhythm pattern in this hearing. This is needed so that identical stanzas do not raise liking.
- **Arousal.** Equation (5): τ_f = 0.75 s with impulses (IC − mean IC), PICK and UNPREP; τ_s = 20 s; adaptation τ_h = 60 s; u as in the palette, set to −a_s after the music ends.
  - Read-out sign note: IC impulses raise rated arousal and SCR but lower heart rate (Egermann).
- **Calm** = −(first-order low-pass of u, τ_S = 45 s, starting from rest). Report the post-music rise.
  - *New:* report calm with arousal as one activation dimension on two clocks.
- **Joinability.** Per phrase, the geometric mean of E, T_B, Rp, V, St and Pb (equation 8). The song value is the geometric mean over phrases.
- **Hazards.** Equation (9), simulated with 4,000 Monte Carlo listeners (u_i ~ N(0, 0.7)), refractory traces τ = 5 s and 15 s, strength 3. *New:*
  - window terms (entropy, ΔIC, tension slope) weighted by min(1, t/12 s);
  - entropy entered as a residual against the corpus positional baseline;
  - closure = the closing note, or at least its last 1 s, instead of a fixed 2 s.
- **Self-teaching path.** The capped IC_LTM and IC_STM, causal EWMA with a half-life of 4 notes. Crossover = first note after which STM < LTM for 6 notes. Report the crossover's position, the per-phrase gaps, and three bar-shuffle percentiles (LTM, STM, gap). The STM is not reset between stanzas.

**Combination and smoothing.**
- The shape is an 8-channel × time array plus the note-indexed teaching pair, kept on seconds.
- For comparison:
  - resample each channel to 100 points of normalised position (per stanza and per whole song);
  - z-score for shape and keep the raw mean as level;
  - smooth with loess (span 0.3) for peaks and extrema;
  - take DCT-II coefficients 1 to 4 of the z-curve as shape coordinates.
- No Fourier filtering, and no clustering into types without the Shapes report's null battery.

**Summary features of a shape** (all computed by `run.py`):
- Per channel: level; peak position (loess); peak in last third; DCT-II 1 to 4; end minus mean; hump count.
- Per arrival: A(t⁻)/A_max; build seconds; z IC; mean z H over the preceding 8 notes; IC dip.
- Hazards: expected chills and tears per hearing; hazard share at closures against closure time share; share in the last third; spacing of hazard peaks.
- Activation: mean; Schäfer-weighted remembered value (0.58 · mean + 0.25 · mean of peak and end).
- Song joinability B.
- Self-teaching: crossover (note, s, position); mean gap; per-phrase gaps; shuffle percentiles.
- Tempo sensitivity of the above at ±25% tempo.

## (b) Pre-outcome predictions of a "good shape"

All OUR INFERENCE, derived from the palette's mechanisms and committed here before any outcome is examined. "Good" means more adopted, more liked or more lasting under whatever outcome label is used. Each prediction is stated relative to matched controls from the same corpus. Thresholds are design values.

| # | Prediction | Direction or value |
|---|---|---|
| G1 | **Builds precede arrivals by about one τ_A** | The above-median build drive before section or final arrivals lasts 8 to 20 s (mode), and few builds exceed 45 s. Good songs show this more than weaker songs, and more than matched non-arrival windows. |
| G2 | **Arrivals are predictable, after uncertainty** | IC at phrase-final and chorus-initial strong-beat notes is below the preceding 8 notes. The dip deepens with preceding entropy (negative correlation). Good songs have deeper dips than weaker songs at equal mean IC. |
| G3 | **Surprise sits in the journey** | High-IC notes fall in low-entropy stretches and away from closures. The rewarding-quadrant share exceeds bar-shuffled versions, and more so in good songs. |
| G4 | **One global wanting and intensity peak in the last third** | Loess peak position between 0.65 and 0.9 of the song (song forms; for a strophic hymn, the final stanza's third phrase), followed by a release of at least one phrase-end. |
| G5 | **Mean activation kept up** | The share of time with slow arousal below its song median minus 1 SD for longer than one phrase is low. The Schäfer-weighted remembered activation exceeds that of weaker songs. The only long trough is post-climax or final. |
| G6 | **A post-climax pause** | A sparser, slower 8 to 16 s passage follows the maximum-u window more often than in shuffles, and the song ends on a held note or rest (calm rises after the end). |
| G7 | **Peaks at closures** | The share of chill and tear hazard mass in closing-note windows exceeds those windows' share of time (ratio > 1). Song-end windows carry the largest share. |
| G8 | **Peaks are spaced** | Successive tear-hazard maxima are more than 15 s apart and chill maxima more than 5 s apart. There are 1 to 3 strong device stacks per 3 to 4 minutes, and more stacks are not better. |
| G9 | **Tears placed by appoggiaturas on the last line** | Appoggiatura density in a stanza's last phrase is at least 1.3× its density elsewhere, more so in good songs. |
| G10 | **Early self-teaching** | The STM overtakes the LTM no later than the end of the first stanza's repeat, or the first chorus. The real order's STM IC is lower than in at least 80% of bar shuffles. Good songs cross earlier than weaker songs, beyond the amount of repetition. |
| G11 | **The culture stays moderate** | Mean LTM IC sits in a middle band, neither minimal nor maximal for the corpus. An inverted U, or a plateau, against outcome after controlling for repetition. |
| G12 | **Counter-habituation at the end** | In strophic or chorus forms, the last stanza or chorus is more novel than middle ones (LTM IC, or edit distance to the first statement). Good songs show this more. |
| G13 | **Joinability high where the group enters** | B(chorus or refrain) > B(verse). Song B for congregational tunes above 0.55 on the prototype's scale. |
| G14 | **Placement beats magnitude** | Notes-only features predict *when* listener responses peak better than *how large* they are (palette eq. 10). |

## (c) TESTABLE IDEAS

Labels: OUR INFERENCE unless stated. "Shuffles" means bar shuffles within the song keeping the first and last bars, unless stated. Corpora:
- Bach chorales and Essen (music21 copies): Essen is non-commercial only; chorale encodings are licence unconfirmed; internal counts.
- OpenScore Lieder: CC0 (relayed).
- Hooktheory clips and 3/4 and 6/8 lead sheets: licence unconfirmed, internal aggregate counts only.
- MTC (Meertens Tune Collections): CC BY-NC-SA 3.0, relayed; AI and data-mining use to be confirmed in writing.
- Hymnary.org instance counts: terms unverified.

No row uses TheSession.org or any figure from withdrawn studies. No row asks anyone to judge rendered audio.

| # | Variable | Expected direction or value | How it could be counted (data the project holds, or a named open source) | What result would refute it | Label |
|---|---|---|---|---|---|
| T1 | Above-median build drive before arrivals: seconds of b > median(b) before phrase-final, chorus or final arrivals, at notated tempo | Mode 8 to 20 s; longer than before matched non-arrival downbeats | Lieder (tempo words to seconds), Hooktheory (bpm), chorales and Essen at a stated tempo; prototype `run.py` arrivals table with the b − median change | No mode, or no difference from non-arrival windows | OUR INFERENCE (τ_A MEASURED prior) |
| T2 | Arrival IC dip against preceding entropy | Dip < 0 in most arrivals; dip correlates negatively with mean z H over the preceding 8 notes | All 406 chorales and German Essen (prototype PPM; replicate with IDyOM if licence clarified); shifted pseudo-boundaries as control | Dip ≥ 0, or correlation ≥ 0 | OUR INFERENCE from MEASURED (Sears; Cheung surface) |
| T3 | Self-teaching crossover in strophic singing | Crossover inside or just after stanza 1 (position ≤ 0.4 for 3 stanzas); STM IC below ≥ 80% of shuffles | Chorales ×3, Essen ×3 (prototype); MTC families per Grammar Study 1 | Crossover absent by stanza 2 in most tunes, or real STM IC not below shuffles | OUR INFERENCE |
| T4 | Self-teaching beyond repetition (junction-preserving null) | Real STM IC below shuffles that permute only phrase-parallel bars (junction intervals kept) | Same corpora; new null in `run.py` | Real order no better than the junction-preserving shuffles | OUR INFERENCE |
| T5 | Crossover and outcome | Earlier crossover predicts more Hymnary instances (or larger MTC family stability), controlling for repetition share, metre, length and date | Open Hymnal tunes (licence unconfirmed) joined to the Hymnary export; MTC (CC BY-NC-SA 3.0) | Coefficient ≤ 0, or no gain over the repetition-share control | OUR INFERENCE |
| T6 | Positional entropy baseline | Corpus mean combined entropy falls steeply over the first 6 to 8 notes, then plateaus (prototype: chorales 3.9 → 1.3 bits; Essen 4.1 → 2.0) | `entropy_baseline.json`; replicate on Lieder melodies | No plateau by note 12 | OUR INFERENCE (simulation); consistent with MEASURED 7 to 8 note context (Kern) |
| T7 | Chill-hazard last-third share with residual entropy | Above 1/3 in song forms; in chorales 0.25 to 0.35 (prototype) | Hooktheory and Lieder through `channels.py` | Below 1/3 in song forms after the burn-in and residual fixes | OUR INFERENCE |
| T8 | Closure concentration ratio (hazard share in closing-note windows ÷ their time share) | > 1, largest at song end | Chorales, Essen, Lieder | Ratio ≤ 1 in most songs: closure multipliers too weak, refit needed | OUR INFERENCE from MEASURED (Wassiliwizky, poetry) |
| T9 | Liking across identical stanzas, with and without the new G_rep term | Without G_rep it rises (prototype); with G_rep it falls or stays flat | `run.py` strophic runs; listener check only with continuous-rating data (none held) | With G_rep liking still rises, or the measured massed-repeat decline fails to replicate in a listener set | OUR INFERENCE; MEASURED basis (Gold 2019) |
| T10 | Tempo sensitivity of shape | Peak positions of W and hazards shift by more than 0.1 of normalised position for ±25% tempo in more than 30% of songs | Lieder with tempo words; Hooktheory bpm ±25% | Shifts under 0.05 in nearly all songs (tempo could then be dropped) | OUR INFERENCE (prototype: bwv269 W peak 0.76 → 0.15) |
| T11 | Notes-only intensity against published continuous tension | Prototype T correlates with mean tension at ρ ≥ 0.5, at a 2 to 3 s lag, for Mozart K.280/ii and Mendelssohn Op. 30 No. 6 encoded from public-domain scores | Published averaged curves from Lehne et al. 2013 figures (data licence unconfirmed; use figure values only) | ρ < 0.3 for both pieces | OUR INFERENCE; MEASURED reference (deadpan ρ .59 to .70) |
| T12 | Harmonic term window length | Harmony-only T correlates better with tension when smoothed over 8 to 13 s than over 1.5 s | Same pieces as T11; Farbood & Upham's Schubert "Morgengruss" (public-domain score) against published values | No improvement, or a better fit at short windows | OUR INFERENCE from MEASURED (Farbood & Upham) |
| T13 | Tension ribbons as a predictor | Tensile strain adds less than 0.05 in ρ over roughness plus bass pitch | Same as T11 and T12 | Adds ≥ 0.1 | OUR INFERENCE from MEASURED absence (Herremans & Chew) |
| T14 | IC sign in heart-rate read-outs | Any HR read-out driven by IC impulses is negative in the first 1 to 4 s | Literature check only (Egermann 2013); no held data | A controlled study with HR rising after high-IC events at fixed loudness | MEASURED (Egermann 2013) |
| T15 | Culture effect, size-matched | German songs have higher IC under a Han LTM than under a German LTM of equal size; chorales are higher under a German-folk LTM of equal size than under a chorale LTM | Essen German against Han, and chorales, each subsampled to equal note counts | Effect vanishes or reverses when sizes match | OUR INFERENCE; MEASURED direction (Pearce 2018) |
| T16 | Wanting peak in the last third (song forms) | Loess peak of W at 0.65 to 0.9 in most songs | Hooktheory clips, Lieder | One third of songs or fewer | OUR INFERENCE from MEASURED (Lyu; Schäfer) |
| T17 | Counter-habituation | Final chorus or stanza has higher LTM IC (or edit distance) than middle ones | Hooktheory and lead sheets with ≥ 3 choruses; chorale settings of one tune across cantatas | No more novel | OUR INFERENCE |
| T18 | Placement against magnitude | Notes-only features predict peak timing better than peak size | Vuoskoski 2022 OSF ratings with hand transcriptions (licence unconfirmed) | Timing no better than size | OUR INFERENCE (palette eq. 10) |
| T19 | Shape coordinates are a continuum | DCT-II 1 to 4 per channel across chorales and Essen show no clusterability above AR(1) and phase-randomised surrogates | Shapes report null battery on prototype outputs | Real data beat every surrogate on dist-dip and are bootstrap-stable (ARI > 0.6) | OUR INFERENCE; MEASURED basis (Cornelissen 2026) |
| T20 | Smoother artefacts on real curves | Loess 0.3 humps per channel ≤ raw-signal humps at the same prominence; DCT-II k = 6 adds humps on step-like channels (B, hazards) | Prototype outputs, all songs | DCT-II adds no humps on real step-like curves | OUR INFERENCE (simulation) |
