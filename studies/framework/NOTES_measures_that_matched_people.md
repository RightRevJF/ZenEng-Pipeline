# Measures on the notes that have been shown to match people (maintainer's reading notes, 9 Dec; first pass)

**Read this first (added 14:5x the same day):** the paper already made this research pass on 9 Nov (Window 90; `Measuring musical greatness from notes.md`), with firmer numbers than mine: the notes explain about 1% to 25% of any measured human outcome, and no notes-only measure is validated against preference for whole songs. Two things below are corrected by it: the surprise-by-uncertainty interaction (Gold et al.; Cheung et al.) "runs the other way in a larger study (Mas-Herrero and Marco-Pallarés 2025)", and the inverted U of syncopation is small and linear in real drum patterns (Senn et al. 2018). Windows 100 and 101 found no inverted U of originality against being kept. Treat this file as a supplement to Window 90, not a new finding.

For judging research to test, not for the engine. Each line says what was measured, against what human response, and how sure the source lets us be. What I have only from a search summary is marked (summary only) and must be read before anyone leans on it.

## 1. Liking against surprise and uncertainty (the best-supported family)
- **Gold, Pearce, Mas-Herrero, Dagher and Zatorre 2019** (J. Neurosci. 39:9397): a statistical-learning model of expectation (IDyOM) gives each note its information content (IC) and each context its entropy. Two studies; study 1 had 43 listeners. "Significant quadratic effects of IC and entropy on liking that outperformed linear effects": liking is highest at **intermediate** surprise and intermediate uncertainty; and an interaction: more predictability is preferred when the context is more uncertain. Repetition lowered liking and kept the shape. https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811
- **Cheung et al. 2023** (pleasantness of over 1,000 chords from 739 Billboard songs): pleasantness predicted jointly by surprise and uncertainty, with separate cognitive and sensory contributions. (summary only) https://pure.mpg.de/pubman/item/item_3558121_1/component/file_3558256/Cheung_2023.pdf
- **A later replication with a choice task in two large samples** (ub.edu/brainvitge, "Predictive processes shape individual musical preferences"): the inverted U again, and smaller surprises preferred in low-entropy melodies, larger in high-entropy ones. (summary only)
- **A caution, Albury et al. 2023** (Front. Psychol. 14:1175682): the same melodies were liked more or less depending on what else was heard beside them. Liking is partly relative to context. https://pubmed.ncbi.nlm.nih.gov/38034280/

What this means for us: the composite's surprise term rewards more surprise up to a cap and gates at a floor. The evidence is for a **peak in the middle**, in both IC and entropy, and for their interaction. A candidate for J5: IC and entropy from our own model (`lib/pop/pop_ppm.pkl`), per note, read whole-song; the reading is distance from the corpus's middle in both, plus the interaction, not "more is better". The paper already holds the family (Window 46; 11.23's precision from trailing entropy); this is its measured shape.

## 2. What sticks in memory (not the same as liking)
- **Jakubowski, Finkel, Stewart and Müllensiefen 2017** ("Dissecting an earworm"): tunes named as earworms by 3,000 people against matched tunes, 83 melodic features. Earworm tunes "generally contained notes with longer durations and smaller pitch intervals", were faster, and had more common overall contours with unusual interval patterns within them (the last from the paper's abstract as I recall it; to be read). https://durham-repository.worktribe.com/OutputFile/1371487
- **Hooked on Music** (Burgoyne, Van Balen, Bountouridis, Honing; Van Balen et al. ISMIR 2015): recognition times from a widely played game, modelled with corpus-based "second-order" features (how conventional a melody's motives are against a corpus: "the mean log document frequency over all melodic motives"). Their finding as I recall it: recognisable hooks are melodically **conventional** and vocally prominent; to be read for numbers. https://archives.ismir.net/ismir2015/paper/000148.pdf
- This agrees with Module 0.4 as amended ("typical, not minimal") and with judging research's own leads.

## 3. Accompaniment and texture (for R1 and J3)
- **Giraud, Levé, Mercier, Rigaudière, Thorez 2014** (ISMIR): texture formalised as melody and accompaniment layers, with an algorithm that finds homorhythmic layers. https://archives.ismir.net/ismir2014/paper/000143.pdf
- **Couturier, Bigo, Levé 2022, 2023** (ISMIR): a syntax and annotations for texture in piano scores: density, diversity of elements, roles; and a way to compare textures. https://archives.ismir.net/ismir2022/paper/000061.pdf
- **Soum-Fontez, Giraud, Guiomard-Kagan, Levé** (string quartets): "changes in texture usually mark structural transitions"; textural features (repeated notes, syncopes, homorhythmy, parallel moves, imitation). https://hal.archives-ouvertes.fr/hal-03322543
- **Huron 2001, 2016** (voice leading as auditory streaming): the rules of part-writing follow from what keeps lines perceptually separate (onset asynchrony, pitch proximity within a line, no crossing). The source for "independence from the voice's rhythm" as a measure with a mechanism.
- None of these tests a texture measure against liking. They give recipes; whether a recipe matters is J3's to find.

## 4. What the field says about scoring music by formula
- **A 2025 survey of evaluation metrics for music generation** (arXiv 2509.00051) lists "poor correlation between objective metrics and human perception" among the main limits of current methods.
- **A 2025 comparison of piano transformers** (arXiv 2511.07268): distribution-distance metrics ordered models roughly as five listeners did; perplexity did not; "no metric fully captured musical quality"; no correlations given; ratings not said to be released.
- **A 2026 survey of listening-test questions** (arXiv 2611.21809): 284 questions from 150 papers fall into six dimensions: rhythm, melody, audio, composition, structure, lyrics. A checklist for coverage: our framework has nothing yet under "structure" and "composition" beyond what J2 began.
- So nobody has a proven judge to hand us. The honest target is the one in the plan: measures proved one at a time on known answers.

## 5. Rated collections we might use as a second outcome (for R4; nothing downloaded)
- Hooked on Music's recognition data (was public for research; licence to be checked; audio-based, with symbolic features derived).
- Gold et al.'s melodies with liking ratings (stimuli and ratings: availability to be checked).
- The earworm study's tune lists (named commercial songs; notes would have to come from a corpus we may use).
