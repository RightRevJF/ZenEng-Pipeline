# WEEKLY_FIRST_PRINCIPLES_SYNTHESIS_2026-12-28.md

28 December 2026 — weekly synthesis and next research pass

## Purpose and status

This page carries the 28 December weekly synthesis into the repository and sharpens it against the current one-listener problem. It is not a claim that MEL has solved musical quality. It separates findings from assumptions, records what was actually inspected, and proposes tests that can distinguish competing explanations.

The governing objective remains: one mathematically coherent listener, one recursively updated internal state, one declared information unit, one memory constraint, and quantities defined as readings of that state. A list of variables that share bits is not yet one system.

## Executive verdict

Three conclusions deserve to survive hostile review:

1. Musical expectations are not one homogeneous prediction. Long-term tonal/schematic expectations and short-term learned contour expectations can interact non-additively when they bear on the same note.
2. Prediction error can modulate later memory, including confidence for material encoded before the critical musical event. This is not evidence that prediction error is pleasure, tension, resolution, or musical quality.
3. Rhythmic complexity cannot safely be represented by syncopation alone. Layer configuration and instrument role alter the relationship between syncopation and pleasurable urge to move.

The synthesis therefore supports a **single state with multiple predictive consequences**, not necessarily multiple independent listener stores. The research challenge is to represent interacting predictive sources inside one update rule without turning them into a bag of separately charged variables.

A fourth issue remains open: reference context can change judgments of predictability and liking for an unchanged melody. That result, from Albury, Bianco, Gold and Penhune (2023), should remain a cross-cutting experimental control. It does not yet tell us whether the mechanism is contrast, recalibration, demand, or another judgment-level process.

## 1. Ishida & Nittono (2024): schematic and dynamic expectations

**Exact citation:** Ishida, K., & Nittono, H. (2024). Relationship between schematic and dynamic expectations of melodic patterns in music perception. *International Journal of Psychophysiology, 196*, 112292. https://doi.org/10.1016/j.ijpsycho.2023.112292

**Reading status:** Full author-accepted manuscript inspected, including methods, results, discussion, references, tables and figures as text. Data and materials are identified at https://osf.io/um42f/. The manuscript is 27 numbered pages.

### Design and result

The authors distinguish:
- schematic expectation from long-term tonal knowledge;
- dynamic expectation from short-term statistical learning of melodic-contour transitions.

They created short piano melodies from two phrases plus a final note, transposed them into all 12 major keys, and manipulated (a) syntactic regularity and (b) whether the final note was a high- or low-probability continuation of the learned contour. The final note was equally likely to be syntactically regular or irregular overall, while contour transitions were 90/10. Participants performed a timbre-change cover task. Forty were recruited; 37 were analyzed. The study was preregistered.

Both manipulations produced ERP effects in overlapping latency ranges. The double deviant produced a larger response than the sum of the two single-deviant responses: interaction F(1,36)=9.76, p=.004, partial eta squared=.213; double-deviant amplitude exceeded the sum of single-deviant amplitudes, t(36)=3.13, p=.004.

### What it supports

There is evidence that long-term tonal regularities and short-term learned contour regularities both influence early auditory responses, and that their combined violation is not a simple additive combination under this design.

This is a direct warning against treating every expectation as one scalar surprisal term with a fixed linear conversion to response.

### What it does not support

The paper does not establish a complete predictive hierarchy. The authors explicitly give at least two explanations for the interaction:
- antagonism: when one expectation is met, it may damp the error response to the other;
- increased salience of a double deviant.

They also acknowledge that prior musical knowledge can affect statistical learning and that further evidence is needed to establish hierarchical predictive mechanisms.

The stimuli are deliberately narrow: brief, monophonic piano phrases and final-note manipulations, with tonal context in major keys. This is not evidence about section-level form, whole-song expectation, groove, timbral orchestration, or preference. Participants were recruited in Japan, and the design does not establish cross-cultural invariance.

### MEL verdict

**Moderate-to-strong evidence for interacting expectation sources at note level; weak evidence for the proposed neural hierarchy; no direct evidence about pleasure or musical greatness.**

A one-state model can accommodate this if its prediction is conditioned on a recursively updated representation that preserves relevant long-term and local distinctions. It does not require two independent stores. The decisive question is whether a single state update can reproduce the interaction without adding an uncharged second queue.

## 2. Benes et al. (2026): expectation violation and declarative memory

**Exact citation:** Benes, N., Panitz, D. Y., Gabay, S., & Mendelsohn, A. (2026). Musical expectations modulate declarative memory formation. *Psychonomic Bulletin & Review, 33*, article 245. https://doi.org/10.3758/s13423-026-03020-4

**Reading status:** Full open-access article inspected, including methods, results, discussion, references and supplementary-material listing. Article is a brief report; supplement is listed as a DOCX. The article is available at https://pmc.ncbi.nlm.nih.gov/articles/PMC13601126/ and https://doi.org/10.3758/s13423-026-03020-4.

### Design and result

