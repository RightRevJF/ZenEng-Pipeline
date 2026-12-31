# What survives a chain of singers?

**Goal.** A mathematical framework that can tell, from the notes and a few stated facts about listeners, whether music works, and an engine that writes great music by it.

**Question.** What do experiments actually show when melodies, rhythms, or sung/whistled signals are learned imperfectly and passed from one person to the next? What changes, what remains, whether structure emerges rather than mere simplification, and whether the end state reflects learners' prior expectations.

**Scope and reading standard.** I read the full open texts of Anglada-Tort et al. (2023), Ravignani et al. (2016/2017), Jacoby and McDermott (2017), Verhoef et al. (2011; the same whistle experiment reported in Verhoef 2012 and revisited by Verhoef and Ravignani 2021), Kirby et al. (2015), and Griffiths and Kalish (2007). I read the full accessible abstract and commentary record for Lumaca and Baggio (2017), and used the 2018 review by Lumaca, Ravignani and Baggio to verify its design. Where the exact participant count for Lumaca and Baggio was not visible in an accessible primary text, I leave it unreported rather than infer it.

## Short answer

The strongest evidence is not that musical material simply gets shorter or easier. Across several controlled transmission experiments, initially random or deliberately unstructured material acquires reusable categories, motifs, repetition, contours, and rhythmic organization. But the outcome is not one universal simple loop. Different chains retain distinct patterns; the social arrangement of transmission changes convergence; and US, Indian, and Tsimane listeners show culturally differentiated biases.

The best direct melody evidence is Anglada-Tort et al.'s large-scale singing study: 3,424 melodies transmitted through 1,797 US and Indian participants. In ten-generation chains, pitch vocabularies narrowed, large intervals became less common, melodic contours became more arch-like, and longer melodies shortened. The same study shows that social transmission rapidly amplifies shared group biases, while self-transmission preserves more idiosyncratic variation. Memory interference and vocal constraints alter what survives.

There is also an important counterexample to a simplistic “the easiest thing wins” account. In the whistle experiments, the set developed repeated and recombined building blocks while preserving distinctions among signals. In Lumaca and Baggio's emotion-signaling task, melodic structures accumulated, but compositionality did not significantly increase. The end result was neither a single repeated tune nor a fully language-like code.

The proposed learnability-plus-expressivity mechanism is demonstrated in Kirby et al. (2015) for miniature languages, not established as the causal mechanism of ordinary music. Some music experiments build in a distinctiveness constraint (unique whistle items or different emotional meanings), but none cleanly manipulates the same pair of pressures across realistic songs. This is an analogy with partial musical support, not a proven music law.

## Evidence table

| Study | Material and people | Transmission design | What changed / survived | Grade |
|---|---|---|---|---|
| Anglada-Tort et al. (2023) | Three-tone, five-tone, and 4–12-tone melodies; 1,797 participants across 12 experiments in US and India | Mostly across-person chains, generally 10 generations; also within-person chains | Small pitch sets, smaller intervals, arch contours, fewer tones in long melodies; chain identity and cultural differences remain | **SOLID** |
| Ravignani, Delgado & Kirby (2016/2017) | 32 random drum patterns per participant; 48 non-musician participants | Six independent chains, eight people/generations each | Rhythmic regularity, riffs, meter-like grouping and simple duration ratios emerge; chain-specific riffs remain | **SOLID** |
| Verhoef, Kirby & de Boer (2014), based on Verhoef (2012) | 12 artificial slide-whistle signals; 40 university students | Four chains × ten generations; four learning/recall rounds per person | Reused, mirrored, repeated and recombined components emerge; distinct signals remain; recall error falls | **SOLID** for artificial acoustic signals; **THIN** as evidence about song |
| Verhoef & Ravignani (2021) | Reanalysis of the same 40-person whistle-chain dataset | Same four chains × ten generations; not a new sample | More discrete pitch targets, increasing reuse and sequential chunk strength; evidence mixed for several predicted “melodic universals” | **LIKELY** |
| Lumaca & Baggio (2017) | Five-tone isochronous riffs associated with basic/compound emotions | Two-person sender–receiver signaling games in eight-generation diffusion chains | Proximity, symmetry, good continuation and within-set similarity increase; compositionality does not significantly increase | **LIKELY** |
| Jacoby & McDermott (2017) | Random two- and three-interval click rhythms; US and Tsimane participants | Repeated reproduction used to estimate rhythm priors; also within- and across-person iterative chains | Responses gravitate toward integer-ratio rhythms; US and Tsimane prior distributions differ, while both show some integer-ratio peaks | **SOLID** for rhythm priors; **THIN** as evidence about whole-song cultural transmission |
| Kirby, Tamariz, Cornish & Smith (2015) | Miniature languages: letter strings paired with abstract meanings; 60 students | Four chains and six closed groups, six generations | Structure emerges when naïve learning and communication both operate; either pressure alone yields a different, less structured outcome | **SOLID** for the language task; **THIN** as a music mechanism |
| Griffiths & Kalish (2007) | Formal Bayesian models of language learning; no music participants | Mathematical analysis of iterated learning | Under posterior sampling, the stationary distribution reflects the learner prior; under MAP learning, data quantity also matters | **SOLID** as a conditional theorem; **THIN** as a direct claim about music |

