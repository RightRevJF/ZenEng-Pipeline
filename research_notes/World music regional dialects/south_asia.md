# South Asia (Hindustani, Carnatic, folk and film song) as a dialect of one musical language

Pass 4, regional dialects. 28 November 2026. Builds on `reports/world_music/1_rhythm_and_metre.md`, `2_melody_pitch_psychoacoustics.md`, `3_form_and_repetition.md` and `SUMMARY.md`. It does not restate those passes. Their findings on rupak (Clayton 2020: sam on khali, matra 1 subdivided 28%, matras 3, 5, 7 over 95%), Castellano et al. 1984 (r ≈ .82 with tone duration) and Charan et al. 2025 (Hindi-Urdu pop) are taken as read. What is new here: the Carnatic and Hindustani rhythm corpora and their counts per tala, the structure of jhaptal, ektal, dadra, keherwa, deepchandi, misra chapu and khanda chapu, eduppu (where a Carnatic composition starts against sama), tempo and cycle timing per tal, how a sung line lands on sam, vadi in the probe-tone data, pitch-salience methods, Bollywood scale use, refrain counts in khyal, and the licences.

**Labels.** MEASURED: a study or corpus count reports it. THEORY ONLY: a published model or a descriptive or theoretical source states it with no data on that point. OUR INFERENCE: worked out here, and no source states it.

**How the sources were read.** Every paper and page below was read through a summarising fetch tool (WebFetch), not as the original PDF, except for the Zenodo metadata, which was read raw from the Zenodo API. **Every exact figure needs checking against the original before anything is built on it.** No TheSession data was opened or used. No figure comes from the project's withdrawn studies (judging research run 10, studies/session_lab, studies/gates_strengthened, studies/transfer, studies/next_tests t4). No raw audio or large data was downloaded.

---

## 1. Tala: cycle structure, sam and khali, laya, and measured stroke and onset distributions

### Takeaway
Indian cycles are built from the same 2s and 3s as every metre found so far (jhaptal 2+3+2+3, rupak and misra chapu 3+2+2, khanda chapu 2+3, deepchandi 3+4+3+4). Two measured facts carry over directly. Strokes get **denser just before sam** and **sparser just after it**, and the first matra after sam runs longest. And the same 3+2+2 grouping can carry a light "one" (Hindustani rupak) or a heavy one (Carnatic misra chapu). So grouping is core, and the weight on "one" is a dialect setting. Tihais are cadences built backward from a fixed landing, and a named variant (anagat) lands deliberately one beat early.

### Cited Findings

