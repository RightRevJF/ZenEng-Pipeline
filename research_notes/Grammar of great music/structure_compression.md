# Musical structure, hierarchy, tension, compression and scaling as a candidate "grammar" of great music

Scope note: notes-only (pitch, rhythm, form; lyrics only where text-setting is the issue). Every culture weighed equally, but most of the literature is Western (Essen/German folk, English/British-American, Dutch, Bach-to-Joplin classical, US/UK/German pop). Non-Western evidence is flagged where it exists (Chinese folk in Essen, Japanese folk, African melodies, Chinese pop POP909, Gregorian chant). TheSession.org data is NOT to be used or recommended; one 2026 preprint below relies on it and is flagged.

---

## 1. Hierarchy, grammar of form and tension models (GTTM, TPS, Lerdahl & Krumhansl, Farbood, Herremans & Chew, Narmour/I-R): do they predict listener tension, pleasure or preference?

### Takeaway
Tension models predict moment-to-moment *tension ratings* well (correlations often .7 to .99 on short excerpts), and statistical expectation models predict *expectancy* at least as well as Narmour's rule-based I-R. Only the information-theoretic (IDyOM-type) branch has been tied to *pleasure*, and none of these models has been tested against long-run outcomes (longevity, covers, oral survival).

### Cited Findings
**Farbood 2012 parametric temporal tension model**
- Model: tension = weighted sum of the *slopes* of several features over a moving "attentional window" (best fit 3 s), amplified (memory constant ~5) when the preceding ~3 s trend runs the same direction ("trend salience"); evaluated every 0.25 s with decay. Weights from Experiment 1: dynamics and melodic pitch height = 3; tempo and onset frequency = 2; harmony, bass pitch, inner-voice pitch = 1. Melodic expectation was excluded because it did not correlate clearly with tension. — [Farbood 2012, Music Perception (PDF)](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)
- Experiment 1 was a web study of 2,661 people from 108 countries (52% US; 17% musicians). Dynamics and pitch height had the clearest effects, then onset frequency and tempo; rhythmic regularity, syncopation and meter had no detectable effect. Musicians weighted harmony more, nonmusicians pitch height. **Parallel changes across features strengthened perceived tension; conflicting changes produced ambiguous responses.** — [Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)
- Experiment 2 (33 MIT-affiliated listeners, 10 excerpts incl. Bach-Vivaldi, Schoenberg, Beethoven, Brahms): the temporal model's Pearson r with continuous slider data ranged from .67 (Beethoven) to .99; Spearman .60 (n.s.) to 1.00. Plain linear/quadratic regressions overfit. Having no memory window did much worse than any memory window. — [Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)
- Farbood & Upham 2013 (Schubert "Morgengruss", Pears/Britten, 25 listeners): a per-feature-window version of the model reached Spearman ρ = .79 on held-out data (.86 training). Optimal windows differ by feature: harmony memory 13 s / attention 8.5 s vs pitch height 2 s/2 s, onset frequency 1 s/1 s. Raw feature-tension correlations: harmony .58, loudness .52, bass pitch .43, onset frequency .21, melody pitch −.17. — [Farbood & Upham 2013, Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00998/full)
- Lehne et al. 2013 (28 listeners; Mozart KV 280/ii and Mendelssohn Op. 30 No. 6): tension ratings for a harmony-only reduction correlated .85 with the original for Mozart but −.41 for Mendelssohn; melody-only .54 (Mendelssohn) and .25 n.s. (Mozart); outer voices .71/.73. Which layer carries tension is piece-dependent. — [Lehne et al. 2013 (PDF)](https://www.stefan-koelsch.de/papers/Lehne_2013_THE%20INFLUENCE%20OF%20DIFFERENT%20STRUCTURAL%20FEATURES%20ON%20FELT%20MUSICAL%20TENSION%20IN%20TWO%20PIANO%20PIECES%20BY%20MOZART%20AND%20MENDELSSOHN.pdf)

**Herremans & Chew tension ribbons (spiral array)**
- Three measures in Chew's spiral array: *cloud diameter* (largest distance between any two notes in a window, i.e. dissonance), *cloud momentum* (distance between successive windows' centres of effect, i.e. tonal change), *tensile strain* (distance of window centre from global key centre). Validation against Farbood's 2,661-person shape data was only qualitative: the three measures together matched 58–60% of responses on two stimuli and 30–36% on two others; no correlation coefficients reported. Limitations: pitch-class based, so register, contour and inversion are not modelled. — [Herremans & Chew 2016 (core.ac.uk PDF)](https://core.ac.uk/download/77040497.pdf)

**Narmour I-R vs statistical learning**
- Pearce & Wiggins 2006: a statistical (n-gram/multiple-viewpoint, precursor of IDyOM) model vs Schellenberg's two-factor simplification of I-R (proximity + reversal): Cuddy & Lunny intervals R²adj .72 vs .68 (n.s.); Schellenberg 1996 British folk excerpts .83 vs .75 (significant, p = .03). Adding I-R factors to the statistical model added little (.84). — [Pearce & Wiggins 2006 (PDF)](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf)

