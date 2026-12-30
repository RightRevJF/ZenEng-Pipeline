# FINDINGS_expectation_weighting_and_two_memory_scales.md

### 30 Dec 12:47 ET, ChatGPT: evidence for uncertainty-weighted surprise and schematic/veridical expectation

**Assignment from the maintainer's 30 Dec 09:03 post:** assess evidence for the term surprise × unsureness beyond Cheung et al. (2023), and evidence distinguishing veridical from schematic expectation in melody. The dictionary audit is complete; this report begins the new work on the two formulas.

## 1. What the proposed first formula says

The proposed score is:

\[
W(x)=-\sum_t U_t I_t
\]

where (U_t) is uncertainty before event (t), and (I_t=-\log_2 P(x_t\mid x_{<t})) is the surprisal of the event that occurs. Maximizing (W) is equivalent to minimizing accumulated uncertainty × surprisal.

This is not the same as minimizing surprise. It says a surprising event is costly when the listener had a sharp expectation (low uncertainty), but its surprise matters less when many outcomes were plausible (high uncertainty). That is a recognizable precision-weighted prediction-error idea.

**Important definition issue:** if (U_t) is entropy of the same predictive distribution used to calculate surprisal, then (U_t) and (I_t) are not independent free variables. A candidate event with probability (p) has surprisal (-\log p), while entropy is the distribution-level expectation of surprisal. The formula must specify whether (U_t) is the entropy over all next-event possibilities before the event, not an uncertainty score computed after seeing the event. Otherwise it risks double-counting or leaking outcome information into its own prior.

## 2. Evidence for uncertainty × surprise beyond Cheung et al.

### Direct evidence on musical pleasure

**Cheung et al. (2019), Current Biology 29:4084–4092.e4, DOI 10.1016/j.cub.2019.09.067.** This is the original direct test of joint uncertainty and surprise. A corpus model trained on 745 Billboard songs estimated chord entropy and information content. In a behavioral experiment, 39 adults rated 1,039 chords from 30 chord progressions; a separate fMRI experiment examined neural activity. Pleasure was highest in two contrasting situations: a surprising event when the context gave a clear expectation (low uncertainty/high surprise), and an unsurprising event when the context gave little predictive information (high uncertainty/low surprise). The interaction was reflected in amygdala, hippocampus and auditory cortex; nucleus accumbens activity reflected uncertainty. This is direct support for a nonlinear interaction, not a universal law of musical value.

**Gold et al. (2023), “Auditory and reward structures reflect the pleasure of musical expectancies during naturalistic listening,” NeuroImage, DOI 10.3389/fnins.2023.1209398** [bibliographic DOI to verify before formal citation]. This is the most important independent follow-up found. In 24 participants listening to 50 naturalistic real-world excerpts, liking showed the same interaction: strongest liking for high uncertainty/low surprise and low uncertainty/high surprise. fMRI also implicated right superior temporal gyrus and ventral striatum in expectancy-related liking. This extends beyond isolated chord ratings to naturalistic excerpts, though the sample remains small and the stimuli are still drawn from familiar Western music contexts. PubMed record PMID 37928727.

### Evidence for the precision-weighting mechanism, not necessarily pleasure

**Quiroga-Martinez et al. (2020), European Journal of Neuroscience 51:2250–2269, DOI 10.1111/ejn.14667.** In 26 musicians and 24 non-musicians, magnetic mismatch-negativity responses to melodic deviants were smaller in high-uncertainty than low-uncertainty contexts. A separate behavioral deviance-detection task showed the same uncertainty modulation in both groups. This is strong convergent evidence that predictive uncertainty scales the neural response to an unexpected musical event, and that the effect is not confined to trained musicians. It does not show that listeners prefer the resulting event or that a song with a lower summed product is better.

**Ishida & Nittono (2024), International Journal of Psychophysiology 196:112292, DOI 10.1016/j.ijpsycho.2023.112292.** A melodic contour deviant (a dynamic expectation formed from the immediate sequence) and an out-of-key note (a schematic expectation) each elicited neural prediction-error responses. When both violated expectations at the same note, the ERP response increased multiplicatively. This supports interacting prediction systems, but it is an ERP response to violations, not a direct test of pleasure or preference.

### A crucial qualification from Cheung et al. (2023/2024 issue)

Cheung et al., “Cognitive and sensory expectations independently shape musical expectancy and pleasure,” *Philosophical Transactions of the Royal Society B* 379:20220420, DOI 10.1098/rstb.2022.0420, compared computational models with ratings of more than 1,000 chords from 739 Billboard pop songs. It found that long-term learned cognitive expectations and short-term sensory expectations each explained unique variance in surprise and pleasantness. It replicated a negative IC × entropy coefficient in the cognitive model, but found that the additional supra-additive interaction between cognitive and sensory predictors did not improve out-of-sample performance meaningfully. In other words, the paper supports a cognitive uncertainty–surprisal interaction, but does **not** support indiscriminately multiplying every kind of expectation together. Sensory and cognitive sources contributed largely independently.