## 1. Melodies passed by singing: Anglada-Tort et al. (2023)

**Full reference:** Anglada-Tort, M., Harrison, P. M. C., Lee, H., & Jacoby, N. (2023). “Large-scale iterated singing experiments reveal oral transmission mechanisms underlying music evolution.” *Current Biology*, 33(8), 1472–1486.e12. https://doi.org/10.1016/j.cub.2023.02.070

This is the strongest direct evidence because the transmitted objects are melodies sung by people, not abstract symbols or tones tapped on a pad. The paper reports 12 behavioral experiments with 1,797 online participants in the United States and India, and 3,424 transmitted melodies.

### Main melody chain

Experiment 1 used three-tone melodies (two intervals) drawn from a continuous pitch-interval space, not from a preselected Western scale. There were 590 across-participant chains, each ten generations long: 5,900 singing trials and 188 US participants. Each participant heard a synthesized target and sang it back as accurately as possible. Their output became the next participant's input. The participant did not know this was a chain experiment.

Across generations:
- Interval entropy fell: the distribution became more concentrated.
- The number of detected interval categories fell: fewer interval types were reused.
- Mean absolute interval size fell. Intervals larger than seven semitones fell from 36.38% at baseline to 11.90% in the last generation.
- Copying error fell: the resulting material became easier to reproduce.
- The distribution concentrated around recurring interval combinations, including arch-shaped three-note figures.

These changes are not equivalent to a simple decrease in note count: the three-note condition held the number of notes fixed. The result is a narrowing and structuring of the *interval vocabulary* and its combinations.

### Did repetition within each tune increase?

**Not demonstrated.** The study measured population-level reuse of interval categories and combinations across the transmitted melody set (falling interval entropy and detected interval-vocabulary size). That does not tell us whether any one melody acquired more internal repetition. The prominent three-tone arch `[+7, −7]` does return to its opening pitch after an intervening note (an A–B–A pitch relation), but the paper does not count this as a repeated motif, compare immediate A–A repetition with delayed A–B–A returns, or report a within-melody repetition statistic. Five-tone melodies increasingly showed arch-shaped contours; again, contour convergence is not itself repeated-figure recurrence. The variable-length experiment measured note-count change, not internal motif repetition. Therefore the precise answer to the maintainer's question is: **the paper establishes reuse across melodies and return-to-tonic-like pitch shapes in some three-note melodies; it does not establish that repetition within a tune increased, nor whether immediate repeats or delayed returns became more common.**


### Longer melodies

Experiment 2 used five-tone melodies: 159 chains, 51 US participants. Experiment 3 used variable-length melodies of four to twelve tones: 216 chains, 83 US participants.

Five-tone melodies developed more distinctive arch-shaped contours. Clustering of the final generations found most melodies around two contour types, both minor variations of an arch. In the variable-length experiment, mean melody length decreased; ten-to-twelve-tone melodies nearly disappeared, while six-to-seven-tone melodies became most common. Thus the chains did not simply preserve all input detail: some material was lost, but a patterned melodic vocabulary emerged.

### What constrained survival?

The study separated several causes instead of treating “ease” as one variable.

