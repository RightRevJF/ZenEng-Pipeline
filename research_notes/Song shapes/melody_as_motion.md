# Melody as motion: Larson's musical forces and a computable, notes-only motion trajectory

Labels used throughout: **MEASURED** (a study reports data), **THEORY ONLY** (a published model states it, no data on that point), **OUR INFERENCE** (derived or counted here; no source states it). Counts from this pass's own code are marked **OUR INFERENCE (our count)**. Reading route is given for every source: "full text" means the whole paper was read; "summary tool" means it was read through a summarising fetch tool, so its figures should be checked against the original before anything is built in; "abstract only" means only the abstract was read.

This pass builds on three earlier reports and does not repeat them: contours form a continuum and k-means invents the four classic shapes ([Shapes of music like story arcs](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md)); "the notes set where and when, performance sets how strong" ([neurochemical palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)); time in seconds at a felt beat near 0.6 s, phrases near 9 semitones ([world-music SUMMARY](../../zeneng-pipeline/reports/world_music/SUMMARY.md)). No TheSession data and no figure from the withdrawn studies was used.

## Larson's theory exactly: what gravity, magnetism and inertia are, how stability is set, and how well the models fit

### Takeaway
Larson's three forces are clearly defined in words, and his 1993 program predicted 80% of the distinct continuations sung in Lake's experiment. But the equations and fitted weights of the 2004 Single-level and Multi-level models could not be read this pass. The only modern, published re-implementation predicts human final-note judgements at r = .40, and in it inertia carries most of the predictive power. The theory is tonal and Western by construction, and nobody has tested it on another tradition.