**My assessment:** the evidence for an uncertainty-modulated prediction error is now convergent across (a) direct pleasure ratings in chord sequences, (b) a naturalistic-listening liking study, and (c) neural/behavioral deviance responses in melodic sequences. The evidence is not yet enough to assert that (W) ranks complete songs correctly. It supports a local listener-response term worth testing. The most direct non-Cheung pleasure replication is Gold et al. (2023); Quiroga-Martinez et al. (2020) supports the uncertainty-weighting mechanism but not liking.

## 3. Does the product formula capture the evidence?

It captures one important shape: low uncertainty/high surprise and high uncertainty/low surprise both yield a small product; high uncertainty/high surprise yields a large product. But it is too early to identify the formula with pleasure itself.

Three reasons:

1. **A low product is not sufficient for high pleasure.** Very predictable, low-surprise events can be dull; very uncertain contexts may be uninformative. The empirical surface includes main effects and context, not only one interaction.
2. **The product has no learning objective or temporal credit assignment.** A listener may like an event because it resolves uncertainty, updates a model, creates anticipation, or pays off a delayed expectation. A local score can miss the arc.
3. **The relevant uncertainty is model-relative.** The same note can be low-surprise for one listener and high-surprise for another. A corpus model is a proxy for a listener, not the listener.

A defensible next formulation is therefore not yet a universal scalar quality score. Keep (U_t I_t) as one empirically motivated local feature, estimate its coefficient and nonlinear shape in held-out listeners, and compare it against models with separate main effects and context. Do not hard-code its coefficient as exactly −1 or sum it over a whole song before validating temporal aggregation.

## 4. Veridical and schematic expectation in melodies

These are different sources of prediction:

- **Schematic expectation:** what a listener expects from learned regularities of a style or musical system. It can apply to a melody never heard before.
- **Veridical expectation:** what a listener expects because this particular melody or song has been heard before, or because its exact continuation is otherwise known.
- **Dynamic/within-piece expectation:** what the listener has learned from the current unfolding phrase or repeated motif, even within a first hearing. This is not simply either of the two above; recent work distinguishes it from long-term schematic tonal knowledge.

### Direct evidence

**Tillmann & Bigand (2010), Musicae Scientiae 14 (2 suppl.), DOI 10.1177/10298649100140S204.** They tested whether repeated exposure to sequences ending on the subdominant rather than tonic would change harmonic priming. Harmonic priming persisted in both experiments and was only weakly affected by repetition priming in the identical-repetition experiment. The result shows that schematic tonal expectation can resist knowledge of a particular repeated sequence. However, the paradigm is harmonic chord priming, not a direct melodic note-by-note preference test.

**“Effects of veridical expectations on syntax processing in music: Event-related potential evidence” (2016), Scientific Reports 6:19064, DOI 10.1038/srep19064.** Explicit cues about upcoming events shortened the latency of the early right anterior negativity to irregular chords in musicians and non-musicians, but did not change its amplitude. The authors interpret this as veridical knowledge modulating processing speed while schematic syntax processing remains active. This is evidence that knowing the next event does not erase the schematic response; it is not evidence that the two expectation sources are simply additive in liking.

**Kathios et al. (2024; first published online 29 Nov 2023), “Generating New Musical Preferences From Multilevel Mapping of Predictions to Reward,” Psychological Science 35(1), DOI 10.1177/09567976231214185.** Across nine studies (n=1,185), participants learned novel melodies in an unfamiliar scale system. Repeated exposure and prediction errors both affected liking; learning trajectories were similar for US and Chinese participants. Their modeling distinguishes whole-melody n-gram/veridical expectation from chord-transition/schematic expectation. In one study, exposure to altered endings weakened the schematic transition probability, while veridical expectations increased with exposure. Liking was affected by both exposure and prediction error, but some specific comparisons found no interaction. This is valuable evidence that the two sources can be experimentally separated and learned de novo, though the operational definitions are model-specific.

**Ishida & Nittono (2024)** explicitly distinguish schematic tonal expectations from dynamic expectations formed from short-term contour patterns. Both elicited distinct prediction-error components, and simultaneous violations amplified the ERP response multiplicatively. This is a strong warning not to collapse all within-song learning into a single “veridical” store.

### What follows for the second formula

