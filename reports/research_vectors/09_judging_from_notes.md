# Research vector 9: how well can notes alone judge a song

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV9.k. Builds on vectors 1 to 8 in this folder.

## For Jason

Judging chart success from the notes alone is weak everywhere it has been tried: the best notes-only study of 266 chart melodies came out near chance, and even audio and lyrics together reach only about two thirds of the way from chance to perfect, so an honest target for a notes-only judge of hits is modest. The notes do better at the question closest to your idea of greatness, which parts of a tune survive being passed on: in 147 Dutch tune families, short, unsurprising phrases with small steps and repeated motifs lasted best. A famous experiment showed why success is hard to predict at all: when 14,341 people could see what others downloaded, the same songs rose or fell in different "worlds", although the best songs rarely did badly. People agree only moderately about what they like in made things, so a judge should be measured against the average of a large panel, not against single listeners or the charts. The project's own method is strong, but the research points to one weakness worth fixing first: splitting songs by a hash of each song lets the same artist or tune family appear on both sides, which can make a test look better than it is.

## Why this vector

Every earlier vector proposed measures to count on real songs. This vector asks how far any notes-only judge can go: what accuracy published notes-only and audio models reach for success and survival, what ceilings listener agreement and social influence set, and which method faults have misled music prediction before, so the project's rule-first method can be audited against them.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, several only as abstracts, press releases or secondary summaries (marked); check figures against the originals before they enter project documents. Notes (outside the repository): `/home/claude/research_notes/Judging from the notes/` (`success_survival.md`, `ceilings.md`, `pitfalls.md`).

## What the evidence says