Participants heard Bach chorale phrases with instrument identity serving as a probabilistic cue to consonant or dissonant endings. The cue-outcome association was learned over trials. Neutral visual images appeared before and after the critical musical event, and recognition memory was tested 24 hours later. The study used five core chorale phrases, each in consonant/dissonant versions and two timbres. The full paper reports 60 participants and a non-preregistered design.

Unsigned trial-wise prediction error predicted later recognition and confidence. The relationship between prediction error and confidence was stronger for images presented during the anticipatory period before the musical transition. The accuracy effect did not reliably differ by temporal period.

### What it supports

Expectation-related variables can modulate memory encoding, and the temporal position of the encoded material matters. This makes it plausible that anticipatory context changes the processing of events before the predicted outcome arrives.

### What it does not support

It does not establish that anticipation itself is pleasurable, that prediction error is tension, or that a larger prediction error produces a better musical experience. The authors acknowledge that prediction error and contextual/event-boundary change were not independently manipulated. Event segmentation and salience are competing explanations.

The stimulus base is Bach chorales and Western tonal harmony; the visual recognition task is not a direct measure of musical memory, preference, or composition quality. The design's lack of preregistration should be considered when interpreting the analysis.

### MEL verdict

**Promising evidence that predictive context affects later memory; not evidence for a musical reward function or an aesthetic score.**

MEL should retain memory encoding as a possible consequence of prediction, but must not add it to tension or pleasure under one generic "effect" variable.

## 3. Seeberg et al. (2025): rhythmic layers change the syncopation–PLUMM relation

**Exact citation:** Seeberg, A. B., Matthews, T. E., Højlund, A., Vuust, P., & Petersen, B. (2025). Beyond syncopation: The number of rhythmic layers shapes the pleasurable urge to move to music. *Cognition, 262*, 106178. https://doi.org/10.1016/j.cognition.2025.106178

**Reading status:** The publisher's full article HTML was accessible through the introduction and abstract during this pass, but later article sections and the full downloadable PDF/supplement were not retrievable through the available route. The result is therefore **not** represented as a complete full-text audit. The data and analysis code are linked by the article to https://osf.io/ce4f9/ and https://github.com/alberteseeberg/Beyond_syncopation.

### Design and result reported by the article

Two online studies (N=108 and N=46) used 12 rhythms in four layer configurations. Study 1 varied snare-only, snare+hi-hat, snare+bass drum, and the full three-layer rhythm. Study 2 replaced the sparse snare-only condition with bass-drum-only. Participants rated pleasurable urge to move and pleasure. The relationship between syncopation and ratings depended on layer configuration; the single-layer condition was nearly flat in Study 1, while the fuller combinations showed more pronounced inverted-U patterns.

### What it supports

Syncopation is not a sufficient standalone measure of rhythmic complexity or groove. The role of a syncopation depends on the other rhythmic layers and their instrumentation. Low-frequency/tactile contributions may also matter.

### Important limitations and open questions

The stimuli are drum patterns in a Western popular-music frame. The introduction explicitly acknowledges that metrical priors are drawn from Western music and that listeners enculturated in other traditions may have different internal models. The paper argues that underlying learning and prediction processes may nevertheless be universal; that is a hypothesis, not a demonstrated cross-cultural result here.

The two online samples are modest, especially Study 2. The reported outcomes are self-rated urge and pleasure, not measured movement kinematics. Layer count, instrument role, spectral range, loudness, and tactile energy can covary; a clean claim about "number of layers" requires careful control of these acoustic and functional differences.

### MEL verdict

**Evidence that rhythmic-layer configuration moderates the syncopation–PLUMM relationship; mechanism and cultural generality remain open.** Do not treat syncopation as a universal scalar of rhythmic complexity.

## 4. Albury et al. (2023): reference context changes judgments

**Exact citation:** Albury, A. W., Bianco, R., Gold, B. P., & Penhune, V. B. (2023). Context changes judgments of liking and predictability for melodies. *Frontiers in Psychology, 14*, 1175682. https://doi.org/10.3389/fpsyg.2023.1175682

**Reading status:** Full open-access article was read in the preceding weekly pass. It should remain in the current synthesis as a critical control, not be mistaken for new evidence this pass.

The same melodies received different liking and subjective-predictability judgments depending on the comparison set in which they were heard. The paper also reported that subjective predictability related to liking differently from IDyOM-derived information content. The result supports context-sensitive evaluation, but does not isolate whether the cause is contrast, recalibration, familiarity, or demand effects.

**MEL consequence:** Include reference context as a randomized between- or within-participant factor when testing liking and subjective predictability. Do not automatically add it to the note-derived listener state: it may be a judgment baseline rather than a property of the musical sequence.

## 5. Cross-paper synthesis: what is and is not one system?

The findings do not require MEL to create independent stores for every psychological label. They require the model to distinguish:
- information available from the recent sequence;
- learned long-term regularities;
- current event-specific expectations;
- the actual sensory event and its prediction error;
- subsequent memory updating;
- affective outcomes;
- evaluative reference context.

A candidate one-state architecture must make clear which of these are encoded in the listener state and which are measured consequences or experimental conditions.