- **Vocal production:** One experiment compared voice with a slider. Slider-transmitted intervals were biased toward large intervals; voice-transmitted intervals toward small intervals. The vocal apparatus therefore changes the direction of transmission, not merely the error rate.
- **Working memory:** In Experiments 7 and 8, participants heard three-note melodies, then a random-tone distractor for five or ten seconds before singing. Experiment 9 had no distractor. Even five seconds of interference shifted the resulting melodies toward smaller intervals and simpler structures; ten seconds accelerated the fall in interval entropy. Memory is a causal bottleneck in this paradigm.
- **Cultural exposure:** Experiment 10 replicated the short-melody task in India with 120 chains and 54 participants. Indian participants' intervals averaged 3.25 semitones (95% CI 2.93–3.57), compared with 5.71 semitones (95% CI 5.55–5.86) for US participants. US participants showed peaks around perfect fourths/fifths; Indian participants showed peaks around the major second and minor third. Singing accuracy was comparable, so this is not explained simply by one group being better singers.
- **Social transmission:** Experiments 11 and 12 compared participants copying their own productions with participants copying other people's productions. In the US, individual transmission used 615 chains and 184 participants; in India, 223 chains and 73 participants. Social transmission produced faster convergence and more homogeneous structures. Individual transmission preserved greater diversity and idiosyncratic biases. Social transmission also increased differences between the US and Indian group-level attractors.

This last result is crucial. A chain's endpoint is not just a property of an isolated learner. The social topology changes which individual biases cancel and which become shared. A simple “all listeners have the same prior, therefore the chain converges to it” story is too simple for real groups.

**Limits.** These were synthesized discrete-pitch melodies, usually three notes, with fixed rhythm. The authors explicitly caution that this is not a reconstruction of historical music evolution: chains are short, linear, and socially restricted. The experiments isolate pitch and singing rather than full songs with lyrics, harmony, rhythm, and social use.

**Grade: SOLID** for the measured transmission effects; **LIKELY** for their contribution to historical cross-cultural musical structure.

## 2. Rhythms passed by drumming: Ravignani, Delgado & Kirby (2016/2017)

**Full reference:** Ravignani, A., Delgado, T., & Kirby, S. (2017; published online 19 December 2016). “Musical evolution in the lab exhibits rhythmic universals.” *Nature Human Behaviour*, 1, 0007. https://doi.org/10.1038/s41562-016-0007

Forty-eight participants (mean age about 23; 37 female) were recruited from the University of Edinburgh. Participants with formal musical training or regular instrument practice were excluded. The researchers generated 32 random drumming patterns, with random timing and hit strength. Each person reproduced all 32 on an electronic drum pad; their outputs became the next person's inputs. There were six independent chains, each with eight generations.

The patterns became more systematic and easier to imitate. The authors measured increasing mutual predictability among elements and decreasing imitation error. Repeating rhythmic riffs emerged; some riffs were reused across different patterns within a chain. Different chains developed partly different riffs, so the result was not one universal repeated rhythm.

The resulting patterns also moved toward six statistical regularities found in world music: an underlying isochronous beat; hierarchical beat strength; grouping in twos or threes; a preference for binary grouping; a small number of duration categories; and construction of riffs from those durations. The experiment is especially useful because these features were not built into the random starting patterns.

**What it did not show.** The study did not test melodies, harmony, lyrics, or the expressive meaning of songs. It shows that repeated motor reproduction can structure rhythm. Its authors explicitly call for cross-cultural replications; it should not be treated as proof that every culture's rhythm will converge on identical patterns.

**Grade: SOLID** for the emergence of rhythmic organization in this laboratory task; **LIKELY** for a contribution to musical universals.

## 3. Whistled signals: Verhoef, Kirby & de Boer (2014), and the 2021 melodic reanalysis

### Original experiment

**Full reference:** Verhoef, T., Kirby, S., & de Boer, B. (2014). “Emergence of combinatorial structure and economy through iterated learning with continuous acoustic signals.” *Journal of Phonetics*, 43, 57–68. https://doi.org/10.1016/j.wocn.2014.02.005

This paper reports the whistle experiment also described in Verhoef, Kirby, and Padden's 2011 CogSci paper and Verhoef's 2012 *Language and Cognition* article. It is one dataset, not three independent replications.

