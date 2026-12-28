# MEL Experiment Designer — Research Update 005
Date: 28 Dec 2026

## Scope and new evidence

This pass prioritizes interactions among pitch/harmonic expectation, rhythm, motor anticipation, pleasure, and memory. It does not claim that a predictive model is a theory of musical quality.

### Full-text reading: Albury et al. (2026)

Alexander W. Albury, Roberta Bianco, Aaron P. Johnson & Virginia B. Penhune, “Stimulus Predictability and Liking Enhance Auditory–Motor Encoding and Memory for Melodies,” *Annals of the New York Academy of Sciences*, first published 2 June 2026, DOI 10.1111/nyas.70310.

Read the full publisher HTML article: abstract, introduction, methods, results, discussion, conclusion, ethics, conflicts, and reference list. Two supporting-information DOCX files are listed by Wiley, but the download endpoints were inaccessible in this pass; therefore the supplements were identified but not read. Article: https://nyaspubs.onlinelibrary.wiley.com/doi/10.1111/nyas.70310

Protocol: N=36 recruited; three excluded from relevant analyses, leaving N=33. Sixteen 13-note isochronous simulated-piano melodies, quarter notes at 140 bpm, 6.4 s. First nine notes were context; final four were motor-learning targets. Three groups differed in mean IDyOM information content of context notes; target-note IC was matched across groups. Listening ratings were liking and predictability; pupil dilation recorded at 1000 Hz. Participants then learned to play the final four notes over 15 trials per melody and completed recognition against 16 foils.

Findings: perceived predictability declined as IDyOM IC rose; liking showed an inverted-U-like pattern, with medium-IC melodies most liked. Pupil dilation differed by IC and liking during the target segment. More predictable melodies had lower average motor asynchrony; more liked melodies had steeper learning slopes. Predictable melodies were better recognized. Importantly, liking and predictability had partly separable effects, and the authors caution that pupil response may reflect changing processing demands as context-to-target complexity changes, not pleasure alone. There was no direct pupil-to-motor-performance link. This is not proof that pupil dilation is a pure pleasure meter.

Methods details that matter for MEL: the target notes were deliberately matched in IC across context groups; learning trials were randomized; the first trial of each five-trial block was excluded from learning-slope analysis because switching melodies caused adjustment costs; mixed models included participant and melody effects. The small sample, artificial short piano melodies, and coarse three-level IC manipulation limit generalization.

### Full-text reading: Keitel et al. (2025)

Anne Keitel et al., “Cortical and behavioral tracking of rhythm in music: Effects of pitch predictability, enjoyment, and expertise,” *Annals of the New York Academy of Sciences*, first published 18 March 2025, DOI 10.1111/nyas.15315.

Read full publisher HTML: introduction, participants, stimulus construction, procedures, preprocessing, IDyOM modelling, mutual-information analysis, results, discussion, data statement, and references. Wiley lists a 402 KB supporting DOCX; its download endpoint was inaccessible, so supplement-specific analyses were not independently read. Preregistration: https://osf.io/qctpj/ ; data and stimuli: https://osf.io/3gf6k/ ; article: https://nyaspubs.onlinelibrary.wiley.com/doi/10.1111/nyas.15315