**Proposed distinction:**
- State variables are retained only if they alter future predictions or future state transitions.
- Outcome variables (tension, pleasure, confidence, urge to move) are not added to the state merely because they correlate with prediction error.
- Reference context is initially treated as an experimental condition. It becomes part of the listener state only if evidence shows it changes subsequent predictions, not merely rating scale use.

This guards against turning MEL into a bag of features.

## 6. Revisions to MEL grammar and hypotheses

### Retain, with sharper definitions

1. **Predictive state:** the only internal state of the listener; updated recursively from prior state and the incoming event.
2. **Expectation:** a conditional distribution over possible future musical events or structures.
3. **Prediction error:** a comparison between the event observed and the distribution predicted before it arrived. Preserve signed and unsigned forms; do not assume either maps directly to affect.
4. **Anticipation:** a prospective state or behavior measured before the predicted event, not inferred retrospectively from surprise.
5. **Tension:** an independently measured subjective response, not defined as entropy or unresolved surprisal.
6. **Release/resolution:** an event or sequence that changes a previously established expectation or structural uncertainty. Do not equate it with pleasure.
7. **Pleasure/preference:** separate affective/evaluative outcomes.
8. **Memory:** a later consequence of listening, not automatically part of the online state.
9. **Reference context:** a controlled comparison environment until shown to change predictive state.

### New hypothesis H-MEL-EXP-02

When long-term schematic and short-term dynamic expectations predict the same event, their prediction-error effects may interact rather than add linearly.

**Falsification:** a sufficiently powered preregistered factorial replication with independent manipulation of each expectation source finds stable additive effects across relevant stimulus families, or the interaction disappears when acoustic salience and task demands are controlled.

### New hypothesis H-MEL-RHY-03

The relation between rhythmic syncopation and pleasurable urge to move is conditional on layer configuration and instrumental role, not a universal function of syncopation count alone.

**Falsification:** across controlled layer manipulations, syncopation alone predicts PLUMM with no reliable interaction and generalizes across timbre, spectral balance and listener populations.

### Caution H-MEL-MEM-01

Prediction error may alter later memory, including confidence for material presented before the critical event. This is a memory hypothesis, not a pleasure hypothesis.

**Falsification:** preregistered replications fail to find prediction-error effects after separating event boundaries, arousal, visual salience and memory encoding time.

## 7. Prioritized next steps

### Priority 1 — expose the one-state builder's actual predictive contexts

Before inventing retrieval memory, motif stores, or another expectation register, require a read-only trace from THE_ONE_STATE builder for each event:
- pre-event predictive distribution;
- retained contexts and their spans;
- state bits allocated to each distinction;
- influence of each context on the distribution;
- evictions and update transitions;
- post-event state.

Without this, an apparent "new" long-range effect may already be represented in the shared state or may be a second uncharged memory system.

### Priority 2 — test interaction inside one state

Construct a small factorial sequence set with:
- schematic tonal expectation manipulated independently;
- short-term contour transition probability manipulated independently;
- both predicting the same note in the congruent condition;
- both predicting different notes in a conflict condition;
- acoustic interval and sensory salience controlled.

The model must predict the joint condition before seeing the outcome. Compare additive, multiplicative and antagonistic response mappings. Do not infer a hierarchy merely because one interaction is significant.

### Priority 3 — rhythmic layers with acoustic controls

Build matched patterns that independently vary:
- syncopation;
- number of rhythmic layers;
- instrument role/timbre;
- low-frequency energy and loudness;
- metrical ambiguity.

Measure tapping phase accuracy and variability separately from self-reported urge to move and pleasure. Do not treat self-reported PLUMM as actual movement.

### Priority 4 — reference-context replication

Use identical target melodies following different comparison sets, randomizing order and controlling familiarity. Measure subjective predictability, model-derived information content, liking, and confidence separately. This establishes whether context affects predictive state, evaluative calibration, or both.

### Priority 5 — keep the musical-quality problem separate

None of these studies establishes a note-only criterion for greatness. A predictor that tracks expectation, a model that predicts memory, and a model that predicts groove are not yet a theory of why a whole song works. The one-state model must still pass the repository's section-order, varied-return, loop, vamp, reversal and trivial-path controls.

## 8. Source and reading ledger

- Ishida & Nittono (2024): full author-accepted manuscript, methods/results/discussion/references inspected; OSF materials identified.
- Benes et al. (2026): full open-access brief report, methods/results/discussion/references inspected; supplement listed but not independently downloaded in this pass.
- Seeberg et al. (2025): publisher full-text HTML introduction and abstract inspected; later sections and supplement not retrieved; treated as provisional rather than a complete audit.
- Albury et al. (2023): full open-access article inspected in preceding pass; carried forward as prior evidence, not newly read this week.

## Final recommendation

Keep the one-state requirement. Do not create separate stores for schematic expectation, dynamic expectation, memory, anticipation, or affect merely because experiments distinguish them. The model should preserve only those distinctions that demonstrably change future prediction or state updating; other constructs remain observable outcomes.

The most productive next step is a read-only predictive-context trace from the existing one-state builder, followed by a factorial test of schematic × dynamic expectation. This is a direct test of whether one recursively updated state can carry interacting expectations without adding a second listener.