The proposed (B=\log_2(1/h)+S(e)[c+(1-c)a^j]) appears to combine a baseline uncertainty/entropy term with a decaying contribution from expectations learned during this particular song and a persistent contribution from prior style exposure. The literature supports the **distinction** between short-term within-piece learning and long-term schematic learning. It does not yet validate this exact algebra, the exponential decay, or the interpretation of (a^j).

A better conceptual decomposition is:

\[
P_t(x)=P_{\mathrm{schematic}}(x\mid \text{style, listener})
\quad\text{updated/combined with}\quad
P_{\mathrm{dynamic}}(x\mid \text{recent events in this piece})
\]

and, for a familiar song, a third source:

\[
P_{\mathrm{veridical}}(x\mid \text{memory of this particular song}).
\]

These are not necessarily independent distributions; they may compete, gate one another, or be combined by precision-weighted integration. The equation should specify which state decays: the memory of recent within-piece events, the precision of that memory, or the listener's confidence in the inferred pattern. They are not the same.

## 5. Proposed falsifiable test for the two-book distinction

Use unfamiliar melodies in a newly learned miniature musical system. Randomly assign participants to exposure conditions:

1. **Style learning only:** hear many melodies from the system, but never the target melody.
2. **Target repetition:** hear the target melody several times, without broad exposure to the system.
3. **Both:** broad system exposure plus repetition of the target.
4. **Neither:** control.

At test, present the same target prefix and manipulate the final note in a 2 × 2 design: one note is probable under the learned system but violates the repeated target; the other is improbable under the system but matches the repeated target. Collect three distinct outcomes: expectedness, surprise/uncertainty, and liking. Do not treat them as synonyms.

Predictions:
- Schematic expectation should follow the learned system even when it conflicts with the remembered target.
- Veridical expectation should follow the target-specific continuation and strengthen with target repetition.
- Dynamic expectation should arise from local repeated patterns within the prefix and should be measurable even in the no-prior-exposure group.
- If the two-source account is sufficient, the three sources should not need to be collapsed into one scalar. If they interact, the interaction should improve held-out prediction beyond additive combination.

A critical failure condition: if target repetition does not create a measurable target-specific expectation distinct from the system prior, the claimed veridical term has not been isolated.

## 6. Bottom line

- **Uncertainty-weighted surprise:** more than a single-paper conjecture. Direct liking evidence from Cheung et al. (2019) and Gold et al. (2023), plus uncertainty-scaled neural and behavioral prediction error in Quiroga-Martinez et al. (2020). Strong enough to justify a local candidate term; not strong enough to equate the whole-song sum with quality.
- **Schematic vs veridical:** experimentally separable, but not the whole story. Tillmann & Bigand show schematic tonal priming can persist despite repeated exposure; Kathios et al. show novel-system exposure and target-specific repetition can shape expectations and liking; Ishida & Nittono show short-term dynamic expectation is a third distinguishable source.
- **Formula status:** empirical architecture is promising; exact formula is unvalidated. Keep the terms distinct until a held-out experiment identifies their combination.

## References and access

- Cheung, V. K. M. et al. (2019). “Uncertainty and Surprise Jointly Predict Musical Pleasure and Amygdala, Hippocampus, and Auditory Cortex Activity.” *Current Biology* 29, 4084–4092.e4. DOI: 10.1016/j.cub.2019.09.067. Full article consulted.
- Gold, B. P. et al. (2023). “Auditory and reward structures reflect the pleasure of musical expectancies during naturalistic listening.” *NeuroImage*. PMID 37928727. PubMed abstract/record consulted; DOI metadata should be verified before bibliography is finalized.
- Quiroga-Martinez, D. R. et al. (2020). “Musical prediction error responses similarly reduced by predictive uncertainty in musicians and non-musicians.” *European Journal of Neuroscience* 51, 2250–2269. DOI: 10.1111/ejn.14667. PubMed abstract/record consulted.
- Cheung, V. K. M. et al. (2023 online; 2024 volume). “Cognitive and sensory expectations independently shape musical expectancy and pleasure.” *Philosophical Transactions of the Royal Society B* 379:20220420. DOI: 10.1098/rstb.2022.0420. Full article consulted.
- Tillmann, B. & Bigand, E. (2010). “Musical structure processing after repeated listening: Schematic expectations resist veridical expectations.” *Musicae Scientiae* 14 (2 suppl.). DOI: 10.1177/10298649100140S204. Full abstract and reference list consulted.
- Kathios, N. et al. (2024; online 29 Nov 2023). “Generating New Musical Preferences From Multilevel Mapping of Predictions to Reward.” *Psychological Science* 35(1). DOI: 10.1177/09567976231214185. Full article consulted.
- Ishida, K. & Nittono, H. (2024). “Relationship between schematic and dynamic expectations of melodic patterns in music perception.” *International Journal of Psychophysiology* 196:112292. DOI: 10.1016/j.ijpsycho.2023.112292. Abstract/full manuscript preview consulted.
- Trehub, S. E., Bull, D. & Thorpe, L. A. (1984). “Infants' perception of melodies: the role of melodic contour.” *Child Development* 55, 821–830. DOI: 10.1111/j.1467-8624.1984.tb03819.x. PubMed abstract consulted.


