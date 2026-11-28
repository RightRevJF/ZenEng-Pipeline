# Performance affordances: how the notes invite or block a performer's expressive strength

Scope note. This pass asks where a score gives a performer, and a singer in particular, room to add strength, and whether listeners respond at those moments. It builds on the neurochemical palette's split, "the notes set where and when an effect falls, and performance, sound and listener set much of how strong it is" ([1_palette.md](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md), equation 10, `y_c(t) = g_c · n_c(t)`), and on the shapes report's intensity-planning rules (one global peak at 0.65 to 0.9 of duration, ramps into arrivals; [Shapes of music like story arcs.md](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md)).

Labels: **MEASURED** (a study reports data), **THEORY ONLY** (a published model or practitioner source states it, no data on that point), **OUR INFERENCE** (derived here). Reading route: every source in this pass was read through a summarising fetch tool, never line by line, and several only through an abstract or a secondary account (stated per item). **Every figure below is to be checked against the original before it enters a rule file.** No TheSession.org data was used. No figure from the project's withdrawn studies appears. No data were downloaded. Nothing here asks Jason to judge music by listening to the engine's rendered audio.

## 1. Which computational score-to-performance rules predict where performers add intensity, slow and lengthen, and how much of performance the score explains

### Takeaway
The KTH rules give a compact, note-computable map of *where* performers add strength: louder with pitch height ("High loud"), louder, longer and with more vibrato on notes remote from the chord or key ("melodic" and "harmonic charge"), crescendo coupled to accelerando across phrase arches, lengthening and micropauses at phrase ends, and a final ritard. Data-driven models confirm that pitch height is the single strongest score predictor of pianists' loudness, but score features explain only about 17 to 28% of note-level dynamics variance, and the best single timing rule covers 14% of lengthenings. That is the "where yes, how much no" split again, measured.

### Cited Findings

