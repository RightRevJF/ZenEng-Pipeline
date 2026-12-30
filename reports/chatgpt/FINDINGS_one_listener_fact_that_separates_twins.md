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


---

## Neural basis shared with speech: a substantial correction and a clearer answer

The maintainer's follow-up asks which of the candidate features has a known neural basis shared with speech. This changes the answer in an important way. **The strongest direct neural overlap is not tonal hierarchy or musical syntax. It is the lower-level representation of pitch and pitch-change—especially the direction of pitch movement that forms melodic contour and has a close speech analogue in intonation.** The higher-order statistical expectation of the next note appears more music-specific.

### The decisive paper: direct cross-domain cortical recordings

Sankaran, Leonard, Theunissen & Chang (2024), “Encoding of melody in the human auditory cortex,” *Science Advances* 10(7), eadk0010. **Full main article read**, including methods, results, discussion, limitations implicit in the design, and references; supplementary PDF/audio not independently inspected. https://doi.org/10.1126/sciadv.adk0010 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10871532/

This is the most directly relevant study located. The researchers recorded high-density electrocorticography (ECoG) from the auditory cortex of eight patients undergoing clinical monitoring for epilepsy. Participants passively heard 214 unfamiliar monophonic instrumental phrases (4,578 notes, drawn from Western classical, jazz and folk recordings) and 499 spoken English sentences. Two participants also heard a specially constructed “melodic speech” control. The sample was nonmusician, with 0–8 years of formal training.

The authors separated three pitch-derived variables:
1. **Absolute pitch**: the F0 of the current note.
2. **Pitch-change**: the difference between the current and preceding note, including its size and direction (interval/contour).
3. **Melodic expectation**: the surprisal of the current note given the preceding notes, estimated by a pretrained MelodyRNN.

The findings are unusually clean for our question:
- Distinct, largely non-overlapping electrode populations encoded pitch, pitch-change and expectation within superior temporal gyrus (STG).
- Neural populations that encoded pitch and pitch-change in music also encoded the corresponding dimensions in speech. The amount of variance explained for pitch and pitch-change across music and speech was strongly correlated (r = 0.82 and r = 0.79, respectively). Tuning profiles were highly correlated across domains (r = 0.70 and r = 0.82). Crucially, decoders trained on one domain decoded pitch and pitch-change in the other domain above chance.
- **Melodic expectation did not share that code with speech.** Expectation-encoding electrodes were almost exclusively music-selective; stronger expectation encoding predicted greater music selectivity (partial r = 0.31, p < .001). Speech-selective electrodes instead encoded phoneme-based expectation in their own population. The paper's conclusion is not “music and speech use the same language mechanism,” but that auditory cortex contains both general-purpose representations for pitch/pitch-change and domain-specific populations for the statistical structure of music.

This provides a much stronger neural basis than an anatomical analogy: the study compared music and speech in the same participants, measured direct cortical activity, and demonstrated cross-domain decoding. It also gives us an important constraint: **the neural code for the direction/size of pitch movement is shared; the neural code for what note is statistically expected next is distinct.**

Limitations: only eight clinical ECoG participants, with electrode placement determined by clinical needs; unilateral coverage; Western instrumental music and spoken English; the expectation model was trained on approximately 45,000 Western popular melodies. The findings do not establish universality across musical cultures, tonal languages, singing, or the whole brain. They do, however, directly establish the cross-domain result within the tested population and stimulus range.

### Earlier neuropsychological evidence: contour and intonation

Patel, Peretz, Tramo & Labreque (1998), “Processing Prosodic and Musical Patterns: A Neuropsychological Investigation,” *Brain and Language* 61, 123–144. **Full article read**, including stimulus construction, both patient profiles, task procedures, results, discussion, appendix and references. https://doi.org/10.1006/brln.1997.1862 ; https://www.brainmusic.org/MBB91%20Webpage/Patel_etal_1998.pdf