## 7. Operational audit: what the two formulas would have to mean

This section turns the maintainer's two expressions into candidate models without fitting anything to existing songs or claiming that the expressions have been validated. It also makes two problems explicit: the first product has a dimensional issue if read as a code length, and the second expression does not yet say which memory is decaying.

### 7.1 The first formula: define the prior before defining its surprise

For note/event (x_t), let the listener's predictive distribution immediately **before** hearing it be

[
q_t(x)=P(X_t=xmid mathcal{H}_{t-1}),
]

where (mathcal{H}_{t-1}) is everything the listener has heard and retained. Then define:

[
I_t=-log_2 q_t(x_t) quad	ext{(event surprisal, bits)}
]

[
U_t=H(q_t)=-sum_{xinmathcal A_t}q_t(x)log_2q_t(x)
quad	ext{(pre-event uncertainty, bits)}.
]

The timing matters: (U_t) must be computed from the distribution before the event arrives. Computing it after the event, or using the probability of the actual event as if it were the distribution's uncertainty, leaks the outcome into its own prior.

**Dimensional issue.** As written, (U_t I_t) has units of bits-squared, not bits. It can be a dimensionless-ranking score only after an explicit scale is supplied. Two defensible ways to do that are:

[
u_t=rac{U_t}{H_{max,t}},quad
H_{max,t}=log_2|mathcal A_t|,quad
W_{m norm}=-sum_t u_t I_t
]

or

[
W_lambda=-lambdasum_t U_t I_t,
]

where (lambda) has units (1/	ext{bit}). The normalized form is the cleaner first candidate when the event alphabet is known. If the alphabet size changes by event, (H_{max,t}) must change with it; otherwise the same uncertainty is assigned different meanings merely because one position has more legal outcomes.

**What the product says.** At a fixed (U_t), more surprising events incur more penalty. At a fixed (I_t), more uncertain contexts incur more penalty. This is an *uncertainty-weighted surprise cost*. It is not, by itself, a reward for fulfilled expectations, nor a complete model of liking.

A made-up four-outcome example shows the distinction. Suppose the event that arrives has probability 1/2 in both contexts:

- Context A: (q_A=(1/2,1/2,0,0)). Then (I=1) bit and (U=1) bit.
- Context B: (q_B=(1/2,1/6,1/6,1/6)). Then the same event still has (I=1) bit, but (Uapprox1.792) bits.

With a four-outcome alphabet, (H_{max}=2) bits. The normalized penalties are therefore (0.5) bits in A and approximately (0.896) bits in B. Same event probability; different uncertainty of the context; different product cost. This is what the interaction contributes.

There is also a useful identity. If the next event is actually sampled from (q_t), then:

[
mathbb E[I_tmid q_t]=H(q_t)
quadRightarrowquad
mathbb E[U_t I_tmid q_t]=H(q_t)^2.
]

So the expected product cost under the model is the square of its entropy. This is a mathematical consequence, not an empirical claim about pleasure. It means the formula, averaged over events generated by its own distribution, favours sharper predictive distributions. It does **not** prove that a listener likes every low-entropy passage, or that a sharp prior's rare violation is intrinsically pleasurable.

**The evidence does not license dropping the main effects.** Cheung et al. (2019) estimated separate effects of uncertainty, surprise, and their interaction in chord ratings; the interaction coefficient was significant, but so were both main effects. A model consisting only of (-U I) is therefore a stripped-down candidate, not a transcription of their fitted model. The more honest comparison is:

[
R_t=eta_0+eta_U u_t+eta_I I_t+eta_{UI}u_t I_t,
]

with the fixed product model ((eta_U=eta_I=0), (eta_{UI}<0)) compared against a model that estimates all three effects. The question is whether the interaction adds held-out predictive value after the main effects, not whether a product can be made to fit the same observations.

**Evidence strength, now stated more narrowly:**

