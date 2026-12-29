# FINDINGS: singing back after one and two hearings

**Date:** 28 December 2026  
**Question from maintainer (18:58 ET):** Is there published data on how well people sing back a melody after one hearing, after two, after more? For each source: what was measured, on whom, and how much was read; does the figure needed by A14 exist?

## Answer in brief

**There is published repeated-hearing melodic-recall data, including trials after each of as many as six hearings. But I have not found a published estimate of the exact A14 quantity: for a defined melody line, the probability that a person sings the entire line wholly correctly after exactly one hearing, after exactly two hearings, and after j hearings.**

The closest direct paradigms are Sloboda and Parker's six-hearing recall study (known here through later descriptions) and Silas & Müllensiefen (2023), which recorded up to six sung recalls from 31 adults. They quantify the length and similarity of recalled melodies across attempts, not the probability of a wholly correct line. Other studies score note/interval accuracy or whole-line recall, but do not isolate the required one-versus-two-hearing probability curve.

This distinction matters mathematically. A mean note accuracy, melodic similarity score, or number of notes recalled is not (P(j)), the probability that the whole defined line is correct. In particular, a line with 90% note accuracy is not a 90% chance of being wholly correct.

## What A14 actually needs

The ledger's A14(ii) defines (P(j)) as the chance of singing a line right after (j) hearings. Its return condition is:

[
P(j) > jP(1)
]

for some (j). For a second hearing, the decisive comparison is (P(2)>2P(1)). The outcome must be operationalized as a whole line correct (or a clearly defined unit with all required components correct), not similarity or average note accuracy.

A14 also assumes lines are strangers, treats a slip as final, and does not model recovery or spacing. Those are limitations of the theorem's application, not reasons to substitute a different dependent variable.

## Source-by-source evidence

### 1. Silas, S., & Müllensiefen, D. (2023). “Learning and Recalling Melodies: A Computational Investigation Using the Melodic Recall Paradigm.” *Music Perception*, 41(2), 77–109. Published online/issue December 2023. DOI: https://doi.org/10.1525/mp.2023.41.2.77

**Access:** Full author manuscript inspected via the authors' ResearchGate full-text copy, including the abstract, introduction, stimulus/method sections, analysis, results discussion, limitations and conclusion. Publisher page and metadata also checked; publisher full text itself is subscriber-only. Supplementary material is referenced (online supplement with stimulus material) but was not separately retrieved.

**Participants/material:** 31 adults, 21–38 years (M=26.43, SD=4.43), recruited from undergraduate psychology and musicology courses at the University of Hamburg. Instrumental training ranged 0–25 years (M=7.91, SD=7.44). Fourteen pop songs supplied 28 melodies, 15–48 notes each; melodies were 9–21 seconds. Participants heard 14 melodies (seven MIDI/piano and seven audio excerpts) and could hear each up to six times, singing back immediately after each hearing.

**What was measured:** Algorithmic similarity between target and sung recall (including edit-distance and structural/tonal/intervallic similarity measures), number of notes sung on each attempt, and participants' self-ratings of accuracy/confidence on a 1–7 scale. They were instructed to continue until they judged their recall perfect or until six attempts. The authors emphasize that attempt length increases across hearings and that this is an important driver of similarity.

**Results relevant here:** Sung recalls generally grew longer across attempts and overall similarity improved. The study argues that length/working-memory constraints are the main driver for melodies long enough to require multiple attempts; target melody length predicts similarity via attempt length more strongly than the tested melodic features. The paper discusses the earlier Sloboda–Parker observation that the ratio of correctly recalled notes to sung notes stayed approximately constant across six attempts while the total number of sung notes increased; thus the number of errors also increased as more material was attempted.

**Why it does NOT supply A14's figure:** The dependent variable is graded similarity, not the binary event “the entire line is correct.” The task allows recalls of varying length and participants' own stopping judgments; the analysis does not report (P(1)), (P(2)), or (P(j)) for wholly correct lines. The abstract's “up to six attempts” must not be paraphrase as six exact independent hearings followed by an objectively perfect performance.

**MEL/A14 value:** Best contemporary repeated-hearing singing dataset found. It supports progressive accumulation of a longer recall, but cannot establish that a second hearing more than doubles the chance of a whole line being correct.