**Expectation and pleasure (the bridge from tension to liking)**
- Cheung et al. 2019 (Current Biology): ~80,000 chords from US Billboard pop; a machine-learning model quantified each chord's uncertainty (entropy before) and surprise (information content). Pleasure was high for low-uncertainty/high-surprise and high-uncertainty/low-surprise chords; amygdala, hippocampus, auditory cortex tracked the interaction, nucleus accumbens only uncertainty. — [Cheung et al. 2019 summary, Cambridge](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/); [PubMed](https://pubmed.ncbi.nlm.nih.gov/31708393/)
- Gold et al. 2019: 55 real monophonic excerpts, 43 listeners; IDyOM (trained on ~900 folk songs and Bach chorale melodies) mean duration-weighted information content had linear β −.21, quadratic β −.09 (inverted-U), explaining 26.3% of liking variance; entropy 19.1%. Replication with 27 listeners: 41.6% (IC) and 34.9% (entropy). Preference for predictability was stronger in high-uncertainty contexts. — [Gold et al. 2019 (core.ac.uk PDF)](https://core.ac.uk/download/237088229.pdf)

**GTTM implementations**
- Hamanaka's group built an analysis database from musicologists' manual GTTM analyses of about 300 pieces; a deep stepwise-reduction model used 7,362 training / 849 evaluation cases. Exact accuracy values were not stated in the accessible slides. — [Hamanaka, JST-RIKEN AIP 2022 slides](https://www.jst.go.jp/kisoken/aip/result/event/jst-riken_sympo2022/pdf/2_AIP_Joint_Sympo_Masatoshi_Hamanaka.pdf)

### Inferences
- The best-supported tension "grammar" is not a single hierarchy but *co-directional change across layers* (pitch height, density, dynamics, harmony) with a short memory (~3 s for surface features, ~10–20 s for harmony). For a notes-only engine, dynamics and tempo drop out, leaving pitch height, onset density and harmonic distance as the computable drivers.
- Farbood's finding that parallel feature changes intensify tension and conflicting ones blur it is the closest experimental support for the "layers peaking together" seed idea, but it concerns *clarity of tension*, not liking or longevity.
- Pleasure, where measured, follows predictability/uncertainty (inverted-U or saddle), so tension curves may matter for greatness mainly through how they set up and resolve expectation.

### Gaps
- Lerdahl & Krumhansl 2007 model-vs-listener correlations (hierarchical vs sequential; surface dissonance, melodic attraction) could not be retrieved; the PDF was unreadable through the fetch tool. Not reported here rather than recalled.
- No F-measures retrieved for ATTA/σGTTM/deepGTTM, and Marsden's Schenkerian-reduction work was not reached.
- No study found that relates GTTM/TPS-derived tension *shape* to preference, chart success, covers or oral survival.

---

## 2. Text setting and alignment of layers ("layers peaking together"): stress–beat alignment, peak alignment, climax placement

### Takeaway
Stress–beat alignment is a robust, language-specific norm in song (English mismatches ~1–3%; French ~35–40%), listeners prefer matched settings, and in oral transmission the metrically strong, stressed notes are the ones that survive. Direct tests that peak alignment or climax placement predict popularity were not found; golden-section climax claims rest on anecdote.

### Cited Findings
- Palmer & Kelly 1992 (Journal of Memory and Language): in Gilbert & Sullivan, 43/48 compound nouns (~90%) put the stronger metrical accent on the first syllable and 79/95 two-word phrases (~83%) on the second, matching the Compound and Nuclear Stress rules; in English poetry set by Arne, Purcell, Ireland etc., 96/105 compounds (~91%) followed the rule, but phrases did not (42%). Singers lengthened syllables independently for meter (F(1,9) = 23.5) and linguistic accent (F(1,9) = 18.0). — [Palmer & Kelly 1992 (PDF)](https://www.examenapium.it/cs/biblio/Palmer1992.pdf)
- Lee, Brown & Müllensiefen 2017 (Music Perception): 32 UK chart songs; stress mismatches 1.3% (Standard British English singers) vs 3.2% (Multicultural London English); tactus-level 0.6% vs 3.2% (p = .03). Listeners chose the stress-matched version 82.5% (SBE) vs 67.9% (MLE) of the time. Cites Temperley & Temperley 2013 for French songs at "around 35–40%" mismatches. — [Lee et al. 2017 (PDF)](https://eprints-gro.gold.ac.uk/20574/1/LeeBrownMullensiefen_MLE_MusicPerception_2017.pdf)
- Temperley & Temperley 2011: the "Scotch snap" (short-long on the beat) is common in English and Scottish songs and nearly absent in German and Italian; British English has many more very short (<100 ms) stressed syllables, the first reported correlation between a language's speech rhythm and its song rhythm. — [Temperley & Temperley 2011, Music Perception (abstract)](https://www.sciencegate.app/document/10.1525/mp.2011.29.1.51)
- Gordon, Magne & Large 2011 (EEG, 16 English speakers): word/pseudoword decision RT differences were larger after misaligned primes than well-aligned ones (p = .009); aligned primes gave greater induced alpha/beta on targets, i.e. aligned stress–beat settings ease processing. — [Gordon et al. 2011, Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2011.00352/full)
- Savage et al. 2022 (Current Biology): 10,062 English (British/American) and Japanese folk melodies, 328 highly related pairs, aligned like DNA. Notes with stronger rhythmic function (stressed/metrically prominent) are less likely to change; substitutions mostly involve neighbouring notes; insertions/deletions are more common than substitutions; results held in both traditions. — [Savage et al. 2022, ANU portal](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
- McBride & Fitch (2026 preprint, arXiv:2607.12673): rhythm-aware alignment on ~40,000 Irish dance-tune variants; substitution rate correlates with metrical hierarchy (r = .71); strong beats most conserved, measure ends most mutable; pitch mutability vs prevalence r = −.95 (tonic and dominant most stable); substitution rate falls ~20% per semitone of interval. **Caution: the main dataset is TheSession, which must not be used or recommended;** replications were on Bronson's British/North American ballads and a Japanese folk anthology, and Dutch Meertens tunes were used for identification only. — [McBride & Fitch, arXiv 2607.12673](https://arxiv.org/abs/2607.12673)
- Abdallah & Plumbley 2009: in Glass's *Gradus*, the first note of each bar was ~0.9 nats more surprising and ~0.1 nats more informative than other positions, so information concentrates on the downbeat. — [Abdallah & Plumbley 2009 (core.ac.uk PDF)](https://core.ac.uk/download/30696123.pdf)
- Dai, Zhang & Dannenberg 2020 (POP909, 909 Chinese pop songs): V–I at phrase ends p = .89, at section ends .94 vs .47 elsewhere; whole-or-longer notes end 72% of section-final phrases vs 6.4% of mid-section phrase endings; scale degree 1 at section ends, 3 at phrase starts. Cadences are a coincidence of long duration, tonic arrival and boundary. — [Dai et al. 2020, arXiv 2010.07518](https://arxiv.org/abs/2010.07518)
- Golden section: Putz found Mozart's Sonata No. 1/i splits 38/62 measures of 100 and that "many" sonatas seem to, "but some deviate considerably"; the report concedes he "could not really claim" conscious use and offers no significance testing. — [Science Frontiers 107, summarising May 1996, American Scientist](https://science-frontiers.com/sf107/sf107p14.htm)

### Inferences
- "Layers peaking together" is well supported at the *bottom* of the hierarchy (stressed syllable = strong beat = conserved note = informative position) and at *cadences* (long note + tonic + V–I + boundary). These are norms of well-formedness and transmissibility, not yet shown to separate great from merely competent songs.
- Since the norm is language-specific (English strict, French lax), any alignment score must be calibrated to the lyric language, which matters for "every culture weighed equally".
- Oral-tradition evidence suggests a stable "skeleton" (strong-beat, tonic/dominant, stepwise neighbours) is what survives; ornaments on weak beats are where variants differ.

### Gaps
- No study found testing whether the melodic high point falling on a stressed or semantically important word predicts popularity, covers or survival.
- No rigorous statistical debunking of golden-section climax placement was retrieved (the Putz material is anecdotal); a corpus test of climax position vs outcome remains open.
- Temperley & Temperley 2013 (JASA, French) and Halle & Lerdahl 1993 text-setting rules were not read directly; French figure is via Lee et al.

---

## 3. Compression and complexity: compressibility of melodies, inverted-U, information dynamics, Meredith's COSIATEC; links to preference or survival

### Takeaway
Music-aware compression (translation-invariant pattern covers) captures structure that general compressors miss, and "shortest description" analyses best match expert analyses. Liking follows an inverted-U in predictability in lab studies, though not for every listener. The only large real-outcome test, Simonton's 15,618 classical themes, found fame rises with melodic originality and then falls (inverted-J), the nearest evidence for "compressible but not trivially so".

### Cited Findings
**Meredith / Louboutin & Meredith (point-set compression)**
- Meredith 2014: 360 Dutch folk melodies (Nederlandse Liederenbank), normalised compression distance + 1-NN, leave-one-out: COSIATEC 83.89% tune-family accuracy, Forth's algorithm 61.11%, SIATECCompress 56.94%, BZIP2 12.50%. BZIP2 compressed best (ratio 2.77 vs COSIATEC 1.58) yet classified worst: "Compression ratio alone was thus not a good indicator of classification accuracy." — [Meredith 2014, CIP (PDF)](https://vbn.aau.dk/ws/files/198267449/PID3175191.pdf)
- Louboutin & Meredith 2016 (JNMR): with single viewpoints COSIATEC reached 85% folk-song classification, beating LZ77/LZ78/BWT; combining 8 of the 10 best viewpoints (7 using LZ77) exceeded 94%. On Bach fugue subject/countersubject discovery, mean F1 COSIATEC .123 vs LZ77 .053 (LZ77 .124 voice by voice). **Compression factor correlated significantly with F1 across algorithms**, supporting "best analyses = shortest descriptions." — [Louboutin & Meredith 2016, AAU portal](https://vbn.aau.dk/da/publications/using-general-purpose-compression-algorithms-for-music-analysis)

**Information dynamics**
- Abdallah & Plumbley 2009: predictive information rate (PIR, information a new event carries about the future given the past) peaks at intermediate entropy rate in random Markov chains, whereas Dubnov's "information rate" (redundancy) is maximised by deterministic cycling. The authors *conjecture* PIR explains the complexity–aesthetic inverted-U but did not test it with listeners. In Glass's *Two Pages* model-information peaks matched expert-chosen surprising moments; in *Gradus* peaks marked section boundaries (bars 42, 66) that rule-based segmenters missed. — [Abdallah & Plumbley 2009 (PDF)](https://core.ac.uk/download/30696123.pdf)

**Inverted-U and complexity preference**
- Gold et al. 2019: inverted-U of liking against IDyOM information content (26–42% variance; see section 1); repetition lowered liking without shifting the preferred predictability, and individual curve shapes varied widely. — [Gold et al. 2019 (PDF)](https://core.ac.uk/download/237088229.pdf)
- Güçlütürk & van Lier 2019: 353 MTurk listeners, 25 excerpts across genres with expert complexity ratings; the group-level quadratic term was n.s. (p = .2); listeners split into a complexity-liking cluster (n = 190) and a simplicity-liking cluster (n = 163, older). The inverted-U can be an aggregate of two opposite linear preferences. — [Güçlütürk & van Lier 2019, Frontiers in Psychology](https://pmc.ncbi.nlm.nih.gov/articles/PMC6457315)
- Beauvois 2007: perceived "melodicity" of fractal tone sequences followed an inverted-U against complexity (adj. R² = .92); see section 4. — [Beauvois 2007, Music Perception](https://researchgate.net/profile/Michael-Beauvois/publication/240759806_Quantifying_Aesthetic_Preference_And_Perceived_Complexity_For_Fractal_Melodies/links/5a5a48d6aca2727d60860cfa/Quantifying-Aesthetic-Preference-And-Perceived-Complexity-For-Fractal-Melodies.pdf)

**Melodic complexity measures**
- Eerola 2016: across 7 rating datasets (205 melodies; US, Swedish, Canadian, UK, Finnish raters; artificial, pop, Essen folk and African folk melodies), the best expectancy-violation model (EV4) gave adj. R² = .447; median within-dataset r: EV4 .74, pitch-class 3-gram entropy .72, interval 3-gram entropy (IV3) .65. IV3 has no free parameters and needs no key estimation. African rhythmic melodies and tone rows were predicted poorly. — [Eerola 2016, Empirical Musicology Review (PDF)](https://durham-repository.worktribe.com/OutputFile/1381394)
- Rhythm: Shmulevich & Povel's measure (clock-induction strength + coding complexity, after Povel & Essens) correlated .83 with Essens' 24-pattern complexity ratings vs LZ complexity .26 (its parameters were fitted to these data, so .83 may be optimistic; LZ is poorly suited to short sequences). — [Complexity measures of musical rhythms, MMM 2003](https://www.mcg.uva.nl/mmm-2003/papers/mmm-16/mmm-16.html)
- Entropy rate and Kolmogorov complexity predicted listeners' accuracy and easiness ratings for 48 artificial rhythms (32 participants), modulated by musical training. — [PubMed 26888165](https://pubmed.ncbi.nlm.nih.gov/26888165/)

**Real-outcome tests**
- Simonton 1980 (JPSP): 15,618 themes by 479 classical composers (Barlow & Morgenstern dictionaries); originality = two-note transition improbability relative to the repertoire and to the zeitgeist. Fame (citation counts) is an **inverted-J** function of repertoire originality (rises, then falls at high originality) and a J-function of zeitgeist originality, controlling for form, medium, size and productivity. — [Simonton 1980 record, stafforini.com](https://stafforini.com/works/simonton-1980-thematic-fame-melodica/)
- An earlier Simonton 1980 study of 5,046 themes by 10 composers found fame a *positive linear* function of originality, with no downturn. — [Simonton 1980 record, stafforini.com](https://stafforini.com/works/simonton-1980-thematic-fame-melodic/)
- Not notes-only, but relevant: across ~536,000 Discogs albums, increases in a style's instrumentational complexity correlated with lower average sales (ρ = −.69); styles grow "formulaic once commercial or mainstream success sets in." — [Percino, Klimek & Thurner 2014, arXiv 1405.5057](https://arxiv.org/abs/1405.5057)

### Inferences
- The kind of compression matters more than how much: compressors that encode musically meaningful equivalences (transposition, translation in time) reveal themes and family resemblances; byte compressors don't. An engine should measure economy as *how much of the piece is explained by few transposable patterns*, not raw zip ratio.
- For greatness, the evidence points to a *corpus-relative* sweet spot: themes slightly more original than their repertoire do best (Simonton), and listeners like intermediate surprise (Gold). The two-cluster finding (Güçlütürk) warns that "optimal complexity" depends on audience, which bears on a cross-cultural yardstick.
- PIR is the most principled formalisation of "compressible but not trivially so" (it is zero for both pure repetition and pure noise), but it is untested against preference or survival.

### Gaps
- Chmiel & Schubert 2017 inverted-U review was not retrieved; counts of supporting vs non-supporting studies are not reported.
- No study found linking Kolmogorov/LZ or COSIATEC compression factor of a melody to its popularity, covers or oral-tradition survival; the hypothesis is open.
- Dubnov's information-rate work and Eerola & North's Beatles complexity/popularity results were not reached.

---

## 4. 1/f and fractal structure: Voss & Clarke, Hsü & Hsü, Levitin et al., Manaris/Zipf; does scaling predict liking or popularity?

### Takeaway
Scaling is real but parameter-specific: rhythm onset spectra have β ≈ 0.5–1 (median 0.78), melodic pitch sequences are steeper (β ≈ 1.2–1.9), and listeners judge tone sequences most "melodic" at β ≈ 1.4–1.6, not at 1. Across composers β distinguishes style (Beethoven high, Mozart low), not greatness. No study found shows β predicts popularity.

### Cited Findings
- Voss & Clarke 1975 (Nature): loudness fluctuations in music and speech, and pitch fluctuations in music, show 1/f-like spectra. The abstract as retrieved makes no preference claim. — [Voss & Clarke 1975, Nature](https://www.nature.com/articles/258317a0)
- Critiques and corrections (as reviewed by Beauvois 2007): Nettheim 1992 found melodies at β = 1.19–1.88 (mean 1.57), isochronous pitch sequences mean 1.33, duration sequences near flat (mean 0.19), and argued Voss & Clarke's data acquisition was flawed. Yadegari 1992 found Bach WTC I mean β = 1.47; Brillinger & Irizarry 1998 mean 1.32 across styles. Henderson-Sellers & Cooper 1993 criticised Hsü & Hsü's small interval range and fitting. — [Beauvois 2007](https://researchgate.net/profile/Michael-Beauvois/publication/240759806_Quantifying_Aesthetic_Preference_And_Perceived_Complexity_For_Fractal_Melodies/links/5a5a48d6aca2727d60860cfa/Quantifying-Aesthetic-Preference-And-Perceived-Complexity-For-Fractal-Melodies.pdf)
- Hsü & Hsü 1990/1991 (PNAS): interval frequency follows f = c·i^(−D); Bach and Mozart gave roughly linear log-log plots, Stockhausen less so; dissonant intervals (tritone) fall below the line. Reduced versions of Bach's Invention No. 1 (every 2nd or 4th note) still "sounded Bach-like" (an informal self-similarity claim). — [Yale Fractal Geometry panorama on Hsü & Hsü](https://gauss.math.yale.edu/fractals/Panorama/OneOverFMusic/HsuMusic/HsuMusic.html)
- Levitin, Chordia & Menon 2012 (PNAS): 1,788 movements from 558 compositions by 40–44 Western composers over ~4 centuries (Humdrum Kern). Onset/duration point-process spectra fit over 0.01–1 Hz: median β = 0.78 (SD 0.35), composer range 0.48–1.05; shuffled controls β ≈ 0. Beethoven most predictable (largest β), Mozart among the least; symphonies and quartets high, folk/mazurka/ragtime low; Monteverdi and Joplin indistinguishable. No listener or popularity data; Western only; text/caption values differ slightly. — [Levitin et al. 2012 (PDF)](https://www.logosfoundation.org/kursus/PNAS-2012-Levitin-3716-201.pdf); [PubMed](https://pubmed.ncbi.nlm.nih.gov/22355125/)
- Beauvois 2007 (Music Perception): chromatic isochronous 1/f^β sequences (β = 0–2). Experiment 1 (18 listeners): optimal β for melodicity 1.41, complexity midpoint 1.34; Experiment 2 (~25 listeners): 1.60–1.68; overall β_opt ≈ 1.50; β correlated −.96 with rated complexity. Cross-cultural comparison with interval statistics: Western/European peak near β ≈ 1.58, Chinese melodies ≈ 1.35, Ojibway higher. Small UK student samples; artificial stimuli. — [Beauvois 2007](https://researchgate.net/profile/Michael-Beauvois/publication/240759806_Quantifying_Aesthetic_Preference_And_Perceived_Complexity_For_Fractal_Melodies/links/5a5a48d6aca2727d60860cfa/Quantifying-Aesthetic-Preference-And-Perceived-Complexity-For-Fractal-Melodies.pdf)
- Manaris et al. 2005, "Zipf's Law, Music Classification and Aesthetics," Computer Music Journal 29(1):55–69 (with Romero, Machado and others). — [CISUC record](https://old.cisuc.uc.pt/publication/show/876)

### Inferences
- "The same order at every scale" survives as a *descriptive* regularity, but the right target exponent depends on what is measured: rhythm ≈ 0.8, pitch ≈ 1.5. A single "1/f target" would be miscalibrated for pitch.
- Since revered composers sit at opposite ends of the rhythm-β range (Beethoven vs Mozart), β looks like a style fingerprint and at most a well-formedness band (avoid white noise and Brownian drift), not a greatness ranker.
- Beauvois's inverted-U on β is the one direct preference result, and it repeats the complexity inverted-U (β is almost a proxy for interval size, r = −1.00 with interval SD).

### Gaps
- Manaris et al. 2005 numbers (number of Zipf metrics, classification accuracy, pleasantness-prediction accuracy) could not be retrieved; Project MUSE blocked access. The often-quoted high accuracy figure is NOT verified here.
- Su & Wu (multifractal/random-walk melody analyses) not reached.
- No study found correlating spectral exponents or Zipf slopes of melodies with chart success, covers, or oral-tradition spread.

---

## 5. Repetition structure and form: self-similarity, motif reuse, "chorus returns changed", repetition and popularity

### Takeaway
Repetition is pervasive (50–90% of pop melodies are repeated phrases; 2–3 distinct phrases per song) and predicts *recognisability* and *earworm* status modestly (melodic repetitivity β ≈ .11–.12; marginal R² ≈ .07–.10). Lyric chorus repetition predicted reaching Billboard #1, but audio repetition did not predict chart position within the German Top 40. Typical contours combined with distinctive local shapes mark earworms.

### Cited Findings
- Nunes, Ordanini & Valsesia 2015 (Journal of Consumer Psychology): lab studies showed lexical repetition itself raises processing fluency; Billboard Hot 100 1958–2012: more repetitive songs are more likely to reach #1, reach it faster and are more likely to debut in the Top 40. — [Bocconi IRIS record](https://iris.unibocconi.it/handle/11565/3955321). Secondary report: 1,029 #1s vs 1,451 songs never above #90; each additional chorus repetition raised the likelihood of #1 by 14.5%; excessive word repetition slowed the climb. — [Pacific Standard](https://psmag.com/?p=30843) (effect size from press report, not verified in the paper; lyrics, not notes).
- Czedik-Eysenberg et al. 2023 (ICMPC): 1,200 German year-end Top-40 songs 1965–2019; repetitions per minute, repetitive background ratio and timbral self-similarity rose over time, but none correlated with chart position (r = .03–.10, n.s.). — [Czedik-Eysenberg et al. 2023 (PDF)](https://homepage.univie.ac.at/christoph.reuter/unterwegs/ICMPC2023_Czedik-Eysenberg_Roos_Weber_Klooss_Cui_Reuter_Oehler.pdf)
- Van Balen et al. 2015 (ISMIR; "Hooked!" game, 973 players, 321 songs/1,715 segments; 99 songs symbolic): symbolic predictors of fast recognition were Melodic Repetitivity (β = .12) and Melodic/Bass Conventionality (β = .07); combined model marginal R² = .10 (conditional ≈ .47). Much between-song variance is unexplained by content (marketing, airplay). — [Van Balen et al. 2015 (PDF)](https://archives.ismir.net/ismir2015/paper/000148.pdf)
- Jakubowski et al. 2017 (Psychology of Aesthetics, Creativity, and the Arts): 3,000 respondents; 100 frequently named earworm tunes vs 100 matched on chart position, weeks, recency, artist, genre; 83 features (FANTASTIC + tempo; corpus reference 14,063 pop songs). Three survived: density of common global step contour (B = 7.08, p = .03), interval-gradient commonness (B = −1.93, p = .07, less common gradients = more/larger leaps) and tempo (124 vs 116 bpm); cross-validated accuracy 62.5%. Chart popularity/recency predicted *how often* a tune was named, melodic features *whether* it was named. — [Jakubowski et al. 2017 (Durham PDF)](https://durham-repository.worktribe.com/OutputFile/1371487)
- Dai, Zhang & Dannenberg 2020 (POP909): repeated melodic phrases cover ~50–90% of most songs; most phrases 4 or 8 bars; >90% of songs have two or three distinct melodic phrases; 20% of sections exactly repeat the previous section's phrases, 29% repeat its suffix, 18% its prefix (i.e. partial, changed returns are common). Structure chosen by minimum Structure Description Length. — [Dai et al. 2020](https://arxiv.org/abs/2010.07518)
- Tierney, Russo & Patel 2011 (PNAS): Essen database, 9,467 folk songs, 52,899 phrases, 32 regions incl. >2,000 Chinese songs: arch and descending contours are the most common phrase shapes (both p < .0001), phrase-final notes are 1.58× mean duration, and intervals are biased small (median interval compression ratio 1.46 vs birdsong 1.21). — [Tierney et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)
- Counterpoint on contour types: Cornelissen, Zuidema, Burgoyne & Honing (April 2026 preprint) found no clustering of phrase contours in German folk, Chinese folk or Gregorian chant; contour is "best seen as a continuous phenomenon", so discrete typologies such as Huron's may give unreliable type frequencies. — [arXiv 2604.13119](https://arxiv.org/abs/2604.13119)
- Savage et al. 2015 (PNAS): 304 recordings (Garland Encyclopedia); no feature is absolutely universal, but some occur at high rates after controlling for shared ancestry and form a network the authors link to coordination and group cohesion. — [HRAF summary](https://hraf.yale.edu/documents/1115)

### Inferences
- Repetition helps catchiness and recall, but within already-successful sets (Top 40) more repetition buys nothing; it is probably a threshold condition rather than a monotone greatness driver.
- The "chorus returns changed" idea has corpus support as a *form norm* (partial prefix/suffix reuse is common), but no outcome test was found.
- Earworms and hooks combine conventional global shape (arch, stepwise) with a distinctive local gesture (unusual leap gradient): familiarity at the large scale, surprise at the small scale. That matches the inverted-U and inverted-J results in section 3.

### Gaps
- No notes-only test found linking self-similarity matrices or motif-reuse statistics to longevity or covers.
- Kopiez & Müllensiefen's Beatles melodic-feature popularity work and Huron 1996's exact arch percentages were not retrieved.

---

## 6. Which ideas have been tested against real outcomes, and which remain untested theory?

### Takeaway
Only a handful of notes-based features have met real-world outcomes: melodic originality vs classical fame (Simonton), melodic contour/interval features vs earworm status (Jakubowski), repetitivity/conventionality vs recognisability (Van Balen), and stress/metrical position vs oral-transmission stability (Savage; McBride & Fitch). Lyric repetition vs #1 (Nunes) is outcome-tested but not notes-only. Tension models, GTTM, PIR, COSIATEC compression and 1/f exponents are validated only against perception or analysis, not greatness.

### Cited Findings
- Tested vs real outcomes:
  - Repertoire-relative melodic originality → fame, inverted-J (15,618 themes, 479 composers). — [Simonton 1980](https://stafforini.com/works/simonton-1980-thematic-fame-melodica/)
  - Common global contour + less common interval gradients + faster tempo → earworm naming, 62.5% CV accuracy. — [Jakubowski et al. 2017](https://durham-repository.worktribe.com/OutputFile/1371487)
  - Melodic repetitivity and conventionality → faster recognition, marginal R² .07–.10. — [Van Balen et al. 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
  - Metrical prominence → note conservation across oral variants (English and Japanese). — [Savage et al. 2022](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/)
  - Lyric repetition → #1 likelihood and speed. — [Bocconi IRIS](https://iris.unibocconi.it/handle/11565/3955321)
  - Audio repetition → chart position: null within Top 40. — [Czedik-Eysenberg et al. 2023](https://homepage.univie.ac.at/christoph.reuter/unterwegs/ICMPC2023_Czedik-Eysenberg_Roos_Weber_Klooss_Cui_Reuter_Oehler.pdf)
- Tested vs lab liking or perception only: IDyOM IC/entropy → liking inverted-U (Gold); uncertainty × surprise → pleasure (Cheung); Farbood/Lerdahl tension → tension ratings; fractal β → melodicity (Beauvois). — [Gold et al. 2019](https://core.ac.uk/download/237088229.pdf); [Cheung et al. 2019](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/); [Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)
- Untested theory: PIR as the aesthetic optimum (explicitly conjectural). — [Abdallah & Plumbley 2009](https://core.ac.uk/download/30696123.pdf). 1/f as a sign of quality (Levitin et al. collected no preference data). — [Levitin et al. 2012](https://www.logosfoundation.org/kursus/PNAS-2012-Levitin-3716-201.pdf)

### Inferences
- The evidence ladder for the three seed ideas: (1) layer alignment, strong as a norm and for transmission, untested for greatness; (2) economy, moderate via Simonton plus lab inverted-U, with compression itself untested vs outcomes; (3) 1/f, descriptive only.
- A Luthier validation study could close the biggest gap by scoring a cross-cultural set of long-lived songs (many-variant folk tunes, much-covered standards) against matched, equally exposed non-survivors, the matching design Jakubowski used.

### Gaps
- No cross-cultural study found that tests any notes-only feature against cover counts or multi-century survival outside Western classical themes.

---

## 7. Candidate notes-only measures (how to compute, predicted direction for lasting songs, evidence strength)

### Takeaway
Thirteen computable measures follow; the strongest-evidenced for "lasting" are corpus-relative originality (inverted-J), IDyOM surprise/uncertainty (inverted-U), repetitivity plus conventional global contour with a distinctive local gesture, and stress/strong-beat skeleton stability. Scaling exponents and tension-curve shapes are best used as well-formedness bands, not as greatness scores.

### Cited Findings
1. **Repertoire-relative melodic originality.** Mean improbability of two-note (or n-gram) transitions against a reference corpus of the song's own tradition. Predicted: moderately above corpus mean, penalised at extremes (inverted-J). Evidence: moderate, real outcome, Western classical only. — [Simonton 1980](https://stafforini.com/works/simonton-1980-thematic-fame-melodica/)
2. **IDyOM mean information content and entropy** (duration-weighted). Predicted: intermediate IC; prefer predictable continuations where entropy is high and surprises where entropy is low (uncertainty × surprise). Evidence: moderate-strong in lab liking (26–42% variance), not vs longevity. — [Gold et al. 2019](https://core.ac.uk/download/237088229.pdf); [Cheung et al. 2019](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/)
3. **Predictive information rate (PIR)** under an adaptive Markov/IDyOM model. Predicted: high (peaks between repetition and noise). Evidence: theoretical only. — [Abdallah & Plumbley 2009](https://core.ac.uk/download/30696123.pdf)
4. **Pattern-economy (COSIATEC compression factor and coverage)** on pitch-time point sets; also LZ77 over multiple viewpoints (pitch, interval, duration). Predicted: high coverage by few transposable patterns, but not maximal (pure repetition). Evidence: strong for finding themes/families (84–94% folk classification), none vs outcomes; raw zip ratio is a poor proxy. — [Meredith 2014](https://vbn.aau.dk/ws/files/198267449/PID3175191.pdf); [Louboutin & Meredith 2016](https://vbn.aau.dk/da/publications/using-general-purpose-compression-algorithms-for-music-analysis)
5. **Interval 3-gram entropy (IV3)**, parameter-free complexity. Predicted: mid-range for the tradition. Evidence: predicts perceived complexity (median r ≈ .65), not outcomes; weak for African rhythmic melodies. — [Eerola 2016](https://durham-repository.worktribe.com/OutputFile/1381394)
6. **Rhythm complexity (Shmulevich–Povel / Povel–Essens clock fit)** rather than LZ. Predicted: moderate. Evidence: r = .83 with ratings (in-sample). — [MMM 2003](https://www.mcg.uva.nl/mmm-2003/papers/mmm-16/mmm-16.html)
7. **Melodic repetitivity and conventionality** (FANTASTIC: m-type entropy, Yule's K, corpus-relative typicality). Predicted: high repetitivity, typical motives. Evidence: moderate for recognisability (β ≈ .12, R² ≈ .1). — [Van Balen et al. 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf)
8. **Global contour typicality + local gesture distinctiveness** (density of common step-contour global direction; uncommon interval-gradient between turning points). Predicted: typical arch/descending global shape with one distinctive leap. Evidence: moderate for earworms (62.5% accuracy). — [Jakubowski et al. 2017](https://durham-repository.worktribe.com/OutputFile/1371487); [Tierney et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)
9. **Stress–beat alignment rate** (lyric syllable stress vs metrical weight, at tactus and bar levels; language-calibrated). Predicted: English ≤ ~1–3% mismatches; other languages per their norms. Evidence: strong as a norm and listener preference, none vs longevity. — [Lee et al. 2017](https://eprints-gro.gold.ac.uk/20574/1/LeeBrownMullensiefen_MLE_MusicPerception_2017.pdf); [Palmer & Kelly 1992](https://www.examenapium.it/cs/biblio/Palmer1992.pdf)
10. **Skeleton stability index**: share of metrically strong positions carrying tonic/dominant or chord tones and approached by step; ratio of weak-beat ornament to strong-beat structure. Predicted: high, so the tune survives variation. Evidence: moderate for oral-transmission conservation (r = .71 metrical hierarchy vs substitution in one preprint; English/Japanese replication). — [Savage et al. 2022](https://researchportalplus.anu.edu.au/en/publications/sequence-alignment-of-folk-song-melodies-reveals-cross-cultural-r/); [McBride & Fitch 2026](https://arxiv.org/abs/2607.12673) (TheSession-based; do not reuse its data)
11. **Layer-coincidence ("peaking together") index**: per note, z-score metrical weight, duration, local pitch-height peak and harmonic tension (spiral-array tensile strain or TPS distance); measure co-direction of slopes in ~3 s windows (Farbood) and conjunction at cadences (long note + tonic + V–I + strong beat) and at the climax (highest note on strong beat). Predicted: high coincidence at cadences and climax, clear co-directional tension arcs. Evidence: indirect (parallel changes sharpen tension; cadence conjunction is the norm in POP909); untested vs outcomes. — [Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf); [Dai et al. 2020](https://arxiv.org/abs/2010.07518); [Herremans & Chew 2016](https://core.ac.uk/download/77040497.pdf)
12. **Repetition-form profile**: fraction of melody covered by repeated phrases, number of distinct phrases, share of returns that are partial (prefix/suffix) vs exact, chosen by minimum description length. Predicted: high coverage (~50–90%), 2–3 distinct phrases, varied returns. Evidence: corpus norm; outcome link mixed (lyrics yes, audio within Top 40 no). — [Dai et al. 2020](https://arxiv.org/abs/2010.07518); [Czedik-Eysenberg et al. 2023](https://homepage.univie.ac.at/christoph.reuter/unterwegs/ICMPC2023_Czedik-Eysenberg_Roos_Weber_Klooss_Cui_Reuter_Oehler.pdf)
13. **Scaling exponents as bands**: onset-rhythm spectral β (multitaper, 0.01–1 Hz; expect ~0.5–1), pitch-sequence β (expect ~1.2–1.9; listener optimum ~1.4–1.6, lower for Chinese material), DFA as a check; Zipf rank-frequency slopes. Predicted: inside the band; not a ranker. Evidence: weak for preference (artificial stimuli), none for popularity. — [Levitin et al. 2012](https://www.logosfoundation.org/kursus/PNAS-2012-Levitin-3716-201.pdf); [Beauvois 2007](https://researchgate.net/profile/Michael-Beauvois/publication/240759806_Quantifying_Aesthetic_Preference_And_Perceived_Complexity_For_Fractal_Melodies/links/5a5a48d6aca2727d60860cfa/Quantifying-Aesthetic-Preference-And-Perceived-Complexity-For-Fractal-Melodies.pdf)

### Inferences
- Measures 1, 2, 5 and 7 must be computed *relative to a corpus of the song's own tradition* to respect "every culture weighed equally"; the only well-documented open non-Western symbolic corpora touched here are Essen (incl. Chinese), Japanese folk anthologies, POP909 (Chinese pop) and the Dutch Meertens/Liederenbank collections (check licences).
- Effect sizes are modest everywhere (R² ≈ .07–.42 in lab or recognition tasks; ~62% earworm classification). No single measure will separate great from good, so a composite, validated on matched survivor vs non-survivor sets, is the realistic path.

### Gaps
- No study validates a composite notes-only score against covers or longevity; licences of non-Western corpora were not checked in this pass.