This study compared speech prosody with musical analogues made from the same pitch contours and timing patterns. Two patients with acquired amusia were tested alongside eight controls. One patient showed preserved performance on both analogous speech-prosody and musical-contour tasks; the other showed parallel impairments, especially where pitch and temporal patterns had to be retained over a short interval. The authors proposed overlapping resources for speech intonation/melodic contour and for temporal grouping.

The paper is valuable because it explicitly isolates contour from exact tonal intervals: the melodic analogues retained the F0 shape but were not forced into a Western scale. It also explicitly says that a tonal centre and fixed musical intervals have no linguistic counterpart and appear to be domain-specific.

But this is small-N lesion evidence, not a large neural-localization study. The authors themselves acknowledge that the shared impairment could reflect a general auditory short-term-memory problem or damage to overlapping pathways; they call for further tests. It supports the 2024 result, but should not carry the main evidential weight.

### The important counterweight: shared “syntax” is not settled

Chen et al. (2023), “The human language system, including its inferior frontal component in ‘Broca’s area,’ does not support music perception,” *Cerebral Cortex* 33(12), 7904–7929. **Full main article read**, including all four experiments, methods, results, discussion, limitations and references; supplementary files not independently inspected. https://doi.org/10.1093/cercor/bhad087 ; https://escholarship.org/uc/item/0263r3h3

Across three fMRI experiments with 48 participants overall and a behavioral study with three people with severe aphasia, the authors found that individually localized core language regions showed little or no response to music, no consistent sensitivity to musical structural manipulations, and no necessary role in judging tonal well-formedness. The three aphasic participants performed well on musical-structure judgments despite severe linguistic deficits. A further experiment included native Mandarin speakers, so the result was not rescued by the use of a tone language.

This is a serious challenge to broad versions of Patel's Shared Syntactic Integration Resource Hypothesis and to claims that “Broca's area” is the shared grammar engine for music and speech. It does **not** show that no speech-related resources overlap with music. The authors explicitly restrict their conclusion to the core fronto-temporal language-selective network and note that speech perception and prosody are outside the scope of their experiments. They leave open shared resources for other aspects of speech, including prosody and pitch perception.

So the responsible synthesis is:
- **Shared:** acoustic pitch and pitch-change/contour coding in auditory cortex; likely some auditory pattern retention and grouping resources, with older and smaller lesion evidence.
- **Not established as shared:** the core linguistic syntax network or a single common “music grammar” mechanism.
- **Music-specific in the 2024 direct recordings:** cortical encoding of melodic statistical expectation.
- **Not the same thing:** a shared auditory code for pitch does not mean music and speech carry the same kind of meaning.

### Re-ranking the four candidate facts by neural overlap

| Candidate | Neural relation to speech | Grade and qualification |
|---|---|---|
| **Contour / pitch-change** | Strongest direct overlap: the same STG populations and cross-domain decoders represent pitch-change in music and speech; speech's F0 contour is intonation. | **Established within the tested domain and range.** Best answer to the maintainer's “which candidate has a known neural basis shared with speech?” |
| **Interval size and direction** | The 2024 study's pitch-change variable includes both interval magnitude and direction, and its speech analogue was the change in median F0 between adjacent syllables. | **Established for the overlapping pitch-change range tested.** Do not assume speech encodes the full fine-grained musical interval system with equal precision. |
| **Tonal hierarchy / home note** | A tonal centre and fixed musical interval scale have no direct linguistic counterpart; tonal hierarchy is a music-specific learned structure. | **No direct speech analogue established.** Tone languages use pitch to distinguish lexical tones, but that is not the same as tonic/dominant hierarchy. |
| **Words** | Actual lyrics recruit linguistic processing because they are words. But the 2023 study found that songs (melodic contour plus linguistic content) did not elicit a stronger response in the core language network than lyrics alone. | **Language processing is present when lyrics are present; it does not show that the musical contour itself is language.** Lyrics are an added verbal channel, not an explanation of instrumental music. |