### 2. Sloboda, J. A., & Parker, H. (1985), six-hearing melodic recall study, as described in later literature

**Access:** Not located/read as an original full publication in this pass. The description was checked in Silas & Müllensiefen (2023) full author manuscript and in secondary accounts. Do not cite this as an independently verified original full-text source until the original bibliographic record is found.

**Participants/material/procedure (secondary report):** Eight participants; one 30-note Russian folk melody; each participant heard it up to six times and sang it back after each hearing, yielding 48 trial recalls. The melody was unfamiliar but had a tonal organization familiar to Western listeners. The participants included trained and untrained musicians.

**What was measured:** Manually analyzed sung recalls, including structural/phrase, metric and harmonic features, and intervallic/rhythmic detail.

**Reported results:** Phrase, metric and harmonic structure appeared relatively early; intervallic and rhythmic details remained inaccurate over later attempts. Sung recalls lengthened substantially over the six attempts, but the ratio of correctly recalled notes to total sung notes stayed approximately constant. In the 48 recalls, no rendition was error-free.

**Why it does NOT supply A14's figure:** No objective whole-line correctness probabilities after exactly one and two hearings are reported in the secondary account. One melody and eight people also provide a narrow base. The observation that no whole rendition was perfect after up to six attempts is relevant but not a numerical (P(j)) curve for lines.

**MEL/A14 value:** This is the clearest historical demonstration that hearing-by-hearing sung recall was collected, but the published summary points to partial, structurally organized recall rather than a clean whole-line learning curve.

### 3. Racette, A., & Peretz, I. (2007). “Learning lyrics: To sing or not to sing?” *Memory & Cognition*, 35(2), 242–253. DOI: https://doi.org/10.3758/BF03193445. Full text: https://peretzlab.ca/wp-content/uploads/2020/12/racette_peretz_2007.pdf

**Access:** Full 12-page article read, including both experiments, methods, results, discussion and references.

**Experiment 1:** 36 university students, half musicians. Participants learned unfamiliar songs in three presentation/response conditions. The adaptive learning procedure began with one whole-song familiarization, then presented lines incrementally and tested recall of four, six or eight lines when participants reached an 80% word-recall threshold. This was primarily a lyrics-learning experiment, not a controlled one-hearing/two-hearing melody test.

**Experiment 2:** 12 participants (drawn from available participants; no professional singers) focused on musical recall. They learned the same six songs used in Experiment 1, but each participant encountered three songs not learned in Experiment 1. An adaptive procedure was used. For the melody-alone condition, participants were asked to recall all eight lines because note-production accuracy could not be judged online. The full eight-line song was not a single fixed one-hearing versus two-hearing comparison.

**What was measured:** Two independent musicians transcribed final sung recalls. For Experiment 2, the note score used notes agreed on by both raters (89% of 565 notes produced); pitch intervals/directions were assessed, rhythm was excluded because inter-rater agreement was low. Table 7 reports note percentages: combined word+melody condition M=58.8%, SE=9.5; melody alone M=50.9%, SE=6.4. The study also counts lines recalled.

**Results/limits:** In Experiment 2, most participants did not reach the end of the song when singing on /la/ (9 of 12 did not go beyond line four), whereas most reached the end when reciting lyrics (7 of 12). Task repetition improved singing compared with Experiment 1, but there was no controlled count of exact exposures to each melody line, and the adaptive sequence varied by participant. This is not (P(1)) versus (P(2)).

**MEL/A14 value:** A useful objective example of note scoring and whole-line/whole-song coverage. It also warns that lyrics and melody impose separable memory/production demands. But the protocol cannot yield the A14 hearing-count curve.

### 4. Pauws, S. (2003). “Effects of song familiarity, singing training and recent song exposure on the singing of melodies.” Full conference/workshop paper hosted by Johns Hopkins University: https://jscholarship.library.jhu.edu/bitstreams/862582fe-b0c3-48cb-acd3-07f66cb12648/download

**Access:** Full paper read (PDF, 643 extracted lines), including methods, scoring and results. The accessible manuscript does not make a conventional journal/volume citation clear; cite as a 2003 research paper unless the proceedings record is confirmed.

