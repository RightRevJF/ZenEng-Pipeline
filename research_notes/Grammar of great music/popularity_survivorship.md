# Musical features vs popularity, longevity and covers; survivorship bias; licence-permitted outcome data (for Luthier, notes-only greatness judge)

Scope note for the report writer: nearly all quantitative work found is on Anglo-American (US/UK) charts or Western European art music. Non-Western notes-level popularity studies were searched for and essentially not found (see Q5). Two pages could not be fetched at the end of the session (MusicBrainz data licence page; data.discogs.com) because a permission prompt went unanswered; those licence claims are flagged as unverified.

## Q1. Hit song science: what do features (especially notes-level) achieve, and what is the ceiling?

### Takeaway
Audio-feature hit prediction sits near chance to modest (AUC about 0.55 to 0.67; "high popularity" not learnable at all in Pachet & Roy), and the few symbolic (notes-level) studies explain roughly 7% of variance in a related outcome (recognisability). Chart-success effects of musical "typicality" are statistically real but practically small (about half a week on the chart per SD).

### Cited Findings
- Pachet & Roy 2008 (ISMIR): 32,978 titles with 632 human labels (HiFind), 49 generic + 98 Sony-proprietary acoustic features, RBF-SVMs. Popularity min-F (specific / generic / human labels / letters-of-title control / random): Low 35/36/41/32/27; Medium 34/36/37/28/22; **High 3/4/3/3/3**. Authors: these gains over random "are not meaningful"; popularity "cannot be learned" from these features; closing line "Hit song science is not yet a science, but a wide open field." Western commercial catalogue. — [Pachet & Roy 2008](https://csl.sony.fr/wp-content/uploads/2008/01/pachet-08c.pdf)
- Note the letters-of-the-song-title control scored almost as well as acoustic features (e.g. Low 32 vs 35/36), a useful baseline-design idea for Luthier. — [Pachet & Roy 2008](https://csl.sony.fr/wp-content/uploads/2008/01/pachet-08c.pdf)
- Herremans, Martens & Sörensen (dance hits): UK Official Charts dance top 40 (Oct 2009 to Mar 2013; 759 unique songs) and Billboard dance top 10 (1985 to 2013; 3,361 songs); 139 Echo Nest audio features after removing artist metadata. Top 10 vs positions 30 to 40: AUC 0.53 (C4.5) to **0.65** (logistic regression); 0.67 best (D2); accuracy about 64%. An out-of-time split gave AUC 0.81, which the authors themselves suggest may be partly coincidental. — [Herremans et al., arXiv 1905.08076](https://ar5iv.labs.arxiv.org/html/1905.08076)
- Ni et al. 2011 ("Hit song science once again a science?"): UK top 40, top 5 vs 30 to 40, shifting perceptron on Echo Nest features, "more optimistic" results; Herremans et al. criticise it as very short with little methodological detail. No numbers obtained. — [Herremans et al. summary](https://ar5iv.labs.arxiv.org/html/1905.08076)
- Interiano et al. 2018 (Royal Society Open Science): more than 500,000 songs released in the UK 1985 to 2015; happiness and brightness decline, sadness rises slightly, songs become less "male"; successful songs are happier, more party-like, less relaxed and more "female"; random forests on acoustic features, then with a "superstar" variable (artist recently charted). Exact AUCs not retrieved (PMC page behind a captcha). — [eScholarship record](https://escholarship.org/uc/item/96b901t6); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990848)
- Askin & Mauskapf 2017 (American Sociological Review): about 27,000 Billboard Hot 100 songs, 1958 to Mar 2016 (25,102 with Echo Nest data); 11 audio attributes; typicality = cosine similarity to all songs charting in prior 52 weeks (mean .81, SD .06). Inverted-U for peak position (linear 7.672, squared −6.805) and weeks on chart (squared −1.570, p<.05). Practical size: a song 1 SD less typical stays about **11.5 vs 11 weeks**. Sample is charting songs only (authors acknowledge selection bias). — [Askin & Mauskapf 2017 PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf)
- Van Balen, Burgoyne et al. 2015 (ISMIR), "Hooked!" game: 973 players, 321 Western pop songs 1930s to present, 1,715 segments; outcome = speed of recognition. Symbolic subset (99 transcribed songs, FANTASTIC features): Melodic Repetitivity β = 0.12 [0.06, 0.19], Melody/Bass Conventionality β = 0.07. **Marginal R²: symbolic .07; audio .06 (same 99 songs); combined .10**; conditional R² (with song random effects) about .46. — [Van Balen et al. 2015](https://eprints-gro.gold.ac.uk/17202/1/Vanbalenetal_ISMIR_2015.pdf)
- Mauch, MacCallum, Levy & Leroi 2015 (Royal Society Open Science): about 17,000 Billboard Hot 100 recordings 1960 to 2010, audio harmonic and timbral "topics"; three stylistic revolutions about 1964, 1983, 1991. Descriptive (evolution), not a popularity predictor. — [arXiv 1502.05417](https://arxiv.org/abs/1502.05417)
- Serrà et al. 2012 (Scientific Reports 2:521): patterns stable for 50+ years ("high degree of conventionalism"), restriction of pitch transitions, homogenisation of timbre, rising loudness. Descriptive. — [arXiv 1205.5651](https://arxiv.org/abs/1205.5651)
- Hamilton & Pearce 2024 (Scientific Reports): new symbolic melody dataset from US charts 1950 to 2023; melodic "revolutions" 1975 and 2000 (smaller 1996), each a significant drop in complexity; melodies less complex and more note-dense over time. Descriptive, US only. — [DOAJ record](https://doaj.org/article/9eb38d27179742bf933a40a4d1f37afd)
- A Stanford CS229 student project predicted hits from MIDI features (not peer-reviewed; numbers not retrieved). — [Wang 2014](https://cs229.stanford.edu/proj2014/Kedao%20Wang,%20Predicting%20Hit%20Songs%20with%20MIDI%20Musical%20Features.pdf)

### Inferences
- Across designs, feature-only discrimination of hit vs near-hit is about AUC 0.55 to 0.67, and the only notes-level variance estimate found is about 7% (for recognisability, not covers). The project's own within-artist chord-repetition effect (about −0.04) is in the same small-effect regime, so it is consistent with the literature rather than a failure.
- Hit-vs-near-hit comparisons (top 10 vs 30 to 40) are already conditioned on charting; they test fine gradations among survivors, which depresses AUC. A notes-only judge may do better at the extremes (see MusicLab) than in the middle.
- Inverted-U (optimal differentiation) appears in Askin & Mauskapf and in Simonton's classical data (Q3), making "distance from period norm" a better candidate feature than raw complexity. This needs a period-specific reference corpus, not a global one.

### Gaps
- Exact Interiano et al. AUCs with and without the superstar variable (page captcha-blocked).
- Ni et al. 2011 numbers; no full text obtained.
- No peer-reviewed study found using symbolic melody features to predict covers or long-run streaming directly.

## Q2. MusicLab (Salganik, Dodds & Watts 2006): luck vs quality, and the ceiling it implies

### Takeaway
Social influence raised both inequality and unpredictability; quality bounded only the extremes ("the best songs rarely did poorly, and the worst rarely did well, but any other result was possible"). A notes-only judge should be expected to sort tails, not to rank the middle.

### Cited Findings
- Design: 14,341 participants in two experiments (7,149 and 7,192); 48 songs by unknown bands; about 20% in an independent condition, 80% split across eight independent "social influence worlds" (about 700 each). Experiment 2 sorted songs by download count (stronger social signal). — [Salganik, Dodds & Watts 2006, Science](https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf)
- All eight social worlds were more unequal (Gini) than the independent world in both experiments (p<0.01; p<0.001); unpredictability was higher under influence and higher still in experiment 2. Exact Gini values are only in the figure. — [same](https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf)
- Quality (independent-condition market share) is positively related to success on average, but same-quality songs had a wide range of outcomes; the relationship was more convex under strong influence. Best songs were the most unpredictable by market share; intermediate songs by rank. — [same](https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf)

### Inferences
- MusicLab "quality" is itself a revealed preference by naive listeners, i.e. the best case a notes-only judge could hope to recover. Even perfect recovery of that quality would leave large outcome variance, so the ceiling for predicting realised success is well below 1, and lowest for the very best songs' market share.
- Covers are a social process too (musicians cover prestigious artists; Q3), so covers inherit cumulative-advantage noise. Within-artist designs (as the project used) partly control prestige.

### Gaps
- Exact quality-success correlation coefficients were not in the fetched text. Follow-ups worth reading: [Predictability in an unpredictable artificial cultural market (arXiv 0908.1320)](https://arxiv.org/pdf/0908.1320); [On the optimality and predictability of cultural markets with social influence (arXiv 1505.02469)](https://arxiv.org/pdf/1505.02469), which argue early-market signals restore some predictability (not fetched).

## Q3. Longevity and covers: covers networks, jazz standards, classical survival, Simonton

### Takeaway
Covers are extremely concentrated (power-law; 22% of artists ever covered, top 0.1% get 41% of versions) and driven by genre, language and prestige. Simonton found an inverted-U between opening-melody originality and classical theme fame across 15,618 themes; a small 2022 replication on 428 Romantic pieces found no relation. Jazz re-recording shows canon formation depends on network position, not just the music.

### Cited Findings
- Ortega 2021 (PLOS ONE): SecondHandSongs scraped Jan 2020 (about 788k covers, 96k originals); network of 106,095 artists and 855,650 cover versions. Power-law indegree (α ≈ 2.94). Only **22% of artists have been covered; top 100 artists (0.1%) account for 41% of versions**. Most covered: Beatles (16,825), Duke Ellington (10,564), Bing Crosby (7,011), Bob Dylan (5,986), Thelonious Monk (4,860). Covers per artist rose from about 1.07 (1910s) to 18.18 (1950s), fell to 9.68 (2010s): pre-1950s covering as reworking (jazz standards), post-1950s as tribute. Genre affinity is the main criterion, language second, nationality relevant. **63% of artists English-speaking**; SecondHandSongs may underrepresent flamenco, raï, afrobeat; Brazilian and French clusters visible. Data on OSF (osf.io/6j2ru). — [Ortega 2021](https://pdfs.semanticscholar.org/f132/4479f4f0d56a4014d98322613582fdd56f11.pdf)
- Discogs-VI (ISMIR 2024): from the July 2024 Discogs dump (described as "under a Public Domain license"), 1,911,611 versions in 348,796 cliques; YouTube-matched subset 493,049 versions / 98,785 cliques. Clique = same normalised title + shared writer. Caveats: title variants split works, rule-based matching weak across languages, no reported geographic or language breakdown. — [Discogs-VI, arXiv 2410.17400](https://arxiv.org/html/2410.17400v1)
- Jazz (Tom Lord Discography counts, undated table): Body and Soul 2,088 recordings, St. Louis Blues 1,847, Summertime 1,709; jazz compositions led by Caravan 1,532, 'Round Midnight 1,524, Take the "A" Train 1,434; rank 100 is 265. — [Owsley, UMSL](https://www.umsl.edu/~owsleydc/tune_rank.htm)
- Phillips 2011 (AJS), jazz canon 1897 to 1933: jazz from structurally disconnected cities was re-recorded more often, especially hard-to-categorise recordings, though original music was less likely to come from such cities. Re-recording is the outcome, i.e. a covers measure with first recordings as the denominator. — [Columbia Business School abstract](https://business.columbia.edu/faculty/research/jazz-and-disconnected-city-structural-disconnectedness-and-emergence-jazz-canon); book: [Phillips, Shaping Jazz (Princeton)](https://press.princeton.edu/isbn/9780691150888)
- Simonton's method (as described in the 2022 replication): originality = 1 − (mean of the two-note transition probabilities over the **first five transitions, i.e. the first six notes** of each theme), probabilities taken from the whole theme corpus. Fame = frequency the theme is heard in performance or recording (a composite from performance and recording frequency). Reported relation: **curvilinear inverted-U**; replication paper cites Simonton's R² = 0.48 (the model behind that figure is not specified there). Simonton 1986: originality rises with age and in periods of biographical stress. — [arXiv 2210.12201](https://arxiv.org/pdf/2210.12201)
- Primary Simonton sources located: "Melodic structure and note transition probabilities: a content analysis of 15,618 classical themes" (Psychology of Music, 1984) — [SAGE](https://journals.sagepub.com/doi/10.1177/0305735684121001); "Thematic fame, melodic originality, and musical zeitgeist" (1980) — [ResearchGate](https://www.researchgate.net/publication/232455231_Thematic_fame_melodic_originality_and_musical_zeitgeist_A_biographical_and_transhistorical_content_analysis); "Computer content analysis of melodic structure" (1994) — [SAGE](https://journals.sagepub.com/doi/10.1177/0305735694221003); Beethoven 105 compositions (Empirical Studies of the Arts 1987) — [SAGE](https://journals.sagepub.com/doi/abs/10.2190/B94K-CP9N-VUT8-RLKH)
- 2022 replication: 428 Romantic MIDI pieces (Kunst der Fuge; six composers), originality over all notes, popularity = Google hit counts: r = −0.034, R² ≈ 0.001, no inverted-U. Its reported "R² = 0.523" is uncentered (no constant) and not comparable to Simonton's. Not a strong test: small n, crude popularity proxy, transition table built from the same pieces. — [arXiv 2210.12201](https://arxiv.org/pdf/2210.12201)
- New York Philharmonic Performance History: CC0 1.0, 1842 to present, more than 23,000 performances, XML/JSON, fields composerName, workTitle, movement, date, soloists, conductor, venue. — [GitHub nyphilarchive](https://github.com/nyphilarchive/PerformanceHistory)

### Inferences
- Simonton's measure is cheap to reimplement for Luthier (bigram surprisal of the opening six notes, against a period-matched reference corpus), and his inverted-U agrees in form with Askin & Mauskapf's chart result, which is the strongest cross-domain hint in this literature of a recurring "grammar" (familiar-but-not-too-familiar).
- Covers depend strongly on language, genre and prestige; notes-only judges should be evaluated within-genre and within-language, and within-artist or within-songwriter as the project did.
- The pre-1950s "reworking" era (jazz standards, Tin Pan Alley) is where covers most directly reflect the song (notes and words) rather than a recording; it is the cleanest test bed for notes-to-covers.

### Gaps
- Simonton's exact coefficients and the variables in the R² = 0.48 model were not read in the primary papers (paywalled); need the 1980/1984 full texts to confirm the inverted-U shape and turning point.
- Da-TACOS (ISMIR 2019) details were not fetched — [paper](https://archives.ismir.net/ismir2019/paper/000038.pdf).
- No study found on Spotify-era "evergreen" longevity (streams of old songs) linked to symbolic features.

## Q4. Survivorship bias: designs and datasets that include the forgotten

### Takeaway
Most corpora (PDMX, Lakh, Hooktheory, Rolling Stone lists, SecondHandSongs originals) are survivor-selected. Denominators of "everything that was made or released then" exist in a few places: chart runs (all entrants), copyright registrations, hymnal printings, orchestra programmes, and discographies of first recordings.

### Cited Findings
- Askin & Mauskapf explicitly note their sample includes only charting songs (selection bias), arguing it is not large enough to overturn results. — [Askin & Mauskapf 2017](https://Www.Gwern.net/doc/culture/2017-askin.pdf)
- CoCoPops (ISMIR 2023, CC-BY-4.0): 398 songs with expert melody + harmony transcriptions, from the McGill Billboard Hot 100 sample and Rolling Stone 500 (RS200); 145,822 note onsets; the two sources overlap by only 15 songs; 95% of songs 1956 to 1991. Pairs chart-sampled songs with critic-canon songs. — [Arthur & Condit-Schultz 2023](https://archives.ismir.net/ismir2023/paper/000027.pdf)
- Catalog of Copyright Entries: NYPL project transcribed registrations (book volumes 1923 to 1969) and renewals (1923 to 1977, plus all classes 1978 to 1991) as public-domain data on GitHub. Music (Part 5) inclusion is not stated. — [NYPL CCE about](https://cce-search.nypl.org/about)
- Music Part 5 volumes are scanned on Internet Archive (e.g. Jul to Dec 1961; 1964). — [archive.org 1961](https://archive.org/details/catalogofcopyrig3155libr/); [archive.org 1964](https://archive.org/details/catalogofcopy19643185libr/); US Copyright Office historical records programme digitising over 9 million record pages — [LoC blog 2023](https://blogs.loc.gov/copyright/2023/09/digitizing-over-9-million-historical-record-pages-and-counting/)
- PDMX ratings: of about 254,077 scores only 14,182 (5.6%) have non-zero ratings (2.83 to 4.98 stars), and dedup kept the highest-rated arrangement. Ratings come from MuseScore users who chose to transcribe a work, a survivor-selected sample. — [PDMX, arXiv 2409.10831](https://arxiv.org/html/2409.10831v2)
- NY Phil records every performance including works played once and never again (more than 23,000 performances since 1842), giving a natural denominator for classical survival. — [GitHub](https://github.com/nyphilarchive/PerformanceHistory)

### Inferences
- Best designs: (1) cohort-based: take all songs entering a contemporaneous register in year t (chart entrants, copyright registrations, first recordings in a discography, tunes in hymnals published in year t, works premiered/first programmed) and model later re-use (covers, re-recordings, reprintings, repeat programming) as a survival/hazard outcome; (2) within-creator fixed effects (compare a songwriter's covered vs uncovered songs), which removes prestige and network luck; (3) matched near-miss controls (same artist/year/genre); (4) period-matched reference corpora for originality and typicality features; (5) report effects at the tails (top vs bottom decile) as well as rank correlations, following MusicLab.
- Hymnody is unusually suited: tunes appear in many hymnals over centuries, the music is mostly public domain, and the count of later hymnals carrying a tune is a clean longevity-plus-uptake measure with a print-year denominator. Licence of Hymnary index data must be checked first.
- Copyright registrations give titles, not notes; linking to notes needs sheet-music scans (e.g. the Levy collection) and OMR, which is labour-heavy.

### Gaps
- Whether the McGill Billboard sample is a random draw from all charting songs (I believe so, but did not fetch the 2011 paper) — verify.
- Hymnary.org reuse terms: the intro page links to a "Copyright" page but states no data licence; no API or download confirmed. — [Hymnary intro](https://hymnary.org/wiki/intro)
- Levy Sheet Music Collection terms not checked.

## Q5. Non-Western popularity and longevity data; notes-level studies

### Takeaway
I found no peer-reviewed notes-level study linking melody to popularity, longevity or covers in Bollywood, Chinese, Japanese enka, Arab, Latin American or African popular music. Global covers data are skewed to English (63% of SecondHandSongs artists).

### Cited Findings
- SecondHandSongs network: 63% English-speaking artists; Brazilian and French clusters; flamenco, raï and afrobeat likely underrepresented. — [Ortega 2021](https://pdfs.semanticscholar.org/f132/4479f4f0d56a4014d98322613582fdd56f11.pdf)
- Discogs-VI gives no geographic or language breakdown and notes rule-based title matching struggles across languages. — [Discogs-VI](https://arxiv.org/html/2410.17400v1)
- Searches for Hindi film song melody/popularity returned an ISMIR 2013 paper and a 2025 Newcastle thesis whose content was not checked. — [ISMIR 2013 paper 103](https://archives.ismir.net/ismir2013/paper/000103.pdf); [Shah 2025 thesis](https://theses.ncl.ac.uk/jspui/bitstream/10443/6760/1/Shah%20P%20J%202025.pdf)

### Inferences
- Discogs (global releases, many local labels) is the most plausible route to non-Western cover counts, if cliques are rebuilt with language-aware title matching and writer credits.
- Equal weighting across cultures will require building outcome measures per culture (within-culture ranks), since raw cover counts are dominated by English-language catalogues.

### Gaps
- No sources found for enka, Chinese, Arab, Latin American or African notes-level popularity studies within this session's budget. A dedicated search (e.g. CompMusic project, Hindustani/Carnatic corpora, Chinese Jingju corpora, Arab-Andalusian corpora) is needed.

## Q6. Licence-permitted data for notes + covers/longevity

### Takeaway
Clearly open (verified this session): NY Philharmonic (CC0), PDMX (public-domain/CC0 scores; release licence stated inconsistently as CC-BY vs CC0), CoCoPops (CC-BY-4.0), Discogs dump (public domain per Discogs-VI authors), NYPL CCE (public domain). Unclear: SecondHandSongs (ToS silent on data mining/AI; API page unreachable), Hymnary. TheSession.org excluded per licence.

### Cited Findings
- NY Phil Performance History: CC0 1.0; attribution requested as goodwill only. — [GitHub](https://github.com/nyphilarchive/PerformanceHistory)
- PDMX: scores restricted to Public Domain Mark or CC0 uploads; paper calls the dataset CC-BY ("fully commercially viable") in one place and CC0/Public Domain in another; check the Zenodo release. PDMX notes Lakh MIDI, despite a CC-BY 4.0 label, contains documented copyrighted works; MAESTRO and EMOPIA are non-commercial. — [PDMX arXiv](https://arxiv.org/html/2409.10831v2); [Zenodo v9](https://zenodo.org/records/15571083)
- CoCoPops: CC-BY-4.0 on GitHub. — [ISMIR 2023](https://archives.ismir.net/ismir2023/paper/000027.pdf)
- Discogs dump: "shared under a Public Domain license" (per Discogs-VI); Discogs-VI's own licence not stated in the paper. — [Discogs-VI](https://arxiv.org/html/2410.17400v1); dataset page [mtg.github.io](https://mtg.github.io/discogs-vi-dataset)
- NYPL CCE registration/renewal data: Public Domain. — [NYPL](https://cce-search.nypl.org/about)
- SecondHandSongs Terms of Service contain no clauses on scraping, data mining, AI, database rights, commercial reuse or redistribution; nearest is a ban on unauthorised access. An API access page exists but could not be fetched. — [SHS ToS](https://secondhandsongs.com/page/TermsOfService); [SHS API page](https://secondhandsongs.com/page/API/Access)
- Ortega's derived SHS cover network is on OSF (osf.io/6j2ru); the article is CC-BY but terms for the SHS-derived data are not stated. — [Ortega 2021](https://pdfs.semanticscholar.org/f132/4479f4f0d56a4014d98322613582fdd56f11.pdf)

### Inferences
- Realistic ceiling for notes-only prediction: on present evidence, a notes-only model should expect roughly AUC 0.6 to 0.7 for hit-vs-near-hit or covered-vs-uncovered within comparable groups, and single-digit to low-teens percent of variance in continuous success; better separation at the extremes (best rarely fail, worst rarely succeed). The −0.04 within-artist effect is typical of single features. Higher ceilings were reported only with metadata (artist, prior success) or in Simonton's classical themes (R² 0.48 for a model whose content is unverified).
- Best survivorship-aware designs: cohort registers with later uptake as the outcome (hazard models); within-creator fixed effects; period-matched originality/typicality with an inverted-U term; tail-focused evaluation; within-culture ranking for cross-cultural equal weighting.
- Ranked fresh outcome sources (licence status in brackets):
  1. Discogs monthly dumps, rebuilt as cover/version cliques with language-aware matching, especially non-English writers [public domain per Discogs-VI; verify on data.discogs.com]. Strength: global, includes releases never covered (denominator). Weakness: no notes; needs linking to scores.
  2. NY Philharmonic Performance History x public-domain scores (PDMX, KernScores) [CC0; PDMX PD/CC0]. Outcome: repeat programming over 180 years vs one-off works; a Simonton-style test with a modern denominator.
  3. Hymn tunes: count of hymnals carrying each tune across publication years, paired with public-domain tune notation [Hymnary terms unverified; seek permission]. Strongest survivorship design for a covers-like uptake measure; relevant to the user's church context.
  4. Pre-1950s popular song: CCE Part 5 music registrations (all registered songs, survivor-free denominator) linked to later recordings via Discogs [public domain scans]; notes via public-domain sheet music OMR.
  5. Jazz re-recording counts (Phillips-style, first recordings as denominator) [Tom Lord Discography is commercial; Owsley table is a 200-tune summary only].
  6. CoCoPops (chart sample vs critic canon, expert transcriptions) [CC-BY-4.0]; small (398 songs) but already note-level.
  7. SecondHandSongs [ToS silent; contact SHS for written permission before any AI processing].
  8. PDMX ratings as an outcome [PD/CC0], weak: survivor-selected and only 5.6% rated.
- Do not use TheSession.org (licence forbids AI processing, per brief).

### Gaps
- MusicBrainz core data CC0 and Wikidata CC0 are widely stated but could not be verified this session (MusicBrainz licence page fetch blocked pending user approval; Wikidata not checked).
- Licences of POP909, Nottingham, Wikifonia (defunct; licence murky), KernScores and Hymnary not verified this session.
- Discogs data dump terms page (data.discogs.com) fetch blocked pending user approval.
