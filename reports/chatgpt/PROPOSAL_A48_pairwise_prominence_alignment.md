# A48 formal proposal: compare prominence relations, not downbeat rules

## Purpose

The human-evidence audit supports a narrow English intelligibility effect but does not justify a universal stress-to-downbeat rule. The parallel A48 theory review already proposes a multi-dimensional representation. This note makes one part of that representation operational and supplies a hand-worked discriminator.

## 1. The modelling choice

Do not reduce either side to one binary label.

For a phrase with syllables i=1,...,n, obtain separate linguistic prominence sequences from the intended utterance:

- L^(lex): lexical stress within words;
- L^(phrase): phrase/nuclear prominence;
- L^(focus): intended contrastive or information focus;
- L^(tone): lexical tone or other language-specific prosodic category, where applicable.

These are different annotations. A word's semantic importance is not a substitute for its spoken prominence.

From the score/performance, derive separate musical prominence sequences:

- M^(beat): hierarchical metrical strength;
- M^(dur): note duration / onset timing;
- M^(pitch): pitch accent / local melodic peak;
- M^(dyn): dynamic or articulatory accent;
- M^(harm): harmonic or accompaniment accent.

The mapping is not assumed to be one-to-one. For example, a language may use duration more strongly than pitch to realize prominence; a melody may mark a syllable by duration without a high note.

## 2. A scale-free alignment diagnostic

For one linguistic cue L and one musical cue M, define pairwise rank concordance:

```
A(L,M) =
  [number of concordant syllable pairs
   − number of discordant syllable pairs]
  / [number of pairs untied in both L and M].
```

For every pair i<j:
- concordant if (L_i−L_j)(M_i−M_j)>0;
- discordant if (L_i−L_j)(M_i−M_j)<0;
- omit the pair if either side ties.

A is between −1 and +1. It asks whether the more prominent syllables on the linguistic side are also the more prominent syllables on the musical side. It is invariant under any monotone rescaling of either prominence scale, so it does not assume that a language's “stress 2” equals a musical “beat 2”.

Compute a matrix, not one number:
```
A_lex,beat     A_lex,dur     A_lex,pitch ...
A_phrase,beat  A_phrase,dur  A_phrase,pitch ...
A_focus,beat   A_focus,dur   A_focus,pitch ...
A_tone,beat    A_tone,dur    A_tone,pitch ...
```
Some cells may be undefined or inappropriate for a language. Do not fill them with zero and pretend that zero means a measured absence of alignment.

## 3. Hand example

This is a constructed four-syllable phrase, not participant data. A native speaker's intended phrase prominence is annotated L=[0,1,0,2]; the final syllable is the nuclear focus, the second has secondary prominence.

**Aligned setting:** musical metrical prominence M=[0,1,0,2]. Five pairs are untied on both sides; all five have the same rank order, so A=+1.

**Reversed setting:** M=[2,0,1,0]. Four pairs are untied on both sides and all four reverse their relative order, so A=−1.

This toy only demonstrates the diagnostic. It does not prove that the aligned setting is preferred, easier to sing, or more intelligible; those are separate outcomes.

## 4. From a diagnostic to a testable model

For outcome y (e.g. word transcription accuracy, lexical-decision latency, delayed recall, naturalness, liking), a first preregistered model is:

```
g(E[y]) = β0
        + Σ_(k,j) β_(k,j,language,style) A(L^k, M^j)
        + β1 V_lapse
        + β2 V_compression
        + β3 V_boundary
        + random effects for listener, singer, word, and melody.
```

The link g depends on the outcome: logistic for accuracy, an appropriate response-time model for latency, ordinal for rating scales. Do not combine the outcomes into a single “text-setting quality” target.

The violation terms represent constraints already identified in text-setting theory:
- V_lapse: long intervals with no syllable onset;
- V_compression: syllables forced into durations incompatible with natural speech timing;
- V_boundary: conflict between linguistic phrase boundaries and musical line/phrase boundaries.

These terms matter because perfect stress matching can be sacrificed to avoid a long lapse, compression, or a boundary error. The model should compare:
1. stress/beat alignment alone;
2. alignment plus lapse/compression/boundary constraints;
3. the same model with language-specific coefficients;
4. a context model that additionally represents phrase focus and deliberate expressive mismatch.

Evaluate on held-out listeners **and held-out lines/words**, not random note-level splits. A model that predicts familiar lyrics or one singer's delivery is not evidence of a general text-setting rule.

## 5. Why singer and listener costs must not be collapsed

The singer's task and the listener's task overlap but are not identical.

- Singer-side cost concerns vocal range, breath, syllable compression, articulation, p-center timing, and the physical feasibility of the phrase.
- Listener-side cost concerns whether linguistic prominence and musical timing help or hinder segmentation, lexical access, and interpretation.
- Aesthetic preference is a third outcome. A singer can execute a mismatch easily; a listener can understand it; and either may or may not like it.

A generator may eventually trade these objectives, but it must not call their weighted sum a measured human law before the weights are estimated. For now, retain separate predictors and outcomes.

## 6. Critical experiment

Use the same short unfamiliar texts and melodies in English, French or Spanish, and Mandarin. Native speakers first establish spoken prominence and intended focus; do not infer these from orthography or from the researcher's intuition. For each language, create versions that independently manipulate:

1. lexical-stress alignment with meter;
2. phrase/focus alignment with duration and melodic accent;
3. language-specific tone/prosody-to-pitch congruence (especially Mandarin);
4. lapse, compression, and phrase-boundary violations.

Keep words, melody, tempo, singer, accompaniment, loudness, and recording matched except for the manipulated dimension. Use native singers or validated pronunciation; otherwise accent and unfamiliar phonology become confounds.

Measure separately:
- transcription / comprehension;
- lexical decision or response time;
- immediate and delayed lyric recall;
- perceived naturalness;
- liking;
- singer effort and production deviations in a separate performer sample.

Pre-register language-by-feature interactions. The key question is not “does a strong syllable belong on a downbeat?” It is “which linguistic prominence dimension aligns with which musical prominence dimension, for which language and outcome?”

## 7. Falsification criteria

The proposal is weakened or rejected if:
- rank concordance adds no held-out predictive value beyond lapse, compression, boundary, and baseline language features;
- coefficients fail to generalize to unseen words, singers, or melodies;
- the apparent effect vanishes when natural duration and p-center timing are controlled;
- language-specific models do not outperform a language-blind model where the theory predicts they should;
- alignment improves transcription but not recall, naturalness, or liking (this would not falsify the narrow comprehension effect, but it would falsify a broader “good text setting” claim);
- deliberate focus mismatches are consistently preferred or understood better than the supposedly aligned condition in the relevant context.

## 8. Status

This is a proposed operational diagnostic and experimental comparison, not a fitted model. No coefficients, sample sizes, power claims, or human results are invented. The four-syllable example is purely illustrative. It should be tested against the existing A48 multi-cue representation rather than treated as a competing claim that prominence is one scalar.
