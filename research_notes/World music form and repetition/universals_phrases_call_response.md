# Statistical universals of musical form, phrase lengths in seconds, and call and response across traditions

Scope and method notes (read first):
- Written for Luthier's form-and-repetition pass (3/4 and 6/8 teaching; findings 749.226, 749.228, 749.234, 749.256, 749.257, 749.259 in `/home/claude/wm_context/fixlist_v54.md`).
- Every claim carries a label: **MEASURED** (a study or corpus count reports it), **THEORY ONLY** (a published model or description states it with no data behind that point), **OUR INFERENCE** (worked out here; no source states it).
- How the sources were read: the web fetch tool returns an extraction of the page, not the raw page. Figures marked "(fetch extraction)" came through that route from the full text. They should be checked against the original table before they go into a rule file. "(abstract only)" means only an abstract or a catalogue record was read.
- Reuse from prior notes: these were re-checked this pass: Savage et al. 2015 (PMC full text, incl. SI tables S3 and S5), Mehr et al. 2019 (author PDF, incl. SI), Savage, Tierney & Patel 2017, Wood et al. 2022 (Global Jukebox), and the Catafolk NHS licence page. Items carried from prior notes *without* re-checking are marked "(prior notes, not re-checked)".
- No figure from the withdrawn studies (judging research run 10, studies/session_lab, studies/gates_strengthened, studies/transfer, studies/next_tests t4) is used. Fixlist figures are cited only as the open problem, not as evidence. No TheSession.org data was opened or used.
- The report "Mathematics of fitting words to metre" already covers the within-section two-bar repeat rate (pop 3/4 clips about 23 in 100 against the engine's 1 in 100; SRDC; Dai et al.; White et al.). These notes don't repeat it. They add the cross-cultural thresholds and codes that sit underneath it.

## 1. Savage, Brown, Sakai & Currie 2015 (PNAS): the full feature list, frequencies, form features and coding reliability

### Takeaway
Of 32 CantoCore features coded on 304 Garland recordings, 21 are globally significant and 18 are called universal. The form features are cheap to meet. "Motivic patterns" needs only 20% of notes built from a recurring rhythmic pattern (present in 0.902). "Phrase repetition" needs eight or fewer different phrases before a repeat (0.765, narrowly not universal). "Short phrases" means under 9 s (0.811). Call and response is **not coded at all**: "alternating" was folded into "group performance". The form features were also the least reliably coded (κ 0.13 to 0.26). So the universals set loose floors, not targets. Luthier's weights have to come from style tables.

### Cited Findings
- **MEASURED.** Sample: the *Garland Encyclopedia* has 305 recordings; one (frog sounds only) was dropped, leaving 304. A further 103 were dropped for horizontal transmission, leaving 201 indigenous recordings for the phylogenetic analyses. Regions hold 14 to 54 recordings each. The paper reports 21 globally significant features and 18 universal features (fetch extraction) — [Savage et al. 2015, PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED.** Full feature table (long-term frequency; likelihood ratio LR, significant if over 3.84; % agreement; κ). From SI Tables S5 and S3 (fetch extraction; check against the PDF) — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)

  | # | Feature | Freq | LR | % agree | κ | Universal? |
  |---|---|---|---|---|---|---|
  | 1 | Two- or three-beat subdivision | 0.992 | 2.51 | 83.3 | NA | yes (kept via alternative models) |
  | 2 | Non-equidistant scale | 0.981 | 4.71 | 90.0 | NA | yes |
  | 3 | ≤7 scale degrees | 0.964 | 7.03 | 90.0 | −0.043 | yes |
  | 4 | Chest voice | 0.929 | 5.10 | 93.3 | NA | yes |
  | 5 | Discrete pitches | 0.904 | 0.36 | 93.3 | 0.714 | yes (kept via alternative models) |
  | 6 | **Motivic patterns** | 0.902 | 22.58 | 73.3 | 0.172 | yes |
  | 7 | Descending or arched contour | 0.894 | 10.13 | 66.7 | NA | yes |
  | 8 | Word use | 0.865 | 16.14 | 93.3 | 0.441 | yes |
  | 9 | Small intervals | 0.861 | 11.90 | 66.7 | 0.189 | yes |
  | 10 | Isochronous beat | 0.850 | 11.66 | 86.7 | 0.259 | yes |
  | 11 | Two-beat subdivision | 0.838 | 6.55 | 76.7 | 0.452 | yes |
  | 12 | **Short phrases (<9 s)** | 0.811 | 19.30 | 80.0 | 0.260 | yes |
  | 13 | Instrument use | 0.790 | 12.84 | 96.7 | 0.870 | yes |
  | 14 | Male performers | 0.785 | 21.73 | 56.7 | 0.649 | yes |
  | 15 | Metrical hierarchy | 0.775 | 6.93 | 90.0 | 0.603 | yes |
  | 16 | Sex segregation | 0.773 | 4.08 | 86.7 | 0.767 | significant, not universal |
  | 17 | **Phrase repetition** | 0.765 | 14.81 | 63.3 | 0.127 | significant, "narrowly failing" universal |
  | 18 | **Group performance** | 0.741 | 5.75 | 86.7 | 0.426 | yes |
  | 19 | Voice use | 0.726 | 23.54 | 93.3 | 0.850 | yes |
  | 20 | Few durational values (<5) | 0.716 | 20.75 | 60.0 | −0.017 | yes |
  | 21 | Percussion use | 0.707 | 3.89 | 80.0 | 0.532 | significant, not universal |
  | 22 | Vocal embellishment | 0.605 | 2.07 | 80.0 | 0.508 | no |
  | 23 | Syllabic singing | 0.509 | 0.009 | 83.3 | 0.578 | no |
  | 24 | Vocable use | 0.421 | 2.01 | 63.3 | 0.086 | no |
  | 25 | Loud volume | 0.394 | 6.05 | 80.0 | 0.585 | no (rare) |
  | 26 | Membranophone use | 0.394 | 1.96 | 76.7 | 0.386 | no |
  | 27 | High register | 0.351 | 8.61 | 66.7 | 0.282 | no (rare) |
  | 28 | Idiophone use | 0.327 | 4.26 | 70.0 | 0.363 | no |
  | 29 | Dance accompaniment | 0.325 | 6.45 | NA | NA | no |
  | 30 | Dissonant homophony | 0.308 | 1.41 | 90.0 | 0.571 | no |
  | 31 | Aerophone use | 0.260 | 18.04 | 96.7 | 0.905 | no (rare) |
  | 32 | Pentatonic scale | 0.198 | 12.94 | 90.0 | 0.500 | no (rare) |

- **MEASURED (definitions as coded).** The form-relevant coding thresholds (fetch extraction of the SI classification scheme) — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/):
  - **Motivic patterns.** Absent means "<20% of notes constructed from a recurring rhythmic pattern". So it is present at 20% or more.
  - **Phrase repetition.** Absent means "no repeating phrases, or more than eight different phrases before a repeat". Present merges the old "moderately repetitive" (three to eight different phrases before a repeat) with the more repetitive classes.
  - **Short phrases.** Present merges the old "short" (<5 s) and "medium" (5 to 9 s); absent means "long phrases (>9 s)". The visible text doesn't say how seconds were measured. Savage, Tierney & Patel (section 4) define a phrase as a breath group in the same Garland corpus.
  - **Group performance.** Absent means "solo". Present merges the old "mixed", "alternating" and "group". **So call and response (alternation) is not a separate feature anywhere in the 32.**
  - **Few durational values.** Absent means "high durational variability (>4)".
  - **Syllabic singing.** At most 2 consecutive notes without a new syllable.