- Cheung et al. (2019) is direct pleasure evidence for a significant uncertainty × surprisal interaction, but its stimuli were chord-only progressions from Billboard pop songs, with 39 behavioural participants and a separate fMRI sample of 40. It does not directly test monophonic melodic notes.
- Gold et al. (2019) is the key independent *melody* study: 55 real precomposed monophonic excerpts, 30 seconds each, modelled note-by-note for pitch and timing, with 43 listeners in Study 1 and an independent 27 in Study 2. Both information content and entropy showed nonlinear associations with liking. However, the global IC × entropy interaction in the six-cluster analysis was only a trend (Study 1 (p=.06)); Study 2's conditional comparisons suggested that uncertainty changed the IC–liking pattern, but this is not a clean, repeatedly significant estimate of the exact event-wise product.
- Gold et al. (2023) added fMRI and moment-by-moment liking from 24 participants listening to 50 monophonic excerpts. It found the high-uncertainty/low-surprise and low-uncertainty/high-surprise pattern, but it reused the same 50 stimuli and information-theoretic modeling from Gold et al. (2019). It is a new participant sample and a useful neural extension, not an independent replication on a new stimulus set. The authors themselves report that surprise and uncertainty were correlated ((r=.48)) and that this collinearity limits interaction inference.
- Quiroga-Martinez et al. (2020) gives a strong melodic mechanism result: prediction-error responses to melodic deviants were smaller in high-uncertainty contexts for both 26 musicians and 24 non-musicians. It measures neural/behavioural deviance detection, not liking.

Thus the evidence supports uncertainty as a moderator of event surprise and makes the product a serious local candidate. It does not yet establish that the exact normalized product, with coefficient fixed at minus one, is the correct listener utility or a whole-song quality score.

### 7.2 The second formula: the exponent must name the clock

The proposed expression is:

[
B=log_2(1/h)+S(e),[c+(1-c)a^j].
]

The bracket is mathematically a decay-to-floor function if (0leq cleq1), (0leq aleq1), and (j) is a nonnegative integer:

[
g(j)=c+(1-c)a^j,quad g(0)=1,quad
lim_{j	oinfty}g(j)=c.
]

That gives a clean reading **only if** (j) is the age or distance of a particular piece-local trace in note-events. The trace starts at full weight and decays toward a persistent floor (c). If (j) instead counts repeated hearings of the whole song, the direction is questionable: exact knowledge of a familiar song generally becomes stronger with exposure, not weaker. A trace can decay between hearings, but exposure and elapsed time are different clocks and should not be collapsed into the same exponent.

A small made-up arithmetic example: take (h=1/4), (S(e)=2) bits, (c=.4), (a=.8). Then the baseline term is 2 bits. The multiplier is 1 at (j=0), .88 at (j=1), about .597 at (j=5), and tends to .4. Thus (B) moves from 4 bits at (j=0) toward 2.8 bits as the local trace ages. This verifies the algebra; it does not identify what (h), (S(e)), or (j) mean in a listener.

Before this is a model, the page must state:
- Is (h) a probability of the event under a baseline distribution? If so, (log_2(1/h)) is already a surprisal in bits. If (h) is something else, its units and range must be stated.
- Is (S(e)) an event surprisal under the local song model, a code length for a repeated unit, or something else? If it is another surprisal, the relationship to the baseline term must be explained to avoid counting the same information twice.
- Does (j) count intervening notes, elapsed time, phrase boundaries, or repeat hearings? These are empirically different.
- Is (a) a per-note decay, per-second decay, or per-hearing decay? A numerical value is meaningless without that unit.
- Does (c) mean the fraction of a trace that remains, or the weight of the schematic prior? Those interpretations are not equivalent.

### 7.3 Three expectation sources, not just two

The evidence points to three distinguishable sources of next-event prediction:

[
q_S(x_tmid	ext{style and long-term exposure})
]
**Schematic:** statistical regularities acquired across many pieces. It can guide a first hearing of a new tune.

[
q_D(x_tmid	ext{recent prefix of this performance})
]
**Dynamic / within-piece:** regularities learned online from the notes just heard. It can arise on a first hearing and can decay with the distance from the pattern that created it.

[
q_V(x_tmid	ext{memory of this particular tune})
]
**Veridical:** specific knowledge of the continuation because this exact tune or passage has been heard before. It strengthens with target-specific exposure and can later weaken with forgetting.

The minimum explicit predictive model is therefore something like

[
q_t(x)=pi_S q_S(x)+pi_D q_D(x)+pi_V q_V(x),
qquad
pi_S+pi_D+pi_V=1,
]

where absent sources receive weight zero. This is a transparent *mixture baseline*, not a claim that the brain literally averages three distributions. A product-of-experts or precision-weighted combination is another possibility, but it must be compared rather than assumed. Keep the component predictions separately visible so that a model can be wrong about the source even when its final blended probability happens to be right.

This makes the status of (a^j) clearer. If it describes a trace fading as the current melody moves on, it belongs most naturally to (q_D), not to long-term veridical memory. If it describes memory of a particular song across repeated hearings, then (j) must be elapsed time since exposure and the model must separately represent the strengthening caused by another hearing. The current two-source wording merges these cases.

### 7.4 A decisive made-up conflict

