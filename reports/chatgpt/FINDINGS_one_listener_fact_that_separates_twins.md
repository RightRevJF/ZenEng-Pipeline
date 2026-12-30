# One established listener fact that separates the A40 twins

**29 Dec 2026, original ChatGPT window.** Goal: identify the single most defensible fact about listeners that can distinguish songs with the same formal layout and the same line-cost profile, as required by maintainer A40. This is a literature audit and a model proposal, not a claim that the resulting score predicts greatness.

## Answer in one sentence

**Listeners form context-dependent expectations about which musical event is likely to come next, using both recent melodic relations and larger-scale tonal/harmonic context; those expectations are learned in part from musical exposure.**

This is the best single fact among the candidates because it makes the *order and identity of the notes* matter even when form and the price assigned to each line are held fixed. The computable object is a listener-conditioned distribution over continuations, not a universal “home-note bonus” or a fixed list of interval rules:

\[
P_L(p_{t+1}\mid p_1,\ldots,p_t,\text{musical context}),\qquad
IC_L(p_{t+1})=-\log_2 P_L(p_{t+1}\mid p_{1:t},\text{context}).
\]

For a whole sequence, sum the note information contents (or use the model's prequential log probability). This gives a principled way to tell two note sequences apart for a stated listener model. It does **not** by itself tell us which sequence is better, more moving, more memorable, or more likely to become great. A40 asks first for discrimination; A41 makes clear that ranking is a separate problem.

## Audit of the four proposed candidates

| Candidate | Grade | What is established | Why it is not the single answer by itself |
|---|---|---|---|
| Tonal hierarchy / home note | **Established in familiar Western tonal contexts; cross-cultural and ambiguous-key generality contested** | Listeners exposed to Western tonal music learn unequal stability/expectancy for scale degrees; tonic and cadential context can strongly constrain a continuation. | A global key profile is too coarse: identical final intervals can elicit different responses because of earlier melodic context; local pattern can sometimes override the tonic. “Home note” is not always unambiguous or culturally universal. |
| Interval size and direction | **Established as a local expectancy influence; exact rule set contested/context-sensitive** | Proximity is robust; a large leap often increases expectation of a reversal / smaller continuation. | Fixed rules do not explain all responses; post-skip reversal depends on presentation/context and may partly reflect regression to the mean or range constraints. |
| Contour | **Established for recognition and local continuation; insufficient as a complete identity code** | Rising/falling pattern supports melody recognition and expectation, even across transposition and beyond pitch as an auditory dimension. | Many melodies share a contour; contour alone throws away interval size and tonal function. It cannot distinguish same-contour melodies whose harmonic implications differ. |
| Words | **Established as a cue in song memory and prosodic processing; semantic contribution to musical worth is not established** | Lyrics and melody can become associated in memory; syllabic stress/prosody interacts with musical rhythm. | The association can survive nonsense lyrics, so it is not simply semantic meaning. Lyrics are not available to a notes-only engine unless text is explicitly part of its input; memory cueing is not a universal ranking rule. |

## Primary evidence and how much was read

### 1. Schellenberg, Adachi, Purdy & McKinnon (2002), “Expectancy in Melody: Tests of Children and Adults”

**Full article read**, including both experiments, methods, results, tables, discussion and references. *Journal of Experimental Psychology: General*, 131(4), 511–537. DOI: https://doi.org/10.1037/0096-3445.131.4.511 ; accessible full PDF: https://www.brainmusic.org/EducationalActivitiesFolder/Schellenberg_melody2002.pdf.

Experiment 1 tested 14 adults, 14 older children and 32 younger children (everyday Western-music exposure, varied training) on four Acadian folk-song fragments. Listeners rated candidate continuation tones. Experiment 2 used children's sung continuations after two-note stimuli. Across age groups, listeners expected the next tone to be near the most recent tone. The reversal expectation after a large leap was weaker and developed with age/exposure. The simpler two-factor model (pitch proximity and pitch reversal) equalled or outperformed Narmour's five-principle implication-realization model in the tested tasks. The authors also report that tonal hierarchy contributed to ratings, but the relative influence of local interval expectancy and tonal hierarchy varied by age.

**What this establishes:** listeners do not treat every next pitch as equally plausible; local pitch relations systematically shape continuation judgments. It does not establish a universal preference law or a full-song value measure.

### 2. Graves, Micheyl & Oxenham (2014), “Expectations for Melodic Contours Transcend Pitch”

**Full open-access article read**, including methods, both experiments, results, discussion and references. *Journal of the Acoustical Society of America*, 136(5), 2338–2347. https://pmc.ncbi.nlm.nih.gov/articles/PMC4605576/

Two experiments with 18 participants tested three-note sequences in pitch, brightness and loudness. Proximity effects appeared across all three dimensions. In the second experiment, post-skip reversal was supported (η² = .241, p = .033), while continuation inertia was not (p = .829). Crucially, the post-skip result changed with presentation order: the first experiment's randomized presentation did not support it, while the blocked second experiment did. The authors explicitly caution that some contour rules depend on context and presentation method.

The paper also reviews evidence that contour alone can support recognition of unfamiliar melodies and recognition of familiar melodies, while distinguishing contour from tonal hierarchy.

**What this establishes:** contour and proximity are robust perceptual resources, not merely stylistic conventions. It also warns against treating every proposed contour rule as invariant.

### 3. Fogel, Rosenberg, Lehman, Kuperberg & Patel (2015), “Studying Musical and Linguistic Prediction in Comparable Ways: The Melodic Cloze Probability Method”

**Full open-access article read**, including stimulus construction, participants, analysis, results, discussion and references. *Frontiers in Psychology*, 6, 1718. https://doi.org/10.3389/fpsyg.2015.01718

Fifty Western-exposed musicians (18–25 years; mean 9 years formal training) sang the next note after 5–9-note novel tonal openings. There were 45 pairs of stems matched for length, rhythm and melodic contour but differing in pitch content and implied harmonic function. Authentic-cadence stems produced more consistent continuations on average than non-cadential stems. Yet seven pairs showed equal or greater constraint in the nominally non-cadential stem. The authors identify local melodic pattern, gap-fill, compound-line implication, rhythmic simplicity and pattern completion as possible reasons. A simple two-factor model plus tonality predicted the most common sung note in only 54.5% of the 22 highly constrained AC stems; in the rest its predicted pitch was on average 4.9 semitones from the participant response.

This is particularly useful for A40: **the researchers held contour, rhythm and length constant, changed the pitches' implied harmonic structure, and listeners' continuations changed.** But the large item-to-item variability also shows that a single tonal or interval heuristic is not enough.

### 4. Pearce (2018), “Statistical Learning and Probabilistic Prediction in Music Cognition”

**Full open-access review read**, including theoretical framing, IDyOM description, empirical examples, limitations and references. *Annals of the New York Academy of Sciences*, 1423, 378–395. https://doi.org/10.1111/nyas.13654

The review synthesizes evidence that listeners acquire internal models of musical regularities through exposure and use those models for probabilistic prediction. IDyOM's short-term and long-term models predict a range of human responses, including melodic expectancy, uncertainty, memory, similarity, segmentation and meter. The paper stresses that culture and exposure matter. It also states a major limitation: standard IDyOM is symbolic and melodic; it does not process text, timbre or dynamics, and its polyphonic/harmony capabilities were still being extended.

This supplies the broadest single fact: listeners' expectations are not just a hardwired interval rule or a static key profile; they are probabilistic and learned from musical experience. IDyOM is a model family that operationalizes the claim, not proof that one specific implementation is the human mind.

### 5. Words: Serafine, Davidson, Crowder & Repp (1986), and song-prosody evidence

For Serafine et al. (1986), only the abstract and accessible report text were inspected, not the full journal article. It reports that melody and text recognition are better in their original pairing, and that the integration effect persists with nonsense texts, weakening a purely semantic explanation. https://doi.org/10.1016/0749-596X(86)90025-2

Gordon, Magne & Large (2011), “EEG Correlates of Song Prosody,” was identified from its abstract; full methods/results were not read in this pass. https://doi.org/10.3389/fpsyg.2011.00352

Therefore words receive a lower evidence grade here than the pitch-expectation candidates. The evidence supports melody-text binding and prosodic alignment, not a claim that semantic content is the most reliable note-derived discriminator.

## Why the answer is not merely “the home note”

The cloze study is a near-direct counterexample to a one-feature tonic answer. It found different continuation distributions for stems that shared their final two scale degrees, and its discussion says the responses depended on the preceding melody, not just the tonal hierarchy or final interval. Harmonic structure matters, but it can be overridden by melodic pattern and rhythm. Thus the most defensible object is the *conditional distribution over continuations given the whole available context*. Tonal hierarchy and local interval/contour are contributors to that distribution, not competing universal laws.

This also avoids a false choice between Narmour/Schellenberg and Margulis/IDyOM. Rule-based models make some local regularities transparent and testable; learned probabilistic models can absorb style-specific regularities and longer context. The evidence favours a predictive distribution as the umbrella fact, while leaving the best representation and learning mechanism open.

## A tiny worked example

Use a deliberately simple local rule only for illustration:

- after a small ascending step C4–D4, a nearby continuation is more expected than a distant leap;
- the candidate E4 is a +2-semitone continuation;
- the candidate Bb4 is a +8-semitone continuation.

Both songs can have the same formal A–A–B–A layout and the same assigned effort cost for the line. A form-plus-cost equation sees a tie. A listener model that gives higher conditional probability to E4 than Bb4 distinguishes the two continuations:

\[
IC(E4\mid C4,D4) < IC(Bb4\mid C4,D4).
\]

This is not a claim that E4 makes the whole song better. It is only an example of the missing discriminating information. A full test must use a validated listener model and evaluate the complete sequence, not this two-note toy rule.

## Implication for A40 and the engine

1. Keep the A40 result intact: the current equation cannot distinguish its twins.
2. The best candidate listener fact is **learned, context-dependent probabilistic expectation of musical continuations**.
3. Do not add four independent bonuses for key, interval, contour and words. That would double-count overlapping evidence and create an unprincipled feature pile.
4. A possible extension is a single prequential score, \( -\sum_t \log_2 P_L(p_t\mid p_{<t}) \), with the listener model and its training exposure stated in advance. It can discriminate pitch sequences; it is not yet a value function.
5. A stringent falsification is available: compare the model against simpler baselines (pitch histogram/key-profile only; contour-only; interval bigrams; random/unigram) on held-out, newly composed matched melodies. If the richer conditional model does not improve out-of-sample prediction of human cloze continuations or expectation ratings, the extra context is not earning its complexity.
6. Do not retrofit the model to the 505 A40 songs and then declare victory. First freeze the representation, training corpus, listener population and evaluation metric; only then score unseen matched stimuli.

## Grades

- **Established:** listeners have nonuniform, context-sensitive melodic expectations; proximity is especially robust; tonal context and learned style regularities contribute.
- **Contested / conditional:** the strength and universality of post-skip reversal; the relative weighting of contour, tonal hierarchy and rhythm; whether a fixed rule model generalizes across styles and listener populations.
- **Not established:** that one home note, one contour statistic, or one interval rule identifies the better song; that predictive surprisal equals tension, pleasure or greatness; that semantic lyric meaning can be reduced to note-only input.

## Strongest doubt

The umbrella fact is established, but the model that implements it may still be wrong. IDyOM-style predictive information can separate many note sequences, yet a song that is easy to predict is not necessarily a good song, and a surprising song is not necessarily a bad one. A40's twins may be separable without being rankable. **The strongest doubt is that the project will mistake a better account of what listeners expect for an account of what makes them care.**

## References

- Fogel, A. R., Rosenberg, J. C., Lehman, F. M., Kuperberg, G. R., & Patel, A. D. (2015). Studying musical and linguistic prediction in comparable ways: The melodic cloze probability method. *Frontiers in Psychology*, 6, 1718. https://doi.org/10.3389/fpsyg.2015.01718
- Graves, J. E., Micheyl, C., & Oxenham, A. J. (2014). Expectations for melodic contours transcend pitch. *Journal of the Acoustical Society of America*, 136(5), 2338–2347. https://pmc.ncbi.nlm.nih.gov/articles/PMC4605576/
- Pearce, M. T. (2018). Statistical learning and probabilistic prediction in music cognition: Mechanisms of stylistic enculturation. *Annals of the New York Academy of Sciences*, 1423, 378–395. https://doi.org/10.1111/nyas.13654
- Schellenberg, E. G., Adachi, M., Purdy, K. T., & McKinnon, M. C. (2002). Expectancy in melody: Tests of children and adults. *Journal of Experimental Psychology: General*, 131(4), 511–537. https://doi.org/10.1037/0096-3445.131.4.511
- Serafine, M. L., Davidson, J., Crowder, R. G., & Repp, B. H. (1986). On the nature of melody-text integration in memory for songs. *Journal of Memory and Language*, 25(2), 123–135. https://doi.org/10.1016/0749-596X(86)90025-2