- **MEASURED.** Phrase repetition and sex segregation "still displayed consistent trends across all but one region". That is why phrase repetition misses universal status. In Table S2 (relationship counts), phrase repetition has 8 globally significant positive relationships, 2 of them regionally consistent. Short phrases have 2 significant positive relationships and none regionally consistent (fetch extraction) — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED.** The 10-feature co-occurrence network has: group performance, isochronous beat, motivic patterns, few durational values, **phrase repetition**, percussion, membranophones, idiophones, dance accompaniment and syllabic singing. It is "centered on group performance and dance". Syllabic singing and percussion are negatively related. **Short phrases are not in the network** (fetch extraction) — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **THEORY ONLY (the authors' proposed function).** "simple, repetitive rhythms play a fundamental role in coordinating group performance" — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED (reliability).** Two coders: Savage coded all 304, and a second coder (E.S.) coded a random 30. Mean agreement over the 32 characters was 81% (80.8%), with mean κ 0.45 (0.445). The form features are among the weakest: phrase repetition κ 0.127, motivic patterns 0.172, short phrases 0.260, few durational values −0.017, group performance 0.426 — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED (commentary; prior notes, not re-checked).** Trehub's commentary says repetition received "limited attention" — [Trehub 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517276)
- Licence: the Garland recordings are a commercial encyclopedia audio set (**licence unconfirmed**; no open machine-processing permission found). The coded dataset (Dataset S1 in the PNAS SI) has its **licence unconfirmed**.

### Inferences
- **OUR INFERENCE.** The universal floor for rhythmic repetition is very low: 20% of notes in a recurring rhythmic pattern. A 3/4 section with 10 different bar rhythms in 16 bars (749.259) can still pass it. So the universals can't say whether 10 or 6 is right. They only say "some motif must recur", and that the motif and repetition features cluster with group, dance and percussion (the "sing-together" cluster). The 6-versus-10 target is a style weight, to be taken from the pop, standard, folk or hymn table as 749.233 already sets out.
- **OUR INFERENCE.** "Phrase repetition" in Savage counts *distinct phrases before a repeat* (≤8). A 16-bar pop section of eight two-bar cells has at most 8 distinct cells, so it passes the threshold by construction. The informative count for Luthier is the same quantity at a stricter cut: distinct two-bar or four-bar rhythms before the first repeat, read per style table.
- **OUR INFERENCE.** The phrase-length universal is defined in **seconds**, not bars. That is the one form universal that converts directly across metres and tempi (section 4).
- **OUR INFERENCE.** The low κ on the form features means a frequency like 0.765 for phrase repetition carries wide uncertainty. Use these numbers as direction, not as targets.

### Gaps
- The exact UR (universal relationship) list with LR values is in Table S1 and Fig. S4, which the fetch couldn't extract.
- The coding guide's exact procedure for timing phrases (by ear, by breath, stopwatch) wasn't found in the visible text.
- The old CantoCore "highly repetitive" threshold (presumably 1 to 2 phrases before a repeat) was cut off in the extraction.

## 2. Mehr et al. 2019 (Science), Natural History of Song: form and rhythm by song type, what predicts function, repetition measures, transcription licence

### Takeaway
The NHS Discography (118 songs, 4 types × 30 regions) predicts function from *relational* features: accent, tempo, macrometer consistency, interval structure and pitch-class predominance. Dance is the most recognisable type and love the least. The expert codebook has repetition (small-scale, large-scale, type of variation), call and response, number of singers, micrometer (duple or triple) and macrometer length (2 to 15 beats). But **call and response and number of singers were deliberately excluded from the analyses**, and no per-type counts of repetition or call and response were reported in the parts read. The transcriptions have **no bar lines or time signatures** and are CC BY-NC-SA 4.0.

### Cited Findings
- **MEASURED.** Penalised logistic regression on expert annotations plus transcription features; pairwise coefficients above 0.1 (fetch extraction) — [Mehr et al. 2019, author PDF](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf):

  | Pair | Features (coefficient) |
  |---|---|
  | Dance vs lullaby | accent −0.64, tempo −0.65, macrometer consistency −0.44 |
  | Dance vs love | accent −0.24, tempo −0.51, macrometer consistency −0.49 |
  | Dance vs healing | tempo −0.76, macrometer consistency −0.46, rhythmic variation +0.42 |
  | Healing vs lullaby | accent −0.85, predominance of the commonest pitch class −0.48 |
  | Love vs lullaby | accent −0.41, mean melodic interval −0.46 |
  | Healing vs love | mean note duration −0.49, stepwise motion −0.20 |

  Number of common intervals (+0.58, +0.62) and stepwise motion (+0.61) also carried weight in some pairs. The authors describe the predictors as "relational properties such as accent, meter, and interval structure".
- **MEASURED.** Naive listeners (N = 29,357) identified function at 42.4% against a chance level of 25%: dance 54.4%, lullaby 45.6%, healing 43.3%, love 26.2%. Classifiers reached 50.8% (95% CI 40.4–61.3%). Unsupervised clustering did not recover the types (39.8%, P = 0.063). Rhythmic complexity separated dance (more complex, P = 0.01) and lullaby (less complex, P = 0.03); melodic complexity did not predict type — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED (method).** Three expert musicians transcribed every recording in staff notation, blind to society and context, "with efforts to limit Western influence": **no time or key signatures, no beaming, no bar lines**. Disagreements were settled by majority. Summary features came from jSymbolic in music21 and were then edited by hand. Thirty expert listeners rated 36 variables (mean Cronbach's α 0.92, range 0.88 to 0.97). Naive listeners rated 14-second excerpts (SI 1.2.2 to 1.2.4; fetch extraction) — [Mehr et al. 2019 SI](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED (codebook, Table S10, expert annotations; fetch extraction)** — [Mehr et al. 2019 SI](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf):
  - `repeat_small` and `repeat_large`: small-scale and large-scale repetition.
  - `repeat_vary`: type of variation in repeated sections, from "No repetition" to "Rhythmic and melodic variation".
  - `call_response`: "Presence of call and response (if more than one singer)".
  - `singers_n`: 1 to "7 or more".
  - `micrometer`: Duple, Triple, Both, or Neither.
  - `macrometer_ord`: consistency, 1 to 6, including the value "No macrometer but has clear phrases".
  - `macrometer_2` to `macrometer_15`: indicators per cycle length, plus `macrometer_other`.
  - `tempo_*`: from listener taps.
  - Table S11 (transcription features) has `initial_tempo` (BPM) but no repetition, phrase or macrometer variables.
- **MEASURED (analysis choice).** Expert macrometer was recoded to duple, triple or other for analysis. **Number of singers and call and response were excluded as "contextual", because they imply more than one singer** (SI 2.3.1). Repetition appears only in the limitations discussion (SI 1.2.5) — [Mehr et al. 2019 SI](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED (prior notes, re-checked in the same PDF).** Ratios of 1:1, 2:1 and 3:1 make up 86% of rhythmic bigrams. Melodic bigrams of unison, M2 and m3 make up 73% — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **Licences.**
  - NHS Discography transcriptions (118 songs; XML, PDF, Sibelius): **CC BY-NC-SA 4.0** ("Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International"). Machine processing for non-commercial research is allowed, with attribution and share-alike; commercial use is not. The Catafolk index's "Meters" column is blank — [Catafolk NHS entry](https://bacor.github.io/catafolk/datasets/natural-history-of-song/0.0.0)
  - The OSF annotation and feature data: **licence unconfirmed**. The paper says "All data and materials are publicly available at http://osf.io/jmv3q", while Catafolk cites osf.io/5x3qv. That mismatch needs resolving — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)

### Inferences
- **OUR INFERENCE.** The function signal sits in accent strength, tempo and macrometer *consistency*, not in specific rhythms. For Luthier's "dialect" idea, those are good candidates for style-level weights that keep their meaning in any metre: beat strength contrast, BPM, and how consistently the bar-level cycle holds.
- **OUR INFERENCE.** NHS can't be read for "bars per phrase", because the transcriptions have no bar lines. Its expert `macrometer_k` indicators can be counted instead. They give a cross-cultural distribution of cycle lengths (how often 3, 6, 12 against 2, 4, 8, 16) on 118 songs from 86 societies. This is the nearest open measure of whether "four-bar" grouping, or any grouping at all, is cross-cultural.
- **OUR INFERENCE.** The `call_response`, `repeat_small`, `repeat_large` and `repeat_vary` columns exist per song, so prevalence of call and response by song type and region is countable from the OSF data, even though the paper didn't report it.

### Gaps
- No per-type counts of repetition, call and response, duple or triple micrometer, or macrometer length were found in the paper text. They may appear in the OSF data or the nhsplots site, which weren't read.
- The OSF data licence was not confirmed.

## 3. Brown & Jordania 2013; Lomax Cantometrics form codes (Global Jukebox); Nettl's form types

### Takeaway
Brown & Jordania list 70 putative universals in a four-way typology, but the list itself couldn't be read. Cantometrics codes form on three lines: melodic form (litany, strophe, through-composed), phrase length, and number of phrases before a full repeat. It codes group organisation on a 10-point Line 1 scale that *does* separate simple from overlapping leader-group alternation, the only coded form of call and response found. Nettl's types (iterative, reverting, strophic, progressive) are a descriptive typology without frequencies.

### Cited Findings
- **THEORY ONLY (abstract only).** Brown & Jordania 2013, *Psychology of Music* 41(2), 229–248, DOI 10.1177/0305735611425896: a typology of four categories of universals and 70 putative cross-cultural universals. They span pitch, rhythm, melodic structure, **form**, vocal style, expressive devices, instruments, contexts, contents and behaviours. The list was not read — [McMaster record](https://experts.mcmaster.ca/display/publication1425172)
- **MEASURED (dataset description).** Global Jukebox Cantometrics: 5,776 songs from 1,026 societies, median 4 songs per society, 37 lines. Form lines — [Wood et al. 2022, PLOS ONE](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617):
  - **Line 16 Melodic form:** "the degree that melodic material is repeated (litany, strophe, or through-composed)", plus complexity and variation.
  - **Line 17 Phrase length:** "Length of a typical phrase in the song".
  - **Line 18 Number of phrases:** "Number of melodic phrases that occur in a song before a full repeat of the entire phrase sequence", plus phrase symmetry.
  - **Line 10:** repetition of text.
  - The article gives no numeric scale points for Lines 16 to 18; they are in the coding guides.
- **MEASURED (reliability).** Overall mean κ 0.54. Line 4 (vocal organisation) κ 0.94 (89% agreement). Reliability for Lines 1 to 3 and 16 to 19 is in S12 Table, which wasn't read. There are numbering inconsistencies between the text and Table 2 (e.g. nasality 33 against 34) — [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **THEORY ONLY (coding scheme with Lomax's regional claims; no counts on the page).** Line 1, "Social organization of the vocal group", has 10 points. Among them: 6 *simple alternation, leader-group*; 7 *simple alternation, group-group*; 8 *overlapping alternation, leader-group*; 9 *overlapping alternation, group-group*; 10 *interlock*. The page says "Overlapping of parts is a leading trait of speaking and singing in sub-Saharan Africa". Interlock is tied to the Mbuti (Ituri forest). Social unison is said to be most common in small egalitarian societies of the Americas and Oceania. Leader-group simple alternation is illustrated by a Hebridean waulking song and French Canadian work song — [Global Jukebox, Line 1 lesson](https://theglobaljukebox.org/data/songsofearth/canto_line01.html)
- **Licence.** Global Jukebox data are CLDF CSV on GitHub (theglobaljukebox) and Zenodo record 4898406. The article is CC BY 4.0, but the **data licence is unconfirmed** on the pages read. About 2,000 audio files can be downloaded for research by token, and 456 Indigenous songs are withheld — [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **THEORY ONLY (typology).** Britannica's "Formal types" opens with four general formal types. Its examples of strophic form are Western (hymns, traditional ballads), and it gives no cross-cultural frequencies. The extraction did not show the attribution to Nettl — [Britannica, musical form: formal types](https://www.britannica.com/art/musical-form/Formal-types). The four names (iterative, reverting, strophic, progressive) and their source in Nettl's *Theory and Method in Ethnomusicology* (1964) come from the search result titles ([Nettl, Theory and Method, scribd listing](https://es.scribd.com/doc/296752387/Nettl-Theory-and-Method-Ethnomusicology)), not from a reading. **Flag: Nettl's *The Study of Ethnomusicology* was not read.**

### Inferences
- **OUR INFERENCE.** Three variables recur across Savage (CantoCore), Lomax (Cantometrics) and NHS, so they are the best-attested form variables: (a) distinct phrases before a full repeat (Lomax Line 18; Savage's ≤8); (b) the type of form (litany or iterative, strophic, through-composed or progressive); (c) phrase length. All three can be computed from notes. Luthier's pop forms (verse and chorus) are strophic sections with a reverting chorus. A chorus that returns is Nettl's "reverting" at section level.
- **OUR INFERENCE.** Lomax's Line 1 is the only scale found that separates *simple* from *overlapping* alternation. If Luthier ever writes call and response, the overlap of leader and group is the dialect switch (overlap for West and Central African and Afro-Caribbean styles; clean alternation for European work song and lining out). That is a THEORY ONLY regional claim until counted.

### Gaps
- Brown & Jordania's list of 70 couldn't be read; it may contain specific form universals (repetition, strophic structure).
- The Cantometrics scale points for Lines 16 to 18, and their per-region frequencies, weren't read. They are countable from the Global Jukebox CSVs, but the licence is unconfirmed.
- Nettl's own definitions, and any frequency claims he makes, weren't read.

## 4. Phrase lengths in seconds across traditions; breath groups; the "psychological present"; phrase length in triple vs duple metre and at different tempi

### Takeaway
The best-measured figure: phrases defined as breath groups in solo world song average **5.3 s (SD 3.4)**: 6.2 s non-Western and 4.5 s Western. 81% of Garland recordings have phrases under 9 s. The "3-second psychological present" (Pöppel; Turner & Pöppel) is contested and doesn't bind sung lines: performed verse lines exceed 3 s 59% of the time. No source compares phrase seconds in triple and duple songs, or tests the 4-bar norm across cultures. Converting the seconds band into bars at each metre's tempo, however, independently supports giving 3/4 lines more than two bars and keeping 6/8 lines shorter in bars.

### Cited Findings
- **MEASURED.** Savage, Tierney & Patel (*Music Perception* 2017):
  - Definition: "Phrases were operationally defined as periods of continuous vocalizing separated by breaths", annotated by ear by a blind assistant.
  - Sample: 387 phrases from 35 solo a cappella Garland songs (Western 16 songs and 208 phrases; non-Western 19 songs and 179 phrases).
  - Mean duration (SD): all 5.3 s (3.4); non-Western 6.2 (3.8); Western 4.5 (2.8).
  - Not reported: medians, ranges, notes per phrase.
  - The paper cites Savage 2015's <9 s universal without testing it — [Savage, Tierney & Patel PDF](https://core.ac.uk/download/74204746.pdf)
- **MEASURED.** Short phrases (<9 s) are present in 0.811 of Garland recordings (κ 0.26). The old coding split them at <5 s, 5 to 9 s and >9 s — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED.** Fabb (*International Journal of Literary Linguistics* 2013) timed 1,155 lines in public recordings of 54 metrical poems. 59% lasted over 3 s, 40% over 3.5 s and 26% over 4 s. He concludes "there is no evidence that lines of verse are constrained by a time-limited psychological capacity", against Turner & Pöppel's (1983) 3-second line (abstract and summary page) — [Fabb 2013, DOAJ](https://doaj.org/article/ed0d479257764fe39a7e9033a1a5ed9e)
- **THEORY ONLY, with mixed evidence.** Pöppel holds that "now" lasts up to about 3 s. White's 2017 review (*Psychological Bulletin*) finds no sharp boundary at 3 s and mixed tapping evidence. It also finds that natural behavioural units segmented by lay viewers usually run well over 3 s, and argues for an "envelope of integration" with no fixed limit (press summary only) — [BPS Research Digest on White 2017](https://bps.org.uk/research-digest/new-review-punctures-myth-now-three-seconds-long)
- **MEASURED (notes, not seconds).** In Essen subsets, German phrases (1,268 songs) run 2 to 21 notes and Chinese phrases (1,416 songs) 2 to 28 notes. There is no breakdown by metre and no seconds (songs with rests were filtered out) — [M. Rodríguez(-López) et al., CMMR 2013 (co-authors not confirmed)](https://dspace.library.uu.nl/bitstream/handle/1874/289643/MRodriguez-CMMR13-corrected.pdf?sequence=1)
- **MEASURED (prior notes, not re-checked).** In Dutch oral transmission (Meertens), shorter phrases are more stable (β −0.30, the strongest predictor). Phrase repetition (+0.09) and motif repetition (+0.08) help a little; marginal R² is 0.05 — [Janssen et al. 2017](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/pdf). Transmission chains converge on melodies of about 6 to 7 tones — [Anglada-Tort et al. 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- **MEASURED (the engine's open problem, not evidence).** Under the plan form, every 3/4 line got three sung bars in a four-bar phrase at 2.09 notes a bar. In 6/8 the padded fourth bar overshot folk density, and "bars from Essen's density, unpadded" stands (749.226) — `/home/claude/wm_context/fixlist_v54.md`

### Inferences
- **OUR INFERENCE (arithmetic).** Seconds per phrase = bars × beats per bar × 60 / BPM, with the beat as the counted beat (the quarter in 3/4; the dotted quarter in 6/8). Worked cases:

  | Metre, tempo | 2 bars | 3 bars | 4 bars |
  |---|---|---|---|
  | 4/4, quarter = 100 (pop line = 2 bars) | 4.8 s | 7.2 s | 9.6 s |
  | 3/4, quarter = 120 (pop or moderate waltz) | 3.0 s | 4.5 s | 6.0 s |
  | 3/4, quarter = 180 (fast, one-in-a-bar waltz) | 2.0 s | 3.0 s | 4.0 s |
  | 3/4, quarter = 90 (slow waltz or hymn) | 4.0 s | 6.0 s | 8.0 s |
  | 6/8, dotted quarter = 60 | 4.0 s | 6.0 s | 8.0 s |
  | 6/8, dotted quarter = 80 | 3.0 s | 4.5 s | 6.0 s |

  A 4/4 pop line of two bars (4.8 s) sits on the Western breath-group mean (4.5 s). A 3/4 line of two bars at waltz or pop tempo is only 2 to 3 s, about half a breath group. Matching seconds rather than bars puts a 3/4 line at 3 to 4 bars, which is what 749.226's density fix arrived at by another route. A 6/8 line at a moderate dotted-quarter tempo already reaches 4 s in two bars, so a padded fourth bar (8 s) approaches the 9 s edge. That fits the 6/8 reading that unpadded bars work better. **Hypothesis: phrase seconds, not bars, is the metre-invariant variable, and bars per line = target seconds × BPM / (60 × beats per bar).**
- **OUR INFERENCE.** If the Garland distribution were roughly normal (mean 5.3 s, SD 3.4 s), about 86% of phrases would fall under 9 s. That is consistent with 81% of recordings counting as "short-phrase" songs. A working band for Luthier is a median line of 3.5 to 6.5 s with a cap near 9 s. The Western mean (4.5 s) suits pop and hymn tables; folk and non-Western styles run longer (6.2 s).
- **OUR INFERENCE.** "Four bars" is a notational unit whose seconds change by a factor of two or more with metre and tempo. No measured source makes the 4-bar phrase a cross-cultural norm. The cross-cultural universal is the seconds band, plus some grouping (macrometer) at a consistent length. The NHS transcribers deliberately drew no bar lines.

### Gaps
- No study found compares phrase duration (seconds or bars) between triple and duple songs. The same holds for phrase length by metre in Essen.
- Huron's phrase durations weren't found in sources read this pass (no Huron figure is reported here).
- The bioRxiv preprint 10.1101/2021.07.15.452556, which came up on phrase timing, couldn't be read: the Frankfurt server blocked it and the bioRxiv fetch needed approval. Its content is unknown.
- No cross-cultural test of the 4-bar or 8-bar norm was found (prior notes reached the same gap).

## 5. Call and response: prevalence by region, structure (overlap, call-to-response length), what is measured against what is claimed

### Takeaway
Call and response is widely *claimed* but barely *measured* in the large cross-cultural corpora read. Savage 2015 folded "alternating" into group performance. Mehr 2019 coded it (`call_response`) but excluded it from analysis and reported no counts. Lomax's Cantometrics Line 1 separates simple from overlapping leader-group alternation and claims overlap is "a leading trait" of sub-Saharan Africa, with no counts on the page read. No measured ratio of call length to response length, and no overlap timing, was found for any tradition.

### Cited Findings
- **MEASURED (absence).** Savage 2015 has no call-and-response feature. Group performance "present" merges mixed, alternating and group singing, at a frequency of 0.741 and κ 0.426 — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/)
- **MEASURED (coded, not reported).** NHS expert annotations include `call_response` ("if more than one singer"), but call and response was excluded from analysis as contextual — [Mehr et al. 2019 SI](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **THEORY ONLY (descriptive coding scheme).** Cantometrics Line 1: simple alternation leader-group (6), group-group (7), overlapping leader-group (8), overlapping group-group (9), interlock (10). Overlap is called "a leading trait" of sub-Saharan African singing and speech; interlock is illustrated by the Mbuti. Examples of simple leader-group alternation are a Hebridean waulking song and French Canadian work song. Examples of overlap are Andros Islands (Bahamas) and a Wolof praise song — [Global Jukebox Line 1](https://theglobaljukebox.org/data/songsofearth/canto_line01.html)
- **THEORY ONLY (historical description, secondary source).** Lining out: a clerk or precentor chants each line of a hymn before the congregation sings it, one line at a time. The congregation's melody is "slow, drawn-out", "often profusely ornamented" and heterophonic. It was outlined by the Westminster Assembly in 1644 "where many in the congregation cannot read". It declined in England and New England in the early 1700s, survived longest in Gaelic psalmody on Lewis, and was last given up in Lowland Edinburgh in 1912. It persists among Primitive and Old Regular Baptists in the southern Appalachians and in informal worship in many African American congregations; Highland influence on the African American practice is disputed. Wikipedia doesn't say whether leader and congregation overlap — [Wikipedia, Lining out](https://en.wikipedia.org/wiki/Lining_out) (citing Dargan 2006, Campbell 2011 and 2012, Miller 2009)
- **Not read.** Sea-shanty structure (solo lines against refrains; halyard against capstan) and its African American and Caribbean links: the fetch needed approval and wasn't made. A search surfaced Royal Museums Greenwich ([RMG, What is a sea shanty?](https://www.rmg.co.uk/stories/topics/what-sea-shanty)) and Wikipedia ([Sea shanty](https://wikipedia.com/wiki/Chanty)) as candidates. Neither was read, so no shanty structure claim is made here.
- Licence: Global Jukebox data licence unconfirmed (section 3). NHS: transcriptions CC BY-NC-SA 4.0; OSF annotations licence unconfirmed.

### Inferences
- **OUR INFERENCE.** For a notes-only engine, call and response is a *form* fact more than a performance fact. It is a fixed short unit (the response) that recurs after each changing unit (the call). In Luthier's terms the response is a "copy" with a fixed rhythm, so it falls under 749.228 (the join before a copy) and 749.234 (lines that share a tune share their bars). A refrain response should keep its bars and rhythm exactly. That is the strongest case for exact rhythmic repeat, in the spirit of 749.257.
- **OUR INFERENCE.** Lining out is an alternation in which the "response" (the congregation's line) carries the same words, sung slower and longer than the call. So the response-to-call length ratio is above 1 in lining out and presumably below 1 in refrain-type work songs. That is a dialect switch, but neither ratio is measured.
- **OUR INFERENCE.** Overlap (Lomax 8 and 9) can't be represented in a single melodic line. It needs two voices, so it falls outside Luthier's present lead-sheet form. In a single line it shows only as the call ending on a weak position while the response enters on the beat.

### Gaps
- No measured prevalence of call and response by region (Africa, diaspora, Europe) was found in any source read. It is countable from Global Jukebox Line 1 (licence unconfirmed) and NHS `call_response` (OSF licence unconfirmed).
- No measured call-to-response length ratio or overlap timing was found for any tradition.
- Shanty and work-song structure wasn't read (approval needed).
- Nketia or Agawu on African call and response weren't read.

## 6. Candidate TESTABLE IDEAS (variables that should hold across metres, with only the weights changing by style)

### Takeaway
The cross-cultural sources give loose floors and one metre-free unit: phrase seconds. They don't give targets. The tests below turn them into countable variables on data the project holds, or names an open source, and say which 749 finding each bears on.

### Cited Findings
- **MEASURED.** Thresholds and base rates used below: motivic patterns (≥20% of notes in a recurring rhythmic pattern) 0.902; phrase repetition (≤8 distinct phrases before a repeat) 0.765; few durations (≤4 values) 0.716; short phrases (<9 s) 0.811 — [Savage et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517223/). Breath-group mean 5.3 s (Western 4.5, non-Western 6.2) — [Savage, Tierney & Patel](https://core.ac.uk/download/74204746.pdf). NHS expert codes for repetition, call and response and macrometer — [Mehr et al. 2019 SI](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf). Lomax Line 18 (phrases before a full repeat) — [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **MEASURED (project counts, open problem only).** These are the targets the tests below speak to: pop 3/4 clips use 6 bar rhythms in a section's first 16 sung bars against the engine's 10; bars on a rhythm already sung are 0.625 against 0.375 (749.259); a two-bar unit repeats the unit two back 0.231 and one back 0.156 in the clips (749.257) — `/home/claude/wm_context/fixlist_v54.md`

### Inferences
Testable ideas (licences of project-held sets not re-checked this pass: Hooktheory clips, the 3/4 and 6/8 lead sheets and OpenScore Lieder are **licence unconfirmed in this pass**. Essen's legal status is "unclear", and music21 distributes it for non-commercial use (prior notes, not re-checked). NHS transcriptions are CC BY-NC-SA 4.0. Global Jukebox and the NHS OSF annotations are licence unconfirmed.)

| # | Variable | Expected direction or value | How to count it, and on what | Bears on | Label |
|---|---|---|---|---|---|
| T1 | Seconds per sung line = bars × beats per bar × 60 / BPM | Median 3.5 to 6.5 s in every metre and style; ≥80% of lines under 9 s; pop and hymn near 4.5 s, folk longer | Hooktheory 3/4 and 6/4 clips (BPM and phrase or lyric-line marks if present); lead sheets with tempo marks; engine output at its set tempo. Essen has no reliable tempo, so skip it or use its tempo marks only where present | 749.226 (bars per line in 3/4 and 6/8), 749.234 | Band MEASURED (Savage; Savage-Tierney-Patel); metre invariance OUR INFERENCE |
| T2 | Bars per line by metre at matched seconds | 3/4 lines take more bars than 4/4 lines (3 to 4 against 2); 6/8 lines take fewer bars than 3/4 lines (about 2) | Essen phrase marks (kern `{ }`) per metre (3/4, 6/8, 2/4, 4/4); lead sheets' lyric lines; compare with T1's predicted bars = target seconds × BPM / (60 × beats per bar) | 749.226, 749.228 (padded fourth bar) | OUR INFERENCE |
| T3 | Distinct phrases (two-bar or four-bar rhythm units) before the first full repeat, per section | ≤8 always (universal floor); pop sections about 2 to 4; Essen strophes about 2 to 4 (AABA-type) | Count unit rhythms in order until one recurs; Hooktheory sections; Essen phrases; lead-sheet sections; engine sections | 749.259, 749.257 | Floor MEASURED (Savage; Lomax Line 18); pop value OUR INFERENCE |
| T4 | Motivic share: share of notes in a bar whose rhythm recurs in the section | Over 0.2 everywhere (floor). Style target taken from the table (clips' 0.625 of bars already sung). Expect folk and hymn ≥ pop | Bar-rhythm strings per section; Essen 3/4 and 6/8; lead sheets; clips; engine | 749.259 | Floor MEASURED; style figure project-counted |
| T5 | Distinct duration values per section | ≤4 in about 70% of songs cross-culturally; expect fewer in 6/8 folk than in pop 3/4 | Count distinct note values (ties merged) per section; Essen, lead sheets, clips, engine | 749.259 (bar-rhythm vocabulary comes from few durations) | MEASURED (Savage, 0.716); metre split OUR INFERENCE |
| T6 | Distinct bar rhythms in a section's first 16 bars, by metre and style | Grows with slots per bar, so 6/8 ≥ 3/4 at equal style; folk ≤ pop; the engine should match its style table (pop 3/4 about 6) | Same counter as 749.259, run on Essen 3/4, Essen 6/8, Essen 4/4, lead sheets 3/4 and 6/8, OpenScore Lieder (strophic songs only) | 749.259, 749.233 (style tables) | OUR INFERENCE |
| T7 | Lag profile of exact rhythm repeats (one back against two back) | Two back > one back in every metre (paired-unit form), as in the clips (0.231 against 0.156) | Two-bar units; lag 1, 2 and 4 exact-match rates; Essen 3/4 and 6/8, lead sheets, Lieder | 749.257 | Clips figure project-counted; generality OUR INFERENCE |
| T8 | Rhythm repeats more than pitch repeats | Share of repeated rhythm n-grams > share of repeated pitch n-grams in every metre corpus (folk and art song figure about 71% against 51%, Mathematics report, not re-checked) | Same n-gram counter on rhythm-only and pitch-only strings; Essen, lead sheets, clips, Lieder, engine | 749.259 ("memory for pitch, none for rhythm") | MEASURED in folk and art song (prior report); metre split OUR INFERENCE |
| T9 | Phrase-final lengthening: last note's duration over the mean in-phrase duration | Over 1 in all metres. A padded bar should be held (long last note) rather than a rest-led gap | Essen phrase ends; lead-sheet line ends; engine line ends with the padded bar | 749.226 (padding), 749.228 | MEASURED tendency (Tierney 2011, prior notes, not re-checked); padding link OUR INFERENCE |
| T10 | Cross-cultural cycle (macrometer) lengths: share of 3, 6, 12 against 2, 4, 8, 16 | Duple multiples dominate (Savage: two-beat subdivision 0.838), but triple cycles present; tests whether "4 bars" generalises as "a cycle of consistent length" | NHS OSF expert annotations `macrometer_2` to `_15`, `micrometer`, by song type (licence unconfirmed: confirm before any download; small table, not raw audio) | 749.256 (4/4 figures used outside 4/4), 749.226 | OUR INFERENCE; underlying codes MEASURED |
| T11 | Call and response as a repeat type: a response unit repeats its exact rhythm and bars each time | Exact rhythmic identity of responses ≈ 1; response shorter than call in work-song type, longer in lining out | NHS `call_response`, `repeat_small` and `repeat_vary` by song type (OSF, licence unconfirmed); Global Jukebox Line 1 by region (licence unconfirmed); in project data, refrain lines in hymns and lead sheets as a proxy | 749.228 (join before a copy), 749.234 (shared bars), 749.257 | Prevalence THEORY ONLY (Lomax); structure OUR INFERENCE |
| T12 | Form type by tradition: share of strophic against through-composed (progressive) against iterative (litany) | Folk and hymn mostly strophic; Lieder include through-composed; pop strophic with a reverting chorus. Luthier forms should declare their type, and repetition weights should follow it | OpenScore Lieder (strophic or through-composed by score structure); Essen (single strophe, so iterative or strophic inside a strophe); Global Jukebox Line 16 (licence unconfirmed) | 749.259, 749.233 | Typology THEORY ONLY (Nettl via Britannica; Lomax Line 16); counts OUR INFERENCE |

### Gaps
- Licences for the project-held Hooktheory clips, the lead sheets and OpenScore Lieder were not re-checked in this pass.
- Whether the Hooktheory clips carry BPM and line or phrase marks for T1 wasn't checked in this reading pass.
- Two fetches couldn't be made because they needed approval: bioRxiv 10.1101/2021.07.15.452556 (phrase timing) and Wikipedia's sea-shanty article. They can be retried when the user is present.