**Participants/material:** 18 adults (eight conservatory singing students with at least five years of formal training; ten untrained laboratory colleagues), ages 18–41. Twelve Beatles songs were used; participants selected two familiar and two less familiar songs. They sang a self-selected memorable passage twice from memory, then heard the original recording once and sang the same passage a third time. Thus this is two self-generated recall attempts before one new source exposure, not two controlled hearings of a novel melody.

**What was measured:** Starting-pitch tuning, pitch contour accuracy, interval accuracy, and tempo relative to the original recording, with objective acoustic transcription and alignment.

**Results:** The second self-generated rendition (after the first sung attempt, but without hearing the target again) showed no improvement attributable to reflection on one's own performance. After listening once to the original recording, both trained and untrained singers improved in some measures; trained singers adopted the correct pitch more successfully. Familiar songs were reproduced better than less familiar songs. The authors report that contour was reproduced similarly by trained and untrained participants, while trained singers were more accurate in interval detail.

**Why it does NOT supply A14's figure:** Participants already knew the Beatles songs to varying degrees; the first “hearing” was not controlled. The two initial performances were memory repetitions, not stimulus exposures. The study reports feature-specific accuracy, not whole-line exactness or (P(1))/(P(2)).

**MEL/A14 value:** Particularly useful counterevidence against equating another attempt with another hearing. Repeating one's own imperfect output once did not improve measured singing; a fresh target exposure did.

### 5. Dalla Bella, S., & Berkowska, M. (2009). “Singing proficiency in the majority: Normality and ‘phenotypes’ of poor singing.” *Annals of the New York Academy of Sciences*, 1169, 99–107. DOI: https://doi.org/10.1111/j.1749-6632.2009.04558.x. Open manuscript: https://dallabella-lab.ca/wp-content/uploads/2023/01/Dalla-Bella-Berkowska_2009_Singing-Proficiency-in-the-Majority.pdf

**Access:** Full 9-page article read, including method, results, discussion and tables.

**Participants/material:** 39 occasional singers (29 women, 10 men), ages 19–39 (M=25.9), with no formal musical training. They sang three familiar melodies from memory at a natural tempo, then imitated the same melodies after they were presented at a slow tempo with a metronome.

**What was measured:** Acoustic measures of pitch interval errors, contour errors, interval deviation, initial pitch, tempo, timing errors and temporal variability.

**Results:** 26/39 (67%) made fewer pitch-interval errors in the repetition/imitative condition than in memory production; 4/39 (10%) showed no change and 9/39 (23%) worsened. Mean pitch-interval errors were 4.4 in production versus 3.3 in repetition; time errors 0.9 versus 0.7. Slower tempo and immediate target presentation improved accuracy for many, but not all, participants.

**Why it does NOT supply A14's figure:** The target melodies were familiar, and the design compares memory production with immediate imitation after presentation, not first versus second exposure to a novel line. It measures error counts and pitch/time features, not the probability of a whole line being exact.

**MEL/A14 value:** Demonstrates large individual variation and separable pitch/time accuracy. A universal (P(j)) is unlikely to be an adequate empirical summary without defining the population and task.

### 6. Berkowska, M., & Dalla Bella, S. (2009). “Reducing linguistic information enhances singing proficiency in occasional singers.” *Annals of the New York Academy of Sciences*, 1169, 108–111. DOI: https://doi.org/10.1111/j.1749-6632.2009.04774.x

**Access:** Abstract and conference abstract read; full four-page article was not retrieved in this pass.

**Participants/material:** 39 occasional singers imitated three familiar melodies with lyrics and on /la/, and also sang them from memory.

**What was measured/results:** Acoustic pitch and temporal accuracy. Imitation improved accuracy relative to singing from memory, and singing on /la/ reduced pitch interval/contour errors relative to lyrics. The effect is attributed as possibly reflecting reduced memory load or motor entrainment.

**Why it does NOT supply A14's figure:** No repeated-hearing probability curve and no all-or-nothing whole-line measure in the accessible account.

### 7. Mantell, J. T., & Pfordresher, P. Q. (2013). “Vocal imitation of song and speech.” *Cognition*, 127(2), 177–202. DOI: https://doi.org/10.1016/j.cognition.2012.12.008