### Cited Findings
- **THEORY ONLY.** Larson's own definitions (2012 book, p. 2, as quoted by BaileyShea): gravity is "the tendency of notes above a reference platform to descend"; magnetism is "the tendency of unstable notes to move to the closest stable pitch," "a tendency that grows stronger as the goal pitch is closer"; inertia is "the tendency of pitches or durations, or both, to continue in the pattern perceived". BaileyShea adds that inertia is "not [an] actual force, strictly speaking" ([BaileyShea, MTO 18.3, summary tool](https://mtosmt.org/issues/mto.12.18.3/mto.12.18.3.baileyshea.php)).
- **THEORY ONLY.** Hatten quotes Larson (2012, p. 92): magnetism is "the attraction of any unstable pitch to the closest stable pitch". Stability is set by tonal context, not by proximity alone (in C major F♯ is pulled to G). Hatten proposes extra forces: momentum ("strength or continuity derived from an initial effort"), friction (a pedal dragging a rising line), repulsion (a dissonance pushing voices apart, stronger for a minor second than a major second), and "agential energy" that can work against the environmental forces. He gives no equations ([Hatten, MTO 18.3, summary tool](https://mtosmt.org/issues/mto.12.18.3/mto.12.18.3.hatten.php)).
- **THEORY ONLY → MEASURED (1993 program).** In 1993 Larson defined stability through Lerdahl's basic tonal pitch space and implemented the forces as discrete rules in the program "What Next". The program applied each force once and looked only at the second note for gravity and magnetism. It did not model embellishments ([Larson 1993, CogSci Proceedings 15, summary tool](https://escholarship.org/content/qt5s89q20s/qt5s89q20s.pdf?t=sh6h53)).
- **MEASURED.** On Lake (1987), where music students sang continuations of two-note beginnings, "for the 75 patterns not ending on the tonic, subjects produced 165 distinct third notes" (excluding responses under 12%). The program predicted **132 of the 165 (80%)**: 100% where the data held one third note and 88% where they held two. The misses were escape-tone patterns (e.g. E–F–D) and arpeggiations of IV and V7, which need a higher hierarchical level. No correlation or significance test was reported ([Larson 1993, summary tool](https://escholarship.org/content/qt5s89q20s/qt5s89q20s.pdf?t=sh6h53)). Figures to check against the original.
- **Bibliographic only.** Larson 2004, "Musical forces and melodic expectations: comparing computer models and experimental results," *Music Perception* 21(4), from p. 457 ([CiNii record](https://cir.nii.ac.jp/crid/1360865818707896064); copy at [dub.ucsd.edu](http://dub.ucsd.edu/Mu206/LarsonMusicForces.pdf), unreachable from this session).
- **MEASURED (via secondary statements only).** Larson & VanHandel 2005, "Measuring musical forces," *Music Perception* 23(2): 119–136, DOI 10.1525/mp.2005.23.2.119. The visible abstract says listeners may experience tonal music through a metaphor of physical motion shaped by musical gravity, magnetism and inertia, and it cites evidence that includes pattern distributions in compositions and improvisations ([scite record, abstract fragment](https://scite.ai/reports/measuring-musical-forces-LW0LV1)). A citing statement on the same page reports that the study found "magnetism to be a greater force than gravity and inertia" (citing statement, not the paper). A book review says participants rated the "completeness" of pattern completions and that Larson "derives a formula" from the ratings, but it does not give the formula ([Pell, review of Larson 2012, summary tool](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Bookreviews/Pell_Larson_Review_Final.pdf)).
- **THEORY ONLY (re-implementation) + MEASURED (fit).** Nguyen & Yildirim 2024 state Larson's forces as equations: gravity G = −(distance of the current note to the home note) when above home and 0 below; **magnetism M = 1/d_to² − 1/d_from²**, with d_to the semitone distance to the nearest stable note and d_from the distance to the nearest stable note in the other direction; inertia a ± constant in the direction of the last move (0 on the first note or below home), with a 0.1 "bounce" probability that negates it. Combined: F = w_G·G + w_M·M + w_I·I, next note ~ N(note_t + F, σ). Weights **w_G = 0.3, w_M = 12.5, w_I = 0.4**, chosen so each force contributes in a similar numerical range (not fitted). Noise SDs were 1 (gravity), 0.005 (magnetism) and 0.75 (inertia), with observation σ = 0.025. Inference used a particle filter with 100 particles ([Nguyen & Yildirim 2024, CogSci 46, summary tool](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)).
- **MEASURED.** Against Morgan et al. (2019), with 45 melodic stems and 25 participants, the full model matched average human final-note predictions at **r(43) = .40, R² = .162, p = .006**. Dropping a force lowered the fit: without gravity r = .16, without magnetism r = .19, **without inertia r = −.02**. The authors say they changed Larson's treatment of gravity and inertia, and they took the key as given ([Nguyen & Yildirim 2024, summary tool](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)).
- **THEORY ONLY (critique).** A reviewer of the 2012 book notes that the theory "draws heavily from Schenkerian analysis, a theory specifically rooted in Western tonal classical music," "focuses on melodic behavior only," and asks "how can we possibly empirically test for such a theory grounded in metaphorical relationships?" ([Pell review, summary tool](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Bookreviews/Pell_Larson_Review_Final.pdf)).
- **Bibliographic only.** Larson also applied the forces to jazz: "Musical Forces, Melodic Expectation, and Jazz Melody" ([ResearchGate listing, title only](https://www.researchgate.net/publication/240759790_Musical_Forces_Melodic_Expectation_and_Jazz_Melody)). Physics-style extensions exist as gauge-theory and quantum models of tonal attraction ([Blutner, gauge models, not reachable](http://www.blutner.de/Documents/musical%20forces%20and%20two%20gauge%20models.pdf); [beim Graben & Blutner, Quantum approaches to music cognition, summary tool](https://ar5iv.arxiv.org/html/1712.07417)). One of these fits Krumhansl–Kessler probe-tone profiles at r = 0.989 (C major) to 0.935 (C minor) with a Gaussian-mixture potential ([beim Graben & Noll, Quantum Tonality, summary tool](https://ar5iv.labs.arxiv.org/html/2404.05745)). These model the static stability profile, not motion.

### Inferences
- **OUR INFERENCE.** Larson's three forces map onto three different things a computer can count. Gravity is a pull that depends on position (height above a platform). Magnetism is a pull that depends on the field (distance to the nearest more-stable pitch, as an inverse square). Inertia is a state carried from the previous move (direction). Only gravity and magnetism are forces in the physical sense. Inertia is momentum, as both BaileyShea and Hatten note.
- **OUR INFERENCE.** The inverse-square magnetism is a force law whose potential is 1/d. It is singular at d = 0, which is why Margulis criticised Lerdahl's same-form attraction (see next section). Any implementation needs a floor (d ≥ 1 semitone) or a softened form.
- **OUR INFERENCE.** The 80% hit rate in 1993 measures coverage of a set of distinct responses, not probability calibration. A program that proposes many continuations scores well by that criterion, so the figure is not comparable to the r = .40 of 2024.

### Gaps
- **The Larson 2004 equations, the fitted weights of the Single-level and Multi-level models, and the share of Povel's and Lake's completions they predicted were not read.** The only copy found is on an HTTP-only host that this session cannot reach. No secondary source read quotes them. No figure for them is given here, and nothing was filled in from memory. The Larson & VanHandel 2005 effect sizes are also unread. Both papers must be read in the original before any weight is adopted.
- Stability in the Multi-level model (which levels of Lerdahl's alphabet count as "stable" at each level) is known only qualitatively.
- No test of Larson's forces on non-Western melody was found.

## Related computable models of melodic motion and expectation

### Takeaway
Three computable families exist. The first is tonal attraction: Lerdahl's (s_goal/s_now)/n² and Margulis's stability × proximity × mobility + direction, with explicit numeric tables. The second is a statistical restoring force, Huron and von Hippel's regression to the mean, which accounts for "post-skip reversal" as a side effect of tessitura in melodies from four continents. The third is a set of embodied-kinematic mappings, measured in listeners and performers: falling music is heard as descending, intensification as speeding up, and final ritardandi follow a runner's constant braking power.

### Cited Findings
- **THEORY ONLY.** Lerdahl's melodic attraction, as stated by Margulis (2005, p. 673): attraction = (anchoring strength of goal ÷ anchoring strength of current pitch) × (1 ÷ semitone distance²). Anchoring strengths in a C major I context are **C = 4; E, G = 3; D, F, A, B = 2; chromatic = 1**. Example: A→G = (3/2)·(1/4) = .375. Margulis criticises the inverse square because it gives infinite expectation for a repeated pitch (zero distance) and overweights semitone motion ([Margulis 2005, Music Perception 22(4), summary tool](https://esf.ccarh.org/254-old/254_LiteraturePack1/MelFeatures2_ExpectTheoryt(Margulis).pdf)). Worked values in a later thesis agree: F→E 1.5, F→G 0.375, D→C 0.5, D→E 0.375 ([Henry 2017 PhD, pp. 18–19, summary tool](https://yorkspace.library.yorku.ca/xmlui/bitstream/10315/33626/2/Henry_Deborah_L_2017_PhD.pdf)).
- **THEORY ONLY.** Margulis 2005 single-level expectancy is **z = (s × p × m) + d** ([Margulis 2005, summary tool](https://esf.ccarh.org/254-old/254_LiteraturePack1/MelFeatures2_ExpectTheoryt(Margulis).pdf)):
  - **Stability s (Table 1):** chord root 6; chord third and fifth 5; other diatonic 4; chromatic 2.
  - **Proximity p (Table 2), by semitones 1 to 13 and above 14:** 36, 32, 25, 20, 16, 12, 9, 6, 4, 2, 1, 0.25, 0.02, 0.01.
  - **Direction d (Table 3), by the size of the previous interval:** continuation 6, 20, 12 and 6 after intervals of 0 to 3 semitones; 0 after 4; reversal 6, 12, 25, 36, 52 and 75 after 5, 6, 7, 8, 9 and 10 or more. A repeated pitch after a large interval gets one third of the reversal value.
  - **Mobility m:** 2/3 for a pitch repetition, otherwise 1.
  - **Hierarchic version:** Σ wᵢ[(sᵢpᵢmᵢ) + dᵢ] / Σ wᵢ, with level weights 15 (note to note), 5 (spans up to 2 s) and 2 (2 to 6 s). No level forms beyond 6 s.
  - **Tension:** surprise-tension ∝ 1/expectancy; denial-tension = E_max − E_actual; expectancy-tension ∝ E_max.
  - The values "were set largely by introspection," not fitted. The worked denial examples are internally inconsistent (124 against 88 for the same case).
- **THEORY ONLY.** Margulis's model extends Narmour's implication-realization (I-R) model, whose primary factors are proximity and direction, by adding Lerdahl-style attraction. Schellenberg (1996, 1997) tested and simplified I-R ([Wikipedia, Melodic expectation](https://en.wikipedia.org/wiki/Melodic_expectation); Schellenberg's results not read).
- **MEASURED.** von Hippel & Huron 2000, *Music Perception* 18(1): 59–85: "In melodies from a wide variety of cultures, a large pitch interval tends to be followed by a change of direction." Their analyses of vocal melodies from four continents supported a tessitura (range-constraint) explanation, and they concluded that "gap-fill," "registral direction" and "registral return" are side effects of it ([Scilit record, abstract only](https://scilit.com/publications/d61da2e28fb69e0f7a57e22fd7fd1969)). A teaching page gives the discriminating test. Classify each leap by the song median as departing, crossing, landing or approaching. Regression predicts reversal after departing and crossing leaps, no preference after landing leaps, and continuation after approaching leaps; post-skip reversal predicts reversal everywhere ([Shanahan, Regression to the Mean in Music, summary tool](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html)). Corpus sizes and figures of the 2000 paper were not read.
- **MEASURED (as described by a secondary source).** Bharucha's melodic anchoring is "the urge for a less stable pitch to resolve on a subsequent, proximate, and more stable pitch". Lerdahl & Krumhansl's 2007 tension model has four components, the fourth being voice-leading attractions. The strongest harmonic attraction is V7→I, because of the leading-tone and 4̂→3̂ attractions and the short chord distance ([Wagner 2014, "Cognitive Models of Tonal Tension", full text](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf)). The same source states that melodies with an unstable tone were rated more tense "when the unstable tone was anchored than when it was not". That runs against the usual reading of anchoring as resolution, so check it against Bharucha 1984 and 1996 before use. The source also says "it is still unclear how we can best quantify attraction" (citing Lerdahl & Krumhansl 2007, p. 339) (student paper).
- **MEASURED (abstract only).** Eitan & Granot 2006, "How Music Moves," *Music Perception* 23, from p. 221: "most musical parameters significantly affect several dimensions of motion imagery," "musical abatements are strongly associated with spatial descents," "while musical intensifications are generally associated with increasing speed rather than ascent" ([HUJI record, abstract only](https://roni-granot.huji.ac.il/publications/how-music-moves-musical-parameters-and-listeners%E2%80%99-images-motion)). The pitch-specific results (for example, whether rising pitch maps to ascent at all) were not read.
- **MEASURED.** Friberg & Sundberg 1999 (*JASA* 105(3)) recorded 4 professional dancers stopping from a run. They found "the deceleration power was approximately constant" (velocity ≈ √time). The tempo model is **v(x) = [1 + (v_end^q − 1)·x]^(1/q)**, x = normalised score position (0 at the start of the ritardando, 1 at the last note). Runners q ≈ 3. Twelve Bach ritardandi: mean q = 2.8 (SD 1.2), v_end = 0.43; model r² = 0.980. Nineteen student listeners rated q = 2 and q = 3 highest. Todd's constant-force model corresponds to q = 2 ([Friberg & Sundberg 1999, summary tool](https://continuum-hypothesis.com/music/Does_music_performance_allude_to_locomotion_A_mode.pdf)). The summary tool printed the exponent as (q − 1), while the standard published form uses q. Check it against the original.
- **THEORY ONLY (critique).** Desain & Honing (1996) warn that "a good approximation is not necessarily a good explanation". Physical models cannot explain why ritards depend on rhythmic structure, and perceptual (tempo-tracking) models predict stepwise, metre-tied deceleration ([Desain & Honing 1996, summary tool](https://www.mcg.uva.nl/mcg-2023/papers/dh-96-e.html)).
- **MEASURED (outside Western music).** Sievers et al. 2013 (PNAS) used one five-slider model (rate, jitter, **direction** = ratio of downward to upward moves, **step size** = ratio of big to small moves, consonance) to drive both melodies and a bouncing ball. There were 50 US students and 85 Kreung villagers in Cambodia. Modality (music against movement) had no cross-cultural effect (F(1,131) = 0.004, p = .95), and Kreung settings fell closer to the matching US emotion prototype for every emotion except "angry". Sad was small steps with a high ratio of downward moves, and angry was fast and downward in both cultures ([Sievers et al. 2013, author PDF, summary tool](https://eamusic.dartmouth.edu/%7elarry/published_articles/pnas_article/PNAS_artiicle.pdf)).
- **MEASURED (from earlier report).** Melodic phrases lean arched and descending. Chinese folk phrases lean more descending than German ones. Phrase contour does not cluster into types ([Cornelissen et al. 2021, via the earlier report](https://archives.ismir.net/ismir2021/paper/000016.pdf); [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)).

### Inferences
- **OUR INFERENCE.** In physical terms the published models offer three kinds of term. The first is a field force from a tonal potential (Larson's magnetism, Lerdahl's attraction, Margulis's stability × proximity). The second is a restoring spring toward the centre of the range (von Hippel & Huron's regression). The third is momentum (Larson's inertia; Margulis's direction table, which is inertia after small intervals and reversal after large ones). Margulis's direction table is a piecewise "spring that only engages after a leap".
- **OUR INFERENCE.** The embodied findings (Eitan & Granot; Sievers; Friberg & Sundberg) support mapping pitch descent to settling and speed to intensity. They also say "intensification is speed, not height", which favours a kinetic term (semitones per second, notes per second) over a pure height term for felt intensity.
- **OUR INFERENCE.** Friberg & Sundberg's ritardando is a performance quantity. Under the project's "notes set where and when" rule it belongs in the rendering layer, not in a notes-only judge.

### Gaps
- Narmour/Schellenberg fits, Huron's tables, Todd's kinematic equations (1992, 1995), Johnson and Gibbs on image schemas, Zbikowski, Brower, and Hubbard's review of representational momentum in pitch ([Hubbard 2017, unreachable](http://timothyhubbard.net/hub_PMU17.pdf)) were not read. One citing statement says Hubbard & Ruppel (2013) "show how gravity affects inertia" ([scite](https://scite.ai/reports/measuring-musical-forces-LW0LV1)); the details were not read.
- Eitan & Granot's per-parameter results (pitch rise against ascent, the asymmetries) are known only from the abstract.

## Evidence that motion quantities predict what listeners feel, or mark lasting songs

### Takeaway
There is moderate, direct evidence that force-like terms predict which note listeners expect next. There is good evidence that listeners map pitch and intensity changes onto motion, across cultures. Felt tension tracks height and loudness. No study was found that links a song's force or energy profile to tension curves across whole songs, to pleasure, or to lasting success.

### Cited Findings
- **MEASURED.** The forces model predicted mean final-note expectations at r = .40. Inertia is the force whose removal costs the most: r falls to −.02 ([Nguyen & Yildirim 2024, summary tool](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)).
- **MEASURED.** Larson's 1993 program predicted 80% of the distinct sung continuations in Lake (1987) ([Larson 1993, summary tool](https://escholarship.org/content/qt5s89q20s/qt5s89q20s.pdf?t=sh6h53)).
- **MEASURED (citing statement only).** In Larson & VanHandel's ratings, magnetism was stronger than gravity and inertia ([scite](https://scite.ai/reports/measuring-musical-forces-LW0LV1)).
- **MEASURED (from earlier report).** Listener tension follows melodic pitch height (weight 3 in Farbood's model, alongside dynamics), and a melodic-expectation component "did not correlate in a clear directional way with tension". Granot & Eitan found that a lower register sounded more tense overall, while rising pitch raised tension ([Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf); [Granot & Eitan 2011](https://cris.huji.ac.il/en/publications/musical-tension-and-the-interaction-of-dynamic-auditory-parameter/), both via the earlier report). Lerdahl–Krumhansl tension with attractions, automated, fits judgements at an average adjusted R² of .72 but needs prolongational trees ([Ruiz-Marcos et al. 2020, via the earlier report](https://core.ac.uk/download/337616552.pdf)).
- **MEASURED.** Sievers et al.: the same direction and step-size settings convey the same emotions in music and in motion, in the US and in a Kreung village ([Sievers et al. 2013, summary tool](https://eamusic.dartmouth.edu/%7elarry/published_articles/pnas_article/PNAS_artiicle.pdf)).
- **MEASURED.** A constant-braking-power ritardando (q ≈ 2 to 3) fits performed final ritards (r² ≈ .98), and listeners preferred q = 2 and q = 3 ([Friberg & Sundberg 1999, summary tool](https://continuum-hypothesis.com/music/Does_music_performance_allude_to_locomotion_A_mode.pdf)).
- **MEASURED (from earlier report).** Earworms share a common global contour with unusual intervals ([Jakubowski et al. 2017, via the earlier report](https://www.apa.org/pubs/journals/releases/aca-aca0000090.pdf)). This is a contour result, not a force result.

### Inferences
- **OUR INFERENCE.** The evidence supports force terms as a **local expectation** model (next-note direction and target). It does not yet support them as a **whole-song shape** model. The step from one to the other (integrating forces into an energy or tension curve) is untested in listeners.
- **OUR INFERENCE.** Since "intensification" is heard as speed (Eitan & Granot) and tension tracks height (Farbood), a motion trajectory needs both a kinetic channel and a potential channel. It cannot collapse them into one "energy" number without validation.

### Gaps
- No study was found that correlates an integrated force, energy or work curve with continuous tension ratings.
- No study was found that relates any force profile to popularity, canonicity, hymnal adoption or survival.
- The Morgan et al. 2019 stimuli and data would allow a direct replication of the r = .40 benchmark. The data licence is unconfirmed.

## Turning forces into a song's shape: a computable motion trajectory, tested on public-domain melodies

### Takeaway
On 963 German and 500 Chinese Essen songs, a causal force model predicts the direction of the next note 12 points above the majority baseline (67.9% against 55.9% in German). It falls to baseline when the song's intervals are shuffled, so the structure it captures is real. Almost all of that power is time-symmetric, though: a restoring spring toward the range centre plus inertia and post-skip reversal. It survives playing the melody backwards. Larson-style tonal magnetism adds only about 0.5 to 1 point in German songs, and nothing in Chinese songs. Turned into per-bar curves (height, tonal potential, speed, stored tension), the German potential curve peaks mid-song (median 0.50 of the length) and is not distinguishable from interval-shuffled surrogates that share its first and last notes. The Chinese curve peaks early, at 0.27 against 0.37 in surrogates, which matches its known descending lean. Per-bar potential is computable today. It is a coordinate system for shape, and nothing here shows it is a judge of quality.

### Cited Findings
- **MEASURED (from earlier reports).** Shape should be scored as continuous coordinates (DCT descendingness and archedness, peak position) and tested against autocorrelated surrogates before any typology is adopted ([Shapes of music like story arcs](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md), citing [Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)). Felt time is best counted in seconds at a felt beat near 0.6 s ([world-music SUMMARY, finding 4](../../zeneng-pipeline/reports/world_music/SUMMARY.md)). The palette's build drive b(t) already takes "pitch slope" and its anticipation integrator leaks with τ_A ([neurochemical palette, inputs and state equations](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)).
- **OUR INFERENCE (our count), from the code below.** Corpus: music21's bundled Essen copy, files altdeu10, erk10, boehme10 and kinder0 (German, 963 songs, 33,165 non-repeat moves) and han1 (Chinese, 500 songs, 31,839 moves). Tonic = final note. Time = 0.6 s per quarter (Essen has no tempo). Logistic models were scored by 5-fold cross-validation grouped by song.

  | Model (features) | German acc. | Chinese acc. | German, interval-shuffle | German, retrograde |
  |---|---|---|---|---|
  | majority (always down) | 0.559 | 0.543 | 0.552 | 0.547 |
  | gravity G (height above final tonic) | 0.651 | 0.631 | 0.552 | 0.633 |
  | Larson magnetism M alone | 0.568 | 0.538 | 0.552 | 0.547 |
  | inertia I alone | 0.559 | 0.567 | 0.552 | 0.547 |
  | Larson G+M+I | 0.670 | 0.635 | 0.553 | 0.646 |
  | causal spring SPRc (pull to the mean of notes heard so far) | 0.641 | 0.668 | 0.559 | 0.642 |
  | causal SPRc + I + post-skip reversal (no tonal term) | 0.674 | 0.675 | 0.560 | 0.673 |
  | causal SPRc + M + I + post-skip | 0.679 (duration-stability M: 0.685) | 0.675 | 0.560 | 0.676 |
  | look-ahead spring to the song median + M + I + post-skip | 0.713 | 0.688 | 0.604 | 0.705 |

  Standardised coefficients in the causal German model are SPRc 1.01, I 0.62, post-skip 0.29 and M 0.26. In Chinese they are SPRc 0.93, I 0.20, post-skip 0.28 and M 0.01. Inertia **alone** is slightly negative in Chinese (−0.30): those songs zigzag. It turns positive only once position in the range is known.
- **OUR INFERENCE (our count).** von Hippel's leap classes (leaps of 3 semitones or more, by song median). The figure is the share followed by a reversal:

  | Class | German | Chinese | German interval-shuffle |
  |---|---|---|---|
  | departing | 0.851 (n 3,430) | 0.771 (n 5,798) | 0.619 |
  | crossing | 0.770 (n 2,922) | 0.804 (n 3,277) | 0.547 |
  | landing | 0.480 (n 1,599) | 0.514 (n 3,041) | 0.457 |
  | approaching | **0.274** (n 1,342) | **0.284** (n 2,331) | 0.390 |

  Leaps that approach the median mostly **continue**. That is the regression signature and not the post-skip-reversal signature, in both corpora. Real songs show it more strongly than the shuffled walks.
- **OUR INFERENCE (our count).** Share of moves descending, by size. German: steps of 1 to 2 semitones 0.610 (n 21,298), 3 to 4 semitones 0.543, 5 or more 0.320 (n 4,958). Chinese: 0.573, 0.551 and 0.471. Large leaps mostly go **up** and steps mostly go **down**, which is the gravity-like asymmetry Larson describes. It is weaker in the Chinese set.
- **OUR INFERENCE (our count).** Per-bar shape statistics (bar potential U = height above the closing tonic + tonal instability):

  | Statistic | German real | German shuffle | German retrograde | Chinese real | Chinese shuffle | Chinese retrograde |
  |---|---|---|---|---|---|---|
  | peak of bar potential U, median relative position | 0.50 | 0.46 | 0.39 | **0.27** | 0.37 | 0.44 |
  | peak of bar height, median | 0.50 | 0.50 | 0.43 | **0.20** | 0.35 | 0.64 |
  | peak of stored tension S (τ = 4 s), median | 0.63 | 0.61 | 0.62 | 0.20 | 0.44 | 0.78 |
  | last two bars' U minus rest, mean (share negative) | −0.24 (0.88) | −0.44 (0.93) | −0.30 (0.88) | −0.40 (0.96) | −0.75 (0.97) | −0.08 (0.59) |
  | per-song corr(bar height, bar speed), median | **−0.16** | −0.04 | +0.09 | **+0.18** | +0.02 | −0.02 |

  The late peak of the stored-tension curve in German songs is a lag artefact of the leaky integrator: the surrogates show it too. The end-of-song release is built in by the closing tonic (the surrogates share the last note) and is not distinctive. The height–speed correlation is the one shape variable here that separates real songs from both surrogates and has opposite signs in the two corpora. In German songs, higher bars move more slowly; in Chinese songs, higher bars move faster.
- **OUR INFERENCE (demo trajectories).** The code prints per-bar sparklines and CSVs for three Bach chorale sopranos (bwv66.6, bwv269, bwv347) and two Essen songs. The stored-tension peak falls at 0.15, 0.57 and 0.82 of the length in the three chorales. Shapes vary by tune, and no type is implied.

### Inferences
- **OUR INFERENCE.** Rule-first reading of the test: Jason's belief that songs have shapes survives as "melodies have real, measurable motion structure". That structure is mostly a bounded walk with a restoring spring and momentum. Larson's tonal magnetism is real in German songs but small at the note-to-note level. A shape built from these forces is therefore mostly a **register-and-momentum shape**, with a thin tonal layer on top. Nothing here supports discrete shape types.
- **OUR INFERENCE.** Time symmetry matters. Because retrograde melodies are almost as predictable, most of the forces' power cannot be the arrow of time listeners feel (tension stored, then released). The directional components to keep are those that lose power in retrograde: magnetism (+0.5 to 1 point in real German songs, about 0 in retrograde) and the step-down/leap-up asymmetry.
- **OUR INFERENCE.** For Chinese (han1), Western tonal stability and the culture-neutral duration stability both give zero magnetism. Magnetism needs a tradition-specific stability profile (for example, the pentatonic and the cadential pitch). Gravity, the spring and momentum transfer without change.
- **OUR INFERENCE.** Kinetic quantities need a tempo. Essen has none, so speeds here are relative (fixed 0.6 s per quarter). Hooktheory clips and lead sheets with tempo marks would give true semitones per second.

### Gaps
- The force weights here are fitted to next-direction prediction only, not to listener tension or liking.
- Larson's 2004 weights could not be compared.
- The look-ahead spring (song median) beats the causal spring by about 3 points in German songs. That is information a listener does not have on first hearing, so it should not be used in a listener model. A composer, or the engine, does have it.

### Datasets named, with licences
| Dataset | Licence and machine processing |
|---|---|
| Essen Folksong Collection (music21 copy; altdeu10, erk10, boehme10, kinder0, han1 used) | Legal status unclear; music21's copy is for non-commercial use within music21. **Licence unconfirmed** ([music21 licence file, via earlier report](https://piano.thomer.com/venv/lib/python3.13/site-packages/music21/corpus/essenFolksong/license.txt)) |
| Bach chorales (music21 corpus) | Music in the public domain; **encoding licence unconfirmed** |
| OpenScore Lieder | CC0, machine processing allowed (confirmed in the earlier world-music pass) |
| Hooktheory clips; project lead sheets; Hymnary.org export | **Licence unconfirmed** (governed by the project's own records, not re-checked) |
| Morgan et al. 2019 expectation data; Lake 1987 and Povel 1996 completions | **Licence unconfirmed**; availability not checked |
| TheSession.org | Excluded; never used |

### Code and how to rerun
- Script: `/home/claude/shape_sims/forces/forces.py`. Run `python3 /home/claude/shape_sims/forces/forces.py` (about 1 minute once music21 has cached its parse; about 3 minutes cold) or add `--quick` for 60 songs per file. It uses only music21's bundled corpus and downloads nothing.
- Outputs in `/home/claude/shape_sims/forces/out/`:
  - `model_comparison.json`: every model, its accuracy, log-loss and standardised coefficients, plus the leap-class counts;
  - `trajectories.txt`: sparklines and shape statistics;
  - `traj_*.csv`: per-bar trajectories for the five demo melodies;
  - `run_log.txt`.

### (a) A computable definition of the motion trajectory (OUR INFERENCE throughout; parameters sourced where stated)

**Inputs from the notes only.** Melody notes k = 1…N have pitch p_k (MIDI semitones), onset t_k = onset_k(quarters) × s_q, duration d_k, and bar b_k. The value s_q is the notated seconds per quarter; the default is 0.6 s ([world-music SUMMARY](../../zeneng-pipeline/reports/world_music/SUMMARY.md)). The tonic pitch class is τ (final note for folk and hymn tunes, key otherwise). The platform p_ref is the pitch of the closing tonic. In the causal (listener) form, p_ref is the lowest tonic-class pitch heard so far.

**Stability.** s(pc) uses Lerdahl's anchoring strengths: tonic 4, triad third and fifth 3, other scale tones 2, chromatic 1 ([via Margulis 2005](https://esf.ccarh.org/254-old/254_LiteraturePack1/MelFeatures2_ExpectTheoryt(Margulis).pdf)). The culture-neutral alternative is s_D(pc) = 1 + 3·D(pc)/max D, with D the duration share and the tonic forced to 4. That follows the time-on-tone result in the earlier pitch report. For non-Western sets, a tradition table is still needed.

**Forces at note k** (+ = upward):
1. Gravity G_k = −g·max(p_k − p_ref, 0)/12, with g = 1 (distance form as in [Nguyen & Yildirim 2024](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)).
2. Magnetism (Larson) M_k = 1/d_up² − 1/d_dn². Here d_up and d_dn are the semitone distances to the nearest goal above and below (goals: pitches with s ≥ 3 when s_k < 3; M = 0 on triad tones), with d ≥ 1. The attraction variant A_k = (s_up/s_k)/d_up² − (s_dn/s_k)/d_dn² follows Lerdahl.
3. Inertia I_k = sign(p_k − p_{k−1}).
4. Restoring spring (regression) R_k = −(p_k − p̄_k)/12, with p̄_k the mean of the notes heard so far.
5. Post-skip term Q_k = −sign(p_k − p_{k−1})·[|p_k − p_{k−1}| ≥ 5]. The 5-semitone threshold is where Margulis's direction table switches to reversal.

**Net force and effort.** F_k = w_R·R̃_k + w_M·M̃_k + w_I·Ĩ_k + w_Q·Q̃_k + w_G·G̃_k, with tildes for features standardised within corpus, and P(up at k+1) = σ(F_k). The fitted standardised weights (our count, causal German Essen model) are w_R = 1.01, w_I = 0.62, w_Q = 0.29 and w_M = 0.26, with w_G dropped because it is collinear with R. The Chinese set gives w_R = 0.93, w_I = 0.20, w_Q = 0.28 and w_M ≈ 0. The literature's only stated Larson weights are w_G = 0.3, w_M = 12.5 and w_I = 0.4 on raw scales, chosen for range and not fitted ([Nguyen & Yildirim 2024](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)). **Directional effort** e_k = −log₂ P(actual direction at k+1 | F_k). This is the work the melody does *against* the force field, Hatten's "agential energy" made countable.

**Potentials and kinetics.**
- Height h_k = (p_k − p_ref)/12 (octaves).
- Gravitational potential U_G,k = max(h_k, 0).
- Tonal (magnetic) potential U_M,k = (4 − s_k)/3, which runs from 0 (tonic) to 1 (chromatic).
- Total potential U_k = a·U_G,k + b·U_M,k, with a = b = 1 (design; to be fitted to tension ratings).
- Velocity v_k = (p_{k+1} − p_k)/(t_{k+1} − t_k) (semitones/s).
- Acceleration α_k = (v_k − v_{k−1}) / ((t_{k+1} − t_{k−1})/2).
- Kinetic term K_k = ½(v_k/12)² (unit mass).
- Work against gravity in bar b: W⁺_b = Σ max(Δp, 0). Release: W⁻_b = Σ max(−Δp, 0).

**Stored tension.** dS/dt = (U(t) − S)/τ, with S(0) = U(t₁) and U(t) held over each note's duration. Use τ = 4 s by default, matching the palette's 4 s input window. The palette's 10 to 15 s anticipation clock is the alternative for builds ([palette](../../zeneng-pipeline/reports/neurochemical_palette/1_palette.md)). Warning from the test: S lags U, so S's peak sits late by construction. Report S against surrogates, never alone.

**The trajectory (the "shape").** Per bar (or per 2 s window), take x_b = (Ū_b, K̄_b or mean |v|, S_b, Σe_b, W⁺_b − W⁻_b). The phase-space path is the sequence of (Ū_b, ΔŪ_b/Δt) points. Summaries for scoring:
- DCT coefficients 1 to 3 of Ū and of Σe over normalised time;
- peak position of Ū;
- the end slope;
- the per-song correlation of height with speed;
- mean effort and its share in the final third.

Each summary is reported as a difference from the same song's interval-shuffled surrogate (same first and last pitch, same intervals, same rhythm), so that what it measures is the song's arrangement and not its material.

**Performance layer (not scored from the notes).** The final ritardando is v(x) = [1 + (v_end^q − 1)x]^(1/q), with q ≈ 2 to 3 and v_end ≈ 0.4 ([Friberg & Sundberg 1999](https://continuum-hypothesis.com/music/Does_music_performance_allude_to_locomotion_A_mode.pdf)). It is for rendering only. Nothing in this plan asks Jason to judge rendered audio.

### (b) TESTABLE IDEAS

| # | Variable | Expected direction or value | How to count it (data) | What would refute it | Label |
|---|---|---|---|---|---|
| 1 | Next-direction accuracy of the causal force model minus the interval-shuffle surrogate | At least +8 points in every vocal corpus (Essen German +11.9, Chinese +12.5) | Rerun `forces.py` logic on OpenScore Lieder vocal lines, the lead sheets and Hooktheory melodies | Gain under 3 points in two corpora | OUR INFERENCE (our count on Essen) |
| 2 | Accuracy gained by adding magnetism M to the causal no-tonal model | +0.5 to +1.5 points in tonal corpora; about 0 in pentatonic or modal corpora | Same models on Lieder, lead sheets, Hooktheory; Essen han1 as the pentatonic control | Gain of 0 or less in Lieder and lead sheets, or a gain in han1 as large as in German | OUR INFERENCE (our count) |
| 3 | Time asymmetry: magnetism's gain in real minus in retrograde melodies | Positive (German: +0.9 real against +0.0 retrograde, single-feature) | Retrograde surrogate keeping the original's stability set; all corpora | Retrograde gain at or above real gain | OUR INFERENCE |
| 4 | Reversal rate after approaching leaps / after departing leaps (von Hippel classes) | Approaching under 0.35, departing over 0.75 | Leaps of 3 or more semitones classed by song median; Lieder, lead sheets, Hooktheory, Essen by metre | Approaching reversal over 0.5 in vocal melody (post-skip reversal, not regression) | MEASURED direction ([von Hippel & Huron 2000, abstract](https://scilit.com/publications/d61da2e28fb69e0f7a57e22fd7fd1969)); values OUR INFERENCE (our count) |
| 5 | Share of 5-or-more-semitone leaps that ascend; share of steps that descend | Leaps ascend over 0.5 (German 0.68), steps descend over 0.55 (German 0.61) | Count all corpora, separately for 3/4, 6/8, 4/4 | Leap-ascent share under 0.5 in Lieder and lead sheets | OUR INFERENCE (our count); the claim that large intervals ascend (Vos & Troost) not read |
| 6 | Force weights by metre (w_R, w_I, w_Q, w_M fitted separately in 3/4, 6/8, 4/4) | Equal within bootstrap CI (forces are metre-blind) | Essen songs split by time signature; lead sheets in 3/4 and 6/8 | Any weight differing beyond its 95% CI between metres | OUR INFERENCE |
| 7 | Inertia weight alone (sign) | Positive or near 0 in German and Western song; negative in Han Chinese (−0.30) | Single-feature model per corpus | Sign reversed relative to these | OUR INFERENCE (our count) |
| 8 | Peak position of bar potential Ū, real minus interval-shuffle surrogate | About 0 in German folk song (0.50 against 0.46); later than surrogate (+0.1 or more) in pop if Lyu's late-arousal result reaches the melody notes | Hooktheory clips and lead sheets (with tempo), surrogate per song | Pop real at or below surrogate, which would mean late climaxes live in arrangement and performance, not melody notes | OUR INFERENCE; Lyu 2026 via [earlier report](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md) |
| 9 | Per-song corr(bar height, bar speed) | Negative in German folk (−0.16), positive in Han (+0.18); surrogates about 0 | All corpora; report against surrogate | Real within ±0.03 of surrogate in Lieder and lead sheets (the effect is not general) | OUR INFERENCE (our count) |
| 10 | Clusterability of trajectory summaries (Ū and effort DCTs) | No discrete types (dist-dip not significant, as for contour) | Dist-dip and UMAP protocol from the earlier report on Essen, Lieder, Hooktheory | Real data beating every surrogate family on clusterability with bootstrap ARI over 0.6 | MEASURED for contour ([Cornelissen et al. 2026](https://arxiv.org/html/2604.13119v1)); OUR INFERENCE for trajectories |
| 11 | Correlation of directional effort e_k with IDyOM information content | Moderate positive (about 0.3 to 0.7) | IDyOM on Essen (phase-2 toolchain) | r above 0.9 (forces add nothing to statistics) or under 0.1 (forces are not expectation) | OUR INFERENCE |
| 12 | Force-model fit to human final-note judgements | At or above the r = .40 benchmark with causal spring + inertia + magnetism | Morgan et al. 2019 stimuli (45 stems), if the licence allows | r below .40 | MEASURED benchmark ([Nguyen & Yildirim 2024](https://escholarship.org/content/qt8ds971xf/qt8ds971xf.pdf)); prediction OUR INFERENCE |
| 13 | Bar-level Ū and K̄ against continuous tension ratings | Ū positive (height drives tension); K̄ positive for "intensity"; integrated S adds over Ū at most slightly | Any open continuous-tension dataset with scores (Farbood 2012 stimuli, licence unconfirmed) | Ū not significant once loudness is controlled, or S beating Ū by a large margin (which would contradict the lag warning) | MEASURED for height ([Farbood 2012, via earlier report](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)); rest OUR INFERENCE |
| 14 | Mean directional fit (mean log P(actual direction)) of a hymn incipit against Hymnary Total Instances | Small positive or null (|r| ≤ 0.05) after metre and date controls | 5,000 Hymnary incipits on disk (scale degrees only: no rhythm, so no kinetic term) | CI excluding 0 in the negative direction, or |r| > 0.1 (which would be surprisingly large) | OUR INFERENCE; power figures from the [earlier report](../../zeneng-pipeline/reports/Shapes%20of%20music%20like%20story%20arcs.md) |
| 15 | Gravity as a distance-dependent pull against a binary pull | Distance form predicts better | Swap G definitions in `forces.py` | Binary form equal or better | OUR INFERENCE; distance form from Nguyen & Yildirim 2024 |
| 16 | Magnetism with a tradition-specific stability table in Han songs (for example, cadential pitch and its fifth as goals) | Gain above 0 where Western and duration stability gave 0 | han1 with a pentatonic anchoring table | Still 0, meaning magnetism is not a cross-cultural force at note level | OUR INFERENCE |
