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

**Gold et al. (2023), “Auditory and reward structures reflect the pleasure of musical expectancies during naturalistic listening,” NeuroImage, DOI 10.1016/j.neuroimage.2023.120 tendo** [bibliographic DOI to verify before formal citation]. This is the most important independent follow-up found. In 24 participants listening to 50 naturalistic real-world excerpts, liking showed the same interaction: strongest liking for high uncertainty/low surprise and low uncertainty/high surprise. fMRI also implicated right superior temporal gyrus and ventral striatum in expectancy-related liking. This extends beyond isolated chord ratings to naturalistic excerpts, though the sample remains small and the stimuli are still drawn from familiar Western music contexts. PubMed record PMID 37928727.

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
