# Phrase segmentation without regular phrase lengths: a 2026 full-text audit

**Status:** Full article read (publisher open-access full text). This is a literature finding, not a new MEL score or a claim that phrase boundaries can be inferred from notes without listener knowledge.

## The study

Zofia Anna Hołubowska, Xiangbin Teng, and Pauline Larrouy-Maestri (2026), “Neural and Behavioral Tracking of Musical Phrases Occurs Without Temporal Regularity,” *European Journal of Neuroscience* 63(7), e70481. First published 12 April 2026. https://doi.org/10.1111/ejn.70481. **Full text read.**

The authors recruited 35 adults with low self-reported music expertise (mean Gold-MSI General Index 72.00/126; mean Musical Training subscale 21.82/49). Two participants were excluded from EEG analysis (one recording failure, one unusable signal). The behavioral analyses report degrees of freedom consistent with approximately 34–35 participants; I do not collapse the different analysis samples into one unqualified N.

Stimuli were eight long melodies (69–233 seconds; mean 144.13 seconds) assembled from Bach fugue themes. Phrase lengths ranged from 3 to 30 beats (mean 9.5). The authors built regular and irregular versions while retaining the phrase-boundary cues, plus shuffled controls that disrupted the larger-scale musical structure. The melodies were transposed to C major or C minor while preserving mode. Each theme appeared twice across stimuli within the same regularity and mode condition. Following an eight-person pilot, phrase endings were made somewhat more salient by enlarging intervals and lengthening note durations; there were no silent gaps between phrases.

Participants heard the material twice during EEG recording and later marked phrase boundaries by pressing a key. They were given an explicit definition of “phrase” for the behavioral task. They also answered questions about recognition, cues used, liking, and task difficulty; the central reported outcomes in this article are segmentation and neural tracking, not a demonstrated liking effect.

## What was found

1. **Irregular phrase lengths did not reduce behavioral detection accuracy.** There was no significant difference between regular and irregular conditions (Bonferroni-adjusted p = .444), while both exceeded the shuffled condition (both p < .0001). The stimuli's phrase lengths varied substantially, so equal phrase duration was not required for listeners to find the boundaries.

2. **Listeners' agreement was modest, not unanimous.** Overall Krippendorff's alpha was 0.08 (SD 0.04). Agreement was significantly higher in both musically structured conditions than in shuffled controls, but the small absolute value matters: participants differed considerably in how often they marked boundaries. This is evidence for a group-level structural sensitivity, not a single, perfectly shared segmentation.

3. **Local cues were not enough to explain who detected the boundaries.** In the stimuli, longer preceding-note duration and larger frequency intervals were associated with boundary locations (odds ratios 2.36 and 3.10 respectively in the boundary-occurrence model). But these local features did not significantly explain participants' detection accuracy in the later model; duration was marginal (p = .048), and the model explained only 6.7% of variance (adjusted R² = .046).

4. **EEG tracked phrase boundaries in both regular and irregular conditions.** Phrase-boundary predictors improved the neural model relative to random-onset controls. The irregular condition showed a significant boundary-related cluster around the boundary (−8 to +57 ms); the regular condition showed a comparable immediate cluster plus smaller pre- and post-boundary clusters. Neural modulation was stronger for regular than irregular phrases, even though behavioral accuracy did not differ.

5. **The authors' interpretation is explicitly structural and learned.** Participants mentioned long notes/pauses, cadential or closing harmony, and melodic changes or a phrase heard as a complete unit. The authors conclude that listeners relied on inferred harmony and perceived melodic completeness, not merely local note duration, interval jumps, or regular timing. Accuracy correlated with the Musical Training subscale (r = .456, p < .001), so “non-musician” must not be mistaken for “unenculturated” or “untrained in every relevant sense.”

## What this does—and does not—say for MEL

**It does say:** phrase segmentation is not reducible to a fixed meter of phrase lengths. A listener can follow phrase structure when boundaries occur at irregular temporal intervals. The local event at a boundary is not a sufficient explanation: listeners appear to integrate information across the phrase, including melodic and harmonic context. This is direct evidence against any form detector that simply cuts at equal time intervals, counts notes, or treats a long note / large leap as a boundary by itself.

**It does not say:** that phrase boundaries are determined by notes alone in a culture-free sense; that the listeners heard one phrase as answering another; that a detected boundary is a good or beautiful boundary; or that the detected boundaries identify verse/chorus/bridge order in songs. The stimuli were Bach-derived and major/minor-transposed, and the authors themselves invoke encultured structural knowledge. The behavioral task also supplied a phrase definition. The experiment tested segmentation, not the semantics or function of a phrase in a larger song.

**Important limitation for any “notes alone” claim:** the paper's strongest account depends on learned harmonic and melodic expectations. The least a note-only model can honestly do is make its listener assumptions explicit: a learned style prior (or a stated listener's exposure), plus a sequential representation of melodic/harmonic closure. If the project refuses all learned musical knowledge, it cannot simply cite this paper as evidence that notes intrinsically carry universally readable phrase boundaries. This is a constraint on the premise, not a reason to abandon note-derived computation: the notes can be the input while the listener's learned prior is a stated condition.

## A bounded mathematical implication (not a fitted formula)

For a candidate boundary after event t, distinguish three quantities rather than collapsing them:

- local cue vector: L_t = (duration_t, |pitch_t − pitch_{t−1}|, rest_t, register-change_t);
- sequential structural evidence: S_t = change in the listener's prefix-conditioned estimate of melodic/harmonic completion when event t arrives;
- periodic timing prior: R_t = probability of a boundary at t from the phrase-length history alone.

The study's design implies the testable comparison: does S_t improve prediction of human boundary judgments beyond L_t and R_t, and does it generalize to irregular phrase lengths? Do not claim that this article supplies an exact S_t; it does not. A candidate S_t must be specified independently, computed causally from the notes and the stated listener prior, and tested against the local-cue and periodic baselines.

A simple falsification design for MEL: take unfamiliar, style-matched melodies with boundaries independently annotated by listeners; construct regular and irregular phrase-length versions that preserve the same local boundary cues; include shuffled controls. Preregister that a genuine structural measure must predict boundary placement above L_t and R_t in both regular and irregular conditions, and must lose that advantage on shuffled controls. Report inter-listener agreement separately from accuracy against the annotations. Do not optimize on these test melodies.

## Reading status and reference

- Hołubowska, Z. A., Teng, X., & Larrouy-Maestri, P. (2026). Neural and Behavioral Tracking of Musical Phrases Occurs Without Temporal Regularity. *European Journal of Neuroscience*, 63(7), e70481. https://doi.org/10.1111/ejn.70481. **Full publisher text read.**
- Data availability statement: behavioral data, preprocessed EEG, stimuli, and preprocessing/analysis scripts are available at https://osf.io/btmxa; raw EEG is available from the corresponding author on request. No data were downloaded or added to this repository.

## Strongest doubt

This is a single study using Bach-derived material and a modest sample. Its own modest inter-listener agreement warns against treating music-theory phrase labels as a perfect perceptual ground truth. It supports a structural-segmentation problem worth modelling; it does not yet supply a universal rule of form, and it does not show that a segmentation score predicts musical quality.
