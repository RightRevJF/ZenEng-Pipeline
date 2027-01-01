# Door D on existing data: protocol and licence gate

*Prepared for the maintainer's 1 January 10:20 ET instruction. Protocol only. No corpus files, scores, MIDI, ABC, or phrase-level data were opened, downloaded, or analyzed.*

## Decision in one sentence

**The Janssen et al. corpus is the right scientific precedent but is not eligible for this project’s public-tool path: the Meertens Tune Collections (MTC), including the Folk Song (FS) collection used in the paper, is licensed CC BY-NC-SA 3.0 Unported, not public domain or CC0. Stop before data access.** The paper's own text is separately CC BY; that does not relicense the underlying Meertens melodies or dataset.

## 1. What exactly is the corpus, where is it, and what is its licence?

Janssen, Burgoyne & Honing (2017), “Predicting Variation of Folk Songs: A Corpus Analysis Study on the Memorability of Melodies,” *Frontiers in Psychology* 8:621, DOI 10.3389/fpsyg.2017.00621, used the **Folk Song (FS) corpus in the Meertens Tune Collections**. The paper describes 4,125 digitized monophonic song transcriptions, mostly collected in field work from 1950–1980, plus 1,245 transcriptions from nineteenth- and twentieth-century songbooks. Domain experts had grouped variants into tune families. Their analysis split this source corpus into 360 annotated training melodies, 1,695 test melodies belonging to tune families with at least five variants, and 1,000 background melodies from families with few variants. The reported 9,639 phrase cases and 147 tune families refer to the test analysis, not to a standalone downloadable 9,639-row public dataset. The article reports 170,803 computational phrase-occurrence judgements.

**Repository / access point:** Meertens Tune Collections, distributed by the Meertens Institute through the Dutch Song Database: http://www.liederenbank.nl/mtc . The MTC collections are downloadable as collection archives; the associated Meertens reports describe their contents and terms. The 2017 paper's footnote points to this MTC access point.

**Verbatim collection licence statement** (MTC report, “License and Attribution”):

> Meertens Tune Collections by Meertens Institute is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported License.

The 2019 MTC-FS-INST 2.0 report independently repeats the designation as **CC BY-NC-SA** and says: “To employ this data for commercial purposes, explicit permission should be obtained from the Meertens Institute.” The 2016 MTC-ANN report also states CC BY-NC-SA 3.0 Unported. The relevant MTC licence is therefore **CC BY-NC-SA 3.0 Unported**, with the NonCommercial restriction. This fails the project’s explicit public-tool gate (public domain or CC0 only). Do not use the corpus, its extracted melody files, or a repackaging of its contents in a public MEL tool unless the maintainer obtains a separate written permission that expressly covers the intended use and redistribution. A research-only/non-commercial reading of the licence is not enough to satisfy the project's stricter rule.