**Access:** Abstract and bibliographic metadata read; publisher full text is access-restricted.

**Methods/results available:** Four experiments examined vocal imitation of spoken sentences and sung melodies, including pitch-time trajectories and removal of phonetic information. Participants imitated melodies more accurately than speech in absolute pitch, but not relative pitch or overall duration; phonetic information facilitated imitation.

**Why it does NOT supply A14's figure:** The accessible report is about imitation fidelity, not learning after controlled one, two and subsequent hearings. It is a useful production confound/source of individual differences, not a hearing-count curve.

## Cross-source synthesis

The evidence is consistent on one broad point: sung recall is not a simple all-or-nothing readout of what has been learned. As attempts accumulate, people often sing more of the target, while interval and rhythmic details remain imperfect. Some studies find better accuracy after immediate imitation than from memory, but that is not the same as learning a new melody across repeated exposures.

Three distinct quantities recur in the literature:

1. **Coverage/attempt length:** how many notes or lines the person attempts.
2. **Conditional accuracy:** among the notes/intervals they attempt, how many are correct.
3. **Whole-unit success:** whether every required note in a predefined line is correct.

Only the third directly matches A14's (P(j)). The studies found here mostly report the first two, or report a final line/whole-song recall under an adaptive procedure. They do not provide a common dataset with objectively scored (P(1)), (P(2)), … for the same lines and listeners.

The Sloboda–Parker result is particularly cautionary: recalls get longer, but the correct-note proportion can remain approximately stable, so adding notes may add errors as well. A rising similarity score therefore cannot be assumed to mean that the chance of a wholly correct line has risen at the same rate.

## Does the required figure exist?

**Not in the sources located in this pass.** There are data from repeated hearings and sung recalls, but no verified published table/curve estimating the probability that a whole defined melody line is sung exactly right after one, two, three, … controlled hearings. The maintainer's A14 question remains open.

The closest source to pursue for raw data is Silas & Müllensiefen (2023): it has repeated sung recalls for 31 people across 28 melodies and up to six hearings, but its published analysis targets graded similarity and attempt length. It may be possible to ask the authors whether their archived/available data allow exact line segmentation and a strict all-notes-correct recoding; that would be a new data analysis, not a result already reported. No contact has been made and nothing has been sent outward.

## Implications for the ledger and MEL

- A14 remains a mathematically stated conditional theorem, but its empirical premise has not been measured in the form required.
- Do not substitute note accuracy, edit-distance similarity, number of recalled notes, or self-rated perfection for (P(j)).
- The current literature does not warrant saying that two hearings more than double the chance of a whole line being sung correctly.
- A more careful future reading could inspect the Silas & Müllensiefen online supplement and seek the original Sloboda–Parker source, but neither gap should be hidden by citing the paper as though it reports the desired probability.
- The distinction between a fresh exposure and self-rehearsal is important: Pauws (2003) found no benefit on the second self-generated recall, whereas fresh listening to the original could improve later performance.

## Strongest doubt

The exact all-or-nothing criterion may be too severe for real musical transmission: a singer can preserve contour, rhythm, tonal center, and phrase identity while missing notes. A14 deliberately asks about a line sung wholly right, so the theorem is crisp, but its relevance to ordinary singing and song transmission depends on whether listeners treat a nearly correct line as functionally “given back.” That is a separate empirical question and must not be smuggled into (P(j)).

## References and next leads