Forty university students (ages 18–32; 26 female) formed four parallel chains of ten generations. Each person learned twelve different slide-whistle signals. They heard and immediately imitated each signal, completed four learning rounds, and then reproduced the whole set from memory without hearing it again. That recalled set became the next participant's input. The initial twelve whistles were deliberately varied and did not have obvious combinatorial structure.

The authors report several kinds of change:
- Some signals were mirrored versions of other signals.
- Components from two whistles were borrowed and recombined.
- Whole whistles were repeated or doubled.
- Signals came to share building blocks while retaining distinctive parts.
- Some chains developed their own constraints on how the building blocks could be combined.

Recall error decreased significantly across generations (Page's trend test, p < .001), indicating that the sets became easier to reproduce. Similarity among signals within a set increased significantly (p < .01). The authors' interpretation was that shared subparts let participants group signals into subsets, making the set easier to remember.

The experiment explicitly prevented exact duplicate outputs, using a similarity threshold, to ensure that the twelve signals remained distinct. The authors acknowledged that this was an artificial expressivity pressure: the signals did not actually refer to different meanings, but participants had to reproduce twelve unique items.

**Why this matters:** the result is not “one easy sound wins.” The set develops internal reuse and regularity while preserving enough distinctions for twelve signals to remain separate. The system becomes more compressible *as a set* without collapsing into one repeated whistle.

### 2021 reanalysis for melodic features

**Full reference:** Verhoef, T., & Ravignani, A. (2021). “Melodic Universals Emerge or Are Sustained Through Cultural Evolution.” *Frontiers in Psychology*, 12, 668300. https://doi.org/10.3389/fpsyg.2021.668300

This is a reanalysis of the same four chains and 40 participants, not a new transmission experiment. The participants were asked to learn and recall a whistled *language*, not a musical system. The authors tested seven proposed melodic features.

Findings were mixed:
- Pitch distributions became more discrete; the average number of pitch clusters increased significantly, but the effect on non-uniformity was only marginal (p = .099).
- The number of clusters never exceeded five in this dataset.
- Contours became less complex; arch-shaped contours increased significantly, but descending contours decreased slightly rather than increasing.
- Intervals were already mostly small; their mean size increased slightly rather than shrinking across generations.
- Building-block entropy fell significantly (p < .001), indicating greater reuse/compressibility.
- Associative chunk strength for bigrams and trigrams increased significantly (p = .007), indicating more recurring sequences of components.
- The short-phrase prediction could not be tested strongly because all starting whistles were already under nine seconds.

This is an important correction to overgeneralized claims about musical universals: the data support increasing reuse and some contour structure, but not every hypothesized feature moves in the predicted direction. The authors also note that all participants had some exposure to Western music and that the initial whistle set was designed for a language experiment, not to lack musical features.

**Grade: SOLID** for the original artificial-signal transmission and increased recall fidelity; **LIKELY** for emergent melodic-like organization; **CONTESTED** for treating the observed properties as general melodic universals.

## 4. Artificial melodic systems and emotional meanings: Lumaca & Baggio (2017)

**Full reference:** Lumaca, M., & Baggio, G. (2017). “Cultural Transmission and Evolution of Melodic Structures in Multi-generational Signaling Games.” *Artificial Life*, 23(3), 406–423. https://doi.org/10.1162/ARTL_a_00238

The experiment used five-tone isochronous melodic sequences as signals, paired with basic and compound emotions as meanings. In each two-person signaling game, a sender used a melody to communicate an emotion to a receiver, who selected the intended emotion. The receiver in one game became the sender in the next, producing diffusion chains of eight generations. This is a hybrid of horizontal coordination within a pair and vertical transmission across generations. The 2018 review confirms the two-person, eight-generation design. I could verify the study's stimulus and design from the accessible abstract and review, but not the exact total participant count from an accessible primary full text; I therefore do not supply one.

The authors report increasing regularities consistent with pitch proximity, symmetry, and good continuation. Signals within the same set became more similar. However, compositionality did not increase significantly. The result is not that the melody code became a miniature language with a systematic mapping between subparts and emotional features. Rather, some Gestalt-like regularities and within-set compression accumulated while the intended emotion distinctions remained in play.

There was a methodological dispute. Ravignani and Verhoef (2018) argued that fixed-length, fixed-duration signals already endowed with meanings make the task unlike ordinary music and constrain what universals can be tested. Lumaca and Baggio replied that a signaling-game paradigm can model how affective meanings and melodic structure are transmitted, and that the lack of compositionality is itself informative. This is a genuine scope debate, not a reason to discard the data.

**Grade: LIKELY** for the reported structural changes in this artificial emotion-signaling task; **THIN** as a model of ordinary song transmission.

## 5. Iterated rhythm reproduction and cultural priors: Jacoby & McDermott (2017)

**Full reference:** Jacoby, N., & McDermott, J. H. (2017). “Integer Ratio Priors on Musical Rhythm Revealed Cross-culturally by Iterated Reproduction.” *Current Biology*, 27(3), 359–370. https://doi.org/10.1016/j.cub.2016.12.031

This study needs to be classified carefully. Its main purpose was to estimate the distribution of rhythm priors within listener groups, not to track the historical evolution of whole songs.

In the main US experiment, 26 participants (13 musicians and 13 non-musicians) heard randomly generated three-interval click patterns repeated ten times and tapped along. The averaged tapping pattern was substituted as the next input, and the procedure was iterated five times. The final distribution concentrated around simple integer-ratio rhythms. Copying error improved across iterations and nearly converged by the fifth. Controls showed similar distributions for tapping and vocalizing, and for synchronized tapping and reproduction from memory.

A separate cross-cultural experiment tested 15 Tsimane' participants from two Bolivian villages, producing 121 trials. Their rhythm prior differed from the US distribution, although both groups showed peaks around some integer ratios. The authors conclude that experience substantially modulates rhythm priors; the data do not rule out biological constraints.

Experiment 4 also compared within-person and across-person iterative reproduction. Across-person chains involved five sets of 100 chains, completed by 38 participants; this was a methodological control for dependencies between successive iterations, not a naturalistic chain of complete songs.

**What this adds:** the end state of repeated reproduction can reveal prior biases, and those biases are not identical across cultures. But this is evidence about simple rhythmic timing, not about a full melody or song's cultural evolution.

**Grade: SOLID** for the measured rhythm-prior differences and the validation controls; **THIN** as evidence that entire songs converge to the same priors.

## 6. Does structure require both learnability and expressivity?

### Kirby, Tamariz, Cornish & Smith (2015)

**Full reference:** Kirby, S., Tamariz, M., Cornish, H., & Smith, K. (2015). “Compression and communication in the cultural evolution of linguistic structure.” *Cognition*, 141, 87–102. https://doi.org/10.1016/j.cognition.2015.03.016

The study combines a formal model and a human experiment. In the experiment, 60 students learned and used miniature languages in which letter strings were paired with twelve abstract meanings varying in shape and fill texture. Four transmission chains and six closed groups each ran for six generations. Each generation used pairs of participants: they learned the same signal-meaning system, then communicated with one another. In chains, a new naïve pair entered each generation; in closed groups, the same pair remained.

The results support a three-way distinction:
1. Learning/transmission pressure alone tends toward degenerate systems: highly compressible but ambiguous.
2. Communication/expressivity pressure alone tends toward holistic systems: distinguishable but not systemically structured.
3. When naïve learning and communication both operate, structured/compositional systems emerge.

This is a clear demonstration of the proposed mechanism in a language-like task. It does not show that ordinary music requires the same two pressures, nor that the same variables can be carried over unchanged.

### Does music test the same mechanism?

Partly, but not cleanly.

- **Verhoef's whistles:** participants had to preserve twelve distinct items. The experimenters explicitly prevented duplicates. This is a pressure to remain distinguishable, but it is an imposed task constraint, not spontaneous communication of meanings.
- **Lumaca & Baggio:** melodies were linked to emotional meanings and had to communicate among senders and receivers. This is closer to a real expressivity pressure, though the code is an artificial five-signal set and the task is constrained.
- **Anglada-Tort et al.:** participants reproduced melody targets, but there was no communicative meaning to preserve. The task measures oral fidelity and production, not a distinct expressivity pressure.

Therefore the strong claim “music's structure arises from the same compression–expressivity trade-off demonstrated for language” is **THIN**. There is suggestive convergence across experiments, but no decisive musical experiment that independently varies learnability pressure and communicative distinctiveness while holding the musical material and social arrangement constant.

## 7. Does the end state reflect the learners' prior?

### Griffiths & Kalish (2007)

**Full reference:** Griffiths, T. L., & Kalish, M. L. (2007). “Language evolution by iterated learning with Bayesian agents.” *Cognitive Science*, 31(3), 441–480. https://doi.org/10.1080/15326900701326576

This is a formal result, not a music experiment. Learners are modeled as Bayesian agents who infer a hypothesis from the data they receive, combining likelihood with a prior. If each learner samples from the posterior, the stationary distribution of the chain is determined by the learners' prior. If learners instead choose the maximum-posterior hypothesis, the amount of data transmitted also matters; convergence is not simply to the prior.

The distinction is important. “Culture reveals the learner's prior” is not an unconditional theorem for any chain. It depends on the learning rule and the information passed between generations.

### Is this confirmed in music?

There is direct evidence that culturally learned expectations shape musical reproduction, but not a complete confirmation of the Griffiths–Kalish theorem in music.

- Jacoby and McDermott found different rhythm-prior distributions in US and Tsimane' listeners. This supports culturally modulated prior expectations in rhythm.
- Anglada-Tort et al. found different melodic interval attractors in US and Indian groups, and showed that social transmission amplifies shared group biases. This is strong evidence that group exposure and shared production/perception biases shape outcomes.
- The Anglada-Tort study also found that within-person chains remained more diverse, while social chains converged faster. This is a warning against assuming one identical prior shared by all learners.
- The 2021 whistle reanalysis explicitly acknowledges that the participants' Western musical exposure may have shaped their reproductions.

The best current statement is: **musical transmission is filtered by learned and shared expectations, alongside vocal, motor, and memory constraints.** The claim that the chain's final distribution equals a population prior in the strict Bayesian sense remains untested for melodies.

**Grade: LIKELY** that cultural priors help shape musical transmission; **THIN** that the exact Griffiths–Kalish convergence result has been experimentally demonstrated for music.

## 8. What the studies actually mean by “recall,” and what they do not compare

The maintainer specifically asked for recalled material marked against re-read material. The distinction is important, and the papers do not all contain a read/re-read control.

- **Verhoef whistle chains:** each participant first heard and imitated each whistle during four learning rounds, then reproduced all twelve from memory. The next generation received the recalled output. The authors compared input and output using an acoustic distance measure and found falling recall error. There was no matched condition in which participants could simply re-listen or re-read the signal set at recall.
- **Anglada-Tort singing chains:** participants heard each synthesized melody and sang it back. Memory interference was experimentally manipulated by inserting five or ten seconds of auditory distraction before the response. There was no re-hearing condition matched to delayed recall. The results show memory interference changes what is transmitted, not that a particular tune survives better than it would after a fresh replay.
- **Ravignani drumming chains:** participants imitated patterns and their output was passed onward; the study did not compare memory recall with a replay condition.
- **Jacoby and McDermott:** the central rhythm-prior procedure used synchronized tapping to repeated clicks. A separate control showed similar results when participants reproduced rhythms from memory. This validates the prior-estimation method, but it is not a recall-versus-re-reading experiment on melodies.
- **Lumaca and Baggio:** the sender–receiver game involved repeated learning and use of signal–meaning mappings. The receiver's later use as sender transmits the learned code, but this is not a clean replay-versus-recall contrast.

Thus the literature demonstrates what imperfect reproduction does to signals, but it does not yet provide a unified, controlled estimate of the extra survival benefit of re-exposure over memory-based recall for complete musical phrases.

## 9. Synthesis: what survives, and why it does not become a dull loop

Across these studies, “survival” has at least four separable dimensions:

1. **Acoustic/motor survivability:** signals that are easier to produce survive more often. Large vocal intervals are disadvantaged in singing, but this need not apply to non-vocal instruments.
2. **Memory survivability:** patterns that can be retained across the task's delay and interference are more faithfully reproduced. Memory interference changes the melodic distribution, not merely the overall accuracy.
3. **Structural reuse:** recurring elements, riffs, contours, and rhythmic groupings become more common. The signal set can become easier to encode by reusing parts while preserving distinct identities.
4. **Population and cultural survivability:** shared biases can be amplified by social transmission, while individual chains preserve idiosyncratic patterns. Different cultural groups can converge internally toward different melodic attractors.

The evidence therefore rejects the crude model “the easiest signal wins, so everything collapses into one loop.” In the experiments that preserve multiple identities, reuse and compression coexist with a requirement to keep signals distinct. Where that requirement is absent or weak, transmission can move toward degeneracy; where it is present, structured reuse is possible. But the language evidence shows that the exact balance matters, and the music evidence has not yet isolated the same causal balance.

For MEL, the practical consequence is modest but important: do not treat survival probability as the same thing as musical quality. A feature can survive because it is easy to sing, easy to remember, or familiar in a culture. None of those facts proves it makes a song moving, meaningful, or worth hearing again. A theory of musical quality must explain how structure is preserved without reducing every successful song to the same easiest pattern.

## 10. Full references and access notes

1. Anglada-Tort, M., Harrison, P. M. C., Lee, H., & Jacoby, N. (2023). “Large-scale iterated singing experiments reveal oral transmission mechanisms underlying music evolution.” *Current Biology*, 33(8), 1472–1486.e12. DOI: https://doi.org/10.1016/j.cub.2023.02.070. Full open article and supplementary methods read.
2. Ravignani, A., Delgado, T., & Kirby, S. (2017; online 2016). “Musical evolution in the lab exhibits rhythmic universals.” *Nature Human Behaviour*, 1, 0007. DOI: https://doi.org/10.1038/s41562-016-0007. Full open article read.
3. Verhoef, T., Kirby, S., & de Boer, B. (2014). “Emergence of combinatorial structure and economy through iterated learning with continuous acoustic signals.” *Journal of Phonetics*, 43, 57–68. DOI: https://doi.org/10.1016/j.wocn.2014.02.005. Full accessible conference version and 2021 full reanalysis read; journal full text was not openly accessible.
4. Verhoef, T. (2012). “The origins of duality of patterning in artificial whistled languages.” *Language and Cognition*, 4, 357–380. DOI: https://doi.org/10.1515/langcog-2012-0019. Same experiment as Verhoef et al. (2014), not an independent replication.
5. Verhoef, T., & Ravignani, A. (2021). “Melodic Universals Emerge or Are Sustained Through Cultural Evolution.” *Frontiers in Psychology*, 12, 668300. DOI: https://doi.org/10.3389/fpsyg.2021.668300. Full open reanalysis read.
6. Lumaca, M., & Baggio, G. (2017). “Cultural Transmission and Evolution of Melodic Structures in Multi-generational Signaling Games.” *Artificial Life*, 23(3), 406–423. DOI: https://doi.org/10.1162/ARTL_a_00238. Abstract and design independently checked against the full 2018 review; exact sample count not verified in accessible primary text.
7. Ravignani, A., & Verhoef, T. (2018). “Which Melodic Universals Emerge from Repeated Signaling Games? A Note on Lumaca and Baggio (2017).” *Artificial Life*, 24(2), 149–153. DOI: https://doi.org/10.1162/artl_a_00259. Full PubMed abstract read.
8. Lumaca, M., Ravignani, A., & Baggio, G. (2018). “Music Evolution in the Laboratory: Cultural Transmission Meets Neurophysiology.” *Frontiers in Neuroscience*, 12, 246. DOI: https://doi.org/10.3389/fnins.2018.00246. Full open review read.
9. Jacoby, N., & McDermott, J. H. (2017). “Integer Ratio Priors on Musical Rhythm Revealed Cross-culturally by Iterated Reproduction.” *Current Biology*, 27(3), 359–370. DOI: https://doi.org/10.1016/j.cub.2016.12.031. Full open article and supplement read.
10. Kirby, S., Tamariz, M., Cornish, H., & Smith, K. (2015). “Compression and communication in the cultural evolution of linguistic structure.” *Cognition*, 141, 87–102. DOI: https://doi.org/10.1016/j.cognition.2015.03.016. Full open article read.
11. Griffiths, T. L., & Kalish, M. L. (2007). “Language evolution by iterated learning with Bayesian agents.” *Cognitive Science*, 31(3), 441–480. DOI: https://doi.org/10.1080/15326900701326576. Full open article read.
