# Survival and spread of melodies in oral traditions (cultural evolution of melody), and open data to measure it

Scope note: 19 tool calls were used. Several sources could only be read at abstract level, and one terms-of-use page (hymnary.org/terms) could not be fetched because it needed an approval nobody gave. Anything below marked "UNVERIFIED (prior knowledge)" comes from the researcher's background knowledge, not from a page read this session. It sits only in Inferences or Gaps and must be checked before anyone relies on it.

Correction to the brief: the Savage et al. 2022 folk-song alignment paper was published in **Current Biology**, not PNAS (see Q1).

## Q1. Which notes and positions mutate or stay stable across variants? (Savage et al. 2022; tune families; Meertens/MTC; Janssen, van Kranenburg)

### Takeaway
Across English and Japanese folk songs, notes with stronger rhythmic functions are less likely to change. Changes cluster where they matter least, substitutions go mostly to neighbouring scale degrees, and insertions/deletions outnumber substitutions. In Dutch songs, phrases that are short, early in the song, repeated, built on expected material, and made of small intervals vary least. These predictors explain only a moderate share of the variation.

### Cited Findings
- Full citation: Savage, P. E., Passmore, S., Chiba, G., Currie, T. E., Suzuki, H., & Atkinson, Q. D. (2022). "Sequence alignment of folk song melodies reveals cross-cultural regularities of musical evolution." *Current Biology* 32(6), 1395–1402.e8. doi:10.1016/j.cub.2022.01.039 — [ANU research portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- Corpus: 10,062 folk song melodies from Japanese and English (British/American) traditions, each modelled as a sequence over an alphabet of 12 scale degrees. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- 328 pairs of highly related melodies were identified and analysed for mutations. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- Note changes were more likely when they had smaller effects on the melody. Notes with stronger rhythmic functions were less likely to change. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- Substitutions were most likely between neighbouring notes. Insertions/deletions ("indels") were more common than substitutions, the reverse of the usual pattern in genetic evolution. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- The results held in both the English and Japanese samples despite large differences in scales and tonal systems. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- Popular coverage: Scientific American podcast, "Researchers analyzed folk music like it was mutating DNA." — [Scientific American](https://www.scientificamerican.com/podcast/episode/researchers-analyzed-folk-music-like-it-was-mutating-dna-they-found-amazing-parallels-between-life-and-art/)
- Janssen et al. (2017), Frontiers in Psychology 8:621, "Predicting Variation of Folk Songs: A Corpus Analysis Study on the Memorability of Melodies." Dutch folk songs; variation measured by a pattern-matching method that finds each phrase's occurrences in the song's variants. — [Frontiers text](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text); [PDF](https://pure.uva.nl/ws/files/14327605/fpsyg_08_00621.pdf)
- Janssen et al. 2017 results (abstract level): shorter phrases varied less, phrases earlier in the melody varied less, phrases with highly expected melodic material varied less, and phrases with smaller pitch intervals varied less. Repetition count and motif repetitivity were tested too. The predictors explain variation "to a moderate degree", and a large share of the variance stays unexplained. — [Frontiers text](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text)
- Janssen PhD thesis (ILLC DS-2018-01), "Retained or Lost in Transmission? Analyzing and Predicting Stability in Dutch Folk Songs." It defines stability as "a melody's resistance to change in transmission" and uses the Meertens Tune Collections. Phrase length, position, and number of repetitions explain some stability. Expected material and recurring motifs have some predictive value. A considerable share is unexplained, but the predictors indicate that "transmission changes are not random." — [ILLC eprints](https://eprints.illc.uva.nl/id/eprint/2150/)
- A related paper exists with the title "Harmonic factors of melodic stability in oral transmission" (SysMus14 proceedings). It was not read. — [Goldsmiths journals](https://bjmh.gold.ac.uk/index.php/sysmus14/article/view/235)
- MTC-ANN contains 360 melodies in 26 tune families, with annotations (v1.1, v2.0.1). — [Meertens Tune Collections](https://www.liederenbank.nl/mtc/); [Utrecht DSpace report](https://dspace.library.uu.nl/handle/1874/346322)

### Inferences
- The cross-cultural core (two very different tonal systems) suggests that metrically strong, structurally important notes act as a "skeleton" that survives. Ornamental, unstressed, and passing material is the most mutable part. For a notes-only scorer, the metrically strong skeleton is the part to study as the "grammar".
- Because indels outnumber substitutions, variants are best compared with alignment methods that allow gaps (Needleman-Wunsch style), not with note-by-note position matching.
- The Dutch results show a familiar memory profile (short, early, repeated, expected, stepwise), but the effect is moderate. Notes-only features will not explain most of the variance in stability.
- UNVERIFIED (prior knowledge): Bertrand Bronson, *The Traditional Tunes of the Child Ballads* (4 vols, Princeton, 1959–1972), gathers thousands of tune variants grouped under the 305 Child ballads. Samuel Bayard's tune-family concept (1950s; "Prolegomena to a study of the principal melodic families of British-American folk song") holds that a few large families account for much of the Anglo-American repertoire. Neither was read this session.

### Gaps
- The Savage et al. full text was not retrieved (the PNAS URL failed, and the paper is not in PNAS). Missing: per-position mutation probabilities, rates for stressed vs unstressed notes, the musical vs linguistic rate comparison, and the data/code licence. Savage's GitHub/OSF repository was not checked.
- Janssen 2017 odds ratios and coefficients, and the numbers of phrases and tune families used, were not obtained (abstract only).
- Bronson and Bayard: no primary source was read. The digitisation and licence status of Bronson's tunes was not checked.
- Olthof and van Kranenburg on motif stability were not reached.

## Q2. Transmission-chain and iterated-learning experiments: what do melodies converge to, and how large are the effects?

### Takeaway
In the largest iterated-singing study (Anglada-Tort et al. 2023, US and India), random melodies passed through 10 generations of singers became shorter, more arch-shaped, built on smaller and more discrete intervals, lower in entropy, and easier to copy. The attractors depended on culture, the voice as production channel, and memory load. Transmission makes melodies more structured and more learnable. It does not lead to one universal set of intervals.

### Cited Findings
- Anglada-Tort, Harrison, Lee & Jacoby (2023), *Current Biology*, "Large-scale iterated singing experiments reveal oral transmission mechanisms underlying music evolution." 1,797 participants across 12 experiments, 3,424 melodies transmitted, recruited on Amazon Mechanical Turk. US (Exps 1–9, 11) and India (Exps 10, 12). — [Goldsmiths PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf); [Cambridge page](https://cms.mus.cam.ac.uk/publications/anglada-tort-singing/)
- Experiment 1: 590 chains × 10 generations = 5,900 singing trials (188 US participants). — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- The share of intervals larger than 7 semitones fell from 36.38% [95% CI 32.66, 40.09] at baseline to 11.90% [8.06, 15.74] by the last generation. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Intervals clustered into discrete peaks near integer semitone values (e.g., about ±4.8 and ±7.1 semitones). Flat contours evolved into arch shapes, and most 5-tone melodies fell into two arch-like contour types. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Length: mean melody length fell. 6–7-tone melodies became most common, and 10–12-tone melodies nearly disappeared (variable-length experiment, 4–12 tones). — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Interval entropy and copying error both fell significantly over generations, so melodies became more structured and easier to transmit. Transmitted melodies also moved toward US pleasantness ratings, which peak at the octave, fifth, and fourth. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Production constraint: melodies passed through a slider drifted toward large intervals (peaks near ±12), and sung melodies drifted toward small intervals. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Memory constraint: 10 s and 5 s interference produced smaller intervals and faster entropy reduction than no interference. Mean interval size was about 2 semitones smaller under interference. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Culture: mean absolute interval was 3.25 [2.93, 3.57] semitones in India vs 5.71 [5.55, 5.86] in the US. US peaks sat near the fifth and fourth, Indian peaks near the major second and minor third. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Social vs individual transmission: Jensen-Shannon divergence between the US and Indian distributions was 0.17 [0.13, 0.22] under social transmission and 0.05 [0.03, 0.06] under individual transmission. Individual transmission produced more diverse, less structured melodies. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Musicians and non-musicians produced broadly similar distributions (Fig. S6). The paper reports no standardised effect sizes (e.g., Cohen's d), only bootstrapped CIs and regression trends. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Data, code, and simulations are on OSF (doi:10.17605/OSF.IO/UANGD). The article is CC BY 4.0. No separate data licence is stated in the paper. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- Press coverage: [Oxford news](https://www.ox.ac.uk/node/8151505); [MPI Empirical Aesthetics](https://www.aesthetics.mpg.de/en/research/former-departments-and-research-groups/research-group-computational-auditory-perception/news/news-rg-cap-detail/article/unchained-melody-1.html); [ScienceDaily](https://www.sciencedaily.com/releases/2023/03/230323103336.htm)

### Inferences
- The lab result agrees with the field data in Q1: oral transmission strips out large leaps and long, unstructured material and keeps a compact, low-entropy, arch-contoured core. That is the strongest available evidence for a "transmission-friendly grammar". The grammar is partly culture-specific (India vs US attractors) and partly constrained by the body (voice vs slider).
- Chains were 10 generations of short melodies (3–12 tones), so the findings apply to motifs and phrases, not whole songs.
- UNVERIFIED (prior knowledge), still to be confirmed with primary sources: Jacoby & McDermott (2017, *Current Biology*) used iterated rhythm reproduction and found integer-ratio priors in US and Tsimane' (Bolivia) participants that differed by culture. A larger follow-up (Jacoby et al., *Nature Human Behaviour*, 2024) covered about 15 countries. Ravignani, Delgado & Kirby (2016, *Nature Human Behaviour*) found that drumming rhythms passed down chains developed rhythmic "universals" (isochrony, few duration categories, small-integer ratios). Lumaca & Baggio (2017, *Artificial Life*) ran melodic signalling games over generations and found increasing structure and learnability. Verhoef (2012) ran slide-whistle iterated learning and found the emergence of combinatorial structure.

### Gaps
- Only the first 100,000 of 163,417 characters of the Anglada-Tort PDF were read. Supplementary effect sizes may sit in the remainder.
- No primary source was read for Jacoby & McDermott, Ravignani 2016, Lumaca & Baggio, or Verhoef. Their numbers and effect sizes are not in these notes.

## Q3. Memorability: which notes-only features predict remembering a melody?

### Takeaway
Distinctiveness relative to a corpus, motivic complexity, note density, and contour changes affect recognition memory for novel melodies. Earworm tunes have common global contours, uncommon gradients between melodic turning points, and faster tempi. In short, melodies that stick are typical in overall shape but distinctive in local detail.

### Cited Findings
- Müllensiefen, D., & Halpern, A. (2014). "The role of features and context in recognition of novel melodies." *Music Perception* 31(5), 418–435. Features were computed context-free and relative to the test set and a pop corpus. Some features predicted both implicit and explicit memory. Motivic complexity relative to the pop corpus affected explicit and implicit memory differently. Rarer motives relative to the test set predicted hits, while rarer motives relative to the corpus predicted false alarms. Other named predictors: note density and relative number of contour changes. — [Goldsmiths record](https://research.gold.ac.uk/id/eprint/10838); [PDF](https://eprints-gro.gold.ac.uk/10838/1/PSY-Mu%CC%88llensiefen2014.pdf)
- Jakubowski, K., Finkel, S., Stewart, L., & Müllensiefen, D. (2017). "Dissecting an earworm: Melodic features and song popularity predict involuntary musical imagery." *Psychology of Aesthetics, Creativity, and the Arts* 11(2), 122–135. About 3,000 survey respondents. 100 frequent earworm tunes were matched to 100 never-named tunes on popularity and style and compared on 83 melodic features. Earworm tunes had more common global contours, less common average gradients between turning points, and faster tempi. Chart success and recency also predicted earworm status. — [Goldsmiths record](https://research.gold.ac.uk/19405); [Durham repository](https://durham-repository.worktribe.com/OutputFile/1371487)
- Janssen et al. 2017 frame folk-song stability directly as melodic memorability: expected material and small intervals mean less variation (see Q1). — [Frontiers](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text)

### Inferences
- Combining the three studies: a melody that survives seems to need a typical skeleton (common contour, expected tonal material, small intervals) plus some local distinctiveness (rarer motives, unusual gradients) that makes it recognisable. A grammar scorer could treat this as a typicality-distinctiveness balance measured against a corpus of the same tradition.
- These features are corpus-relative. "Typical" must be defined against the specific tradition (pop corpus, Dutch corpus, and so on). That fits the brief's requirement to weigh every culture equally: build a background model per tradition.
- UNVERIFIED (prior knowledge): Halpern & Bartlett's work on melody memory (e.g., a 2010 chapter in *Music Perception*, Springer Handbook of Auditory Research) reports a "mirror effect" and weak explicit recognition for novel melodies. Not checked.

### Gaps
- Effect sizes and classification accuracies for both Müllensiefen & Halpern 2014 and Jakubowski 2017 were not in the abstracts. The full PDFs (links above) hold them.
- All memorability studies found here used Western participants and stimuli (UK and US pop). No cross-cultural memorability study was found this session.

## Q4. Survivorship: how can forgotten songs be studied, and which datasets hold both survivors and non-survivors?

### Takeaway
The best natural survivor/non-survivor contrast is any index that records every printing or collecting of an item over time. Examples are the Roud index (about 250,000 references to about 25,000 songs, with singer, place, and date), hymnary.org "instances" (each appearance of a hymn/tune in a hymnal), and the Meertens tune families (many variants vs singletons). Songs or tunes with one reference are the non-survivors.

### Cited Findings
- Roud Folk Song Index: about 250,000 references to nearly 25,000 songs, with about 25,000 Roud numbers (closely related variants share one number). It combines the Broadside Index (printed sources before 1900, cheap print to about 1920) with field recordings from 1900–1975, and cross-references Child and Laws numbers. Records include source singer, locality, date noted, and publisher, searchable over about a dozen fields. — [Wikipedia: Roud Folk Song Index](https://en.wikipedia.org/wiki/Roud_Folk_Song_Index)
- Hosting: the Vaughan Williams Memorial Library (EFDSS) website. Until early 2006 it was sold on CD subscription. — [Wikipedia](https://en.wikipedia.org/wiki/Roud_Folk_Song_Index); [VWML help](https://www.efdss.org/vwml-catalogues-and-indexes/vwml-help)
- Hymnary.org defines an "instance" as "a hymn or 'number' in a hymnal or other collection", which usually has a text and a tune, though it may have one without the other. Counting instances per tune across hymnals and dates is therefore a direct reprint count. — [Hymnary.org: Definition of terms](https://hymnary.org/wiki/definition_of_terms)
- Hymnary.org has a browsable instance listing (e.g., hymnary.org/instances?page=N). — [Hymnary instances](https://hymnary.org/instances?page=60)
- Background on the scope of the index: "Hymnary.org: a comprehensive index of hymns and hymnals" (Project MUSE). — [Project MUSE](https://muse.jhu.edu/article/489876/pdf)
- MTC-FS-INST-2.0 holds 18,618 vocal and instrumental pieces from oral and written sources. MTC-FS-1.0 holds 4,120 vocal folk songs (2,503 oral, 1,617 written). MTC-INST-1.0 holds 2,368 instrumental tunes from 18th-century Dutch manuscripts and prints. — [Meertens Tune Collections](https://www.liederenbank.nl/mtc/)

### Inferences
- Roud is a lyric/song index, not a melody corpus. It gives the outcome (how many references, places, decades) for a song, but the tunes must come from elsewhere: Bronson, VWML digitised manuscripts, or MTC for Dutch. Joining via Child number (Bronson) or via Roud number on Wikipedia's "List of folk songs by Roud number" is the realistic bridge for English-language material. — [Wikipedia list by Roud number](https://en.wikipedia.org/wiki/List_of_folk_songs_by_Roud_number)
- Hymn tunes are probably the cleanest notes-plus-survival dataset in existence. Tunes are named, the music is often public domain, and each printing is dated. A tune printed once in 1850 and never again is a measurable non-survivor. The caveat is that institutional choices (editors, denominations) drive selection, not purely oral love.
- Biases: collectors preferentially took down "good" or old songs, so singletons in folk indexes may be under-collected rather than forgotten. Broadside printings, unlike oral collecting, count commercial uptake.

### Gaps
- No study was found this session that explicitly compares melodic features of survivors vs non-survivors using Roud or hymnary counts. That looks like a genuine opening.
- Whether hymnary.org links instances to actual tune scores (notes) at scale, and whether it offers a bulk export, was not confirmed.

## Q5. Candidate open sources for survival/spread counts, with licences and AI terms

### Takeaway
Of the sources checked, only the Meertens Tune Collections has a verified, explicit open licence (CC BY-NC-SA 3.0) with notes and tune-family labels. Its page says nothing about AI. Roud and hymnary.org are the richest survival indexes, but their terms of use were NOT verified this session and must be read by a human before any automated or AI processing.

### Cited Findings
- **Meertens Tune Collections (Netherlands)**: licensed "Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported", rights holder Meertens Instituut, citation of a report requested. The page does not mention AI, machine learning, or text-and-data mining. Collections: MTC-FS-INST-2.0 (18,618), MTC-FS-1.0 (4,120), MTC-INST-1.0 (2,368), MTC-ANN-2.0.1 (360 melodies, 26 tune families, annotated), MTC-LC-1.0 (4,830), MTC-OGLAUDIO-1.0 (7,178 mp3), MTC-OGLSCANS-1.0 (3,754 scans). — [Meertens Tune Collections](https://www.liederenbank.nl/mtc/)
- MTC was expanded with about 18,000 Dutch songs (news item). — [The Low Countries](https://the-low-countries.com/article/meertens-tune-collections-expanded-with-18-000-dutch-songs)
- **MTCFeatures** (van Kranenburg): precomputed melodic feature sequences for the MTC and the Essen Folksong Collection, on Zenodo (v1.1, 22 Nov 2019) and PyPI. — [Zenodo 3551003](https://zenodo.org/records/3551003); [MTCFeatures docs](https://pvankranenburg.github.io/MTCFeatures/introduction.html); [PyPI](https://pypi.org/project/MTCFeatures/1.1/)
- **Polifonia FoNN** (folk n-gram analysis, v2.0.1) is a tool release on Zenodo for folk-tune pattern analysis. — [Zenodo 10697952](https://zenodo.org/records/10697952)
- **Roud Folk Song Index / VWML**: hosted by EFDSS. Scale as in Q4. The Wikipedia page states no licence or bulk download. — [Wikipedia](https://en.wikipedia.org/wiki/Roud_Folk_Song_Index); [VWML services](https://www.efdss.org/vwml-about-us/services); [VWML projects](https://www.efdss.org/vwml-about-us/vwml-projects/current-projects)
- **Hymnary.org**: the definitions page does not state licence or download terms. The footer links to a Copyright page, and a separate FAQ explains why some copyrighted material is hidden. Hymnary offers embeddable "widgets". — [Definition of terms](https://hymnary.org/wiki/definition_of_terms); [Copyright FAQ](https://hymnary.org/node/42829); [Widgets](https://hymnary.org/widgets)
- **TheSession.org**: excluded per the brief (its licence forbids AI processing). Not used here.

### Inferences
- MTC's NC-SA licence permits non-commercial research and requires share-alike for derivatives. If Luthier or ZenEng is ever commercial, using MTC data in it would need permission from Meertens. Pure research analysis fits the licence.
- UNVERIFIED (prior knowledge), licences to be checked before use:
  - Essen Folksong Collection (Schaffrath; about 8,000+ melodies, mostly German, plus Chinese and other European subsets, with region metadata). It is distributed via KernScores/Humdrum and bundled in music21. The licence is believed to be research or academic use, with no explicit CC terms.
  - Global Jukebox (Lomax Cantometrics; about 5,000+ recordings from about 1,000 societies). Its data repository on GitHub/D-PLACE is believed to be CC BY-NC.
  - Densmore's Native American recordings at the Library of Congress are largely public domain as US federal or old material. The terms for individual tribal cultural heritage need ethical consultation.
  - Bronson's printed volumes are in copyright (Princeton UP).
  - Library of Congress American Folklife Center collections often carry "no known restrictions" statements item by item.
  - Chinese folk songs appear within Essen (Han, Shanxi, Natmin subsets).
- Each of these needs its terms page read for AI/TDM clauses, as was done for TheSession.

### Gaps
- **hymnary.org terms of use: not retrieved** (the fetch needed an approval that went unanswered). Still unknown: AI/scraping prohibitions and any API or data export. Read https://hymnary.org before use.
- **Roud/VWML terms of use: not retrieved.** Still unknown: AI/TDM clauses, bulk access, and whether EFDSS grants research datasets on request.
- Essen, Global Jukebox, Densmore/LoC, Bayard (Penn State collection), and Chinese collections: no terms pages were read this session.
- The Savage et al. 2022 dataset licence (English/Japanese aligned melodies) was not checked. It would be the most directly useful cross-cultural variant dataset.

## Synthesis: candidate notes-only measures that predict survival/stability, and a ranked list of outcome sources

### Takeaway
The evidence points to a consistent "transmission-friendly" profile: a metrically strong, stable skeleton; small, discrete, stepwise-biased intervals; arch contours; low interval entropy; short, repeated, early-established phrases; and corpus-typical global shape with some local distinctiveness. The best open outcome data are MTC tune families (verified licence), then hymn-tune reprint counts and Roud reference counts (terms still to be verified).

### Cited Findings
Candidate notes-only measures, each tied to its evidence:
1. **Skeleton weight**: share of melodic information carried on metrically strong positions. Rhythmically strong notes mutate less. — [Savage et al. 2022](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
2. **Interval economy**: mean absolute interval and share of intervals >7 semitones (transmission cut the latter from 36% to 12%). Smaller intervals predict less variation. — [Anglada-Tort 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf); [Janssen 2017](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text)
3. **Interval-category entropy** (low = more transmissible). — [Anglada-Tort 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
4. **Arch contour** of phrases. — [Anglada-Tort 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
5. **Phrase length, phrase repetition, early placement of the main material**. — [Janssen 2017](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text); [Janssen thesis](https://eprints.illc.uva.nl/id/eprint/2150/)
6. **Expectancy**: mean probability of notes under a corpus model (e.g., IDyOM-style n-gram) of the same tradition. — [Janssen 2017](https://public-pages-files-2025.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/text)
7. **Typicality-distinctiveness balance**: global contour commonness vs rarity of local motives and turning-point gradients, relative to the tradition's corpus. — [Jakubowski 2017](https://research.gold.ac.uk/19405); [Müllensiefen & Halpern 2014](https://research.gold.ac.uk/id/eprint/10838)
8. **Neighbour-substitution robustness**: how far the melody's identity survives simulated stepwise substitutions and indels on weak notes. This is an in-silico transmission test using the mutation spectrum from Savage et al. — [Savage et al. 2022](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)

Ranked outcome sources for "survives and spreads" (best first):
1. **Meertens Tune Collections (MTC-FS-INST-2.0, MTC-ANN)**: 18,618 melodies with notes, tune-family groupings (26 families annotated in MTC-ANN), oral and written sources. CC BY-NC-SA 3.0, with no AI clause stated on its page. Outcome = tune-family size and variant spread. — [liederenbank.nl/mtc](https://www.liederenbank.nl/mtc/)
2. **Hymnary.org instance counts per tune**: dated reprints across hymnals and centuries, a direct survivor vs one-off contrast. **Terms unverified.** — [Definition of terms](https://hymnary.org/wiki/definition_of_terms)
3. **Roud Folk Song Index**: about 250,000 references to about 25,000 songs, with singer, place, and date, so references, localities, and decades can be counted per Roud number. Lyric-level only, and **terms unverified**. — [Wikipedia](https://en.wikipedia.org/wiki/Roud_Folk_Song_Index)
4. **Savage et al. 2022 English/Japanese corpus** (10,062 melodies, 328 related pairs): cross-cultural variant data. Licence not checked. — [ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
5. **Anglada-Tort 2023 OSF data** (doi:10.17605/OSF.IO/UANGD): lab transmission outcomes, US and India. Useful for validating measures 2–4, not for real-world survival. — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
6. **MTCFeatures (MTC + Essen feature sequences)**: ready-made features. Essen regions could serve as a geographic-spread proxy. Licence to check. — [Zenodo](https://zenodo.org/records/3551003)

### Inferences
- A practical first test for Luthier: in MTC-FS-INST, compute measures 1–8 per melody and correlate them with the size of the melody's tune family, the number of distinct places, and the year span. Then repeat on hymn tunes against hymnary instance counts, once the terms are cleared. Two very different traditions, one oral-Dutch and one print-Anglo, would test whether the "grammar" generalises.
- The "every culture weighed equally" requirement is poorly served by what was verified here (Dutch, English/British-American, Japanese, US/India lab). Cross-cultural survival counts outside Europe and East Asia remain the main data gap.
- Caveat for the Rosetta Stone conjecture: the Anglada-Tort results show attractors that differ by culture (US fourths and fifths vs Indian seconds and thirds). So the "correct grammar" is likely a set of shared constraints (memory, voice, metre) that produce different surface grammars in each culture, not one universal interval set.

### Gaps
- No verified, openly licensed source counts survival or spread for African, South Asian, Middle Eastern, Indigenous American, or Oceanian song traditions. Global Jukebox and Densmore are candidates, but their licences are unverified.
- No study was found that predicts real-world survival (reprint or variant counts) from notes alone. The existing work predicts within-family stability or memorability, which is related but not the same outcome.