The main EEG study included 20 participants (planned 24; authors' power calculation based on a prior d=.64 yielded N=21). A further behavioral replication included 52 participants, with 49 analyzed after excluding three who tapped the wrong subdivision. The tonal excerpt was a Mozart Andante; the comparison was made by randomly shifting pitches 1–9 semitones while retaining timing, timbre and velocity. The authors correctly note this is better described as a nonmelodic/atonalized control than as composed atonal music. Dominant beat was 92 bpm. EEG used 32 electrodes, 512 Hz. IDyOM used 953 Essen folk melodies for long-term statistics plus a short-term component; the polyphonic excerpt was reduced to melody plus bass because the model accepted monophonic input. Participants tapped the beat on 18 two-bar trials per condition in the main study; replication used 10 four-bar trials per condition. Tapping variability was median absolute deviation of inter-tap intervals.

Findings: tapping was more consistent for tonal than pitch-scrambled music. Cortical envelope tracking was stronger for the atonalized condition, interpreted cautiously as possibly reflecting greater attention to violated pitch expectations. Enjoyment was higher for tonal music. A methodological failure prevented analysis of preregistered tap-to-beat synchronization accuracy because trigger latency was unavailable; variability is not identical to phase accuracy. This is an unusually useful demonstration that pitch organization can affect temporal tracking even when the event timing is held constant, but the manipulation also destroys melodic and harmonic coherence and is therefore broader than a clean single-variable manipulation.

### New multi-timescale context result: Cassano-Coleman, Izen & Piazza (2026)

“Listeners Systematically Integrate Hierarchical Tonal Context, Regardless of Musical Training,” *Psychological Science*, 37(1), January 2026, DOI 10.1177/09567976251400331. Public APS page gives the abstract but full article is gated; this is abstract-level evidence only. https://www.psychologicalscience.org/journals/psychological-science/09567976251400331/

Across four experiments, naturalistic music was scrambled at multiple timescales. Memory (n=108) and prediction (n=108) improved with more intact context for musicians and nonmusicians; event boundaries reflected tonal context and nested phrase structure; musicians were more sensitive to longer hyperphrase structure. This is directly relevant to MEL's line/section problem, but no detailed method or supplement claims are made here because the full paper was not available.

A further 2025 Oxford book chapter by Marcus Pearce, “Beyond Pitch Expectation: Rhythm and Harmony,” extends IDyOM to temporal expectation, harmony, and Bayesian inference of meter and tonality. The publisher page is abstract-only and access-gated: https://doi.org/10.1093/oso/9780198848004.003.0004 . It is a priority for a later full-text pass, not treated as fully read.

## Main design decision

Do not repeat the previous experiment's broad “tonal versus atonal” comparison as the next confirmatory MEL experiment. That manipulation confounds tonal hierarchy, melodic coherence, sensory roughness and attention. Instead build a factorial design in which the temporal pattern is identical across pitch conditions and the pitch pattern is identical across temporal conditions.

## Proposed experiment MEL-001N: Does pitch predictability change rhythmic anticipation?

### Question
When the temporal events and their acoustic envelopes are held constant, does coherent tonal/harmonic context improve beat prediction, and does it interact with rhythmic predictability?

### Design
Within-subject 2 × 2:
- Pitch context: coherent tonal/harmonic versus locally pitch-scrambled control.
- Rhythmic context: high versus low temporal predictability.

Use newly composed 8–12 s polyphonic excerpts, not a single classical excerpt. Use 24–32 stimulus families. For every family create four versions. Keep note-onset times, note durations, instrument, velocity, loudness and overall envelope matched across the two pitch versions. For the rhythm manipulation, keep the same event count and approximate IOI distribution while changing conditional predictability; avoid making one condition simply denser or louder. Use matched rhythmic sequences and counterbalanced pitch mappings so no specific pitch set is always the coherent condition.

A useful control is to retain the same beat grid and note-onset histogram while varying whether events are predictable from recent timing context. This is not a trivial manipulation: exact matching of event count, IOI histogram, syncopation and conditional entropy may be mathematically incompatible for some small sequences. The generator must log which statistics are exactly matched and which are only balanced across families. Do not claim “rhythm held constant” if the onset sequence changes.

### Trial procedure
1. Four-beat visual or auditory-free beat cue, then excerpt begins; no click track during music.
2. Listener taps the perceived beat with a low-latency instrumented key or MIDI pad.
3. After excerpt, collect enjoyment, perceived beat clarity, pitch coherence, and perceived rhythmic predictability (separate scales).
4. On a subset only, use a probe-tone or continuation choice to estimate pitch expectation. Avoid asking tension and liking on every trial.
5. Separate block: continuous tension trace on selected excerpts, followed by release and satisfaction ratings after a designated cadence/resolution.

### Primary outcome
Robust tapping variability (MAD of inter-tap intervals) by pitch-context × rhythm-context condition. If reliable trigger latency is available, add signed phase error and circular concentration as co-primary or preregistered secondary outcomes. Do not call tapping variability “synchronization accuracy.”

### Hypotheses
H1: High temporal predictability reduces tapping variability.
H2: Coherent tonal context reduces tapping variability relative to pitch-scrambled control, even when onset timing is unchanged.
H3: Pitch-context effect is larger when temporal prediction is difficult (or, competing alternative, coherent pitch context helps most when the rhythm is already predictable). The interaction is genuinely open and should be directional only if justified by a pilot or a formal theory.
H4: Enjoyment and beat clarity are not interchangeable; their relationship with tapping may differ.
H5: Tension and release ratings may depend on the interaction of pitch/harmonic expectation and temporal expectation, but these are secondary exploratory outcomes in the first study.

### Confounds and validation
- Pitch scrambling may alter roughness, melodic contour, register, voice-leading and harmonicity. Measure sensory dissonance, spectral roughness, pitch range, interval distribution and melodic contour; create a second control using within-key note permutations or a constrained non-tonal mapping.
- Ensure rhythmic predictability is validated separately by cloze-like timing prediction or continuation judgement, not just computed entropy.
- Validate beat salience independently using beat-strength measures and a listener beat-induction task.
- Test sound level, envelope and duration matching programmatically.
- Use multiple instrument timbres only after the pitch × rhythm effect is established; timbre can change onset salience and beat tracking.

### Sample size
Do not inherit N=20 or N=49 from Keitel et al. The first is an EEG study under a different contrast; the second is a behavioral replication of a large within-person manipulation. Conduct a feasibility pilot with approximately 24–30 listeners and 24–32 stimulus families, then fit the intended mixed model and simulate the planned confirmatory design. Candidate confirmatory range 60–100 listeners is a planning range, not a power claim. Choose final N from simulation targeting the smallest meaningful within-person interaction, incorporating participant and stimulus variance, trial loss, and random slopes. If the interaction is too imprecise, power the main effects separately and declare interaction estimation exploratory.

### Analysis
For tapping variability use log(MAD) or a robust model after checking residuals. Fixed effects: pitch context, rhythmic predictability, interaction, order, expertise, and validated beat strength. Random intercepts for participant and stimulus family; random slopes for within-participant manipulations where supported. Analyze phase error separately only when hardware latency is measured. For tension traces, use a preregistered time-aligned functional or mixed model, not pointwise fishing. Use hierarchical correction or a declared primary/secondary outcome family.

### Simulated test cases (synthetic, not empirical)
Before recruitment, create at least five synthetic data-generating cases:
1. Rhythm main effect only.
2. Pitch main effect only.
3. Additive pitch and rhythm effects.
4. True pitch × rhythm interaction.
5. No latent perceptual effect, but pitch scrambling increases roughness and roughness drives tapping variability.
6. Participant-specific beat strategies produce apparent group interaction unless random slopes are included.

Run the full planned analysis on each synthetic dataset. Check false-positive rate under null, interval coverage, power over a range of effects, and whether the model recovers the known generating mechanism. No synthetic output should be presented as participant evidence.

## Implications for the wider MEL program

This experiment covers anticipation and rhythm, with melody and harmony as the manipulated context; it creates a controlled bridge to tension/release and later timbre work. It does not settle the section-level question. The 2026 hierarchical-context study suggests a separate MEL-001P: manipulate intact phrase/hyperphrase context while preserving local note and beat statistics, then test prediction, memory and event segmentation. That should be designed only after the full Cassano-Coleman et al. article and supplements are obtained.

The Albury study also suggests a separate motor-anticipation branch: compare passive listening, beat tapping, and learned continuation. Do not collapse pupil dilation, liking, motor learning and recognition into one latent “engagement” score without testing the measurement model.

## Literature advocate / skeptic

**Advocate:** Keitel et al. show that tonal organization can change tapping performance while the timing pattern is held fixed, and cortical tracking responds to pitch surprisal. Albury et al. show that predictability and liking can separately relate to auditory encoding, motor learning and recognition. These findings justify a cross-domain experiment rather than isolated pitch and rhythm tests.

**Skeptic:** Keitel's tonal-versus-pitch-scrambled comparison is an intentionally harsh control, not a natural comparison between two compositional styles; tapping variability is not exact synchronization; the main EEG sample was small; and the authors could not analyze preregistered phase accuracy. Albury's sample was small and its three IC groups may also differ in unmeasured melodic features. Neither study establishes that more predictable music is better, more beautiful or more emotionally effective. A model that predicts tapping or pupil size has not thereby explained musical greatness.

**Decision:** MEL should test cross-domain interactions but keep perceptual expectation, motor timing, arousal, pleasure, tension, memory and aesthetic judgement as distinct outcomes until evidence justifies combining them.

## Reading status and next steps
- Albury et al. (2026): full main article read; two supplements identified but inaccessible in this pass.
- Keitel et al. (2025): full main article read; supplement identified but inaccessible in this pass; OSF data/stimuli and preregistration located.
- Cassano-Coleman et al. (2026): abstract only; full paper gated.
- Pearce (2025) chapter: abstract only; book chapter access gated.

Next: obtain/read Keitel and Albury supplements; inspect OSF materials; deep-read the 2026 hierarchical tonal-context full paper if accessible; build the stimulus generator and validation battery for MEL-001N; preregister only after the manipulations pass validation.