**KTH rule system (Sundberg, Friberg, Frydén; Director Musices)**
- The 2006 overview describes rules for phrasing, micro-level timing, metrical patterns and grooves, articulation, tonal tension, intonation, ensemble timing and performance noise, and says combinations of rules and rule quantities can model emotional expression; a real-time implementation lets users steer expressive character ([Friberg, Bresin & Sundberg 2006, abstract via DOAJ](https://doaj.org/article/b9777deda14d4bfd918b6112f9f21c85)) [THEORY ONLY; abstract only, full text not read].
- The KTH model was built by "analysis-by-synthesis" with expert judgements and listening tests; expression is a weighted linear combination of rule effects; it won first prize at RenCon 2004 ([Cancino-Chacón, Grachten, Goebl & Widmer 2018 review](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) [THEORY ONLY for the model; the RenCon result is a MEASURED competition outcome, relayed].
- Rule definitions, from Friberg's 1995 thesis summary ([A Quantitative Rule System for Musical Performance](https://www.speech.kth.se/music/publications/thesisaf/sammfa2nd.htm)) [THEORY ONLY unless marked]:
  - **High loud**: "increases the loudness in proportion to the pitch height". It is described as modelling physical properties of voice, brass and some woodwinds. No dB value was given in what was read.
  - **Melodic charge**: "Sound level, duration and vibrato extent are increased in proportion to the melodic charge value". Melodic charge values correlate with Krumhansl-style probe-tone ratings at **r = 0.86** [MEASURED for the correlation].
  - **Harmonic charge**: "Sound level, duration and vibrato frequency are increased in proportion to the harmonic charge value", linearly interpolated between chord changes.
  - **Duration contrast**: short notes shorter and softer; K = 1 shortens eighth notes by about 5%. It was **not approved** in a preference test and was reformulated [MEASURED preference result].
  - **Phrase arch**: accelerando/ritardando arches over phrases, with "sound level ... coupled with the tempo variation so as to create crescendi and diminuendi".
  - **Phrase final note**: last note of a phrase and of the piece lengthened, with a micropause after; "In 70% of the cases the 15 subjects found the rule version the most musical" [MEASURED]. Described as resembling speech final-syllable lengthening.
  - **Punctuation**: micropauses at melodic-gesture boundaries; a preliminary evaluation found about 90% of boundaries appropriate [MEASURED, preliminary].
  - **Leap tone duration** (first note of an ascending leap shortened, second lengthened; reverse when descending), **Leap articulation** (level dip or micropause proportional to leap size), **Faster uphill** (shorter durations in ascending lines).
  - **Final ritard**: tempo at the end "decreased according to a square-root function of nominal time".
  - Preferred rule quantities from listening tests: a rule listed as "High high" **2.1** (probably High loud; the fetched text may be garbled, check), Leap articulation 1.9, Phrase final note 1.6, Melodic charge 1.4, Harmonic charge 1.2 [MEASURED; check].
  - Just-noticeable differences for duration: 2.5% for tones over 250 ms and 6 ms for short tones; rule-based JNDs were typically 3 to 4 times psychophysical values [MEASURED].
  - Singing link: the project began with the singing machine MUSSE; the rules "have concurrently been used for the synthesis of singing"; **Phrase arch and Duration contrast were fitted to two sung performances** (thesis Paper III) [MEASURED fit, numbers not read].
- The KTH group's own introduction page groups rules as differentiation (raise contrast between scale tones and note values), grouping (micropauses and lengthening at gesture and phrase boundaries) and ensemble rules, each scaled by a quantity k ([KTH performance introduction](https://www.speech.kth.se/music/performance/performance_intro.html)) [THEORY ONLY].

**Todd's phrase-arch model**
- Todd (1992) is cited for arch-like patterns in dynamics and tempo that clarify phrase structure ([Cancino-Chacón et al. 2018](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) [THEORY ONLY; relayed; Todd's equations were not read in this pass]. KTH's Phrase arch implements the same coupling of tempo and loudness ([Friberg thesis summary](https://www.speech.kth.se/music/publications/thesisaf/sammfa2nd.htm)) [THEORY ONLY].

**Widmer's machine-learned rules**
- From 13 Mozart sonatas (more than 106,000 performed notes, 41,116 melody notes), the PLCG learner found 17 simple rules. Rule TL2, "lengthen a note in a metrically weak position before a longer note", correctly predicted **1,894 lengthenings, 14.12% of all observed lengthenings**, with 588 false predictions (2.86% of counterexamples) and **precision .763**. Four rules together predicted "almost 23 percent" of lengthenings. The rules showed higher coverage on Chopin than on the Mozart they were learned from (no figures given). The authors call near-100% note-level coverage "totally impossible" ([Widmer, Dixon, Goebl, Pampalk & Tobudic 2003, "In Search of the Horowitz Factor"](https://www.cp.jku.at/people/widmer/papers/AIMag24-03-010.pdf)) [MEASURED].
- The same article gives no variance-explained figure for the multi-level phrase model, only a qualitative claim and a second place at RenCon 2002 ([same](https://www.cp.jku.at/people/widmer/papers/AIMag24-03-010.pdf)) [MEASURED, qualitative].

**Basis-function models (Grachten & Widmer; Cancino-Chacón)**
- Basis functions encode score properties (pitch, dynamics markings, metrical position, slurs and so on) and quantify their contribution to expressive dynamics and timing; later versions use feed-forward and recurrent networks ([Cancino-Chacón et al. 2018](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) [THEORY ONLY, model description].
- Fivefold cross-validated prediction of note-level loudness from the score ([Cancino-Chacón, Gadermaier, Widmer & Grachten 2017, Machine Learning 106](https://link.springer.com/content/pdf/10.1007/s10994-017-5631-y.pdf)) [MEASURED]:
  - Magaloff/Chopin (more than 150 pieces, over 300,000 notes): linear R² = **0.171** (r = 0.470); non-linear R² = **0.195** (r = 0.478).
  - Zeilinger/Beethoven (31 movements, over 70,000 notes): linear R² = **0.197** (r = 0.562); non-linear **0.266** (r = 0.568).
  - RCO/Symphonic (20 movements): linear R² = −0.352; best recurrent model **0.282** (r = 0.609).
  - The most important feature for Chopin was **pitch** (first-order sensitivity 0.168 linear, 0.200 non-linear); the paper states "pitch is (positively) correlated with expressive dynamics". For Beethoven it was the notated sforzando (0.209 / 0.289), then diminuendo, **duration** (0.056 / 0.126) and crescendo. Crescendo and diminuendo had total effects well above first-order effects, showing interactions. Notated accents were active on only 1.37% of Chopin notes.
  - Authors' caution: "a low error does not always imply that a performance sounds good."
- Consistent individual differences between performers are reported across comparison studies; the review gives no percentage split of performance variance between score and performer ([Cancino-Chacón et al. 2018](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) [MEASURED, relayed].

**Datasets named and their licences**
| Dataset | Content | Availability / licence | Machine processing |
|---|---|---|---|
| Vienna 4x22 | 4 pieces, 22 pianists, computer-controlled piano | "publicly available" per the 2018 review ([source](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | **Licence unconfirmed** |
| Batik/Mozart | 30+ pieces, one professional | Not publicly available ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | Not available |
| Magaloff/Chopin | 150+ pieces | Not publicly available ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)); the 2017 paper is CC BY 4.0 but the data are not | Not available |
| Zeilinger/Beethoven, RCO/Symphonic | as above | Not publicly available ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | Not available |
| Mazurka (CHARM) audio | 45+ pieces | "publicly available" ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | **Licence unconfirmed**; MazurkaBL annotations: **licence unconfirmed** (not checked) |
| CrestMuse PEDB | 40+ pieces | "publicly available" ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | **Licence unconfirmed** |
| e-Piano Competition | 900+ performances | "publicly available" ([same](https://www.frontiersin.org/journals/digital-humanities/articles/10.3389/fdigh.2018.00025/full)) | **Licence unconfirmed** |
| ASAP | 222 scores (MusicXML and MIDI), 1,067 to 1,068 MIDI performances, over 92 h, beat and downbeat annotations; audio via MAESTRO separately; page totals are internally inconsistent | **CC BY-NC-SA 4.0** ([GitHub README](https://www.github.com/fosfrancesco/asap-dataset)) | Allowed for non-commercial use with attribution and share-alike; no clause against machine processing was seen. MAESTRO's own licence: **unconfirmed** here |
| Vocal performance datasets (e.g., VocalSet, NUS-48E, choral sets) | not examined | **Licence unconfirmed** | Not checked in this pass |

### Inferences
- The KTH rules divide into two kinds for Luthier [OUR INFERENCE]. **Placement rules** read structure and say *where* a performer will push (High loud, melodic and harmonic charge, phrase arch, phrase-final lengthening, punctuation). **Scaling** is the rule quantity k, which listeners set by preference (1.2 to 2.1 in the tests above) and performers set by taste. The score fixes the first kind and cannot fix the second, which is the palette's split stated in performance-rule terms.
- Pitch being the top score feature for Chopin loudness (MEASURED) is empirical support for High loud in pianists. For singers the same direction is physically built in (section 2), so High loud should hold more strongly in voice than piano [OUR INFERENCE].
- An R² of about 0.17 to 0.28 for loudness means roughly three-quarters of note-level dynamics variance lies outside what current score models capture (performer, noise, unmodelled structure). Treat that as a ceiling on any "predicted gain" term from notes alone, not as the notes' true share [OUR INFERENCE].
- Widmer's TL2 (lengthen a weak-position note before a longer note) and KTH Phrase final note both say lengthening attaches to **notes followed by length or by a boundary**. A long note at a phrase end is therefore where performers already stretch; writing the peak word there aligns the peak with an existing performance habit [OUR INFERENCE].

### Gaps
- Exact dB-per-semitone values for High loud, and the melodic-charge and harmonic-charge scale values, were not in what was read; Friberg et al. 2006 full text was not opened.
- Todd 1992's kinematic equations and parameters were not read.
- No timing (as opposed to dynamics) R² from basis-function models was read; Widmer & Tobudic's phrase-level fit figures were not found.
- No published score-to-performance model specifically for **singing** was found in this pass (the 2018 review is piano-centred). KTH's fit to two sung performances is the only vocal fit located, without numbers.

## 2. Singing specifically: where the voice is loudest, brightest and most effortful; vowels, vibrato, breath and peak placement

### Takeaway
A voice is louder near the top of its range than the bottom by tens of decibels, so a note placed high in the singer's range carries a built-in loudness and effort affordance. Male trained voices add a singer's formant whose level rises faster than overall level, so loud high singing also brightens. High pitch costs vowel identity: sopranos retune the first resonance to the pitch above about 400 to 500 Hz, which pulls vowels together, and closed vowels lose out first. Vibrato runs at about 6 to 7 Hz, so a note needs a few tenths of a second before vibrato or a swell can show. Songwriting craft says to put the strongest musical positions on the most important stressed words.

### Cited Findings
- **Loudness rises with pitch.** In 10 college-trained singers, "there is a general increase in SPL with fo, here on the order of 50 dB in the 50–1000 Hz range"; the lowest intensity was 70 dB near the bottom of the range and the highest 113 dB near the top; dynamic range exceeded 25 dB (men) and 20 dB (women) over most of two octaves ([Titze & Maxfield 2017, JASA 142(4)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662467)) [MEASURED; check]. The authors attribute the rise to greater radiation efficiency at higher fo (about 6 dB per octave, a theoretical estimate) and greater lung pressure at higher fo ([same](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662467)) [THEORY ONLY for the 6 dB/octave mechanism].
- **Singer's formant (brightness).** "All male singers ... showed a clear singer's formant" among eight professional tenors, baritones and basses; soprano results varied, possibly from method limits at high fo. Cited work reports that "a 10 dB increase of the overall sound level of a vowel was accompanied by a 15 dB increase" in the singer's-formant region in one singer. The singer's formant is relatively stronger in vowels where that region is normally weak, which narrows the timbre difference between front and back vowels ([Sundberg 1995, "The singer's formant revisited", STL-QPSR 36](https://www.speech.kth.se/qpsr/1995/1995_36_2-3_083-096.pdf)) [MEASURED; OCR-damaged source, check values].
- **Resonance tuning at high pitch.** Almost all sopranos studied tuned the first vocal-tract resonance (R1) to f0 once f0 rose above about **400 to 500 Hz**; tuning is vowel-specific and begins "once f0 approached the value of R1 of that vowel in speech"; most singers cannot hold R1:f0 much above 1000 Hz, beyond which some switch to R2:f0 tuning up to about 2500 Hz; altos and belters can use R1:2f0 tuning at lower pitch, producing "a very loud sound"; resonance tuning can raise loudness with little extra vocal effort ([Smith, Wolfe, Henrich & Garnier 2013](https://www.phys.unsw.edu.au/jw/reprints/SMACsingers.pdf)) [MEASURED, the effort claim relayed from earlier work].
- **Vowel identity at high pitch.** In sopranos, R1 was approximately equal to f0 at high pitch; vowels "move, converge, and overlap" on the resonance plane, reducing intelligibility; for lip-rounded vowels R1 did not follow the tuning line near 1 kHz; the authors suggest tuning gives "greater radiated power for a given effort" (their reasoning, not measured); subjects sang softly without vibrato ([Joliveau, Smith & Wolfe 2004, JASA 116(4)](https://www.phys.unsw.edu.au/jw/reprints/Joliveauetal.pdf)) [MEASURED for tuning and convergence; THEORY ONLY for the power claim].
- **Pitch signals effort to listeners (speech, not song).** In 319 utterances from 33 speakers, f0 rose with physical effort (+0.44 SD real effort, +0.72 SD pretended, +0.25 SD concealed), as did loudness and harmonic energy; pitch was the strongest acoustic predictor of listeners' effort ratings (+0.16 per SD); added 8 to 14 Hz pitch tremor raised effort ratings by 0.08 on a 0 to 1 scale; listeners' four-way identification was 32.8% against 25% chance ([Anikin 2023, PeerJ, "The honest sound of physical effort"](https://peerj.com/articles/14944)) [MEASURED; author name inferred from the page's software citation and first-person text (check); speech, not singing].
- **Vibrato rate and extent.** Vibrato rate is "generally around 6 to 7 Hz", from about 4 to 12 Hz; extent can reach about 1.5 semitones (Castellengo 1993); Prame (1993) found a 15% rate increase at note ends; Vennard (1967) suggests singers adjust vibrato rate to fit the note's duration ([Desain, Honing, Aarts & Timmers 1999, "Rhythmic aspects of vibrato"](https://mcg.uva.nl/mcg-2023/papers/dhat-2/dhat-2.html)) [MEASURED, partly relayed; the 6 to 7 Hz range is uncited in that source].
- **KTH links charge to vibrato**: melodic charge raises vibrato extent and harmonic charge raises vibrato frequency ([Friberg thesis summary](https://www.speech.kth.se/music/publications/thesisaf/sammfa2nd.htm)) [THEORY ONLY].
- **Breath and phrase length.** A sung phrase lasts about 4.5 to 5.3 s across world song corpora; a singing compass of 18.52 ± 4.56 semitones bounds untrained singers ([palette, citing the world-music SUMMARY and Berkowska & Dalla Bella 2013](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)) [MEASURED, relayed from the project's earlier passes].
- **Songwriting craft.** Pattison advises "stressed notes with stressed syllables, unstressed with unstressed", strong beats (in 4/4 the first and third quarter notes) for stress, and to "save the sweaty beats for the wettest words"; he notes that stressed spoken syllables are "higher in pitch", "louder" and "longer" ([Pat Pattison, "Perfect Match"](https://www.patpattison.com/perfect-match)) [THEORY ONLY, practitioner].

### Inferences
- **Register affordance rises with height inside the singer's usable range** because SPL capacity rises with fo (MEASURED), effort cues rise with pitch (MEASURED in speech), and High loud already pushes performers that way (THEORY ONLY). The affordance must fall again at the very top, where dynamic range narrows and control costs rise. The top of the measured range is where intensity is highest (113 dB) but there is no published "sweet spot" figure in what was read, so the fall-off point is a parameter to fit [OUR INFERENCE].
- **Open vowels sing high better.** Tuning starts when f0 reaches the vowel's own R1, and closed vowels (/i/, /u/) have low R1 in speech, so they need modification at lower pitch than open vowels (/a/). Lip-rounded vowels also failed to follow the tuning line near 1 kHz. A peak note on an open vowel therefore keeps both its loudness gain and more of its word identity [OUR INFERENCE from MEASURED tuning data; the speech R1 values per vowel were not fetched in this pass].
- **Long notes are the vehicle for vibrato, swells and messa di voce.** At 6 to 7 Hz, three vibrato cycles take about 0.45 to 0.5 s, so a note shorter than about 0.4 s cannot display vibrato as vibrato, and a swell (crescendo then decrescendo) needs well over a second [OUR INFERENCE from MEASURED rate].
- **Breath before the peak.** If phrases run about 5 s, a high, long, loud peak late in an unbroken 10 s phrase taxes air at the worst moment. A rest within the few seconds before the climb restores air and also creates the timing uncertainty the palette ties to wanting [OUR INFERENCE].
- **Craft convergence.** Pattison's stressed-syllable cues (higher, louder, longer) match three affordance terms (register, dynamic room, duration). Putting the key stressed word on a long, high, strong-beat note uses speech prosody and vocal physics together [OUR INFERENCE].

### Gaps
- No source was read giving passaggio pitches per voice type, or a measured "money note" zone; any figures would come from memory and are not stated here.
- No study of messa di voce timing or minimum duration was read.
- Huron's own work on vocal effort and high-note chills was not located in this pass; the effort evidence above is from speech.
- No study of **where hit vocal melodies place their highest note** (word, beat, duration, vowel) was found. This is open and is proposed as a corpus test below.
- Female singer's formant behaviour and belting acoustics beyond the R1:2f0 note were not read.

## 3. Evidence that these affordances matter for listeners

### Takeaway
Listeners' chills and being moved cluster at crescendos, loudness rises, voice entries and register expansion, and in joyful music being moved tracks loudness. These are the moments a performer can only intensify if the notes give room. But no study was found that holds the performance constant and varies a score's peak affordance (duration, register, vowel) to show a listener effect, and one controlled study found that a voice entry and a sudden dynamic change did not match a guitar solo's chill rate. Evidence for the affordance idea is indirect.

### Cited Findings
- Chills were linked to "new or unprepared harmony, and changes in texture and dynamics" (Sloboda 1991); many chills fell "during a crescendo" (Panksepp 1995); chills accompanied dynamic changes, "the entrance of new voices or instruments" and "increase in loudness and sharpness" (Grewe et al. 2007); "interactions between solo and accompaniment instruments" and "an expansion in the overall frequency range" (Guhn et al. 2007); a rise in roughness (Nagel et al. 2008) ([all as reviewed in Bannister & Eerola 2018](https://www.frontiersin.org/articles/10.3389/fpsyg.2018.02046/pdf)) [MEASURED, relayed; high notes as such were not discussed].
- In the same study's own data (N = 24), removing chill sections lowered chill frequency only when pooled (McNemar χ² = 3.85, p = .049); per piece the drops were not significant. Control sections in one piece containing **a voice entrance, a cello entrance and a sudden dynamic change** did not match the guitar solo, which "remained the most effective elicitor of chills". Continuous ratings correlated with RMS loudness (0.47 to 0.78), roughness and brightness ([Bannister & Eerola 2018](https://www.frontiersin.org/articles/10.3389/fpsyg.2018.02046/pdf)) [MEASURED; correlations not significance-tested].
- Being moved, rated continuously by 415 listeners, tracked RMS loudness in all four joyfully moving excerpts; notes were not analysed ([Vuoskoski et al. 2022, via the palette](https://rcastoragev2.blob.core.windows.net/1861b490cb34411efabe7ace1ca83a01/PMC8754323.pdf)) [MEASURED, relayed from the project's palette].
- In a press-reported study of ten pianists' recordings of one Chopin prelude, listeners' peaks clustered on a note one pianist played quieter, unmarked in the score ([Times Higher Education on Sloboda, via the palette](https://www.timeshighereducation.com/node/9329)) [MEASURED, low-quality report]. This suggests performers can create a peak at a moment the score left open.
- Listeners' felt tension weights dynamics and melodic pitch height most (weight 3 against harmony 1) ([Farbood 2012, via the shapes report](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)) [MEASURED, relayed].
- Chills to poems cluster at closures (×3.6 at the poem's end on the palette's log-link conversion) and with direct second-person address ([Wassiliwizky et al. 2017, via the palette](https://refubium.fu-berlin.de/bitstream/fub188/20311/1/nsx069.pdf)) [MEASURED; conversion OUR INFERENCE in the palette].
- Pitch was the top score predictor of pianists' loudness ([Cancino-Chacón et al. 2017](https://link.springer.com/content/pdf/10.1007/s10994-017-5631-y.pdf)) [MEASURED], so a high note is where performers spend loudness, the feature that tracks being moved [OUR INFERENCE linking two MEASURED results].

### Inferences
- The chain "notes give room → performer adds loudness, length and vibrato there → listener responds to loudness and change" is assembled from separately measured links. No study tests the chain end to end. The affordance score is therefore a *hypothesis about where performance gain can be spent*, not a predictor of listener response by itself [OUR INFERENCE].
- The Bannister & Eerola control result warns that feature presence (a voice entry, a dynamic jump) is not enough. Context and the particular performance carry much of the effect. An affordance score should be read as a **necessary-condition gate** ("this moment can carry strength") rather than a sufficient cause [OUR INFERENCE].
- The palette's chill hazard has a "[+perf]" term (Δloudness, voice entry, address) fitted only where audio exists. A notes-only affordance a(t) is the natural stand-in for that term's *opportunity*, while the realised gain stays a performance variable [OUR INFERENCE].

### Gaps
- No experiment was found that varies a sung peak's duration, register or vowel with the performance held constant (or randomised over singers) and measures chills or ratings.
- Direct data on "sustained high note" chills in vocal music (opera, gospel, pop belting) were not found in this pass; Panksepp's and Grewe's primary papers were not opened.
- No study was found that measures how often singers add crescendo, rubato or vibrato at notated peaks versus elsewhere across many songs.

## 4. Proposed affordance score per moment, and a whole-song affordance profile aligned with the palette's planned peaks

### Takeaway
A notes-only affordance score can be built as a gated product: duration, register-in-range, vowel viability and breath must all be adequate (any one failing blocks the moment), and approach, metric weight, lyric stress, harmonic charge and closure position add to it. Summed over time, it gives a whole-song affordance curve that the judge can compare with the palette's planned peaks: the song's best affordance should sit where the plan puts its peak, late and few. Every functional form and parameter below is OUR INFERENCE unless a source is named for a seed.

### Cited Findings (sources for parameter seeds)
- Vibrato rate about 6 to 7 Hz ([Desain et al. 1999](https://mcg.uva.nl/mcg-2023/papers/dhat-2/dhat-2.html)) [MEASURED] → duration time constant.
- SPL rises with fo over the range, extremes 70 to 113 dB ([Titze & Maxfield 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662467)) [MEASURED] → rising register term.
- R1:f0 tuning from about 400 to 500 Hz in sopranos, vowel-specific ([Smith et al. 2013](https://www.phys.unsw.edu.au/jw/reprints/SMACsingers.pdf)) [MEASURED] → vowel penalty onset.
- Sung phrases about 4.5 to 5.3 s ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)) [MEASURED, relayed] → breath budget.
- Melodic charge (r = 0.86 with probe-tone ratings), High loud, Phrase final note, Final ritard ([Friberg thesis summary](https://www.speech.kth.se/music/publications/thesisaf/sammfa2nd.htm)) [THEORY ONLY / MEASURED as marked] → bonus terms and predicted-performance baseline.
- Weak-position-before-long lengthening, 14.12% coverage, precision .763 ([Widmer et al. 2003](https://www.cp.jku.at/people/widmer/papers/AIMag24-03-010.pdf)) [MEASURED] → baseline timing feature.
- Closure multipliers and the 0.65 to 0.9 global-peak window ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md); [shapes report](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md)) [MEASURED / C-grade descriptive, relayed].
- Stressed syllables on strong positions; strongest notes for key words ([Pattison](https://www.patpattison.com/perfect-match)) [THEORY ONLY].

### Gaps
- No literature value exists for any weight in the combination; all are seeds or "to fit".
- Singer range must be declared (voice type or explicit low/high) because the register term is relative; for congregational songs the range is the congregation's, not a soloist's, and the palette's 18.5-semitone compass is the only measured bound read.
- Vowel openness requires lyrics aligned to notes; Essen and many lead sheets lack them, so the vowel term drops out there (set V = 1).

### Inferences

#### Two quantities, kept separate [OUR INFERENCE]
1. **Predicted performance push P_k**: where a typical performer *will* add loudness or length, from KTH-style rules. This is a baseline expectation, to be checked on ASAP.
2. **Affordance a_k**: how much *room* the notes give a singer to make a moment land. The palette's equation (10) becomes `y_c(t) = g_c · n_c(t)` with the performance gain bounded by affordance: `E[g_c^perf(t)] = g_0 + g_1 · a(t)`, g_1 ≥ 0, to fit.

#### (a) Proposed affordance equations with parameters [OUR INFERENCE throughout]

For each sung note k: onset t_k (s, at notated tempo), duration d_k (s, ties merged, through to the next onset or rest), MIDI pitch p_k, singer's declared range [p_lo, p_hi], vowel openness o_k ∈ [0, 1] if lyrics are known.

```
Gate terms (each in [0,1]; any near 0 blocks the moment)
  D_k = 1 − exp(−d_k / τ_D)                                    duration room (vibrato, swell)
  R_k = σ((p_k − p_c)/s_R) · exp(−[p_k − p_top]₊² / (2·w_top²))  register room: rises with height, falls past the strong top
        with p_c = p_lo + 0.5·(p_hi − p_lo),  p_top = p_hi − δ_top
  V_k = 1 − λ_V · (1 − o_k) · σ((f0_k − f_V(o_k)) / s_V)          vowel viability: closed vowels penalised only when high
        f_V(o) = f_V,closed + o·(f_V,open − f_V,closed)           onset frequency of the penalty rises with openness
  B_k = exp(−[L_k − L_max]₊ / τ_B)                                breath: L_k = time from last rest (≥ r_min) to end of note k

Bonus terms (each in [0,1])
  C_k = 1 − exp(−climb_k / τ_C)       climb_k = seconds of net-rising contour ending at k (step or prepared leap)
  M_k = metric weight of the onset    (downbeat 1, other strong beat 0.7, weak beat 0.4, off-beat 0.2)
  S_k = lyric stress                  (stressed syllable of a content word 1, other stressed 0.6, unstressed 0.2; 0.5 if no lyrics)
  Q_k = melodic charge, rescaled to [0,1] (KTH; distance of the pitch from the chord root on the circle of fifths)
  F_k = closure position              (line end f_line, section end f_sec, song end f_song; 0 elsewhere)
  N_k = 1 if p_k is a new registral high for the song so far, else 0
  P_k^rest = 1 if a rest ≥ r_min falls within [t_k − T_prep, t_k − 0.25 s], else 0   (breath and suspense before the point)

Affordance
  a_k = (D_k^{α_D} · R_k^{α_R} · V_k^{α_V} · B_k^{α_B}) · (1 + β_C·C_k + β_M·M_k + β_S·S_k + β_Q·Q_k + β_F·F_k + β_N·N_k + β_P·P_k^rest) / Z
  Z normalises the bonus factor's maximum to 1, so a_k ∈ [0,1]

Predicted performance push (baseline, KTH-style; for checking on ASAP, not for judging)
  P_k = k_HL·(p_k − p̄_phrase) + k_MC·Q_k + k_PA·arch(t_k) + k_PF·F_k + k_TL·TL2_k
  arch(t) = phrase-position parabola peaking at phrase position φ* ; TL2_k = 1 if k is metrically weak and followed by a longer note
```

**Whole-song affordance profile and peak alignment**

```
  A(t)  = max_k [ a_k · K(t − t_k) ],   K = box kernel over [t_k, t_k + d_k] (a note's affordance holds while it sounds)
  Peak alignment, for planned peaks T_j from the palette (chill/tear hazard maxima, the global intensity peak):
    PA_j = percentile rank, within the song, of max A(t) over t ∈ [T_j − w_−, T_j + w_+]
    PA   = mean_j PA_j                      (1 = every planned peak sits on the song's best-afforded moments)
  Concentration:  C_top = share of the song's top-q affordance notes that fall inside planned-peak windows
  Money-note placement:  t* = onset of argmax_k a_k, as a fraction of song duration; target 0.65 to 0.9 (shapes rule 3)
  Wasted affordance:  W = Σ_k a_k · 1[a_k > a_q and t_k outside all peak windows] / Σ_k a_k · 1[a_k > a_q]
  Blocked peak flag: any planned T_j with max A < a_block over its window
```

Judge use: report PA, C_top, t*, W and blocked-peak flags beside the palette's channel fits; never merge them into the palette's channel scores until a test below supports them [OUR INFERENCE].

**Parameters**

| Parameter | Meaning | Seed value | Basis | How to fit |
|---|---|---|---|---|
| τ_D | duration time constant | 0.5 s | three vibrato cycles at 6 to 7 Hz ([Desain et al. 1999](https://mcg.uva.nl/mcg-2023/papers/dhat-2/dhat-2.html)) | Lieder fermata and notated-swell durations; ASAP lengthening vs duration |
| s_R | register slope | 3 semitones | none; SPL rises across range ([Titze & Maxfield 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662467)) | Lieder: height distribution of notated peaks per voice type |
| δ_top, w_top | strong-top offset and fall-off width | 2 and 1.5 semitones | none (passaggio data not read) | Lieder: how often long notes sit at the part's extreme vs 1 to 3 semitones below |
| λ_V | closed-vowel penalty depth | 0.5 | tuning and convergence data ([Smith et al. 2013](https://www.phys.unsw.edu.au/jw/reprints/SMACsingers.pdf); [Joliveau et al. 2004](https://www.phys.unsw.edu.au/jw/reprints/Joliveauetal.pdf)) | Lieder vowel × height counts |
| f_V,closed, f_V,open, s_V | penalty onset frequencies and softness | ~350 Hz, ~700 Hz, 50 Hz (sopranos; men an octave lower) | onset 400 to 500 Hz typical ([Smith et al. 2013](https://www.phys.unsw.edu.au/jw/reprints/SMACsingers.pdf)); per-vowel values seeds only | Lieder; check against a vowel-formant table before use |
| o (vowel openness) | /a/ 1.0; /ɛ ɔ/ 0.7; /e o/ 0.5; /ɪ ʊ y/ 0.3; /i u/ 0.2 | seed scale | none | fixed by phonetics table; sensitivity check |
| L_max, τ_B, r_min | breath budget, decay, minimum breath rest | 8 s, 2 s, 0.25 s | sung phrases 4.5 to 5.3 s ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)) | Lieder/Essen: distribution of seconds from last rest to peak note |
| τ_C | climb time constant | 2 s | none | Essen/Lieder approach statistics |
| T_prep | look-back window for the breath-rest bonus | 4 s | ~4 to 4.5 s prechill rise ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)) | Lieder |
| α_D, α_R, α_V, α_B | gate exponents | 1 each | geometric gating, as in the palette's belonging term | fit by likelihood of composers' notated peaks (fermata, hairpin apex, ff) |
| β_C, β_M, β_S, β_Q, β_F, β_N, β_P | bonus weights | 0.5 each | none | same; L1 penalty |
| f_line, f_sec, f_song | closure values | 0.2, 0.3, 1.0 | proportional to palette's 0.16, 0.18, 1.28 poem coefficients | Lieder/Essen |
| k_HL, k_MC, k_PA, k_PF, k_TL, φ* | KTH-style push weights | rule-quantity seeds 1.2 to 2.1; φ* = 0.6 | KTH preference quantities ([Friberg thesis summary](https://www.speech.kth.se/music/publications/thesisaf/sammfa2nd.htm)) | ASAP velocity and IOI (CC BY-NC-SA 4.0) |
| w_−, w_+ | peak window | 1 s, 2 s | chill SCR 0.6 to 2.7 s ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)) | sensitivity check |
| q, a_q, a_block | top share; high and blocking thresholds | top 5%; 80th percentile; 0.2 | design | design thresholds, not findings |
| g_0, g_1 | performance gain bounded by affordance | to fit | none | only where audio exists; never on the engine's own renders |

#### (b) TESTABLE IDEAS

Licences of project corpora (Essen, OpenScore Lieder, the lead sheets, Hooktheory clips at `/home/claude/shape/hooktheory_clips.json.gz`) were not re-checked in this pass; use the project inventory's entries. ASAP is CC BY-NC-SA 4.0 ([README](https://www.github.com/fosfrancesco/asap-dataset)).

| # | Variable | Expected direction or value | How it could be counted | What would refute it | Label |
|---|---|---|---|---|---|
| T1 | Duration of each song's highest note (first occurrence of the maximum pitch), relative to the song's median note duration | Ratio > 1; seed expectation ≥ 1.5 | Essen, OpenScore Lieder, lead sheets; compare with notes of the same metric position as control | Ratio ≈ 1 or below, or no difference from same-position controls | OUR INFERENCE |
| T2 | Lyric stress and metric weight of the highest note | Stressed syllable and strong beat more often than the song's base rate | OpenScore Lieder (syllables in score); lead sheets with lyrics | Rates equal to base rates | THEORY ONLY basis (Pattison); test OUR INFERENCE |
| T3 | Vowel openness of notes in the top 15% of each vocal part's range vs the rest | Higher openness at the top, larger for soprano/tenor parts | OpenScore Lieder German texts; grapheme-to-vowel rules; within-song comparison removes language base rates | No difference, or closed vowels more common at the top | MEASURED basis (Smith 2013; Joliveau 2004); test OUR INFERENCE |
| T4 | Approach to the highest note | Approached from below (step, or leap after a note ≥ 1 beat) more often than random notes of equal height | Essen, Lieder, Hooktheory clips | No excess over matched controls | OUR INFERENCE |
| T5 | Rest within the 0.25 to 4 s before the highest note | Probability above that before random notes of equal duration | Essen, Lieder at notated tempo | Equal or lower probability | OUR INFERENCE |
| T6 | Seconds from last rest to end of the highest note (L_k) | Mostly ≤ 8 s; shorter than L at random long notes | Lieder, Essen | Peaks commonly end phrases longer than 10 s | MEASURED basis for phrase length (palette); test OUR INFERENCE |
| T7 | Composer-notated intensity marks (fermatas, hairpin apices, f/ff onsets) vs a_k | Marked notes have higher a_k; odds ratio per SD > 1.5 (seed) | OpenScore Lieder (dynamics and fermatas are in the MusicXML) | Odds ratio ≈ 1, or affordance adds nothing beyond pitch height alone | OUR INFERENCE |
| T8 | Position t* of the song's argmax affordance note | In 0.65 to 0.9 of duration more often than chance (> 25% of songs) | Lieder and Essen whole songs; Hooktheory clips are partial and unsuitable | t* uniformly spread, or concentrated early | C-grade basis (Lyu 2026 via shapes report); test OUR INFERENCE |
| T9 | Pianists' note velocity vs melody pitch | Positive correlation; replicates pitch as top feature | ASAP MIDI performances aligned to scores | r ≤ 0 across pieces | MEASURED basis (Cancino-Chacón 2017); replication |
| T10 | Affordance added to a KTH baseline (pitch, phrase arch, phrase-final, TL2) for predicting velocity and IOI lengthening | Positive partial effect; ΔR² ≥ 0.01 | ASAP, cross-validated by piece | ΔR² < 0.01 or negative coefficients (piano, so a weak test of the vocal terms) | OUR INFERENCE |
| T11 | Long notes (≥ 1 s) by position in the part's range, per vowel class | Cluster 1 to 3 semitones below the part's top for closed vowels; at the top only for open vowels | OpenScore Lieder | Long notes sit at the extreme regardless of vowel | OUR INFERENCE |
| T12 | Affordance at the palette's planned peaks (PA) for stock songs vs shuffled-note surrogates (pitch order shuffled within phrases, rhythm kept) | PA higher in real songs than in surrogates | Essen, Lieder, Hooktheory clips | Real PA within the surrogate 95% band | OUR INFERENCE |
| T13 | Chill onsets vs notes-only affordance of the sung line | Onsets more likely within 0 to 3 s after high-a moments, beyond REG and ENTRY terms | de Fleurian et al. 2024 chill onsets (licence unconfirmed); melody from audio is noisy | No gain in AUC over the palette's hazard without a(t) | OUR INFERENCE |
| T14 | Engine experiment: matched versions differing only in peak affordance (peak word long vs short; open vs closed vowel; rest before climb vs none) | Live singers rate the high-affordance version as giving more room to "make it land", and sung recordings show larger loudness and vibrato at the peak | Luthier generates the versions; singers perform and rate them; measurements from their own recordings, never from the engine's renders, and no step asks Jason to listen-judge renders | No rating or acoustic difference across a panel of singers | OUR INFERENCE |