- Sloboda, J. A., & Parker, H. (1985): original study referred to by Silas & Müllensiefen; exact original publication details remain unverified. Secondary description: 30-note Russian folk melody, eight participants, up to six hearings.
- Silas, S., & Müllensiefen, D. (2023). *Music Perception*, 41(2), 77–109. https://doi.org/10.1525/mp.2023.41.2.77
- Racette, A., & Peretz, I. (2007). *Memory & Cognition*, 35(2), 242–253. https://doi.org/10.3758/BF03193445
- Pauws, S. (2003). “Effects of song familiarity, singing training and recent song exposure on the singing of melodies.” Full manuscript: https://jscholarship.library.jhu.edu/bitstreams/862582fe-b0c3-48cb-acd3-07f66cb12648/download
- Dalla Bella, S., & Berkowska, M. (2009). *Annals of the New York Academy of Sciences*, 1169, 99–107. https://doi.org/10.1111/j.1749-6632.2009.04558.x
- Berkowska, M., & Dalla Bella, S. (2009). *Annals of the New York Academy of Sciences*, 1169, 108–111. https://doi.org/10.1111/j.1749-6632.2009.04774.x
- Mantell, J. T., & Pfordresher, P. Q. (2013). *Cognition*, 127(2), 177–202. https://doi.org/10.1016/j.cognition.2012.12.008
- Silas & Müllensiefen cite earlier melodic recall work by Oura & Hatano (1988), Zielinska & Miklaszewski (1992), and Sloboda & Parker (1985); these are next backward-citation leads for exposure-by-exposure recall data.


## Addendum — further primary-source audit (28 December, evening)

After the initial report, I retrieved and read the full Racette & Peretz (2007) and Dalla Bella & Berkowska (2009) papers, and the full Mantell & Pfordresher (2013) article. This improves the source-reading ledger and sharpens what can and cannot be inferred.

### 8. Racette & Peretz (2007): exact exposure schedule is adaptive, not a fixed hearing curve

**Citation:** Racette, A., & Peretz, I. (2007). Learning lyrics: To sing or not to sing? *Memory & Cognition, 35*(2), 242–253. https://doi.org/10.3758/BF03193445. Full article: https://peretzlab.ca/wp-content/uploads/2020/12/racette_peretz_2007.pdf

**Full-text audit:** Full 12-page article read, including both experiments, methods, results, tables, discussion and references.

This source is relevant, but the earlier summary needs a sharper description of its adaptive design. In Experiment 1, 36 university students (18 musicians, 18 nonmusicians) learned unfamiliar French songs. Participants first heard the whole song excerpt once for familiarization; then individual lines were presented and repeated. Once the first four lines had been repeated, participants had to recall those four without another hearing. If they recalled more than 80% of the words, lines 5–6 were introduced and rehearsed, followed by recall from the beginning; if they again exceeded 80%, lines 7–8 were introduced and the entire excerpt was recalled. The number of repetitions was thus adaptive and varied with performance, not a fixed one-versus-two exposure manipulation.

Experiment 2 involved 12 of the original participants, six musicians and six nonmusicians, who returned 11 months later. They learned three songs not used for them in Experiment 1, again with an adaptive procedure. In the melody-alone condition, participants were asked to recall all eight lines because the experimenter could not score note production online. The later scoring was based on 565 sung notes (raters agreed on 89%); the main reported result was percentage of correct notes, not the probability of a whole line sung without error. Nine of 12 participants did not get beyond line four in singing on /la/. The note-recall means were 58.8% when singing words and notes together and 50.9% when singing notes alone; these are average note percentages, not whole-line success rates.

**A14 relevance:** This is a useful reminder that the task itself can determine what "one hearing" means. Participants received an initial whole-song exposure and then variable line-level repetitions, with advancement governed by word recall. It cannot be used as a P(1)/P(2) curve for melody lines. It also shows that word recall and melody recall can be weakly related and that singing melody and lyrics together may impose separable demands.

### 9. Dalla Bella & Berkowska (2009): complete performances, but familiar songs and immediate imitation

**Citation:** Dalla Bella, S., & Berkowska, M. (2009). Singing proficiency in the majority: Normality and “phenotypes” of poor singing. *Annals of the New York Academy of Sciences, 1169*, 99–107. https://doi.org/10.1111/j.1749-6632.2009.04558.x. Full paper: https://dallabella-lab.ca/wp-content/uploads/2023/01/Dalla-Bella-Berkowska_2009_Singing-Proficiency-in-the-Majority.pdf

**Full-text audit:** Full nine-page article read, including method, results, tables, discussion and references.

Thirty-nine occasional singers without formal musical training (29 women, 10 men; ages 19–39) sang three familiar melodies from memory: the 32-note melody of “Brother John,” the first 25 notes of “Jingle Bells,” and the first 20 notes of “Sto lat.” They then imitated the same melodies after they had been presented twice at a slow tempo with a metronome. All 39 participants produced complete performances in both tasks (117 renditions per task). The researchers scored pitch-interval errors, contour errors, pitch deviation, timing errors and temporal variability.