### Predicting success and survival

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| 152 melody features in a random forest reached 52.6% accuracy (near chance); one feature, entropy of pairs of contour moves, reached 61% and was higher in hits | UK chart melodies | 266 | Frieler, Jakubowski & Müllensiefen 2015 | MEASURED | Abstract-level only |
| Earworms against matched tunes: 62.5% accuracy; more common contours; melody added to a model already holding popularity and recency | FANTASTIC features plus tempo | 100 vs 100 | [Jakubowski et al. 2017](https://durham-repository.worktribe.com/OutputFile/1371487) | MEASURED | Via summariser |
| Audio and human labels did no better than random for high popularity (3 to 4% F against 3%) | Title database | 32,978 | [Pachet & Roy 2008](https://csl.sony.fr/wp-content/uploads/2008/01/pachet-08c.pdf) | MEASURED | Via summariser |
| Dance-chart hits: AUC 0.65 cross-validated (0.81 on about 40 newest songs); audio AUC 0.66, lyrics 0.68, both 0.69 in another set | Audio and lyrics | 400; about 1,700 | Herremans et al. 2014; Dhanaraj & Logan 2005 | MEASURED | Via summariser |
| 75% accuracy with all features; release year the most influential; chord and rhythm features added little | Audio and metadata | About 11,664 | Zangerle et al. 2019 | MEASURED | Via summariser |
| An inverted U on audio typicality; by our arithmetic the peak sits well below the average song, so nearly all real songs gain from being less typical | Hot 100 | 25,102 | Askin & Mauskapf 2017 | MEASURED; arithmetic OUR INFERENCE | Via summariser; coding direction not checked |
| A 97% hit-prediction claim came from oversampling before splitting; corrected, it was little better than random | Listener physiology | 33 listeners, 24 songs | [Princeton reproducibility critique](https://reproducible.cs.princeton.edu/predicting-hits.html) | MEASURED | Critique only |
| Phrase survival in tune families fell with phrase length (−0.30 per SD) and surprise (−0.24) and rose with small intervals, phrase repetition and motif repetition (+0.08 to +0.10); phrase features explain 5% of variation, 22% with tune family added | Dutch folk song phrases | 9,639 phrases, 147 families | Janssen, Burgoyne & Honing 2017 | MEASURED | Via summariser |
| In related folk melodies, notes are added or dropped more often than replaced; replacements go to neighbouring notes; rhythmically and functionally strong notes change least | Cross-cultural folk melodies | 10,062 melodies, 328 pairs | Savage et al. 2022, Current Biology | MEASURED | Abstract only |
| 13 hymn texts appear in all 28 hymnals surveyed; under 20% of late-1800s hymns survive today (texts, not tunes) | Hymnals | 4,905 hymns | Coote, reported in Christianity Today 2011 | MEASURED (secondary) | Via summariser |

No study links melodic features to cover counts or to hymn-tune survival, and no symbolic hit study has more than about 300 songs.

### Ceilings: agreement and social influence

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| One rater's agreement with the rest: faces .85, landscapes .60, architecture .38 to .40, artwork .31 (no music in the study) | Liking ratings | Vessel et al. 2018, recomputed | [Bruder et al. 2024](https://pure.mpg.de/rest/items/item_3620661_2/component/file_3620662/content) | MEASURED (second-hand) | Via summariser |
| Voice liking: agreement .36 to .54; same-rater repeat r = .49; 25 to 41% of variance shared | Sung and spoken performances | 62 | Same | MEASURED | Via summariser |
| A cappella excerpts: liking agreement between raters very low (α .07 to .10), yet excerpt means agreed r = .85 across experiments; acoustic features explained R² .016 overall, about .09 per person | 96 excerpts | 326 + 42 | [Sci. Rep. 2024](https://dx.doi.org/10.1038/s41598-024-58924-9) | MEASURED | Via summariser |
| Agreement between countries for harmony (ρ .28) and melody (.25), against shape and colour (.84) | 10 countries | 4,835 | [arXiv 2502.14439](https://arxiv.org/html/2502.14439v2) | MEASURED (preprint) | Via summariser |
| Social influence raised inequality and unpredictability; the best songs rarely did poorly, the worst rarely well, anything else was possible; knowing independent appeal cut prediction error only about 16% | MusicLab, 48 songs | 14,341; 17,271 | [Salganik, Dodds & Watts 2006](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf); [Salganik & Watts 2009](https://www.princeton.edu/~mjs3/salganik_watts09.pdf) | MEASURED | Via summariser |
| Within social worlds, rank agreement with quality rose over time; a fake popularity lead was erased in 7 of 7 pairs | MusicLab reanalysis and new experiment | 5,068 | [van de Rijt 2019](https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Van-de-Rijt/Self-Correcting-Dynamics-in-Social-Influence-Processes.pdf) | MEASURED; self-correction THEORY | Via summariser |
| Perceived emotion predicted from audio with cross-validated R² .70 to .85 where raters agreed almost perfectly; in a benchmark with low rater reliability, valence predictions reached only r .15 to .20 | Film music; MediaEval | 116 raters; 1,802 items | Eerola et al.; [MediaEval benchmark](https://access.archive-ouverte.unige.ch/access/metadata/9dcab615-91cb-4230-af00-329ddef4f060/download) | MEASURED | Via summariser |
| From MIDI alone, four-way emotion accuracy .684 (chance .25), about the same as from audio | Pop piano clips | 1,087 | [EMOPIA](https://arxiv.org/pdf/2108.01374) | MEASURED | Via summariser |
| Judges of children's compositions agreed .73 (theorists) to .04 (composers) | 11 compositions | — | Hickey 2001 | MEASURED | Abstract only |

### Method faults that have misled music prediction

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Keeping each artist on one side of the split cut genre accuracy by 8 to 17 points and erased significant differences between methods; without it, 48.8% of nearest neighbours were by the same artist | Genre set | 729 songs, 128 artists | [Flexer 2007, ISMIR](https://archives.ismir.net/ismir2007/paper/000341.pdf) | MEASURED | Via summariser |
| A benchmark held 5% exact repeats and 9.3% mislabels; separating artists cut accuracy 7 to 25 points | GTZAN | 1,000 | [Sturm 2014, JNMR](https://ar5iv.labs.arxiv.org/html/1306.1461) | MEASURED | Via summariser |
| A system scoring 88% fell to chance after small tempo changes, because labels tracked tempo | Rhythm set | — | [QMUL press release](https://www.qmul.ac.uk/news/latest-news/2015/se/how-music-listening-programs-can-be-easily-fooled.html) | MEASURED | Press release |
| 90 to 93% of cover-version groups in two benchmarks recur in a new corpus that splits by whole work | Cover corpora | 935 of 1,000; 1,555 of 1,692 | [Discogs-VI](https://arxiv.org/html/2410.17400v1) | MEASURED | Via summariser |
| Music training's effect on cognition fell to about zero with active controls and bias correction; an absolute-pitch memory finding replicated at about half size with large lab differences | Meta-analysis; 6-lab replication | 54 studies; 277 | [Sala & Gobet 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7683441); [Frieler et al.](https://research.gold.ac.uk/id/eprint/10162) | MEASURED | Full; abstract |
| At 150 songs a half and a pass level of .005, the smallest correlation detectable with 80% power is about r = .29 (about .21 at 300); at a true r = .2, power is about 0.36 at 150 and 0.75 at 300 | Fisher-z calculation | — | — | THEORY (calculation) | Computed |

## Suggestions for the maintainer

These are mostly about method. Each audit item says whether the method as this report understands it (PREDICTION file before the join, split halves by md5 hash, power stated before the join, pass level .05/K, marks never rewritten, shuffled-surrogate nulls) already has it. Where the project already does more than this report knows, the item can be closed with a line saying so.

- **RV9.1 Split by group, not by song.** Hash on an artist key or tune-family key (combined where they overlap), not on the song, so no artist or family appears in both halves; report how many cross the split (target zero). This is the change most likely to alter a result, given the artist-filter findings.
- **RV9.2 Fold duplicates and covers first.** Remove exact and near-duplicate transcriptions and treat versions of one work as one unit before splitting.
- **RV9.3 A newer-song hold-out.** Fix each rule on older songs and confirm on newer ones as a second set, since release year dominated every success model.
- **RV9.4 Power at the true N.** State power at the corrected pass level using the number of independent groups (artists or families), not songs, and name the smallest effect that would matter. At a few hundred songs, effects much below r = .2 cannot be seen.
- **RV9.5 A way to read a miss.** Add an equivalence test against that smallest effect (or a Bayes factor), so a miss reads as "no effect" or "inconclusive", not just "missed".
- **RV9.6 Clustered surrogates.** Shuffle within artist, era or genre blocks, so the null keeps the data's grouping.
- **RV9.7 Nuisance baseline.** Report a model with only era, genre, fame, tempo and key; a notes measure must beat that, not just chance.
- **RV9.8 Negative controls and horse tests.** An outcome the notes should not predict, and checks that marks hold under transposition, tempo change and a change of transcription source (this repeats RV8.6 as a method rule).
- **RV9.9 Survivorship base rate.** Draw comparison ("not kept") songs from the same source as kept ones, without regard to outcome, and report the base rate.
- **RV9.10 Honest targets.** Judge against a large panel's average, reported as a fraction of the panel's own reliability, and do not expect a single-listener agreement above about .3 to .5. For chart success from notes alone, plan for an AUC near 0.60 to 0.65 in matched same-era, same-genre designs; treat anything near 0.75 or above on new artists as a likely leak until shown otherwise. Survival of phrases within tune families (short, unsurprising, small steps, repeated motifs) is the outcome the notes predict best, and is closest to the project's own definition of greatness.

## Gaps

No study of liking or quality (as opposed to emotion) predicted from MIDI or scores against crowd ratings; no study linking melodic features to covers or hymn-tune survival; no song-level variance split of song against listener for melodies; the full Frieler 2015 chapter and Interiano 2018 figures; Gelman and Loken 2013 (cited from general knowledge, not read here); Krumme et al. 2012 (bot check, not bypassed); McBride and Fitch 2026 excluded because its Irish corpus is very likely drawn from TheSession.