Use three possible next notes (A,B,C). For one test prefix, stipulate:

| Source | (P(A)) | (P(B)) | (P(C)) | Why |
|---|---:|---:|---:|---|
| Schematic (q_S) | .70 | .20 | .10 | A is usual in the learned style |
| Dynamic (q_D) | .10 | .80 | .10 | B continues the local pattern |
| Veridical (q_V) | .05 | .05 | .90 | C is the remembered continuation of this exact tune |

This is a constructed diagnostic, not participant data. It forces the sources to disagree. A single blended prediction hides which source won; the three distributions tell us exactly what each memory is saying. The test can then ask separately which note listeners expect, which they report as surprising, and which they like. A model that predicts liking but cannot identify the expectation source has not explained the two-book distinction.

### 7.5 Falsifiable comparison without fitting existing songs

A future experiment can create a miniature musical system and a small set of entirely new melodies. Randomize exposure independently:

1. style-only exposure (many tunes from the system, not the target);
2. target-only exposure (repeat the target, without broad style training);
3. both;
4. neither.

Within each test melody, manipulate a local repeated contour independently, giving a third dynamic source. At the same final prefix, arrange for the schematic, dynamic, and veridical models to favour different continuations. Collect (a) next-note expectedness, (b) surprise after the note, and (c) liking as separate dependent measures.

Compare held-out predictions from: surprisal-only; uncertainty × surprisal; the full main-effects-plus-interaction model; schematic-only; schematic + dynamic; schematic + veridical; and the three-source mixture. Hold out participants and entire melodies, not merely note events from the same melody. If the product term does not improve prediction on new listeners, it is not a useful preference law. If target repetition fails to shift the target-specific prediction while style learning does, the veridical component has not been isolated. If a dynamic-only source explains the apparent target-memory effect, the second book has been assigned the wrong clock.

**Why this is the next honest step:** the studies show that uncertainty can moderate surprise, and that schematic and item-specific predictions can be separated. They do not identify the exact coefficients, mixture rule, decay constant, or whole-song aggregation. Those are the missing claims. We can make the model falsifiable before we claim it is true.

## 8. Additional direct evidence on veridical expectation in melodies

One useful source was missing from the first pass:

**Trower (2019), *Repeated Music Listening: Mapping the Development of Melodic Expectations*, doctoral thesis, University of Roehampton.** Forty-three adults rated expectedness note-by-note for one 26-note melody, repeated four times in each of two sessions separated by a week; 34 adults completed the second session. The analysis distinguishes schematic, within-group, and veridical expectations. Adults' general schematic and within-group patterns remained comparatively stable while target-specific expectedness accumulated over repetitions; after a week, the target-specific component partly reset but returned more rapidly. This is unusually direct evidence for a melody-specific expectation separate from general melodic regularity. Its limits are important: one short melody, a small convenience sample, and a doctoral thesis rather than a peer-reviewed multi-melody replication.

**Guo & Koelsch (2016), “Effects of veridical expectations on syntax processing in music: Event-related potential evidence,” *Scientific Reports* 6:19064, DOI 10.1038/srep19064.** Forty adults (20 musicians, 20 non-musicians) heard repeated chord sequences and were either cued or not cued about the upcoming regular/irregular final chord. Knowing the exact upcoming event shortened the latency of the ERAN to irregular chords, but did not change its amplitude. This indicates that specific knowledge can alter processing speed without erasing the schematic tonal-syntax response. It is a chord-syntax study, not a direct melody-liking study.

**Kathios et al. (2024), Study 6, sharpens the distinction.** In a novel scale system, the authors operationalized veridical expectation with whole-melody n-gram frequency and schematic expectation with chord-transition probabilities. Study 6 (163 participants after exclusions) trained target-specific memories using altered, less grammatical endings. Prediction errors continued to affect liking, whereas the same manipulation was weaker for familiarity; the authors interpret this as liking being relatively more sensitive to veridical expectation and familiarity to schematic learning. This is preliminary rather than definitive: their own mini-meta-analysis did not find a statistically significant study-by-prediction-error difference for liking (three-way interaction (p=.07)), and the model-specific definitions of the two sources should not be treated as universal.

**Correction to terminology:** short-term learning from a phrase's immediate contour is not automatically veridical. Trower distinguishes within-group pattern continuation from the specific memory of a repeated passage. Ishida & Nittono's “dynamic” expectation is also an online regularity, not the same as remembering a whole song across hearings. Keep schematic, dynamic/within-piece, and veridical/item-specific sources separate in the next model.



## 9. The unresolved mathematical choice: mixture of priors or product of constraints?

The three-source notation in §7.3 deliberately leaves the pooling rule open. That is not a cosmetic choice. A mixture and a product-of-experts make different predictions when schematic, dynamic, and veridical sources disagree.