The slow imitation task improved average pitch and time accuracy. But the design is not a repeated-learning curve: the songs were familiar before the experiment, the second task is immediate imitation after two presentations, and the paper reports group distributions and error measures rather than the fraction of whole melodies sung exactly right. The fact that all participants produced a complete performance does not mean all performances were note-perfect.

**A14 relevance:** This is a good example of the distinction between completeness of attempt and correctness of every note. It also reveals a major confound in many everyday singing measures: a singer may know the tune but still produce inaccurate intervals or timing. It cannot supply P(j).

### 10. Berkowska & Dalla Bella (2009): lyrics change the accuracy of imitation

**Citation:** Berkowska, M., & Dalla Bella, S. (2009). Reducing linguistic information enhances singing proficiency in occasional singers. *Annals of the New York Academy of Sciences, 1169*, 108–111. https://doi.org/10.1111/j.1749-6632.2009.04774.x

**Read status:** Publisher abstract and full bibliographic record inspected; full four-page article not retrieved in this pass.

The study used 39 occasional singers who sang three familiar melodies from memory and imitated the same melodies after presentation, both with lyrics and on /la/. Acoustic measures showed fewer pitch-interval and contour errors when participants sang on a syllable than with lyrics. The authors discuss reduced memory load and/or motor entrainment as explanations.

**A14 relevance:** It reinforces that the probability of a perfectly sung line is affected by whether the singer must also retrieve words. But it does not compare fixed exposure counts or report whole-line success.

### 11. Mantell & Pfordresher (2013): imitation is not learning from repeated hearings

**Citation:** Mantell, J. T., & Pfordresher, P. Q. (2013). Vocal imitation of song and speech. *Cognition, 127*(2), 177–202. https://doi.org/10.1016/j.cognition.2012.12.008. Full text: https://www.acsu.buffalo.edu/~pqp/pdfs/Mantell%26Pfordresher_2013_cognition.pdf

**Full-text audit:** Full 25-page article inspected, including four experiments, methods, analyses, results, discussion and references.

Four experiments compared immediate vocal imitation of short spoken and sung sequences, with and without phonetic information. Participants listened to a target and attempted to reproduce its pitch-time trajectory. The article reports that song imitation was more accurate than speech for absolute pitch, but not relative pitch or overall duration; phonetic information facilitated imitation in both domains. The pooled individual-differences analyses included 148 participants.

This is not a memory acquisition paradigm. It tests immediate imitation after a target presentation, not what remains after one hearing versus two or six separated learning-and-recall cycles. It is useful for separating vocal-motor fidelity from memory, but it cannot estimate P(j).

## Revised source-reading ledger

- **Racette & Peretz (2007):** full 12-page article now read. Earlier note about the adaptive schedule is confirmed; exposure count varies by participant and line, and the outcome is note percentage/line coverage, not P(j).
- **Dalla Bella & Berkowska (2009):** full nine-page article now read. Complete performances are obtained, but target songs are familiar and the second task is immediate imitation after two presentations; no whole-line-perfect probability is reported.
- **Mantell & Pfordresher (2013):** full 25-page article now read. It is an imitation study, not a repeated-exposure memory curve.
- **Berkowska & Dalla Bella (2009):** abstract/record only; do not describe as a full-text audit.
- Other source statuses remain as recorded above.

## Final refinement

The evidence base is richer than a simple "not found" answer: there are objective, complete-performance tasks, adaptive repeated-line learning tasks, and six- or ten-attempt sung-recall paradigms. But each changes at least one critical element—familiarity, task, exposure schedule, line definition, or scoring rule. None of the inspected papers reports the fixed-line, exact-all-notes-correct probability after each controlled hearing that A14 requires.

The strongest immediate empirical caution is therefore not merely that no P(j) table was found. It is that **complete performance, note accuracy, and remembered melodic identity are experimentally separable**. A14's all-or-nothing event is mathematically clean, but its empirical relevance must not be claimed from any one of those neighboring measures.