**Important distinction:** the *article* is CC BY (the article's copyright/licence statement says so); the *music corpus* is CC BY-NC-SA. One must not transfer the article's CC BY licence to the underlying scores.

Sources:
- Janssen, B., Burgoyne, J. A., & Honing, H. (2017). https://doi.org/10.3389/fpsyg.2017.00621
- MTC-ANN 2.0.1 report, section 7 “License and Attribution”: https://www.liederenbank.nl/mtc/downloads/report-mtcann-2016-1.pdf
- MTC-FS-INST 2.0 report, section 9 “License and Attribution”: https://www.liederenbank.nl/mtc/downloads/reportMTC-FS-INST-2.0.pdf
- MTC dataset access: http://www.liederenbank.nl/mtc

## 2. Measure D: operational definition before any data

The proposed score is:

\[
D(x,s)=\log_2\!\left(\frac{P(x\mid s_{-x})}{P(x)}\right)
\]

where:
- \(x\) is one phrase, represented as a fixed, pre-registered symbolic sequence of relative pitch intervals and relative durations. Phrase boundaries come from the corpus annotations. The representation, treatment of transposition, octave, ornament, and rhythmic scaling must be frozen before analysis.
- \(s\) is one source song / one melody variant in a tune family.
- \(s_{-x}\) is the **rest of that one melody variant after removing the target phrase and every occurrence or near-copy of it**. Near-copy exclusion is essential: otherwise the target can predict itself through a refrain, sequence, or repeated motif.
- \(P(x\mid s_{-x})\) is the probability assigned to phrase \(x\) by a conditional phrase model given the other phrases in that same melody variant.
- \(P(x)\) is the marginal probability assigned to the same phrase by the matched background phrase model, with no conditioning on the source song.
- Both probabilities must be estimated using training material only. For a held-out tune family, no melody, phrase, variant, metadata-derived family proxy, or near-duplicate from that family may enter either model's training data.

The tune family supplies the **outcome**, not extra context for the predictor. For each held-out source melody, calculate D using only its own remaining phrases. Then ask whether D predicts whether the target phrase is found in the *other variants* of that source melody's tune family. Do not let sibling variants leak into \(P(x\mid s_{-x})\): that would turn “this song taught the model” into “the model has already seen the family repetition we are trying to predict.”

Use the same phrase-occurrence definition and similarity thresholds as the Janssen analysis for the outcome, if the licence and a lawful eligible corpus permit replication. For the predictor, pre-register a single conditional sequence model and smoothing rule. Do not try several models and report the winner. If the phrase representation or probability estimator cannot assign stable probabilities to sparse, one-off phrases, report that limitation rather than silently changing the unit.

### What “leave one out” means here

It means **leave the target phrase out of its source melody's context**, and leave the entire target tune family out of all training folds. It does not mean merely remove one phrase token from a pooled corpus while leaving copies of that phrase or its family in training. Every exact occurrence and pre-defined near-copy in the source melody is masked from context; every member of the held-out family is excluded from model fitting and hyperparameter selection.

## 3. Prediction: a result that can fail

**Outcome:** for each source phrase, the number of *other* variants in its tune family in which the phrase is detected, divided by the number of eligible other variants. Model this as a binomial outcome (or a pre-specified overdispersed alternative), with uncertainty clustered/bootstrap-resampled by tune family. This is *corpus stability*—not memorability in an individual listener, liking, quality, or beauty.

**Baseline:** reproduce the established predictor set available in the corpus analysis: phrase length, phrase position, repetitions within the source melody, motif repetivity, IDyOM surprisal/expectancy, and the pre-specified pitch-proximity/reversal terms. Freeze predictor definitions and any transformations. Evaluate a model with these predictors against the same model plus D.

**Validation:** grouped cross-validation by tune family. All variants from a family stay in one fold. Fit conditional and marginal phrase models inside each training fold only. Tune neither thresholds nor model settings on the held-out fold. Report the held-out log loss, calibration, and a family-clustered uncertainty interval; report the simple family-level result as well as phrase-weighted results so large families do not dominate unnoticed.

**Pre-registered decision threshold:**
- **Support for incremental predictive value:** adding D reduces held-out log loss by at least **1% relative to the baseline**, with a family-clustered 95% interval for the improvement wholly above zero, and without worsening calibration.
- **No practically meaningful gain:** the upper 95% interval is below the 1% minimum.
- **Inconclusive:** the interval includes both zero and the 1% threshold, or results depend on one or two tune families / one representational choice.

The 1% is a proposed practical minimum, not a known law or a result from the Janssen paper. The maintainer should approve or replace it before any data access. The threshold must not be chosen after looking at results.

## 4. What could make a positive result meaningless?

1. **Frequency disguised as context.** D may mostly re-express how common phrase x is. Compare it with a strong marginal phrase-frequency baseline; test whether the conditional numerator adds value after phrase frequency, length, and IDyOM surprisal are controlled.
2. **Leakage through copies.** A target refrain, transposed copy, ornamented copy, or near-duplicate left in the context makes D partly a repetition counter. Mask all such occurrences by a pre-registered similarity rule.
3. **Family leakage.** If sibling variants or family-specific fingerprints enter model training, the model may already know the answer. Group all variants by tune family in folds and exclude the entire held-out family from all learned models.
4. **Outcome/predictor circularity.** If the same pattern-matching routine or threshold is used to define both “context support” and the outcome, measurement error can manufacture an association. Keep the predictor probability model distinct from the outcome matching pipeline, or quantify their shared error.
5. **Unequal family size / source history.** Larger families give more opportunities to find a match; recording era, source type, singer/editor, and copying history may affect both available variants and stability. Include denominators, stratify or adjust only with pre-specified metadata, and report family-weighted results.
6. **A model that memorizes tune style.** A conditional model may infer region, mode, meter, or transcription conventions rather than song-specific phrase relations. Test against controls that preserve these broad properties while breaking the within-song phrase arrangement.
7. **A representation chosen to win.** Transposition invariance, rhythmic normalization, phrase-boundary policy, ornament tolerance, and near-copy threshold can all alter results. Freeze one primary representation; label all sensitivity checks as secondary.
8. **A tiny gain with no transport.** Even a statistically positive result may be too small or confined to this corpus/tradition. Report effect size and uncertainty; do not call it a general theory of songs.
9. **Stability mistaken for quality.** A phrase surviving oral transmission may reflect ease of copying, historical exposure, singer convenience, or editorial selection. No positive result licenses a claim that D finds a better line or writes a better song.

## 5. Public-domain / CC0 alternative

I did **not** find a verified public-domain or CC0 corpus that is already a like-for-like replacement for Janssen's resource: phrase-segmented monophonic songs grouped into tune families with enough independently documented variants to estimate phrase survival.

Closest candidates, and why they do not yet qualify:

- **The Public Domain Song Anthology (University of Virginia Dataverse), CC0 1.0:** the dataset record explicitly lists “CC0 1.0 Universal Public Domain Dedication” and offers scores in PDF, XML, and Sibelius formats. It is an eligible licensing lead, but its published description does not establish tune-family grouping, phrase-level variant alignments, or oral-transmission variants. It is not yet a valid substitute for this protocol.
  https://dataverse.lib.virginia.edu/dataset.xhtml?persistentId=doi:10.18130/V3/C4RD06
- **Essen Folksong Collection:** it contains thousands of folk-song transcriptions, but the collection's own `license.txt` is materially more restrictive than a public licence: it says the data are protected by copyright, licensed rather than sold, for personal single-user use and academic research only, and bars embedding the data in distributed teaching materials. The README independently says the files are distributed by licence only. This is not public domain or CC0, and it is not eligible for the public-tool path.
  https://github.com/ccarh/essen-folksong-collection/blob/main/license.txt
- **British Folk Database (BFDB):** a useful modern ABC-format collection, but Zenodo lists its licence as CC BY-NC 4.0. It fails the project's gate, and the record does not establish the required phrase-variant family annotations.
  https://doi.org/10.5281/zenodo.14692025

**Recommendation:** do not substitute a merely similar score collection and pretend the test is unchanged. The CC0 Song Anthology could support a *different* study of phrase/context statistics across public-domain songs, but not the proposed tune-family recurrence outcome unless a separate, defensible variant-family annotation is built from eligible sources. For Door D as currently posed, the responsible result is **protocol ready; dataset blocked by licence; no analysis authorized**.

## References and source checks

- Janssen, B., Burgoyne, J. A., & Honing, H. (2017). “Predicting Variation of Folk Songs: A Corpus Analysis Study on the Memorability of Melodies.” *Frontiers in Psychology*, 8, 621. https://doi.org/10.3389/fpsyg.2017.00621
- van Kranenburg, P., Janssen, B., & Volk, A. (2016). “The Meertens Tune Collections: The Annotated Corpus (MTC-ANN) Versions 1.1 and 2.0.1.” *Meertens Online Reports* 2016-1. https://www.liederenbank.nl/mtc/downloads/report-mtcann-2016-1.pdf
- van Kranenburg, P., & de Bruin, M. (2019). “The Meertens Tune Collections: MTC-FS-INST 2.0.” *Meertens Online Reports* 2019-1. https://www.liederenbank.nl/mtc/downloads/reportMTC-FS-INST-2.0.pdf
- University of Virginia Dataverse. “The Public Domain Song Anthology,” v1.1. https://doi.org/10.18130/V3/C4RD06
- Deedman, A., & Barthet, M. (2025). “BFDB: A dataset of British Folk melodies in ABC Format.” Zenodo. https://doi.org/10.5281/zenodo.14692025


## Independent licensing spot-check — 1 January 12:32 ET

A direct inspection of the Essen collection's own `license.txt` resolves the legal-status uncertainty noted above. It states that CCARH data are protected by copyright, licensed rather than sold, restricted to personal single-user use and academic research, and may not be embedded in distributed teaching materials. This is a stronger and more specific reason to reject Essen than the earlier secondary notice. It is not a public-domain/CC0 substitute and should not be used in a public MEL tool under the current rule.

This correction does not change the protocol's decision: the Meertens FS corpus is blocked by CC BY-NC-SA 3.0; the UVA Public Domain Song Anthology is CC0 but does not supply documented phrase-level tune-family variants; and no like-for-like eligible substitute has been verified. No data were opened or analyzed.