### What this does to our earlier “one fact” answer

The previous report selected learned, context-dependent expectation as the broadest listener fact for distinguishing A40's twins. That remains a plausible *music* discriminator, but it is not the best answer to the narrower neural-overlap question. The 2024 paper separates these facts: pitch-change/contour has a shared speech-music neural code, while melodic expectation is encoded by music-selective populations.

Therefore we should not collapse them into one variable:
- Use a contour representation such as \(c_t = \operatorname{sign}(p_t-p_{t-1})\), alongside interval magnitude \(\Delta_t = p_t-p_{t-1}\), to describe a pitch-motion channel with a close speech-prosody analogue.
- Keep learned melodic expectation as a separate variable, for example \(I_t=-\log_2 P_L(p_t\mid p_{<t})\), and do not call it a shared language mechanism.
- Keep tonal function/home-note stability separate again. It may be learned and powerful, but it is a music-theoretic hierarchy, not speech intonation.

A simple note-only example: C4–D4–E4–D4 has pitch-change signs \((+,+,-)\); E4–D4–C4–D4 has \((-,-,+)\). The two sequences use the same three pitch classes and the same interval magnitudes (two 2-semitone rises/descents in opposite directions), but their contours differ. A contour-sensitive listener can distinguish them, and the relevant direction-of-pitch-change representation has a demonstrated speech analogue. This example says nothing about which contour is better.

### Revised answer to “is music a language?”

The neuroscience supports a more interesting answer than either “yes, music is literally language” or “no, they are unrelated.” Music and speech share some of the auditory machinery that represents pitch and pitch movement. Music also develops its own learned statistical expectations and structural representations. The language network is not simply the hidden grammar engine of instrumental music. Music's distinctive potency may depend partly on those music-specific expectations interacting with auditory, motor, affective and reward systems—not on music being a disguised sentence.

That is consistent with the reward literature but must not be overclaimed: Salimpoor et al. (2011, 2015) link anticipation and peak musical pleasure to dopaminergic reward circuitry, but this does not establish a direct shared speech/music syntax pathway or a formula for greatness.

## Neural-evidence references

- Chen, X., Affourtit, J., Ryskin, R., Regev, T. I., Norman-Haignere, S., Jouravlev, O., Malik-Moraleda, S., Kean, H., Varley, R., & Fedorenko, E. (2023). The human language system, including its inferior frontal component in “Broca’s area,” does not support music perception. *Cerebral Cortex*, 33(12), 7904–7929. https://doi.org/10.1093/cercor/bhad087
- Narayan, S., Leonard, M. K., Theunissen, F., & Chang, E. F. (2024). Encoding of melody in the human auditory cortex. *Science Advances*, 10(7), eadk0010. https://doi.org/10.1126/sciadv.adk0010
- Patel, A. D., Peretz, I., Tramo, M., & Labreque, R. (1998). Processing prosodic and musical patterns: A neuropsychological investigation. *Brain and Language*, 61(1), 123–144. https://doi.org/10.1006/brln.1997.1862
- Salimpoor, V. N., Benovoy, M., Larcher, K., Dagher, A., & Zatorre, R. J. (2011). Anatomically distinct dopamine release during anticipation and experience of peak emotion to music. *Nature Neuroscience*, 14, 257–262. https://doi.org/10.1038/nn.2726
- Wong, P. C. M., Skoe, E., Russo, N. M., Dees, T., & Kraus, N. (2007). Musical experience shapes human brainstem encoding of linguistic pitch patterns. *Nature Neuroscience*, 10, 420–422. https://doi.org/10.1038/nn1872

**Strongest doubt:** the most compelling direct cross-domain result is based on eight clinical ECoG participants and familiar Western/English sound systems. It demonstrates shared coding of pitch and pitch-change, not shared semantics, not a universal language of music, and not what makes a song great. The distinction between music-specific expectation and speech-general pitch coding is promising, but must be independently replicated.
