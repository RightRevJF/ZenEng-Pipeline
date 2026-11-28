# World music melody and pitch: contour, range and register, commonest-pitch share, pitch-class entropy

Scope note for the report writer. These notes are for Luthier, which writes and judges songs from the notes alone. The open problems are in `fixlist_v54.md`. **749.226 P6:** the engine's 3/4 tunes put 0.424 and 0.390 of their notes on the commonest pitch, against 0.287 and 0.280 for the Essen triple-metre arm. **749.227:** the 3/4 tunes have a range of 9 semitones and 6 distinct pitches, against the kept waltzes' 10th percentile of 12 and 8. The 538 lead-sheet waltzes have range 12 / 14 / 19 and commonest pitch 0.167 / 0.225 / 0.313 at the 10th / 50th / 90th. **749.247:** runs of one pitch. **749.255:** the ceiling on the commonest pitch (956) acts only in 4/4. **749.256:** other 4/4 figures are carried into other metres.

Labels follow the project's rules:
- **MEASURED:** a study or corpus count reports it.
- **THEORY ONLY:** a published model or description states it with no data behind that point.
- **OUR INFERENCE:** worked out here; no source states it.

"Read via abstract/summary" means only an abstract or a tool summary was seen, so exact figures should be checked against the original.

Every source reused from the earlier notes (`universals_dialects.md`, `survival_spread.md`, `expectation_reward.md`) was re-fetched in this pass, except where a line says "not re-checked". No figure from the withdrawn studies (judging research run 10, studies/session_lab, studies/gates_strengthened, studies/transfer, studies/next_tests t4) is used. No TheSession.org data was opened. All PDFs were read through a web-fetch summariser, not downloaded, so treat quoted figures as "read through a summary" unless said otherwise.

---

## 1. Melodic contour: how universal is the arch, and does it differ by metre?

### Takeaway
Averaged phrase contours are arch-shaped and slightly descending in European folk song, in a 35-song world sample, and in bird song. Iterated singing in the lab produces arches from flat seeds. But single phrases do not fall into discrete contour types. Contour is a continuous variable, and type counts such as Huron's depend on an arbitrary tolerance setting. Chinese folk phrases are a counter-example: they descend or run level and then descend, rather than arching. **No source we found analyses contour by metre.**

### Cited Findings
- **MEASURED.** Tierney, Russo & Patel 2011 (PNAS) used 9,467 Essen folk songs (52,899 phrases, 32 regions). The contour analysis used phrases of at least 5 notes (77% of phrases). Arches were significantly more common than V shapes, and descending contours more common than ascending (both P < 0.0001, binomial test). The same held for 80 bird songs from 54 families. Shape percentages appear only in their Fig. 3, not in the text. — [Tierney et al. 2011, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)
- **MEASURED.** Same paper, phrase-final lengthening:
  - Human final notes have relative duration 1.58 (SD 0.74) against 0.93 (0.39) for non-final notes (t = 134.3).
  - Bird song: 1.33 against 0.97.
  - Interval compression ratio: median 1.46 in human phrases, 1.21 in birds.
  - Final descent as a separate statistic was not measured. — [Tierney et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)