**Hindustani tal structures**
- Vibhag (section) layouts. Tintal 16 = 4+4+4+4, marked X 2 0 3. Ektal 12 = 2+2+2+2+2+2, marked X 0 2 0 3 4. Jhaptal 10 = 2+3+2+3, X 2 0 3. Rupak 7 = 3+2+2, "X 2 3 or 0 X 2". Dadra 6 = 3+3, X 0. Keherwa 8 = 4+4, X 0. Deepchandi 14 = 3+4+3+4, X 2 0 3. Here X is sam, 0 is khali (the wave, "empty") and numbers are tali (claps). THEORY ONLY (reference description) — [Wikipedia, Tala (music)](https://en.wikipedia.org/wiki/Tala_(music))
- Sam "is always the most important and heavily emphasised". It is where phrases resolve, and the soloist must sound an important note of the raga there. The khali "is played with a stressed syllable that can easily be picked out from the surrounding beats", and the khali vibhag has no bass strokes on the bayan (the left-hand bass drum). THEORY ONLY — [Wikipedia, Tala (music)](https://en.wikipedia.org/wiki/Tala_(music))
- CompMusic's tal guide gives the accent order as sam strongest "(with certain exceptions)", then the tali points, with khali weakest. For rupak it gives "X(0) 1 2" and says sam is a khali and "not accented". Ektal in vilambit (slow) is six vibhags (X 0 2 0 3 4), but in drut (fast) it is "often counted as X 2 0 3", four vibhags of three matras each. THEORY ONLY — [CompMusic, Hindustani taal examples](https://compmusic.upf.edu/examples-taal-hindustani)
- Rupak's simplest theka (the drum's basic stroke pattern) is "Tin tin na / dhin na / dhin na". Light "tin" strokes with no resonant bass mark sam and the first group. Players may replace "na" on matras 5 and 7 with "dha", which "adds bass resonance". One instrumental example shows "two heavy strokes on matras 4 and 6". THEORY ONLY (descriptive), with example analyses — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- Clayton calls matras 1 and 4 "the two most important time points in the cycle", "either of which can be perceived as the strongest". When heavy strokes on 4 to 6 replace the usual alternation, the felt structure "may tend towards 3+4 rather than 3+2+2". Matras 1, 2 and 4 "tend to be slightly longer" than even, with the largest mean difference about 1.5% (matra 1). MEASURED for the timing, THEORY ONLY for the felt "one". Read through a summary; check the percentages for matras 2, 4 and 6 in Clayton's Example 16, which the summary could not read — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)

**Carnatic tala structures**
- The suladi sapta tala system has 7 tala families × 5 jatis = **35 talas**, from 3 to 29 aksharas long. The jati sets the laghu's length: tisra 3, chatusra 4, khanda 5, misra 7, sankeerna 9. The angas are anudrutam U = 1, drutam O = 2 and laghu l = 4 in chatusra. Adi = chatusra-jati triputa, lOO = 4+2+2 = 8. Rupaka (chatusra) = Ol = 2+4 = 6. The page names misra chapu (14) and khanda chapu (10) but gives no internal division. THEORY ONLY — [Wikipedia, Tala (music)](https://en.wikipedia.org/wiki/Tala_(music))
- CompMusic's Carnatic guide gives these counts. Adi: 32 aksharas, 8 equal beats, 4 aksharas a beat (64 and 16 in 2-kalai). Rupaka: 12 aksharas in 3 beats. **Misra chapu: 14 aksharas grouped 6+4+4 (7 beats of 2, i.e. 3+2+2), "beats 1, 4 and 6 are accented"**. **Khanda chapu: 10 aksharas grouped 4+6 (5 beats, i.e. 2+3), with beats 1, 3 and 4 accented.** "Most compositions" begin on sama. THEORY ONLY — [CompMusic, Carnatic taala examples](https://compmusic.upf.edu/examples-taala-carnatic)
- On the 3+4 and 2+3 splits, earlier pass 1 already holds Clayton's statement that South Asian practice always splits 7 as 3+4 and 5 as 2+3. THEORY ONLY — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)

**Laya (tempo), and timing inside the cycle: Hindustani, measured**
- The Hindustani Music Rhythm dataset (HMRf) holds 151 two-minute excerpts, 5.03 h, with 36,011 matra and 2,876 sam annotations. By tal: tintal 54 pieces (17,142 matras, 1,081 sams), ektal 58 (12,999; 1,087), jhaptal 19 (3,029; 302), rupak 20 (2,841; 406). MEASURED — [Srinivasamurthy, Holzapfel, Ganguli & Serra 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full)
- Lay classes by median tempo: vilambit 10 to 60 matras a minute (MPM), madhya 60 to 150, drut over 150. Matra periods run from under 150 ms to over 6 s. One ektal cycle ranges from 2.2 s to 69.7 s, "about five tempo octaves". In vilambit, beat periods are 1.12 to 3.05 s in tintal and 1.13 to 6.24 s in ektal. In madhya and drut they are 0.14 to 0.71 s in tintal and 0.38 to 1.03 s in rupak. MEASURED; table values read through a summary, check Tables 4 and 5 — [Srinivasamurthy et al. 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full)
- **The first matra after sam is the longest on average.** Its deviation is statistically significant for most tals, but not for rupak, and for tintal only in vilambit. In madhya and drut **the cycle speeds up toward its end, so the last matras are shortest**, which the authors read as release after sam and build-up toward the next. Rupak is the most even across positions. One vilambit jhaptal example had a first matra about 15% longer than a steady tempo predicts. MEASURED; the per-position values appear only in figures — [Srinivasamurthy et al. 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full)
- **Stroke density.** "The sam most often has the strongest accent", rupak excepted. Sam "is often approached with dense strokes and fillers", and the matra right after sam is often quieter or sparse. In vilambit, fillers cluster in the second half of each matra and the last few matras are dense. In vilambit tintal, matra 16 has many fillers, read as signalling the coming sam (āmad), and matra 14 has the strongest left-hand (bass) accent. In drut tintal, strong bass accents fall on matras 11 and 14. A dense matra is often followed by a sparse one. MEASURED in spirit, but **qualitative**: read off spectral-flux pattern plots, with no per-position onset counts in the text — [Srinivasamurthy et al. 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full)

**Carnatic corpus and tala tracking, measured**
- The Carnatic Music Rhythm dataset (CMRf) holds 176 pieces, 16.61 h, 121,602 beat annotations and 22,646 samas. Adi 50 pieces (4.21 h); rupaka 50 (4.45 h); misra chapu 48 (5.70 h); khanda chapu 28 (2.24 h). MEASURED; read through a summary — [Revisiting meter tracking in Carnatic music, arXiv 2509.11241](https://arxiv.org/pdf/2509.11241)
- The CMR metadata records each piece's **edupu**: "offset of the start of the piece, relative to the sama, measured in aksharas". It also records the kalai (cycle-length scaling). The 118-excerpt subset is two-minute cuts. MEASURED (that the annotation exists; no edupu distribution read) — [Zenodo 1264394](https://zenodo.org/records/1264394)
- Best audio tala trackers, F-measure (%), beat / sama. Adi 86.6 / 49.3 and rupaka 89.5 / 81.6 (BeatThis-FT). Misra chapu 95.6 / 86.7 and khanda chapu 93.5 / 68.5 (TCN-FS). Overall about 84.6 to 90.3 for beats against about 63.9 to 66.8 for sama. MEASURED; read through a summary — [arXiv 2509.11241](https://arxiv.org/pdf/2509.11241)

**Vocal timing against the cycle (khyal), measured on small sets**
- In 14 recordings of 5 Yaman bandishes in tintal (8 singers, 2,041 hand-labelled syllable onsets, 110 to 180 MPM), singers are "mostly lagging" at a line's start. There is "a significant drop in the timing deviation" on the matra just before sam and khali, and syllables near the new cycle's sam show "far less temporal deviation". Structural offsets are "generally limited to one matra, and in fewer cases 2". MEASURED, but compared on 2 performances, no magnitudes in text — [Expressive timing in Hindustani vocal music, arXiv 2503.21142](https://arxiv.org/html/2503.21142v1)
- In 28 concerts of two tintal bandishes (Bhimpalasi "Ja Ja Re", 15 concerts; Yaman "Yeri Aali", 13), sung onsets lag their canonical place "most of the time". Timing variation is highest in the first three syllables of line 1. "The syllables nearest the tala-cycle boundary show the least pitch and timing variation." For one artist, timing variation peaks on the syllable at sam. MEASURED; mostly in figures. The abstract's "ten artists" conflicts with the table's 15 and 12 — [Melodic and metrical elements of expressiveness, arXiv 2508.04430](https://arxiv.org/html/2508.04430v1)

**How a sung line meets sam: mukhda and eduppu**
- Across Clayton's ten rupak khyals, "a mukhra of 1½–2½ matras, followed by an extended articulation on sam, is the most common pattern". That is a short pickup that lands on and holds the cycle's first beat. Instrumental openings are noted from matra 1.5 and from matra 2.5. MEASURED (descriptive count over 10 pieces, no table) — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- Carnatic eduppu types. Sama: the line starts with the tala. Anagata: it starts after sama. Atita: it starts before sama, which "is rarer". Of Syama Sastri's 72 known compositions, **47 begin sama and 25 anagata** (per Manju Gopal). Most adi-tala varnams begin on sama; most ata-tala varnams begin anagata, 2 units after samam. Common adi offsets are 2, 4 and 6 aksharas. One example has its arudi (landing syllable) "paahi" falling on samam. MEASURED count (secondary: a Medium essay citing Manju Gopal; check the original) — [Kavyavriksha, Eduppu](https://medium.com/kavyavriksha/eduppu-the-pivotal-point-where-the-lyrics-commence-in-the-tala-cycle-67445542faa1)
- The CompMusic examples show adi eduppus of 2, 4 and 6 aksharas, rupaka 2, misra chapu 4 and khanda chapu 2. THEORY ONLY (examples) — [CompMusic, Carnatic taala examples](https://compmusic.upf.edu/examples-taala-carnatic)
- The point where the sung line enters the tala "should be kept fixed" (citing a 1955 Music Academy lecture). Melody-syllable misalignment is "normal even within a set composition". In one Telugu kriti's niraval (improvised variations on one line), syllable stress "becomes almost irrelevant" in later stages. THEORY ONLY plus a single-performance case study — [Radhakrishnan 2012](https://openresearch-repository.anu.edu.au/bitstream/1885/9423/3/Radhakrishnan_Musicolinguistic2012.pdf)

**Tihai: arithmetic of the landing**
- A tihai repeats a phrase three times with two (usually equal) gaps and normally ends on sam. The tintal examples are 4 2 4 2 4 (3×4 + 2×2 = 16) and 2 5 2 5 2 (3×2 + 2×5 = 16). A chakradar ("tihai of tihais") gives (4+1+1+1) × 3 × 3 + 1 + 1 = 65 = 16×4 + 1, so the last stroke falls on sam after four cycles. **An anagat "ends one beat before the sam".** The source contradicts itself: its own 4 2 4 2 4 example "lands on the downbeat" with the next phrase starting there. THEORY ONLY (tertiary source; check against a primary text such as Clayton 2000) — [Wikipedia, Tihai](https://en.wikipedia.org/wiki/Tihai)
- No primary source on Carnatic korvai or mora arithmetic was read. Gap below.

### Inferences
- **The checksum works.** Beat annotations per sama come out at 22,793/2,882 = 7.91 (adi), 22,668/7,582 = 2.99 (rupaka), 54,309/7,795 = 6.97 (misra chapu) and 21,382/4,387 = 4.87 (khanda chapu). So CMR annotates at the beat level (8, 3, 7, 5 beats), not the akshara level, and an onset-by-beat count could be made from it directly. OUR INFERENCE (arithmetic)
- **Same grouping, opposite weight on one.** Hindustani rupak and Carnatic misra chapu are both 3+2+2. Rupak's sam is a khali and "not accented", while misra chapu's beat 1 is listed as accented, along with 4 and 6. So a 7-cycle's grouping does not fix whether its first beat is heavy. That is a style weight, exactly as earlier pass 1 inferred from rupak alone. Both agree that the start of the 2+2 half (beat 4) is strong. OUR INFERENCE (from two THEORY ONLY descriptions plus Clayton's MEASURED subdivision rates)
- **The half-cycle is a landmark everywhere, but its colour is a dialect.** In tintal, jhaptal, drut ektal and deepchandi, khali opens the second half (tintal matra 9 of 16, jhaptal 6 of 10). In dadra and keherwa it falls on the second half too (matra 4 of 6, matra 5 of 8). Western 4/4 puts its secondary strong beat at the same midpoint (beat 3). Hindustani marks that point by taking the bass away, the West by adding weight. For 6/8: dadra = 3+3 with the khali on the second dotted-quarter is the Indian 6/8. It predicts that the second beat of a 6/8 bar is a named, distinct landmark but lighter in bass and weight than beat 1, consistent with the earlier beat-strength tree. OUR INFERENCE
- **Drut ektal is 12/8.** Its fast-tempo count of four groups of three matras (X 2 0 3) is the 12/8 grouping, with the khali on the third dotted-quarter. That is a direct triple-subdivision analogue for 6/4 and 12/8 clips. OUR INFERENCE
- **Density before the landing, sparseness after it.** "Sam approached with dense strokes and fillers" and "matra after sam sparse and longest" amount to measured (if qualitative) evidence for the earlier cross-tradition invariant: density on and just before strong points (pass 1, jembe). In a 3/4 bar this predicts that beat 3 (before the next one) is fuller than beat 2 (after one). Earlier SUMMARY finding 2 said the same thing on other grounds. OUR INFERENCE, supported by MEASURED qualitative patterns
- **Early arrival is a named device, not an error.** The anagat tihai ends one beat before sam on purpose, and the Carnatic atita eduppu starts before sama but "is rarer". Both traditions treat arriving early as a marked, deliberate choice. Arriving late or "lagging" is the unmarked expressive default in khyal singing, and lag narrows as sam nears. That fits 749.253's fix (early entry only at the metre table's own share) and argues for a **low default** early-entry weight outside 4/4 pop. OUR INFERENCE
- **Landing fixed, start floating.** A tihai of length L = 3p + 2g whose last stroke falls on sam in an N-matra cycle must start at matra s ≡ 2 − L (mod N). The cadence is computed backward from where it lands. Clayton's modal mukhda (a 1½ to 2½-matra pickup into a held sam) is the melodic form of the same idea. This is the engine's title-line problem (749.232, .235, .250): fix the stressed arrival on the bar's first beat, then fit the pickup behind it, instead of fixing the start. OUR INFERENCE (arithmetic plus analogy)
- **Tempo and the felt beat.** Madhya lay (60 to 150 MPM, 0.4 to 1.0 s a matra) brackets the 0.6 s preferred beat from pass 1. Vilambit matras (1 to 6 s) are far above it, which is why fillers in each matra's second half carry the felt pulse, and drut matras (under 0.4 s) are grouped. The tradition thus keeps a felt beat near 0.6 s by shifting the metric level across about five tempo octaves. That supports pass 1's finding 4, that the first-beat rule should follow the level nearest 0.6 s, not the notated beat. OUR INFERENCE
- **Sama is acoustically harder to find than the beat** (sama F 49 to 87 against beat F 86 to 96). That fits a "one" that is not reliably the loudest event. But tracker error has many causes, so this is weak support only. OUR INFERENCE

### Gaps
- **No numeric onset or stroke histogram by matra was found for jhaptal, ektal, tintal, adi, misra chapu or khanda chapu.** Srinivasamurthy et al. 2017 give only qualitative readings of plots. Clayton 2020 gives per-matra subdivision rates for rupak only, and the text the summary saw states only those for matras 1, 3, 5 and 7. The CMR and HMR annotations would allow the count on audio, but both are restricted (section 5).
- No measured distribution of eduppu offsets across a corpus was read. CMR records edupu per piece, so a count is possible if access is granted.
- Theka bols for tintal, ektal, jhaptal, dadra, keherwa and deepchandi were not found in any source read. They are not given here, to avoid unsourced claims.
- No primary source on Carnatic korvai or mora arithmetic, or on tihai in a peer-reviewed text, was read.
- No measured study of deepchandi or of Carnatic rupaka's stroke pattern was found.

---

## 2. Raga: vadi, samvadi, nyas, measured pitch distributions and the drone

### Takeaway
The vadi (the raga's "most important" note) is the clearest cross-cultural analogue of "leaning on one pitch". In probe-tone ratings, once tonic and fifth are set aside, **the vadi was rated above the other scale tones by Indian and Western listeners alike, while the samvadi was not**. A single favoured non-tonic pitch is heard as such. Computational raga work builds pitch histograms by time, but **no source read reports the share of time on Sa or on the vadi as a number**. The Sa and Pa drone carries the tonic outside the melody.

### Cited Findings
- Castellano, Bharucha & Krumhansl used 10 rags (Bhairav, Yaman, Bilaval, Khamaj, Kafi, Asavri, Bhairvi, Todi, Purvi, Marva) with synthesised sarod-like tones and a C and G (Sa and Pa) drone. The drone sounded during the context but not the probe, and was left out of the duration measure. Each block opened with the sthayi twice (mean 65.75 s), then 12 scored probe trials. MEASURED — [Castellano, Bharucha & Krumhansl 1984](https://core.ac.uk/download/191890562.pdf)
- **Vadi.** With Sa and Pa removed, the vadi was rated higher than the remaining that (parent scale) tones, F(1, 15) = 18.41, p < .01, testing only rags whose vadi is not Sa or Pa. **The samvadi showed no preference.** MEASURED; read through a summary, check the exact F and whether it holds for both groups separately — [Castellano et al. 1984](https://core.ac.uk/download/191890562.pdf)
- That membership correlated r = .821 with ratings (Indian .832, Western .740, difference F(1, 9) = 6.40, p < .05). Duration and that membership together gave R = .905 (Indian .907, both predictors significant; Western .857, duration only). MEASURED — [Castellano et al. 1984](https://core.ac.uk/download/191890562.pdf)
- Chordia & Rae built frame-based pitch-class distributions (10 ms hop, tonic-tuned, octave-folded, just-intonation bins) on about 20 h, 31 raags and 19 performers. **"The tonic (C) is omitted from Figure 2 due to its ubiquity in all raags."** No share on Sa or the vadi is given. Unseen-data accuracy was PCD 75.2%, pitch-class dyads 57.1%, both 73.7%. The paper says 75% in the abstract, an internal inconsistency. Raag performances usually include "an accompanying drone that sounds the tonic and fifth". MEASURED — [Chordia & Rae 2007](https://archives.ismir.net/ismir2007/paper/000431.pdf)
- Ganguli & Rao (55 khayal concerts, 21.5 h, 26 artists, three allied raga pairs: Deshkar-Bhupali, Puriya-Marwa, Multani-Todi). Their **pitch-salience histogram** counts 10 ms frames, "so salience is proportional to accumulated duration". Their **svara salience** histogram uses only stable segments (within ±35 cents, at least 250 ms), weighted by duration. Their **svara count** histogram counts those segments. In Deshkar, a raw-pitch peak at Ni is "comparable to Re" but vanishes in the svara histograms, because Ni is a kan (grace or touch note). Allied pairs separate at AUC up to .99. MEASURED; read through a summary — [Ganguli & Rao 2018, TISMIR](https://transactions.ismir.net/articles/10.5334/tismir.11)
- The most salient svara rises step-wise across the vistar (the slow, unmetred opening) in their plots, with no numbers in the text. MEASURED (qualitative) — [Ganguli & Rao 2018](https://transactions.ismir.net/articles/10.5334/tismir.11)
- The Indian Art Music Raga Recognition features (Gulati et al.) include pitch, tonic, and **nyas** (resting-note) and tani segments per recording. They are open under CC BY 4.0; audio is by request. MEASURED (dataset content) — [Zenodo 7278506](https://zenodo.org/records/7278506)
- The SANGEET XML schema stores each raag's vadi, samvadi, aroha, avaroha, jati and pakad alongside the notation. MEASURED (dataset content) — [SANGEET, arXiv 2306.04148](https://ar5iv.labs.arxiv.org/html/2306.04148)
- In 310 Bollywood hits (1953 to 2013, mukhda only), Asavari and Bilawal scales each cover "almost a quarter", together half in any decade. Bhairavi, Kafi and Khamaj cover another quarter. Kalyan covers 4% and disappears after the 1980s. Pentatonic scales cover 8%. There are no songs in Bhairav, Marwa or Todi. MEASURED — [Choudhury, Bhagwan & Bali 2013](https://archives.ismir.net/ismir2013/paper/000103.pdf)
- Carnatic intonation work by Koduri, Serrà, Gulati and others (pitch-histogram peak parametrisation) was located but **could not be read**: the repository link redirected in a loop. It is cited only as a pointer — [UPF repository item](https://repositori.upf.edu/items/7240fd78-c671-4ea0-9e1d-489141e481ca)

### Inferences
- **A two-level centre.** In raga the tonic (Sa) is held by the drone and by its "ubiquity", while a separate non-tonic pitch (the vadi) is leaned on and is perceptually salient. This splits pass 2's single "commonest pitch" variable into two: **tonal anchor** (tonic, carried by drone, finals and strong beats) and **leaned-on pitch** (the most-sung non-tonic degree). The engine's 749.255 ceiling acts on the commonest pitch whichever it is. A raga-like dialect would allow a high share on one non-tonic degree, provided the tonic keeps the anchor positions. OUR INFERENCE
- **The samvadi null result.** Only one favoured pitch beyond tonic and fifth stood out. That suggests a melody's lean is perceptually a one-peak variable, not a two-peak one, which favours a single "leaned-on degree share" variable over a full profile match. OUR INFERENCE (one study, 16 listeners)
- **Count against duration, again.** Ganguli & Rao's kan notes are frequent in raw time-pitch but vanish once only stable notes of 250 ms or more are counted. That is the Indian form of pass 2's "count share against duration share (D)". Short ornamental notes inflate a pitch's onset share without adding to its perceived weight. So 749.255's commonest-pitch figure should be read on duration and on notes above a minimum length, as well as on onsets. OUR INFERENCE
- **The drone means the melody need not carry the tonic.** Castellano et al. left the drone out of their duration measure and still found r ≈ .82 with melody durations. So in a drone dialect the melody's own tonic share can be lower than in a cappella folk without losing the centre. For the engine (no drone, sparse chords), the anchor must come from finals and downbeats instead. OUR INFERENCE
- **Bollywood scale use is Western-compatible.** Asavari ≈ natural minor and Bilawal ≈ major cover about half the hits, and Kafi (≈ Dorian), Khamaj (≈ Mixolydian) and Bhairavi (≈ Phrygian) most of the rest. Film song's pitch dialect sits close to the engine's modal pool. The scale equivalences are standard theory and were not sourced in this pass. OUR INFERENCE

### Gaps
- **No study read reports the share of time (or of notes) on Sa, Pa or the vadi in any raga corpus.** This is the same gap pass 2 found for non-Western corpora. It could be counted from the open CC BY 4.0 Raga Recognition pitch features (tonic-normalised), or from SANGEET's symbolic notation.
- Nyas: no measured share of phrase-final time on nyas notes was read, though the Raga Recognition features include nyas segments.
- Koduri et al. and Serrà et al. pitch-histogram papers (Carnatic intonation, peak shape) could not be read. Bozkurt-style histograms for Indian music were not reached.
- No probe-tone study of Carnatic ragas or of film song was found.

---

## 3. Song and text-setting: film song, kriti, bhajan and folk; stress and syllable weight against the beat

### Takeaway
Measured text-setting data for South Asian song are thin. The newest Hindi-Urdu Bollywood study finds **no duration matching for heavy or stressed syllables and only a "very weak" on-beat preference for stressed syllables**. That revises the earlier pass's "none" to "very weak, by alignment not length". In Carnatic and Hindustani composition the governing rule is **where the line enters and lands against the cycle** (eduppu; mukhda into sam), not word stress. Misalignment of melody and speech stress is described as normal.

### Cited Findings
- **Hindi-Urdu Bollywood, 2026 update.** 16 Bollywood songs ("Choli Ke Peeche", "Heeriye", "Kabira", "Raataan Lambiyaan" among them), coded from sheet music, excluding melismas, syllables over four beats, onomatopoeia and syncopated beats. Stress was coded only for bisyllabic words, where analysts agreed. Results: heavy syllables assumed stressed "were not set to longer beats", and evidence for stress is "very weak", with putatively stressed syllables "somewhat more likely to fall on on-beats". The authors conclude that stress is carried by beat alignment, not duration, as in Korean. MEASURED, but a slide deck with no counts or coefficients in the text; preliminary — [Rehan et al., LSA 2026 slides](https://rehan-muh.github.io/assets/files/presentations/lsa_2026_pres.pdf)
- That partly revises the 2025 presentation in pass 1, which found "no preference" for heavy syllables on longer notes or on the strongest beat at 95 to 115 BPM. MEASURED; preliminary — [Charan, Rehan & Narkar 2025](https://rehan-muh.github.io/assets/files/presentations/asa_2025_hindi.pdf)
- In sung Hindi, consonants are often given their own syllables. "Badnam" is sung as four syllables, and "darling" in "Munni Badnam" as four. Weak syllables often fall on strong beats, and the added "ghost" syllables are short but often accented. Khayal repeats a four-to-six-line text "perhaps 20–30 times" in about ten minutes. THEORY ONLY (a composer's anecdotal essay) — [Esmail 2014, NewMusicBox](https://newmusicusa.org/?p=276922)
- **Carnatic composition.** Eduppu, the entry point against sama, is fixed, and a pallavi's structure "must not be altered". Vowel lengthening can push an eduppu earlier: in "Ninne Bhajana", "Seetha" needs its vowel stretched, so the entry moves into the previous count. Words may straddle cycles for prasa (rhyme on the second syllable), as in "Purandaradi", where "pu" ends the previous cycle. THEORY ONLY (practitioner essay with cited lecturers) — [Kavyavriksha, Eduppu](https://medium.com/kavyavriksha/eduppu-the-pivotal-point-where-the-lyrics-commence-in-the-tala-cycle-67445542faa1)
- In a Telugu kriti's niraval, pitch rises land on unstressed syllables and rhythmic stress falls on non-initial syllables. Misalignment is "normal even within a set composition". MEASURED (one performance, qualitative) — [Radhakrishnan 2012](https://openresearch-repository.anu.edu.au/bitstream/1885/9423/3/Radhakrishnan_Musicolinguistic2012.pdf)
- **Khyal.** Pitch variation is highest at a line's start and end, which fall on beats 7 and 5 of tintal, and lowest at the cycle boundary. Pitch gestures and timing gestures do not fall on the same syllables. MEASURED (figures only) — [arXiv 2508.04430](https://arxiv.org/html/2508.04430v1)
- **Film song form.** The standard Hindi film song opens with a mukhda (refrain with "a catchy tune"), then an instrumental interlude, then "two or three antaras with different tunes from the mukhda". Each antara ends in a connector line leading back to the mukhda, and the song returns to the mukhda after each antara. Departures exist: antaras on the mukhda's tune, songs that open on an antara, ghazals with no connector. THEORY ONLY (an expert enthusiast blog, examples without counts) — [Songs of Yore](https://www.songsofyore.com/where-is-the-mukhada-gone-where-is-antara-gone/)
- **Qawwali.** The lead qawwal uses bayan, a spoken or semi-spoken explanation of the poetry. Phrases are repeated so the audience can absorb them, linked to zikr (remembrance), and performances run to over 115 minutes (Aziz Mian). No call-and-response counts, taal names or clap patterns are given. THEORY ONLY — [Hemani 2025, World Music Textbook](https://www.worldmusictextbook.org/chapters/hemani-2025)

### Inferences
- **Two separable constraints, again.** Pass 1 split text-setting into "fill the strong position" and "the strong position's syllable is stressed", plus "strong is long" from Finnish. Hindi-Urdu pop sets "strong is long" at about zero and "stressed on beat" at very weak. Carnatic sets both low inside the line and makes **entry and landing against the cycle** the hard constraint. The weights differ by language; the variables are the same. OUR INFERENCE
- **The engine's stress rule should not lean on duration for South Asian styles.** For any Hindi-Urdu style table, 749.231's stress-on-first-beat score is the only stress term that has any (weak) support, and Arjava and Kentner's "heavy on the crotchet of a crotchet-quaver pair" should be weighted near zero. OUR INFERENCE
- **The entry point is a section-level parameter, not a per-line accident.** In Carnatic practice the eduppu is fixed per composition and returns after every improvised stretch. The analogous engine variable is the offset of each section's first sung onset from the bar line, held constant on every return of that section. OUR INFERENCE
- **Lines meeting the landing.** In khyal, timing freedom is greatest at a line's start and least at the cycle boundary. That matches pass 1's finding that line edges tolerate mismatch, with one refinement: leniency belongs at the line's *opening*, while the *landing* at the cycle boundary is held tight. OUR INFERENCE

### Gaps
- **No measured text-setting study by tal was found** for film songs (dadra against keherwa), Tamil, Telugu or Kannada kriti, bhajan, lavani, baul or qawwali. No study gives the share of stressed or heavy syllables on beat 1 against other beats of dadra (the 6/8 case).
- No count of how often Bollywood songs use dadra (6) against keherwa (8) was found. Choudhury et al. 2013 studied scales only. No metre share for Hindi film song is reported here.
- Qawwali call-and-response (lead line, chorus repeat, girah insertion) has no measured description in what was read. Lavani and baul were not reached.

---

## 4. Form and repetition: cyclic form, mukhda returns, exact repeats

### Takeaway
Cyclic forms are built on a refrain line that keeps returning to the same point in the cycle. In 28 khyal concerts, **line 1 (the mukhda) accounts for about 51 to 56% of all line renditions**. Each return is varied in pitch and timing but anchored at sam. Film song uses mukhda-antara form with a return to the mukhda after each antara. No exact cycle-length repeat rate was found.

### Cited Findings
- Line renditions (L1, L2, L3, L4): Bhimpalasi "Ja Ja Re" 167, 39, 47, 47 across 15 concerts; Yaman "Yeri Aali" 94, 32, 35, 23 across 13 concerts. Line 1, the mukhda, "is sung far more often than other lines". Variation between repetitions was scored by NLSS (Normalised Levenshtein Substitution Score) on pitch shapes at 10 intervals a beat. MEASURED — [arXiv 2508.04430](https://arxiv.org/html/2508.04430v1)
- The syllables nearest the cycle boundary vary least in pitch and timing across repetitions. MEASURED (figures) — [arXiv 2508.04430](https://arxiv.org/html/2508.04430v1)
- Khayal repeats a four-to-six-line text "perhaps 20–30 times" in about ten minutes, each time to new music. THEORY ONLY (estimate) — [Esmail 2014](https://newmusicusa.org/?p=276922)
- In tani avartanam (the percussion solo), the vocalist hands over at a set eduppu, and after the solo the song restarts at that same eduppu. THEORY ONLY — [Kavyavriksha, Eduppu](https://medium.com/kavyavriksha/eduppu-the-pivotal-point-where-the-lyrics-commence-in-the-tala-cycle-67445542faa1)
- Hindi film song: mukhda, then two or three antaras on different tunes, each returning to the mukhda through a connector line. THEORY ONLY — [Songs of Yore](https://www.songsofyore.com/where-is-the-mukhada-gone-where-is-antara-gone/)
- A dense matra is often followed by a sparse one, to contrast progress through the cycle. MEASURED (qualitative) — [Srinivasamurthy et al. 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full)

### Inferences
- **Refrain share.** 167/300 = 0.557 and 94/184 = 0.511 of line renditions are the mukhda. In a cyclic dialect, a single cycle-length line is over half of what is sung. That sits at the high end of the repetition range pass 3 found (94% of passages repeated somewhere, Ollen & Huron). OUR INFERENCE (arithmetic)
- **Repeat the landing exactly; vary the approach.** Repetitions of the mukhda vary most at the opening syllables and least at the sam boundary. So the cyclic form of "a section repeats its bar rhythms" is a repeated landing rhythm with a varied approach. For 749.257 and .259, that argues for keeping the rhythm of a line's *last* bar (the cadence bar) exact on repeats, and letting the opening bar vary when syllable counts differ. OUR INFERENCE
- **Mukhda-antara maps to verse-chorus inverted.** The refrain comes first and returns after each new-tune antara. The engine's verse-chorus plan already covers this. The only dialect setting is "the song opens on the refrain", a form switch, not a new variable. OUR INFERENCE

### Gaps
- No exact (note-for-note or stroke-for-stroke) cycle-length repeat rate was found for theka, film song or kriti.
- No count of distinct bar or cycle rhythms per section, the 749.259 measure, exists for any Indian repertory read.
- The khyal line counts are two bandishes in one tal (tintal). How they generalise is unknown.

---

## 5. Corpora and licences

### Takeaway
Two open, machine-processable South Asian sources exist and suit the project: **SANGEET** (Bhatkhande notation in XML, CC BY 4.0) and the **Raga Recognition features** (pitch tracks, tonic and nyas segments, CC BY 4.0). Saraga is CC BY-NC-SA 4.0, usable for non-commercial research only, with share-alike. The two CompMusic rhythm datasets (CMR, HMR) are restricted on Zenodo with no licence stated. Clayton's rupak data are "freely shared for research", licence unconfirmed.

### Cited Findings

| Corpus | Contents | Licence | Machine processing | Source |
|---|---|---|---|---|
| **SANGEET** (Bhatkhande, Kramik Pustak Malika vol. 2) | Symbolic XML: 319 compositions in 10 raags (116 used: Bhairav 42, Todi 39, Poorvi 35). Taal fields (matra, vibhag, tali and khali indices); raag fields (vadi, samvadi, pakad). Lyrics not yet transcribed; durations only as notes per cell | **CC BY 4.0** (Zenodo) | **Allowed** with attribution | [Zenodo 10112880](https://zenodo.org/records/10112880); [arXiv 2306.04148](https://ar5iv.labs.arxiv.org/html/2306.04148) |
| **Indian Art Music Raga Recognition dataset** (features: CMD, HMD) | Pitch, tonic, nyas and tani segments; metadata. Audio by request | **CC BY 4.0** (features), open; audio terms separate, unconfirmed | Features **allowed**; audio unconfirmed | [Zenodo 7278506](https://zenodo.org/records/7278506) |
| **Saraga** (Carnatic and Hindustani) | 249 Carnatic recordings (52.7 h, 96 ragas, 10 talas) and 108 Hindustani (43.6 h, 61 ragas, 9 talas). Sama, section, tempo and melodic-phrase annotations on subsets; 168 Carnatic multitracks | **CC BY-NC-SA 4.0** on Zenodo; the GitHub page says "different open licenses" without naming them | **Allowed for non-commercial use**, share-alike; per-file licences unconfirmed | [Zenodo 4301737](https://zenodo.org/records/4301737); [mtg.github.io/saraga](https://mtg.github.io/saraga) |
| **Carnatic Music Rhythm (CMR)** | 176 pieces, 16.6 h, beat, sama and edupu annotations | Zenodo access **restricted**, licence field empty: **licence unconfirmed**. The CompMusic site footer is CC BY-NC-ND 3.0, but the page says that applies "unless otherwise specified" | **Unconfirmed**; request needed | [Zenodo 1264394](https://zenodo.org/records/1264394); [CompMusic page](https://compmusic.upf.edu/carnatic-rhythm-dataset) |
| **Hindustani Music Rhythm (HMR)** | 151 excerpts, 5.03 h, sam and matra annotations, lay classes | Zenodo **restricted**, no licence: **licence unconfirmed** | **Unconfirmed**; request needed | [Zenodo 1264742](https://zenodo.org/records/1264742); [Srinivasamurthy et al. 2017](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2017.00020/full) |
| **Clayton, Leante & Tarsitani, NIRP1 Rupak Tal Khyals** (OSF) | Media and onset annotations, R scripts | "Freely shared for research purposes"; no licence named. The OSF API was blocked from this session: **licence unconfirmed** | **Unconfirmed** | [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60); DOI 10.17605/OSF.IO/FQUB5 |
| IEMP North Indian Raga (OSF) | Named in Clayton's references; contents not read | **Licence unconfirmed** | Unconfirmed | DOI 10.17605/OSF.IO/KS325, via [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60) |
| CompMusic **Dunya** (Carnatic and Hindustani research corpora) | Audio and metadata behind the datasets above | Not read; **licence unconfirmed** | Unconfirmed | [CompMusic corpora page](https://compmusic.upf.edu/smc-2014-corpora) |
| Khyal timing sets (arXiv 2503.21142; 2508.04430) | Hand-labelled syllable onsets (2,041), tintal grids; recordings from YouTube and commercial sources | Papers CC BY 4.0; **data licence not stated**; recordings third-party | **Unconfirmed** (annotations); audio not usable | [2503.21142](https://arxiv.org/html/2503.21142v1); [2508.04430](https://arxiv.org/html/2508.04430v1) |
| Bollywood 310-song scale set | Mukhda scales by decade | No dataset release found: **licence unconfirmed** | Unconfirmed | [Choudhury et al. 2013](https://archives.ismir.net/ismir2013/paper/000103.pdf) |
| Hindi-Urdu text-setting tokens (16 songs) | Coded from sheet music | **Licence unconfirmed**; sheet music under copyright | Unconfirmed | [LSA 2026 slides](https://rehan-muh.github.io/assets/files/presentations/lsa_2026_pres.pdf) |
| World Music Textbook chapter (qawwali) | Text only | CC BY-NC-ND 4.0 | Reading only; no derivative data | [Hemani 2025](https://www.worldmusictextbook.org/chapters/hemani-2025) |

- All of the CMR, HMR, Saraga and Raga Recognition sets are in, or linked from, the `mirdata` loader. MEASURED (dataset pages) — [Zenodo 4301737](https://zenodo.org/records/4301737); [Zenodo 7278506](https://zenodo.org/records/7278506)

### Inferences
- **SANGEET is the cheapest new count for the engine.** It is symbolic, CC BY 4.0, small (one GitHub repository), and tagged with taal and vadi. It allows notes per matra by position (sam, tali, khali) and leaned-on-pitch share against the stated vadi, with no audio processing. Its file sizes were not checked; check them before cloning. OUR INFERENCE
- If Luthier or its outputs are ever commercial, Saraga's NC term rules it out for anything beyond research reading. CC BY sources (SANGEET, Raga features) carry no such limit. OUR INFERENCE

### Gaps
- The SANGEET GitHub repository's own licence file could not be checked from this session. The Zenodo record says CC BY 4.0, and the repository should be confirmed to match.
- Dunya's terms, the OSF licences, and the Bhatkhande source volumes' copyright status (1950s translation) are unconfirmed.
- No openly licensed symbolic corpus of Bollywood melodies, Carnatic kritis (beyond the varnam set, not read) or folk song (lavani, baul) was found.
- Whether the Hooktheory data the project holds include any Indian film songs is unknown. Do not assume they do.

---

## 6. Core against dialect, and testable ideas

### Takeaway
South Asia confirms the shared core found earlier and adds two settings to it: **where the landing falls and how the line approaches it**, and **a two-level pitch centre (drone or tonic anchor plus one leaned-on pitch)**.

### Cited Findings
- Everything in this section rests on sections 1 to 5, with the sources linked there. No new source is introduced.

### Inferences

**(a) Core against dialect** (OUR INFERENCE throughout)

*Matches the shared core:*
1. Cycles are built only from 2s and 3s, grouped as evenly as the length allows (3+2+2, 2+3, 2+3+2+3, 3+4+3+4).
2. Each cycle has one privileged return point (sam or sama), to which phrases, tihais, mukhdas and improvisation resolve.
3. Strokes get denser just before the return point and sparser just after it, and timing varies least at the landing.
4. A felt beat sits near the preferred tempo: madhya lay brackets 0.6 s, and other lays shift the metric level.
5. Tonal hierarchy tracks time on tone (r ≈ .82), across cultures.
6. A cycle-length refrain recurs heavily (mukhda over half of line renditions in khyal).

*Local weights (the dialect):*
1. Whether "one" is heavy. Light in rupak, heavy in misra chapu, on the same 3+2+2.
2. How the half-cycle is marked. Khali takes the bass away where the West adds weight.
3. Entry offset against the downbeat. Carnatic sama 47/72 against anagata 25/72 for one composer, against the project's 0.10 late-entry table.
4. Early arrival rare and marked (anagat, atita), with lag as the expressive default in khyal.
5. Stress-beat alignment very weak and duration matching absent in Hindi-Urdu.
6. A drone carries the tonic outside the melody, so the melody can lean on a non-tonic vadi.
7. Ornament notes (kan) are frequent by count but weightless by duration.

**(b) Testable ideas**

| # | Variable | Expected direction or value | How to count (data already held, or a named open source) | Bears on | Label |
|---|---|---|---|---|---|
| 1 | Pickup-to-landing: share of section-opening and title lines whose first stressed or long note lands on beat 1 after a pickup of 1.5 to 2.5 beats | Common across styles; the modal pickup length is 1.5 to 2.5 beats (Clayton, 10 khyals). The engine below the clips | Hooktheory 3/4 and 6/4 clips; 3/4 and 6/8 lead sheets; Lieder; Essen (phrase starts) | 749.232, .250, .253 | OUR INFERENCE (Clayton MEASURED descriptive) |
| 2 | Pre-landing density: onsets per slot in the beat before a phrase-final downbeat, against the same beat elsewhere | Higher before a phrase-final downbeat (the āmad effect) | Essen 3/4 and 6/8 phrase ends; lead sheets; Lieder | 749.253; K3 | OUR INFERENCE (Srinivasamurthy 2017 MEASURED qualitative) |
| 3 | Post-downbeat sparseness: onset share on beat 2 against beat 3 of 3/4 (and the second against the third eighth of each 6/8 group) | Beat 2 ≤ beat 3; the slot after the downbeat is the sparsest strong-adjacent slot | Same as row 2; compare with the engine pool | 749.231; K3 | OUR INFERENCE |
| 4 | Late entry share: lines (or sections) whose first sung onset falls after the downbeat | A style weight. About 0.35 for one Carnatic composer (25/72) against the table's 0.10; expect the lead sheets nearer 0.10 and Lieder to vary | Lead sheets; Lieder; Hooktheory clips; CMR edupu field if access is granted | 749.253 (lines late) | MEASURED (Carnatic, secondary) and OUR INFERENCE |
| 5 | Section-constant entry offset: the same first-onset offset on every return of a section | High consistency in held songs (eduppu is fixed by rule) | Lead sheets and Lieder with repeated sections; engine pool | 749.257, .252 | OUR INFERENCE (THEORY ONLY source) |
| 6 | Weight on "one" separated from grouping: beat-1 onset and stress share across 3/4 styles | Spreads widely by style at fixed grouping (rupak against misra chapu) | 3/4 lead sheets (standards) against Essen 3/4 against Lieder 3/4 against Hooktheory pop 3/4 | 749.231; K3 (the borrowed 0.45) | OUR INFERENCE |
| 7 | Half-bar landmark in 6/8 and 6/4: onset and stress share on the second dotted-quarter (6/8 beat 4) against beat 1 and the weak eighths | Beat 4 below beat 1 but clearly above the weak eighths (dadra's khali) | 6/8 lead sheets; Essen 6/8; Hooktheory 6/4 | 749.256, .231 | OUR INFERENCE |
| 8 | 6/4 as 2×3 or 3×2: onset share on beats 3 and 4 of 6/4 | If 2×3 (drut ektal or 12/8 type), beat 4 > beat 3; if 3×2, the reverse | Hooktheory 6/4 clips | 749.256 | OUR INFERENCE |
| 9 | Leaned-on non-tonic degree: share (by duration) of the commonest non-tonic pitch class, and whether it is ranked above the tonic | One non-tonic degree may lead without loss of centre when the tonic holds finals and downbeats. Only one such peak (the samvadi null) | Essen; lead sheets; engine pool; SANGEET against its stated vadi (CC BY 4.0) | 749.255 | MEASURED analogue (Castellano vadi F = 18.41; samvadi n.s.) and OUR INFERENCE |
| 10 | Commonest-pitch share counted on notes of at least a minimum length (the kan filter) as well as on all onsets | Engine onset share falls more than folk's under the filter if its excess comes from short split or passing notes | Essen; engine pool (extends pass 2's four-way count) | 749.255, .226 | OUR INFERENCE (Ganguli & Rao MEASURED method) |
| 11 | Tonic and vadi time share in raga performance | Sa highest; vadi second among non-Pa degrees. Gives the first non-Western time-on-tonic figure | Raga Recognition features, tonic-normalised pitch, CC BY 4.0: share of frames within ±35 cents of Sa, Pa and the vadi. Check download size first | 749.255 (the reference value for a "leaning" dialect) | OUR INFERENCE (to be measured) |
| 12 | Notes per matra by tal position (sam, tali, khali) in composed bandishes | Sam and the pre-sam matra dense, khali sparser in bass but not empty in melody. Rupak sam light | SANGEET XML (notes per cell × taal indices), CC BY 4.0 | 749.231, .253 | OUR INFERENCE |
| 13 | Refrain share: the fraction of sung lines that restate the section's first line | High in cyclic and refrain styles (0.51 to 0.56 in khyal). Report pop and folk for comparison | Lead sheets and Lieder (Hooktheory clips are single sections, so they can't be used) | 749.257, .259 | MEASURED (khyal) and OUR INFERENCE |
| 14 | Exactness by bar position on repeats: whether the cadence bar is repeated more exactly than the opening bar when a line returns | Last bar more exact than first (the khyal mukhda varies most at its opening, least at sam) | Lead sheets; Lieder; engine pool | 749.257, .259 | OUR INFERENCE (arXiv 2508.04430 MEASURED, figures) |
| 15 | Timing and early-entry leniency by line position: allow early entry at the line's opening, hold the landing at the cycle boundary | Engine early-entry (834) and refit freedoms confined to openings; zero at the cadence downbeat | Engine-side rule check against lead sheets' cadence bars | 749.253, .254 | OUR INFERENCE |
| 16 | Stress-on-beat and stress-is-long as separate weights per language | Hindi-Urdu: on-beat very weak, long ≈ 0. English and German higher on both | Lieder (German) and English lead sheets with lyrics; compare with the Hindi-Urdu slides once counts are published | 749.236, .231 | MEASURED (preliminary) and OUR INFERENCE |
| 17 | Three-fold cadence (tihai-like): a figure stated three times ending on a downbeat at a section's end | Rare in Western song; a dialect operator, not a core rule | Essen; lead sheets | 749.257 (repeat operator) | OUR INFERENCE |
| 18 | Felt-beat level by tempo: the first-beat rule read at the level nearest 0.6 s | Slow 3/4 and 6/8 read at the eighth, fast at the bar (Indian lays shift the level across about 5 tempo octaves) | Hooktheory clips and lead sheets with tempo marks | 749.256 | OUR INFERENCE (Srinivasamurthy 2017 MEASURED ranges) |

### Gaps
- Rows 4, 11 and 12 need CMR edupu (restricted), the Raga Recognition feature download (open, size unchecked) or SANGEET (open, licence file unchecked on GitHub).
- None of the expected values above for 3/4 or 6/8 comes from a South Asian measurement of those metres. They are transfers by analogy, to be counted.