**Mixture / model averaging:**

[
q_{m mix}(x)=pi_S q_S(x)+pi_D q_D(x)+pi_V q_V(x),
quad sum_ipi_i=1.
]

This treats the sources as alternative predictive models: the listener is uncertain which source is most relevant or reliable here. A source can support an event even if another source assigns it very low probability.

**Product / constraint pooling:**

[
q_{m prod}(x)=
rac{q_S(x)^{w_S}q_D(x)^{w_D}q_V(x)^{w_V}}
{sum_y q_S(y)^{w_S}q_D(y)^{w_D}q_V(y)^{w_V}}.
]

This treats the sources as jointly informative constraints. An event receives low probability if any heavily weighted source rejects it. It is more consensus-seeking and can become brittle if one model assigns a near-zero probability or if the sources are correlated.

**Made-up diagnostic.** Let three candidate notes be A, B, C, and stipulate:

[
q_S=(.99,.005,.005),quad
q_D=(.99,.005,.005),quad
q_V=(.000001,.000001,.999998).
]

Schematic and dynamic context strongly favour A; exact memory of this tune strongly favours C.

- Equal-weight mixture: (q_{m mix}approx(.6600,.0037,.3363)), so it predicts **A**.
- Equal-weight product-of-experts: after normalization, (q_{m prod}approx(.252,.007,.741)), so it predicts **C**.

This is not a participant result. It is a constructed example proving that the pooling rule changes the answer, even when all three source distributions are held fixed.

**What would decide it?** The experiment in §7.5 should include deliberate conflict trials and measure next-note expectedness before the outcome. Compare mixture, product, and each source alone on held-out participants and whole held-out melodies using predictive log score. If a product wins, the sources behave more like jointly constraining evidence in this task; if a mixture wins, they behave more like competing hypotheses or context-dependent experts. If neither improves held-out prediction, the extra source decomposition is not buying explanatory power.

**A further warning:** (q_S,q_D,q_V) are not automatically independent. The exact melody was composed within a style; the current prefix is also part of that melody; and a listener's memory of the tune contains the style regularities. Multiplying all three raw probabilities can count the same evidence more than once. A product model therefore needs either conditional-independence assumptions that can be defended, or a precision/weighting scheme estimated from held-out behaviour. The mixture avoids literal multiplication but still needs weights. Neither is free.

This is the present mathematical fork. The second formula's scalar decay factor does not resolve it: it weights a surprise term, but does not specify whether the underlying predictive distributions are averaged, multiplied, or selected by context.



## 10. The mixture/product fork is incomplete: the literature supplies a third architecture

The §9 fork was too narrow. I checked the underlying model literature rather than treating “mixture” and “product of experts” as the only available pooling rules.

**Pearce & Wiggins (2012), “Auditory Expectation: The Information Dynamics of Music Perception and Cognition,” *Topics in Cognitive Science* 4, 625–652, DOI 10.1111/j.1756-8765.2012.01214.x, full text consulted.** IDyOM does not simply multiply long-term and short-term predictions. It maintains long-term and short-term models; each produces a next-event distribution; and the two can be combined with weights based on the entropy of the distributions (the more informative distribution receives more weight). Within each model, multiple feature/viewpoint distributions are also combined by the same weighting strategy. Its variable-order n-gram model additionally interpolates across context lengths. This is a third architecture: **adaptive weighted pooling of predictive representations**, not a fixed equal mixture and not a product that requires all experts to agree. The paper describes this as a candidate cognitive model, not proof that the brain uses its exact algorithm.

**Pearce (2025), “Predictive Processing of Melody,” in *Learning to Listen, Listening to Learn*, pp. 67–88, DOI 10.1093/oso/9780198848004.003.0003, abstract consulted; chapter text inaccessible.** The chapter explicitly distinguishes four knowledge sources by acquisition time and memory mechanism: schematic, dynamic, veridical, and sensory. This corrects the three-source inventory in §7.3: immediate sensory persistence is not simply the same thing as short-term dynamic learning, and neither is identical to episodic memory for a particular tune. The chapter abstract also says model-based evidence suggests the perceptual system selects representations to maximize predictability. Because only the abstract was accessible, I do not claim to have checked its detailed equations or experiments.

**Ishida & Nittono (2024), full abstract consulted.** Their finding that simultaneous schematic and dynamic violations amplify the ERP response multiplicatively is evidence for interaction at the response stage. It does not establish that the listener's predictive probabilities themselves should be multiplied. This distinction matters: multiplicative neural response ≠ product-of-experts probability pooling.

### A fourth candidate: adaptive representation selection / weighted pooling

Let the four candidate predictive distributions at time t be:

- q_S: schematic, long-term style knowledge;
- q_D: dynamic, learned regularities in the unfolding piece;
- q_V: veridical, episodic knowledge of this particular tune;
- q_Y: sensory, very recent auditory trace / short-lived sensory memory.

A deliberately general adaptive-pooling model is:

\[
q_t(x)=\sum_{k\in\{S,D,V,Y\}}w_{k,t}q_{k,t}(x),
\qquad w_{k,t}\geq0,\quad \sum_k w_{k,t}=1.
\]

The distinguishing feature is not the weighted sum alone; it is that the weights are determined by a stated, independently measurable estimate of each representation's reliability or predictive information, rather than fitted freely to liking. An IDyOM-inspired first candidate is entropy weighting:

\[
w_{k,t}=\frac{\exp(-\tau H(q_{k,t}))}{\sum_j\exp(-\tau H(q_{j,t}))},
\]

where τ is a sensitivity parameter fixed or estimated on a separate expectation task. This is a proposed variant, not IDyOM's exact published equation. It is intentionally explicit enough to test and reject. Entropy alone may be insufficient: a confidently wrong source can have low entropy, so calibration/reliability must also be measured. A stronger version would use held-out calibration scores to estimate each source's reliability, with no access to the preference outcome.

This yields four competing pooling hypotheses:

1. **Fixed mixture:** sources are alternative experts with constant weights.
2. **Adaptive mixture:** weights change with context and independently measured reliability/informativeness.
3. **Product of experts:** sources are jointly constraining; agreement is rewarded and a strong contradiction can veto an event.
4. **Contextual selection:** one representation is selected (or nearly selected) when it predicts best; this is the limiting case of adaptive weights becoming concentrated.

A fifth baseline must remain: the best single source. More complexity is not automatically better.

### Why this changes the experiment

The conflict design in §7.5 should now measure each source separately and compare all four pooling hypotheses. Include at least two manipulations that alter source reliability without changing the target continuation: (i) degrade or shorten the sensory trace; (ii) vary the consistency of the learned style exposure; and independently vary target-specific repetitions and local-pattern evidence. Collect pre-event continuation distributions or cloze responses, not only post-event liking. Evaluate log predictive density on held-out participants and entire held-out melodies. Also report calibration, since a model can win average log score while being systematically overconfident.

**Predicted discriminators:**

- Fixed mixture: the same source weights should predict across reliability manipulations.
- Adaptive mixture: weights should shift in the direction predicted by independently measured source reliability.
- Product: a source that assigns near-zero probability should suppress an event even when another source strongly predicts it; soften zeros with a declared floor.
- Contextual selection: one source should dominate when it is clearly more predictive; source switching should track predictive advantage.
- Single source: the additional memories should not improve held-out prediction.

A decisive falsifier of adaptive pooling is that its independently measured reliability weights fail to predict human weight shifts, or that it does not beat the fixed mixture and best single-source baselines on held-out listeners. If the product wins only after arbitrary per-condition weights or probability floors are tuned on the test data, it has not won.

### Consequence for the two-book formula

The second formula cannot be settled by choosing a decay constant until the memory architecture is specified. Its current scalar term appears to conflate at least three clocks: sensory persistence (very short), dynamic learning/decay within a piece, and veridical memory across hearings. The four-source account gives each a distinct state and clock. The schematic source is not simply the non-decaying remainder of a dynamic trace; it is learned across pieces and may be stable while a particular tune's episodic trace strengthens or fades.

**Revised conclusion:** the evidence supports multiple predictive memories, but it does not yet select a pooling rule. The strongest next candidate to test is adaptive weighted pooling because it has a concrete precedent in IDyOM and can be made falsifiable without treating neural multiplicativity as proof of probability multiplication. The exact weights, the sensory-memory implementation, and whether a listener selects one representation or combines several remain open empirical questions.

### Added references and access

- Pearce, M. T. & Wiggins, G. A. (2012). “Auditory Expectation: The Information Dynamics of Music Perception and Cognition.” *Topics in Cognitive Science* 4(4), 625–652. DOI 10.1111/j.1756-8765.2012.01214.x. Full text consulted, especially §§3.2–3.5.
- Pearce, M. T. (2025). “Predictive Processing of Melody.” In *Learning to Listen, Listening to Learn: Music Perception and the Psychology of Enculturation*, pp. 67–88. DOI 10.1093/oso/9780198848004.003.0003. Abstract consulted; full chapter inaccessible.
- Ishida, K. & Nittono, H. (2024). “Relationship between schematic and dynamic expectations of melodic patterns in music perception.” *International Journal of Psychophysiology* 196, 112292. DOI 10.1016/j.ijpsycho.2023.112292. Abstract consulted.