- **THEORY ONLY (an account, tested only by the shape match).** Tierney et al. explain the shared shapes by motor and energy constraints of vocal production. — [Tierney et al. 2011, ADS abstract](https://ui.adsabs.harvard.edu/abs/2011PNAS..10815510T)
- **MEASURED.** Savage, Tierney & Patel 2017 (Music Perception) used 35 solo a cappella Garland songs (387 phrases): 16 Western songs (208 phrases) and 19 non-Western (179 phrases).
  - Method: pitch normalised to semitones from the song mean, 50 time points, quadratic fit y = ax² + bx + c.
  - Global fit: a = −0.0017, b = −0.046 (both p < .001).
  - Western: a = −0.0018, b = −0.0645. Non-Western: a = −0.0017, b = −0.030.
  - The average contour correlates r = .95 with bird song, r = .88 with Essen (52,899 phrases), and bird with Essen r = .85.
  - No per-phrase shape percentages, no final-lengthening result, and no analysis of metre or song function. — [Savage, Tierney & Patel 2017, CORE PDF](https://core.ac.uk/download/74204746.pdf)
- **MEASURED.** Cornelissen, Zuidema, Burgoyne & Honing (arXiv 2604.13119, 2026), *Melodic contour does not cluster*, tested whether phrase contours cluster into discrete types.
  - Data: Essen German songs (1,700 from Erk & Böhme plus 704 from Böhme 1895), 152 Nova Scotia songs (Creighton 1932), the Essen Chinese subsets (Han, Shanxi, Natmin), and Gregorian chant from the Liber Usualis via GregoBase.
  - Contours were sampled at 50 points in several representations, and clustering was tested with a dist-dip test after UMAP.
  - Result: no clustering in any real phrase set, while the test did find clusters in a synthetic clustered set. The only possible exception was very short phrases (4–5 notes) and some lengths of about 15 or more notes. The typical 5–15-note phrases showed none.
  - German and chant phrases tend to arch. Chinese phrases are "better described as descending, or horizontal-descending", which the authors call a counter-example to a strict arch hypothesis, with a range "much larger" than the others (no figure given). Average contours start and end flat.
  - Metre is not analysed. — [Cornelissen et al. 2026, arXiv HTML](https://arxiv.org/html/2604.13119v1) (read through a summary; check figures)
- **MEASURED (as reported second-hand by Cornelissen et al.).** Huron 1996 found four very frequent types in European folk song: ascending, descending, convex (arch) and concave. The other five of his nine types are each "≤1.2%".
  - Cornelissen et al. show these frequencies depend on the tolerance ε used to call a step "level". Tierney et al. 2011 used ε = 0.2 semitones without justification. The entropy-maximising ε on the cross-cultural data is 1.4 semitones.
  - The percentages for Huron's four main types were **not found** in any page read. — [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1); bibliographic entry: [Huron 1996, BibBase](https://bibbase.org/network/publication/huron-themelodicarchinwesternfolksongs-1996)
- **THEORY ONLY (typology).** Adams (1976) classifies contours by the 15 orderings of four boundary pitches: initial, final, highest and lowest. It also needs a tolerance setting, so the same caveat applies. No type frequencies are given. — [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)
- **MEASURED (critique of a clustering result).** Goldstein et al. 2025 reported four broad shapes in Essen using k-means. Cornelissen et al. note that neither elbow plots nor silhouettes supported a choice of k. They attribute the four shapes to Huron's type imbalance and to cosine-like principal components. — [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)
- **MEASURED.** In iterated singing (Anglada-Tort et al. 2023, Current Biology, 12 experiments, 1,797 participants, 3,424 melodies, US and India), five-tone melodies went "from flat melodic contours to distinctive arch-shaped contours". In the last three generations they "clustered around only two contour types". In 4–12-tone melodies the highest pitch tends to fall "near the third tone". — [Anglada-Tort et al. 2023, Goldsmiths PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- **MEASURED (shape descriptions, not counts) for Native North American regions:**
  - Plains: "descending contour", "terraced descent" (Nettl).
  - Eastern Woodlands: contours "descend or undulate with a descending inflection", but curing songs "have a level contour".
  - California-Yuman: "undulating".
  - Arctic: "a small majority" of examples descend in the final phrase (Keillor).
  - Northwest Coast: undulating "with a tendency to move downwards". — [Nettl, Levine & Keillor, *Amerindian Music* (Garland chapter, course PDF)](https://musc102.blogs.wesleyan.edu/files/2021/04/Bruno-Nettl-Victoria-Lindsay-Levine-and-Elaine-Keillor_Amerindian-Music.pdf)
- **MEASURED (cluster descriptions).** Lomax's Cantometrics song-style clusters include "undulating or descending melody" (cluster 2), "Phrases rise, fall" (cluster 3) and "Melody tends to descend" (cluster 6). Cantometrics codes "Melodic shape" as line 15 (CV15, the most typical contour of a phrase). — [Association for Cultural Equity, Song Style Analysis](https://www.culturalequity.org/research/song-style); [Wood et al. 2022, PLOS ONE](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **MEASURED (Western pop, earlier note, not re-checked in this pass).** Jakubowski et al. 2017: a more common global contour predicted earworm status (coefficient 7.08, p = .03). — cited from `universals_dialects.md`; [Durham repository](https://durham-repository.worktribe.com/OutputFile/1371487)

### Inferences
- **OUR INFERENCE.** The universal is a *tendency of the average*: a < 0 and b < 0 on normalised time. It is not a rule that every phrase arches. The non-Western descent coefficient is less than half the Western one (−0.030 against −0.0645). So a scorer should reward arch and descent weakly and at song level (the mean over phrases), with a weight that can change by style. It should not gate phrases.
- **OUR INFERENCE.** A Huron-style type count from the engine's output will move with ε. If the project counts contour types, it should report ε, or use the continuous quadratic (a, b) or the 50-point mean contour correlation instead.
- **OUR INFERENCE.** Nothing found ties the arch to metre. The motor account (breath, subglottal pressure) is independent of metre, so the null expectation is the same sign of a and b in 3/4, 6/8 and 4/4. Magnitudes may differ because phrase lengths in notes differ by metre. This can be counted on Essen directly (see the testable ideas).

### Gaps
- Huron 1996's percentages for each type were not read. Only the "≤1.2%" figure for the minor types was seen, second-hand.
- No study was found of contour by metre, or of contour in dance songs against lullabies.
- Phrase counts per subset and the licences of GregoBase and the Creighton set were not stated in Cornelissen et al.

---

## 2. Song range and register: typical values, voice limits, function, children's songs, metre

### Takeaway
Typical single-phrase range is about 9 semitones: 8.9 in Essen, 9.8 in Western Garland songs and 7.4 in non-Western. Whole-song range in folk vocal melody is about an octave: Dutch vocal 12.5 semitones against 15.6 for instrumental tunes. Range is narrower in children's songs and lullabies than in adult and love songs. Some regional styles are very narrow, from a monotone to a second, or within a sixth. Pop melody concentrates its pitches more tightly over time. **No source compares range across metres.**

### Cited Findings
- **MEASURED.** Essen phrases average a range of **8.9 semitones (SD 3.7)**, 9.5 notes per phrase (SD 3.4), and 5.6 phrases per song (SD 2.8). Bird songs: 9.0 semitones (SD 4.5). — [Tierney et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)
- **MEASURED.** Garland phrase range (Table 1): Western **9.8 (SD 3.4)**, non-Western **7.4 (3.3)**, all **8.7 (3.6)**, Essen **8.9 (3.7)**. Phrase duration: Western 4.5 s, non-Western 6.2 s. — [Savage, Tierney & Patel 2017](https://core.ac.uk/download/74204746.pdf)
- **MEASURED (stated in text).** Dutch vocal melodies span **12.5 semitones** against **15.6** for instrumental ones (Meertens corpora). — [McBride et al., arXiv 2408.12635 (later version)](https://www.arxiv.org/pdf/2408.12635) (read through a summary; check against the paper, which gives no other per-corpus ranges)
- **MEASURED (abstract only).** An automated comparison of **70 matched children's and adult songs from 35 areas** found that children's songs have **fewer scale degrees and narrower melodic ranges**. The authors tie this to motor limits earlier in development (the "vocal mistuning" account). No figures or author names were on the page read. — [PsyArXiv record via SciGate](https://www.sciencegate.app/document/10.31234/osf.io/ptvw7) (abstract only; get the preprint for figures)
- **MEASURED.** In the NHS Discography (118 songs, 4 functions × 30 regions), lullabies and love songs differ partly in "the size of the pitch range (both larger in love songs)" (as the paper's text puts it). Pitch range loads positively on the transcription factor "Melodic Complexity", and the predominance of the most common pitch class loads negatively (see section 3). Melodic complexity did **not** predict song function (dance P = .79, healing .96, love .13, lullaby .35). Rhythmic complexity did: dance songs higher (P = .01), lullabies lower (P = .03). — [Mehr et al. 2019, Science, author PDF](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED.** Infant-directed song (1,615 recordings, 410 people, 21 societies) shows **less pitch variability** and lower intensity and roughness than adult-directed song. Median pitch did **not** differ ("comparable across both forms of song"). — [Hilton et al. 2022, Nature Human Behaviour PDF](https://projects.iq.harvard.edu/sites/projects.iq.harvard.edu/files/epl/files/hilton_et_al-2022-nature_human_behaviour.pdf)
- **MEASURED (song vs speech, 55 languages; earlier note, source not re-fetched).** Song is higher than speech (D = 1.6), slower (D = 1.6) and has more stable pitch (D = 0.7) — Ozaki et al. 2024, cited in `universals_dialects.md`. Not re-checked in this pass.
- **MEASURED (regional descriptions):**
  - Arctic (Inuit): ambitus "could be limited to … a 2nd or be as wide as a 10th".
  - Kwakiutl (Northwest Coast): "range of most … songs, a major 6th".
  - Pueblo: "emphasizes the lower part of the vocal range".
  - Athabascan: "upper or middle vocal ranges". — [Nettl, Levine & Keillor](https://musc102.blogs.wesleyan.edu/files/2021/04/Bruno-Nettl-Victoria-Lindsay-Levine-and-Elaine-Keillor_Amerindian-Music.pdf)
- **MEASURED (Cantometrics cluster profiles):**
  - Narrow range:
    - cluster 5 (Papua New Guinea, parts of central India): "Vocal range is limited".
    - cluster 10 (Mexico to northern South America, South and Southeast Asia): "Tonal range restricted to a monotone or minor or major second".
    - cluster 11 (Sub-Saharan Africa, Algeria, Saudi Arabia, India, South America): "Restricted vocal range ending on a low note".
  - Wide range: cluster 8 (Italy, Caucasus, Urals) and cluster 13 (Sub-Saharan Africa: "great vocal width").
  - Low register: cluster 1 (western Europe and North America): "A fairly low register".
  - A factor links "limitation of the vocal range" with "repetitiousness of the text".
  - Cantometrics line 20 is "Melodic range" (highest to lowest sung note) and line 19 is "Position of final tone" relative to the range. The category boundaries were not in the pages read. — [ACE Song Style Analysis](https://www.culturalequity.org/research/song-style); [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **MEASURED (US pop, Billboard year-end top 5, BiMMuDa, 1,131 MIDI melodies, 1950–2023).** Two-thirds of pitches lie within about **7 semitones** in 1950–74, about **6** in 1975–99 and about **5.5** from 2000 on. Mean interval is about 2.3, 2.1 and 2.0 semitones. Notes per bar went 4.2, 5, 6.3. Pitch information content fell at the 1975 and 2000 "revolutions". The authors call the study preliminary (top-5 songs only). — [Hamilton & Pearce 2024, Scientific Reports, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11224395)
- **MEASURED.** Transmitted melodies shed large leaps: intervals over 7 semitones fell from 36.38% to 11.90% over generations. Mean absolute interval was 3.25 semitones in India and 5.71 in the US. Range itself is **not reported** in the text read. — [Anglada-Tort et al. 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)

### Inferences
- **OUR INFERENCE (key for 749.227).** The engine's 3/4 *whole tune* spans 9 semitones. That equals the average range of one *phrase* in Essen (8.9) and the all-Garland phrase mean (8.7). A folk song of about 5–6 phrases normally covers more than any single phrase. The Dutch vocal whole-song figure is 12.5. So a 9-semitone whole tune is narrow even by folk-song standards, not just by waltz standards. It is close to the "children's song / lullaby / limited range" end.
- **OUR INFERENCE.** The waltzes' 10th percentile (12) sits almost exactly on the Dutch vocal whole-song mean (12.5). A whole-song range floor of about 12 semitones in 3/4 is not a "pop" demand. It matches folk vocal practice.
- **OUR INFERENCE.** Range should be read *with length*. Short carols have fewer phrases to spread over. The fixlist's plan to read the floor from waltzes of similar length (749.227) is consistent with the phrase/whole-song gap above.
- **OUR INFERENCE.** Register by function is measured mainly as *variability* (lullabies and infant-directed song less variable), not as height (no difference in median pitch). For a "punk waltz for high tenor" (song 68), a wide range and high register fit the love/dance end, not the lullaby end.

### Gaps
- No corpus figure for whole-song ambitus in Essen German, Essen Chinese or Densmore was found in a readable source. Cornelissen et al. say only that Chinese phrase ranges are "much larger".
- No source compares range or register by metre (3/4, 6/8, 4/4).
- A published comfortable-tessitura figure for untrained singers was not found in this pass. Von Hippel & Huron 2000 (tessitura and regression to the mean) was located only as a title — [Scilit](https://scilit.com/publications/d61da2e28fb69e0f7a57e22fd7fd1969) — and not read.
- The children's-vs-adult song figures (range in semitones, scale-degree counts) are behind the preprint and were not read.

---

## 3. How much of a melody sits on its commonest pitch, across cultures

### Takeaway
No source we found reports the per-song share of notes on the commonest pitch as a cross-cultural distribution. It is a coded feature in the NHS transcriptions ("predominance of the most common pitch class"), where it loads *against* melodic complexity. It does not separate song functions. Ethnographic and Cantometrics descriptions place the extreme of concentration in text-carrying, recitation-like genres:
- Northwest Coast songs "often concentrating on a single pitch";
- Apache verses "on one or two pitches";
- Inuit "recitative-like passages … on the same pitch";
- Cantometrics' monotone-to-second cluster;
- psalm-tone reciting tones.

The engine's 0.39–0.42 is therefore more like recitation than folk dance song, against Essen's 0.28–0.29 and the waltzes' 90th percentile of 0.31.

### Cited Findings
- **MEASURED (feature exists; values not read).** The NHS transcription features include the predominance of the most common pitch class. It loads **negatively** on the "Melodic Complexity" factor, beside pitch range and number of common intervals, which load positively. Melodic complexity did not predict song function. Tonality was near-universal: 97.8% of expert ratings heard a tonal centre. In the 73 songs with one clear centre, 85.3% of ratings agreed with the modal pitch class. In multimodal songs the second centre was often a perfect fourth away. — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf) (per-song values are in the supplement and data, not read)
- **MEASURED.** Unison, major second and minor third together make up 73% of NHS melodic bigrams. The share of unisons alone is in supplementary Tables S28–S29, not read. — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED (qualitative statement, no value).** Across about 36,000 melodies in 108–113 corpora, "most melodies show a tonic repeated more than other notes", and the tonic and fifth carry longer durations. No tonic share is given in the text. — [McBride et al., arXiv 2408.12635](https://www.arxiv.org/pdf/2408.12635) (read through a summary)
- **MEASURED (descriptive ethnography):**
  - Northwest Coast: "a limited number of pitches, often concentrating on a single pitch" and "recitative-like singing, with fixed pitches for each text".
  - Arctic: "recitative-like passages where words were enunciated on the same pitch".
  - Apache: verses "may be sung in a parlando style on one or two pitches".
  - Eastern Woodlands curing songs: "level contour". — [Nettl, Levine & Keillor](https://musc102.blogs.wesleyan.edu/files/2021/04/Bruno-Nettl-Victoria-Lindsay-Levine-and-Elaine-Keillor_Amerindian-Music.pdf)
- **MEASURED (descriptive, Densmore 1910, Chippewa).** 180 songs were tabulated, 120 of them ending on the keynote (OCR partly garbled). In the Midé songs, repeated tones "usually shade downward", and many songs use only three or four tones. Densmore's tables of compass (range) and accented tone were not reached in the text read. — [Densmore, *Chippewa Music*, Bulletin 45, archive.org text](https://archive.org/stream/chippewamusic00dens/chippewamusic00dens_djvu.txt)
- **MEASURED (cluster descriptions).** Cantometrics cluster 10: "Tonal range restricted to a monotone or minor or major second". The factor "limitation of the vocal range" goes with "repetitiousness of the text". Melodic form (line 16) runs from *litany* (one short phrase repeated) through *strophe* to *through-composed*. — [ACE](https://www.culturalequity.org/research/song-style); [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617)
- **THEORY ONLY (structural description of a practice).** In Gregorian psalm tones, the "reciting tone" (tenor, dominant, tuba) "carries the following words on a single pitch", between a short intonation (2–3 syllables) and the mediant and termination formulas. Reciting tones also carry Yemenite Jewish cantillation ("all other words are sung to reciting tones") and Moroccan Qur'anic recitation (one or two reciting tones). — [Wikipedia, Reciting tone](https://en.wikipedia.org/wiki/Reciting_tone)
- **MEASURED (project data, given in the brief and fixlist).** Engine 3/4: 0.424 and 0.390. Essen triple-metre arm: 0.287 and 0.280. Lead-sheet waltzes (538): 0.167 / 0.225 / 0.313 at the 10th / 50th / 90th. Pop 3/4 K5 at seed 3: 0.331 against 0.303. The pool median fell from 0.318 to 0.29 with the gate on (749.255). — `/home/claude/wm_context/fixlist_v54.md`

### Inferences
- **OUR INFERENCE (arithmetic).** With k distinct pitches the floor on the commonest share is 1/k (1/6 = 0.167 for the engine's 6 pitches; 1/8 = 0.125 for the waltzes' 10th-percentile 8). The engine's 0.42 is about 2.5 times its own floor. Essen's 0.28–0.29 is about 1.7 times a six-pitch floor. Part of the excess follows from narrowness (749.227): fewer pitches raise the floor. But the floor accounts for only 0.167, so most of the excess is concentration, not narrowness.
- **OUR INFERENCE (arithmetic on psalm-tone structure).** In a psalm-tone verse of 12–20 syllables with a 2–3-syllable intonation and 3–5-note cadences, the reciting tone takes roughly half or more of the syllables. That puts chanted recitation at a commonest-pitch share of about 0.5 or more. The engine's 0.42 is between folk song (about 0.28) and recitation. No source states a measured share for psalmody.
- **OUR INFERENCE.** In every tradition read, high concentration on one pitch travels *with* text delivery (recitative, parlando, litany, reciting tone) and with narrow range. It does not travel with dance or metred song. A triple-metre song tune for a dance-derived form (waltz) should sit at the folk or waltz level unless it intends recitation.
- **OUR INFERENCE (mechanism, from 749.247).** Splitting a note for extra syllables repeats its pitch. That raises the commonest-pitch share by *count* while leaving it unchanged by *duration*. A count against duration comparison would show whether the engine's excess is from splitting (recitation-like) or from real tonal emphasis (long tonic notes, which folk songs do have, per McBride et al.).

### Gaps
- **No published per-song distribution of commonest-pitch share** was found for Essen (German or Chinese), Meertens, Densmore or NHS. The NHS per-song values exist in the open data (osf.io/jmv3q) but were not read. This is the main gap. The project can count it directly (see the testable ideas).
- No duration share of the tonic (time on the tonal centre) was found for any corpus.
- Densmore's compass and accented-tone tables and Lomax's range category boundaries were not reached.
- No reliable source on melodic reiteration in Aboriginal Australian song was read. The one chapter fetched (Treloyn, on the Central Australian style in the Kimberley) covers text and melody cycles, not pitch concentration — [ANU Press](https://press-files.anu.edu.au/downloads/press/n2451/html/ch05.xhtml).

---

## 4. Pitch-class entropy and pitch entropy across corpora

### Takeaway
Across 62 folk corpora, chroma (pitch-class) entropy falls within **1.7–2.8 bits** (95% range). Corpora trade pitch entropy against rhythm entropy (r = −0.66, or −0.34 without Densmore). Child-song corpora carry the least total information. Billboard pop melody has grown less complex in pitch since 1975. On memorability, one Western pop recognition study gives positive loadings for m-type entropy and contour variability and a negative one for mean interval. The project's own replication found pitch-class entropy unrelated to artist counts (estimates only). Entropy is too coarse to capture the commonest-pitch problem.

### Cited Findings
- **MEASURED.** McBride, Kim, Nishikawa, Saadakeev, Pearce & Tlusty, *Information and motor constraints shape melodic diversity across cultures* (arXiv 2408.12635, later version). Corpora: 113, about 36,000 melodies (62 Folk, 39 Art, 7 Child, 5 Teaching). Findings:
  - Folk H(Chroma) 95% range is **1.7–2.8 bits**.
  - Mean pitch and rhythm entropy correlate **r = −0.66** (p < 10⁻⁸, n = 62), or **r = −0.34** (p < .05, n = 45) without the Densmore corpora.
  - Pitch entropy exceeds rhythm entropy in 78% of corpora.
  - Total information (entropy × non-repeated length): Folk IQR **80–144 bits**, Art **245–673**, Child **40–93**.
  - Averaged over melodies, 51% of pitch sequences and 71% of rhythm sequences repeat within the song. The authors warn against comparing within-song repetition between corpora.
  - Art music complexity rises with composer birth year.
  - Densmore corpora are more rhythmically complex than other folk.
  - The motor hypothesis explains scalar motion and arches but not repetition, length or small scales. Information constraints are proposed for those. — [McBride et al., arXiv PDF](https://www.arxiv.org/pdf/2408.12635); [abs page](https://arxiv.org/abs/2408.12635) (read through a summary; check figures)
- **FLAG (TheSession).** The later version cites "thesession.org" (J. Keith, TheSession-data, ref. 154) as the source of 37,833 Irish interval sequences. These are used only in an illustrative "Arirang" similarity comparison. Version 1 calls the source "a database of Irish folk songs" without naming it, and its corpus counts are inconsistent (117 in the introduction; the listed groups sum to 111). The Irish data is **not** among the main analysed corpora, so the entropy figures above do not rest on it. **Do not use the Arirang comparison or its "times above chance" figure.** The paper's "ABC" corpora (Shlien collection: 4 European, 2 Middle Eastern) have an unconfirmed licence and source. — [v1](https://arxiv.org/html/2408.12635v1); [later version](https://www.arxiv.org/pdf/2408.12635)
- **MEASURED.** Over generations of iterated singing, interval entropy "decreased significantly" (values in Table S3, not read). Memory interference sped the drop. — [Anglada-Tort et al. 2023](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf)
- **MEASURED (US pop over time).** Of eight features kept, pitch information content (IDyOM-style unpredictability, the nearest analogue to pitch entropy) and rhythmic information content **fell** at the 1975 and 2000 revolutions. The study did not measure pitch-class entropy, distinct pitches or the share of repeated notes. — [Hamilton & Pearce 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11224395)
- **MEASURED (Western pop phrases; recognition memory).** Müllensiefen & Halpern 2014 tested 34 participants on 80 phrases drawn from 473,034 phrases of 14,063 commercial pop songs.
  - In the implicit-memory model (R² = .77 in-sample, .25 cross-validated), m-type entropy (mean.entropy, .215) and d.entropy (.217) load positively, and mean absolute interval (i.abs.mean, −.203) loads negatively. The authors say "smaller average interval size aids implicit memorability".
  - For hits, contour variability (int.cont.grad.std) B = +0.07 (95% CI 0.0 to 0.1).
  - Range, distinct pitches and repeated notes were not reported. — [Müllensiefen & Halpern 2014, Goldsmiths PDF](https://eprints-gro.gold.ac.uk/10838/1/PSY-Mu%CC%88llensiefen2014.pdf)
- **MEASURED (corpus comparison, abstract only).** Scale-degree frequency profiles of Essen and 38 English-language North American children's songs correlate "near-perfectly". Children's songs match Essen more closely than Billboard Hot 100 songs do, and about as closely as Schubert songs. — [Verosky 2023, Empirical Musicology Review, DOAJ](https://doaj.org/article/204c0bcf8368424f9de55d7d15c60137) (abstract only)
- **MEASURED (abstract only).** Shanahan & Albrecht 2019 (Music Perception 36(3)) is a corpus study of descending stepwise endings in oral and notated traditions, with an experiment. Cadences in Western folk music "are more likely to lose scale degree seven" under oral transmission. No entropy or range figures were in the abstract. — [blog reproduction of abstract](https://new-savanna.blogspot.com/2019/02/oral-transmission-of-folksongs.html); [Iowa record](https://iro.uiowa.edu/esploro/outputs/journalArticle/EXAMINING-THE-EFFECT-OF-ORAL-TRANSMISSION/9984446520202771)
- **MEASURED (project, given in the brief; estimates only).** The November 2026 folk-replication study found pitch-class entropy unrelated to artist counts in 473 matched tunes.

### Inferences
- **OUR INFERENCE (arithmetic).** Maximum entropy for k equally used pitch classes is log₂k: 2.585 bits for 6 and 2.807 for 7. The folk upper bound of 2.8 bits is about a uniform seven-note scale. The lower bound of 1.7 bits equals about 3.2 equally used pitch classes.
- **OUR INFERENCE (arithmetic).** Take a six-pitch tune with share p on one pitch and the rest spread evenly. H ≈ 2.33 bits at p = 0.42 (the engine) and ≈ 2.52 at p = 0.29 (Essen arm). Both are inside the folk band. So **pitch-class entropy cannot flag the 749.226 P6 problem**, and the commonest-pitch share should stay a separate variable. This fits the project's null result on entropy against artist counts.
- **OUR INFERENCE.** The pitch–rhythm entropy trade-off holds *between corpora*. If it also holds within songs, a tune that is low on both (narrow and concentrated pitch plus repetitive rhythm, as in 749.227: rhythm repetition 0.90) is unusual for folk. Both dimensions being simple at once may be the real fault. This is untested at song level.

### Gaps
- No published per-corpus table of H(pitch class) for Essen German against Chinese against Densmore was read (values are in figures only).
- Pitch-class entropy in pop over time was not measured as such; only IDyOM-style information content was.
- No study links pitch-class entropy to singability directly.

---

## 5. Perceptual evidence on pitch concentration: repeated notes, monotony against focus, reciting-tone functions

### Takeaway
Direct perceptual tests of "how much one pitch is too much" were not found. The nearest evidence:
- Stable pitch makes speech sound like song.
- Sung text loses intelligibility against speech (about 74% against 96% correct), worst under melisma and at high pitch.
- Recitation traditions put text on one pitch.
- Transmission and memory favour small intervals.

Together these point to a functional split. Reiteration serves text delivery (recitation). Melodic profile (range, contour, varied pitches) carries the song's identity and complexity. No measured "monotony" threshold exists in the sources read.

### Cited Findings
- **MEASURED.** Collister & Huron 2008 (Empirical Musicology Review): listeners made errors on 26.3% of sung and 3.6% of spoken stimuli (sung accuracy 73.7%, spoken 96.4%, "7.3 times as many listening errors" with sung words). Melismatic passages gave a 31.4% error rate (70 of 223). The paper cites earlier work showing that vowel intelligibility falls as F0 rises, and notes that "even when singers avoid high pitches, substantial intelligibility problems are evident". Pitch repetition was not manipulated. — [Collister & Huron, Pitt repository PDF](https://d-scholarship.pitt.edu/19444/1/EMR000050a%2DCollister%2DHuron.pdf)
- **MEASURED (survey, not a performance test).** Fine & Ginsborg 2014: 143 musicians named 43 factors (851 references) affecting sung-text intelligibility. Tessitura and writing for voice made up 9% of the music- and words-related references, and "Voice quality and range" 5% of the performer references. Repeated notes and intervals were not discussed. — [Fine & Ginsborg 2014, Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00809/full)
- **MEASURED.** Speech-to-song illusion: phrases that become song-like on repetition have **more stable pitches** that sit closer to Western scale steps. Song ratings rose from 3.35 to 4.48 (control 2.71 to 2.84), and imitation pitch error fell by about 20 cents. The sample was 40 native English speakers only. — [Chen, Tierney & Pfordresher 2025, Cognition, author PDF](https://ubwp.buffalo.edu/apal-pfordresher/wp-content/uploads/sites/79/2025/06/ChenTierneyPfordresher_Cognition.pdf)
- **THEORY ONLY (practice description).** The reciting tone carries most of the words of a psalm verse on one pitch, framed by short melodic formulas (intonation, mediant, termination). — [Wikipedia, Reciting tone](https://en.wikipedia.org/wiki/Reciting_tone)
- **MEASURED (descriptive).** Native North American "recitative-like singing, with fixed pitches for each text" and parlando "on one or two pitches" occur in text-carrying verse. Eastern Woodlands *curing* songs have a level contour. — [Nettl, Levine & Keillor](https://musc102.blogs.wesleyan.edu/files/2021/04/Bruno-Nettl-Victoria-Lindsay-Levine-and-Elaine-Keillor_Amerindian-Music.pdf)
- **MEASURED.** In NHS, the predominance of the commonest pitch class is part of a "simplicity" pole of melodic complexity, but melodic complexity did not predict function. Listeners still identified function above chance from the whole recording (from earlier notes: 42.4% against 25% chance; not re-checked in this pass). — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf)
- **MEASURED (inverted U, earlier notes, re-check not done in this pass).** Liking shows an inverted U on IDyOM information content and entropy (Gold et al. 2019), and 50 of 57 studies fit an inverted U for complexity or familiarity (Chmiel & Schubert 2017). — cited from `expectation_reward.md`

### Inferences
- **OUR INFERENCE.** "Leaning on one pitch" helps where the aim is text delivery and group recitation (psalmody, parlando, litany). There, a stable pitch frees attention for the words and makes sung pitch easier to match (Chen et al. show stable pitch aids imitation). It plausibly hurts where the song's identity is melodic. It lowers the melodic-complexity factor (Mehr) and the information content, and liking falls off at the simple end of the inverted U. No study measures the threshold.
- **OUR INFERENCE.** Collister & Huron's melisma result means fewer notes per syllable aids intelligibility. That argues for syllabic setting, not for a single pitch. Nothing read shows that monotone beats a stepwise contour for intelligibility.
- **OUR INFERENCE.** For Luthier, a style weight could let recitation-style verses (chant, hymn psalmody, rap-adjacent parlando) carry a high commonest-pitch share, while dance and waltz forms sit near the folk or waltz bands. This is the "same variable, different weight" design the owner wants.

### Gaps
- No experiment was found that varies the share of repeated pitches (or the commonest-pitch share) and measures liking, memorability or intelligibility.
- No cross-cultural perceptual test of reiteration was found.
- Huron's *Sweet Anticipation* treatment of pitch proximity and unisons, and von Hippel & Huron 2000 on tessitura, were not read.

---

## 6. Corpora and licences, and candidate testable ideas

### Takeaway
The project can count every variable above on data it already holds (Essen by metre, the 3/4 and 6/8 lead sheets, Hooktheory 3/4 and 6/4 clips, OpenScore Lieder). The cross-cultural reference figures come mostly from published summaries (Essen phrase range 8.9; Garland 9.8 / 7.4; Dutch whole-song range 12.5; folk H(chroma) 1.7–2.8). A per-song commonest-pitch distribution across cultures does not exist in print. NHS (118 songs) and Densmore are the named open sources for one.

### Cited Findings (licences)
- **Essen Folksong Collection:** licence unconfirmed. The earlier notes recorded its legal status as "unclear" per KernScores (not re-checked) — [KernScores](https://kernscores.stanford.edu/help/data).
- **Meertens Tune Collections:** CC BY-NC-SA 3.0 per the earlier notes (not re-checked) — [liederenbank.nl/mtc](https://www.liederenbank.nl/mtc/). Machine processing for non-commercial research appears allowed under NC-SA (our inference).
- **NHS Discography:** licence not stated in the paper text read. The earlier notes give CC BY-NC-SA 4.0 via Catafolk (not re-checked). Data at osf.io/jmv3q — [Mehr et al. 2019](https://dcknox.github.io/files/MehrSinghKnoxEtAl_UniversalityDiversityHumanSong.pdf).
- **Global Jukebox / Cantometrics:** data licence **unconfirmed**. Wood et al. 2022 state no licence. Audio needs authorisation, and the ACE site points to a "Use and Permissions" page that was not read — [Wood et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629617); [ACE](https://www.culturalequity.org/research/song-style).
- **Hilton et al. 2022 infant-directed corpus (Zenodo):** licence not stated in the text read; unconfirmed — [PDF](https://projects.iq.harvard.edu/sites/projects.iq.harvard.edu/files/epl/files/hilton_et_al-2022-nature_human_behaviour.pdf).
- **Anglada-Tort 2023:** article CC BY 4.0; OSF data licence unconfirmed — [PDF](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf).
- **BiMMuDa (Billboard melodies):** licence unconfirmed. The article is CC BY 4.0 but states no dataset licence — [Hamilton & Pearce 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11224395).
- **Müllensiefen pop corpus (14,063 songs):** licence unconfirmed; likely not public (our inference).
- **GregoBase chant and the Creighton Nova Scotia set (Cornelissen et al.):** licence unconfirmed.
- **Densmore Bulletins (1910 BAE publications):** public domain in the US by age (our inference). The Densmore kern files in humdrum-data are licence unconfirmed.
- **McBride et al.'s 113 corpora:** licences not stated in the text read. Their "ABC" (Shlien) corpora have unconfirmed licence and source. **TheSession data is cited for one illustrative comparison: flagged, not used.**
- **Hooktheory clips, the project's lead sheets, OpenScore Lieder:** licences as held in the project's own records; not checked in this pass (unconfirmed here).

### Inferences: candidate TESTABLE IDEAS

| # | Variable | Expected direction or value | How to count it (data the project holds, or a named open source) | Bears on | Label |
|---|---|---|---|---|---|
| 1 | Commonest-pitch share per song, by metre (notes counted) | No systematic metre effect in folk; Essen 3/4, 6/8 and 4/4 medians all near 0.25–0.30; waltz 90th 0.313. A ceiling read from each metre's own table's 90th, not 4/4's | Essen split by time signature; 3/4 and 6/8 lead sheets; Hooktheory 3/4 and 6/4 clips; OpenScore Lieder by metre. Report 10th / 50th / 90th | 749.226 P6, 749.255 | OUR INFERENCE (direction); MEASURED for the project's own bands |
| 2 | Commonest-pitch share by **duration** against by **count**; difference D = count share − duration share | Folk: D ≤ 0 (the tonic and fifth carry longer notes, per McBride et al.). Engine: D > 0 if the excess comes from splitting notes | Same corpora; the engine's 3/4 pool on song 53's and 68's words | 749.226 P6, 749.247 | OUR INFERENCE, built on a MEASURED qualitative statement |
| 3 | Whether the commonest pitch is the final or tonic (or its fifth) | Folk: commonest ∈ {final, fifth} in a large majority of songs (expected, not measured). Engine: check whether its commonest pitch is structural or incidental (for example a reciting chord tone) | Essen, lead sheets; NHS 118 (open, CC BY-NC-SA per earlier notes) for a cross-cultural check | 749.255 | OUR INFERENCE |
| 4 | Longest run of one pitch, and unison share of melodic bigrams | Folk max run mostly 2–3 (the project's own source lines). Unisons are part of the 73% small-interval share in NHS. A per-metre unison rate is to be counted | Essen by metre; lead sheets; NHS bigram supplement (Tables S28–S29) | 749.247 | MEASURED (73% total); OUR INFERENCE for runs |
| 5 | Whole-song range ÷ mean phrase range | Folk > 1. Phrase mean about 8.9 semitones (Essen); whole song about 12.5 (Dutch vocal). Engine 3/4 is predicted near 1 (whole tune 9 ≈ one folk phrase) | Essen (phrase marks exist in kern); lead sheets with line breaks; engine output | 749.227 | MEASURED anchors; OUR INFERENCE for the ratio |
| 6 | Range and distinct pitches against song length (bars sung or phrases) | Rising and concave. Short songs are narrower, so the floor should be read at matched length | Lead-sheet waltzes binned by bars sung; Essen 3/4 by phrase count | 749.227 | OUR INFERENCE |
| 7 | Phrase contour quadratic (a, b) per song on normalised time, by metre | a < 0 and b < 0 in every metre (motor account). Magnitude differences unknown. Non-Western descent is weaker (−0.030 against −0.0645) | Essen 3/4 against 6/8 against 4/4; lead sheets; engine output. Report the mean contour correlation with the Essen average | 749.256 (4/4 figures carried over), 749.227 (register plan) | MEASURED (sign, overall); OUR INFERENCE (by metre) |
| 8 | Position of the phrase peak (share of the way through the phrase) | Early-to-middle peak. Transmitted melodies peak near tone 3 of 4–12 | Same | 749.227 register plan | MEASURED (lab); OUR INFERENCE (corpora) |
| 9 | Pitch-class entropy alongside commonest share (do both, report the partial) | Folk H(chroma) 1.7–2.8 bits. Entropy and commonest share correlate negatively, but share carries information beyond entropy (it separates 0.29 from 0.42 where entropy moves only about 0.2 bits) | All held corpora | 749.255, 749.226 P6 | MEASURED band; OUR INFERENCE |
| 10 | Song-level pitch-entropy × rhythm-entropy trade-off | Negative within folk corpora at song level (tested only between corpora: r = −0.66, or −0.34 without Densmore). Low-on-both songs rare | Essen per song, by metre; lead sheets | 749.227 (narrow pitch with rhythm repetition 0.90) | MEASURED (corpus level); OUR INFERENCE (song level) |
| 11 | Range by song function or style tag | Love and dance wider than lullaby (NHS). Infant-directed song less pitch-variable | NHS 118 (open source); OpenScore Lieder by text genre if tagged | Style weights for 749.227 | MEASURED |
| 12 | "Recitation mode" flag: commonest share above 0.45 together with range below 7 semitones | Expected only in chant, psalmody, parlando and litany styles. Waltzes and dance songs rarely, if ever, show it | Count the flag rate in Essen, lead sheets and Lieder; compare with the engine pool | 749.226 P6, 749.255 | OUR INFERENCE |
| 13 | Pitch spread: smallest semitone span holding two thirds of notes | Pop fell from about 7 to about 5.5 semitones (1950 to 2000+). Check whether 3/4 pop clips follow 4/4 pop or the older waltz standards | Hooktheory 3/4 and 6/4 clips against lead-sheet waltzes | 749.227 | MEASURED (Billboard, 4/4-dominated); OUR INFERENCE |

### Gaps
- No licence was confirmed in this pass for Essen, Global Jukebox data, GregoBase, BiMMuDa or the NHS data (beyond the earlier notes' Catafolk reading).
- Ideas 1–4 depend on the project's own counts. No published cross-cultural distribution exists to check them against, so NHS and Densmore are the best next open sources.
