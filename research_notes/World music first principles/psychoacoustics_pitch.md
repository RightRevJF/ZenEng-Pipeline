# Psychoacoustics, auditory physiology and the voice: a derivation of home pitch, pitch concentration, range, accent and early arrival

**Scope.** This is a derivation pass. Values come from models of hearing and the voice. Corpus or project figures appear only as checks, and are marked as such. It builds on the earlier passes (`reports/world_music/SUMMARY.md`, `2_melody_pitch_psychoacoustics.md`) and repeats none of their findings except where a check needs them.

**Labels.**
- **MEASURED**: a study reports data.
- **THEORY ONLY**: a published model states it.
- **OUR INFERENCE**: our derivation or computation; no source states it.

**How the sources were read.** Unless a line says otherwise, every paper here was read through a summarising web-fetch tool, so every figure taken from one carries **[summary]** and should be checked against the original before it is hard-coded. No TheSession.org data and no figure from the withdrawn studies is used. The one McBride et al. 2024b figure the brief quotes (Dutch vocal whole-song range of about 12.5 semitones) is TheSession-flagged in the earlier pass, so it appears below only as the brief's own check value.

**Code.** Everything is in `/home/claude/fp_sims/psychoacoustics/`, outside the repository. To rerun, from any directory other than that folder:
- `python3 -I /home/claude/fp_sims/psychoacoustics/q4_hierarchy.py --quick` takes about 3 minutes. Drop `--quick` for more Monte Carlo draws. It writes the hierarchy, the tonic check and the trade-off curves.
- `python3 -I /home/claude/fp_sims/psychoacoustics/q4_operating.py` takes about 5 minutes. It writes the share at each window length.
- `python3 -I /home/claude/fp_sims/psychoacoustics/q1_q2_metre.py` takes about 2 minutes. It writes the slot weights and the clock simulation.

The saved outputs are `q4_quick_output.txt`, `q4_operating_output.txt` and `q1_q2_output.txt`. The random seeds are fixed (20261128, 749), so reruns match to within Monte Carlo error (about ±0.01 on the shares).

---

## 1. Why some pitches feel like home: the tonal hierarchy derived from harmonicity

### Takeaway
A harmonic-template model with no song data gives the probe-tone hierarchy almost exactly: r = 0.98 for major and 0.97 for minor when it is checked against Krumhansl-Kessler. In major, the tonic gets 0.87 of the model's maximum salience, the fifth 0.63 and the third 0.40. Given a bare scale with no tonic, the model picks the pair "degree 1 of major or degree 6 (the relative minor)" as home for both the pentatonic and the diatonic collection. Parncutt's root-support template, applied to the bare diatonic set, instead picks the **fifth** (G in C major). This is the first sign of the result in section 2: the fifth carries the key in major.

### Cited Findings
- **THEORY ONLY [summary].** Milne, Laney & Sharp 2015 model each tone as a harmonic complex of 12 harmonics, harmonic n weighted 1/n^ρ, mapped to cents mod 1200 and smoothed by a Gaussian of SD σ cents. Fit is the cosine similarity between the probe tone's spectral pitch class vector and the tonic triad's. In the best model ("c"), the root and a minor third weigh 1 and the other triad tones weigh ω, with **ρ = 0.67, σ = 5.95, ω = 0.50**. Its cross-validated r(22) is .96 against Krumhansl-Kessler, and its uncross-validated r is .98 for major and .97 for minor ([Milne, Laney & Sharp 2015, CORE PDF](https://core.ac.uk/download/82979997.pdf)).
- **THEORY ONLY [summary].** In the same paper's "scalic tonality" analysis, the Ionian tonic (C major) and the Aeolian tonic (A minor) fit the diatonic scale better than any other triad, and in harmonic minor the minor tonic triad fits best ([same](https://core.ac.uk/download/82979997.pdf)).
- **THEORY ONLY [summary].** Parncutt's root-support weights are **P1/P8 = 10, P5 = 5, M3 = 3, m7 = 2, M2/M9 = 1, m3 = 0**. Parncutt argues that "the tonic in major-minor music is primarily a triad rather than a single tone." He explains why degree 5 is more common than degree 1 in major melodies by "the strong root-supporting function of the P5 interval," and he says the prevalence-stability gap is larger in major because "the root of the major triad is clearer" ([Parncutt 2011, Graz PDF](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Pdfs/Pa11_tonic.pdf)).
- **THEORY ONLY (earlier pass).** Gill & Purves rank about 455,000 pentatonic and 45 million heptatonic candidate scales by harmonic-series similarity. Their top pentatonic is the minor pentatonic ([Gill & Purves 2009, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779864)).
- **MEASURED (earlier pass).** Harrison & Pearce's composite consonance model (interference, harmonicity, familiarity) reaches r = .88 on Bowling's chord ratings ([Harrison & Pearce 2020](https://core.ac.uk/download/228298307.pdf)). Plomp-Levelt roughness and Sethares' dissonance curves are about notes sounding together. In a solo melody they act only through the fusion of successive tones, which the spectral model above already carries. They were not reopened this pass.

### Inferences
- **OUR INFERENCE (computation, `q4_hierarchy.py` part 1).** We reimplemented Milne's model c with its published parameters. It reproduces the paper's fit: r = 0.981 with Krumhansl-Kessler major and 0.969 with minor. The derived C-major salience profile is:

  | C | C# | D | Eb | E | F | F# | G | Ab | A | Bb | B |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 0.870 | 0.007 | 0.209 | 0.027 | 0.402 | 0.285 | 0.031 | 0.625 | 0.053 | 0.166 | 0.147 | 0.147 |

  The derived C-minor profile has C 0.728, Eb 0.633 and G 0.554. These profiles are the "home" ordering: in major, 1 > 5 > 3 > 4 > 2 > 6 > 7; in minor, 1 > 3 > 5.
- **OUR INFERENCE (part 2).** We fitted candidate tonic triads to the bare scale vector, with no tonic assumed. The ranking depends on the triad weights:

  | Collection | Model a weights (equal triad weights) | Model c weights |
  |---|---|---|
  | Pentatonic | C = Am, 0.846 each | Am 0.849 > C 0.781 |
  | Diatonic | C = Am, 0.825 each | Am 0.814 > Em 0.783 > C 0.767 |
  | Harmonic minor | Am 0.829, first | Am 0.804, first |

  So harmonicity alone narrows "home" in a pentatonic or diatonic collection to the relative major/minor pair. It does not choose between the two. The choice has to be made by how the melody distributes its time (section 2) and by position.
- **OUR INFERENCE (part 2, Parncutt template on the bare set).**

  | Collection | Root-support totals |
  |---|---|
  | Pentatonic C D E G A | C 19 > D 18 > A 17 > G 16 |
  | Diatonic | **G 21** > C 19 = F 19 > D 18 |
  | Harmonic minor | E 20 > D 18 = F 18 > A 16 |

  The virtual-pitch root of the diatonic collection is its dominant. Parncutt's template therefore predicts that a melody spread evenly over a major scale already "points at" the fifth, which then has to be heard as the fifth of the tonic. That is the mechanism by which the fifth can be the commonest pitch without becoming home.
- **OUR INFERENCE.** A pentatonic set has exactly two rotations with a complete tonic triad: the major mode (C E G) and the minor mode (A C E). On the triad account of the tonic, only those two can be stable homes. The other three rotations (on D, E and G) can only centre on a dyad or on a single tone. That predicts that pentatonic tunes ending on degrees 2, 3 or 5 of the collection should be rarer than tunes ending on 1 or 6.

### Gaps
- Huron 2001, "Tone and voice," was found only as a record ([Sciencegate](https://www.sciencegate.app/document/10.1525/mp.2001.19.1.1)) and was not read. Its derivations of voice-leading rules are cited from title and abstract-level knowledge only and are not used for any value.
- Terhardt's original virtual-pitch papers and Parncutt's 1989 book were not opened. Parncutt's weights come through his 2011 paper.
- Milne's 2016 microtonal and inharmonic tests and Milne & Holland were not read. The model is tested here only on harmonic spectra.

---

## 2. How much a melody should lean on one pitch, and on which (Q4: concentration)

### Takeaway
Treat the listener as an ideal Bayesian who knows the 24 harmonic-template keys from section 1. Ask for the **most varied** (maximum-entropy) pitch distribution that still lets this listener name the intended key with 90% probability within the notes heard in the span of key memory, about 15 to 20 s. That distribution puts **0.25 to 0.31** of a heptatonic tune on its commonest pitch class, and **0.29 to 0.34** of a major-pentatonic tune.
- In **major**, the commonest pitch is the **fifth**, not the tonic, with the tonic second.
- In **minor**, it is the **tonic**.

To name the key within **one phrase** (about 10 notes) from the pitch distribution alone, the share must rise to **0.38 to 0.45**, which is the engine's 0.39 to 0.42. So the engine's waltzes are concentrated as if every phrase had to establish the key on its own, by pitch counts alone.

### Cited Findings
- **MEASURED (earlier pass, full text).** Tonal hierarchies track how long each tone sounds: profile ratings correlate .82 with tone duration in both Indian and Western listeners hearing rags. "The distribution of tones in music is a psychologically effective means of conveying the tonal hierarchy" ([Castellano, Bharucha & Krumhansl 1984](https://core.ac.uk/download/191890562.pdf)). This is the link that lets a salience profile serve as the listener's likelihood template.
- **MEASURED [summary].** Memory of a prior tonal centre after a modulation lasts **about 15 to 20 s**, with no clear evidence beyond 20 s. In Experiment 1 the original key was still recalled at 13.5 s and had weakened by 21 s. Earlier work found the original key held for "over 10 seconds" (Woolhouse et al. 2016). In Cook 1987, listeners preferred the tonally closed version only in the shortest excerpt, about 30 s long ([Farbood 2016, Music Perception, author PDF](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_MP_2016_Memory_after_Modulation.pdf)).
- **MEASURED (earlier pass, via Parncutt).** In Aarden's Western folk data, "5ˆ is more prevalent than 1ˆ in the major key, and the two scale degrees are about equally prevalent in the minor" ([Parncutt 2011](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Pdfs/Pa11_tonic.pdf)). This is used **only as a check** on the derivation below.
- **THEORY ONLY [summary].** Loudness is generally assumed to integrate over **50 to 150 ms** (Scharf 1978). Near threshold, a 5-ms and a 200-ms tone of equal loudness differ by 7 to 16 dB ([Buus, Florentine & Poulsen 1999, JASA, CORE PDF](https://core.ac.uk/download/13742834.pdf)).
- **Project checks only** ([fixlist_v54](/home/claude/wm_context/fixlist_v54.md)):
  - engine 3/4 commonest pitch 0.424 and 0.390;
  - Essen triple arm 0.287 and 0.280;
  - 538 lead-sheet waltzes 0.167 / 0.225 / 0.313 at the 10th / 50th / 90th percentiles;
  - form B 0.269;
  - engine 3/4 density 2.09 notes a bar.

### Inferences
- **OUR INFERENCE (the objective).** Let `s_k(i)` be the section 1 salience of pitch class i under key k (24 keys, tonic-triad contexts). The listener's template is `q_k(i) ∝ s_k(i)^γ`. γ = 1 is the "ratings track time-on-tone" link above; γ = 0.5 and γ = 2 were run as sensitivity checks. The melody chooses shares `p` over its scale's pitch classes to maximise per-note information `H(p)`, subject to every rival key losing on average:
  `Σ_i p_i [ln q_T(i) − ln q_k(i)] ≥ c` for every rival k ≠ T.
  The exact solution is a Gibbs distribution, `p_i ∝ exp( Σ_k λ_k [ln q_T(i) − ln q_k(i)] )`. When one rival binds, this becomes `p_i ∝ (q_T(i)/q_R(i))^λ`: **each pitch's time is a tempered likelihood ratio against the nearest rival key.**
- **OUR INFERENCE (which rival binds).** For a major tune the binding rival is almost always the **relative minor**. The pitch that best separates C major from A minor is **G**: salience 0.625 under C major, against a low value as the seventh of A minor. C is high under both keys, and E is the third of one and the fifth of the other. So the optimum leans hardest on G. For a minor tune the binding rival is the relative major. Here the best separator is the tonic **A**, because E is the fifth of A minor and the third of C major and so separates nothing. This derives Aarden's asymmetry from harmonicity plus discrimination: **5 over 1 in major, 1 first in minor.** It matches the check for major. For minor it predicts the tonic clearly ahead (A 0.29 against E 0.16 at N = 20), where Aarden reports the two as "about equal." That part is a partial mismatch to test.
- **OUR INFERENCE (the operating point).** The constraint c is set by asking for P(correct key) ≥ 0.9 after N notes, by Monte Carlo over 24 keys with a flat prior. N is the number of notes in the key-memory span: `N = r · τ`, with τ ≈ 15 to 20 s (Farbood). The engine sings 2.09 notes a bar. With a waltz quarter of 0.33 to 0.5 s that is 1.4 to 2.1 notes a second, so **N ≈ 20 to 40**. Results at γ = 1 (`q4_operating_output.txt`):

  | Scale | N = 10 (one phrase) | N = 20 | N = 30 | N = 40 | Commonest at N ≥ 20 |
  |---|---|---|---|---|---|
  | Major pentatonic | 0.387 (degree 1) | 0.341 | 0.328 | 0.320 | **5th** (the tonic close behind, 0.28 to 0.33) |
  | Minor pentatonic | 0.380 | 0.289 | 0.254 | 0.232 | tonic |
  | Major (Ionian) | 0.412 | 0.309 | 0.278 | 0.263 | **5th** (the tonic second, 0.18 to 0.21) |
  | Natural minor | 0.444 | 0.294 | 0.255 | 0.222 | tonic (the fifth second) |
  | Harmonic minor | 0.436 | 0.311 | 0.239 | 0.143* | tonic |

  \*At N = 40 the leading tone G# (spelled Ab in the code) alone identifies harmonic minor, so a uniform spread suffices.

  **Sensitivity.** With γ = 0.5 every value moves by 0.03 or less, except harmonic minor at N = 40 (0.217 against 0.143). With γ = 2, heptatonic major rises by 0.04 to 0.06, major pentatonic by 0.01 to 0.03, and minor falls by 0.02 to 0.09. In every run the commonest pitch is the fifth in major (heptatonic and pentatonic, N ≥ 20) and the tonic in minor.
- **OUR INFERENCE (what the numbers mean for 749.226 and 749.255).**
  - The derived band for a whole tune at song density is **about 0.25 to 0.31 by pitch class** (heptatonic), with a central value near 0.27 at N = 30. The Essen arm's 0.28 to 0.29 falls inside it; that is a check, not a source.
  - The engine's 0.39 to 0.42 equals the N = 10 solution, the concentration needed to fix the key **within a single phrase from pitch counts alone**.
  - Our listener ignores order, finals, downbeats and intervals, all of which real listeners use. So the derived band is, if anything, an upper estimate of what is needed, and the engine's excess is real.
  - In information terms the excess costs about **0.5 bits a note**: H falls from 2.61 bits at N = 30 to 2.09 bits at N = 10 in major. Hearing gains nothing for that loss once the key is held in memory.
- **OUR INFERENCE (counting by time, not notes).** Two weights act on each note. First, loudness and pitch salience integrate over roughly 50 to 150 ms. Second, ratings follow time-on-tone (r = .82). So a note's evidence weight should be `w(d) = min(1, d/τ_int)` with τ_int ≈ 0.1 to 0.15 s, multiplied by time-on-tone above that. The quantity to cap is the **duration-weighted share**. Short split notes (749.247) should count for less than full notes.
- **OUR INFERENCE (pitch class against octave-specific pitch).** The derivation gives shares by **pitch class**. If the commonest pitch class appears in two octaves (the fifth below and above in a plagal ambitus, or the tonic below and above in an authentic one), the octave-specific share is the pitch-class share times the fraction f in the main octave. With f between 0.6 and 0.8, a pitch-class share of 0.27 to 0.31 gives **about 0.17 to 0.25 octave-specific**. The lead-sheet waltz median of 0.225 is a check that falls inside. The engine must say which count each mark uses.
- **OUR INFERENCE (chant).** Chant and recitation sit high because their reciting tone is chosen by text delivery, not by key discrimination. The objective above has no term for that. Chant's concentration therefore falls outside this derivation, and the engine should not inherit it for metred song.

### Gaps
- No experiment measures how many notes listeners need to name a key as a function of the commonest-pitch share. The 0.9 criterion and the i.i.d. listener are assumptions.
- The 15 to 20 s key-memory span is measured **after a modulation** (Farbood), not for building a key from scratch.
- The positional carriers (finals, downbeats) were not modelled quantitatively. They would lower the required share by an amount that is not computed here.
- Pitch-memory decay for single tones (Deutsch) was not read this pass.

---

## 3. How wide the range should be, and why a whole tune exceeds a phrase (Q4: range)

### Takeaway
Three bounds come from hearing, the voice and the scale's own geometry:
1. **Streaming** constrains steps, not range. Steps of up to about 3 semitones stay one stream at any rate. Larger leaps should fall only on slower notes.
2. **The voice** bounds the whole tune. Occasional singers have a total range of 18.5 ± 4.6 semitones. A tune that 90% of them can sing, in a key of their own choosing, spans at most **about 12.7 semitones**, or less if a comfort margin is kept at each end.
3. **The scale's geometry** sets a floor. The smallest span that holds all seven diatonic pitch classes is **10 semitones**, and all five pentatonic ones **9**. Distinct pitches rise as **⌊7R/12⌋ + 1** for a diatonic span of R semitones.

The engine's whole tune spans 9 semitones, so it **cannot** contain all seven diatonic degrees. Its 6 pitches follow arithmetically from its range. One phrase can span 9 semitones; a whole tune needs 10 to 13.

### Cited Findings
- **MEASURED and THEORY ONLY [summary].** The limit for integrated (one-stream) listening "depends mainly on the frequency separation between the alternating tones (less than 3-4 semitones)." Elsewhere the same paper puts the required separation for segregation at "about 3 semitones (1 ERB)." "Larger frequency separations require a slower presentation rate to maintain a serially integrated perception." The coherence limit is stated as "about 0.15 semitones per millisecond"; that statement's exact meaning was unclear in the summary, and it is not used numerically here ([Brochard et al. 2000, JEP:HPP, McGill PDF](https://www.mcgill.ca/mpcl/files/mpcl/brochard_2000_jephpp.pdf)).
- **MEASURED [summary].** At onset intervals of 90, 140 and 190 ms, a 20-semitone separation lies in van Noorden's "inevitable fission" region and a 1-semitone separation in "inevitable coherence" ([ten Hoopen, van Meurs & Akerboom 1982, P&P](https://link.springer.com/content/pdf/10.3758/BF03202531.pdf)).
- **MEASURED [summary].** Fifty occasional singers with no formal training had a mean vocal range of **18.52 semitones (SD 4.56)**, about an octave and a half. The paper reports no comfortable range. 28% were classed as poor-pitch singers ([Berkowska & Dalla Bella 2013, Frontiers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3799299)).
- **THEORY ONLY (method) [summary].** A cross-lab singing protocol sets imitation targets to "span the range of a fifth, with the mean centered around the comfort pitch," so that singers "will not be hampered by register limitations" ([Demorest et al. 2015, Music Perception](https://www.acsu.buffalo.edu/~pqp/pdfs/Demorest_etal_2015_MP.pdf)).
- **MEASURED (earlier pass).** Essen phrases average a range of 8.9 semitones (SD 3.7), with 9.5 notes a phrase ([Tierney, Russo & Patel 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)).
- **MEASURED (earlier pass).** Skips come more often low in a melody's range, and most strongly in vocal music (Ammirante & Russo 2015, via [Harrison, ch. 13](https://pmcharrison.github.io/intro-to-music-and-science/music-across-the-world.html)).
- **Project checks only:**
  - engine 3/4 tune range 9 with 6 pitches;
  - lead-sheet waltzes' 10th percentile 12 semitones and 8 pitches;
  - first package range 14 with 8 pitches;
  - form B range 17 with 11 pitches ([fixlist 749.227 and the package readings](/home/claude/wm_context/fixlist_v54.md)).

### Inferences
- **OUR INFERENCE (streaming at song tempos).** Below the fission boundary of about 3 semitones a sequence is always heard as one stream. At song note rates (onset intervals of 250 to 600 ms), large leaps are not forced into two streams. Streaming therefore puts no ceiling on a tune's range. It constrains steps between **fast** notes. Where the onset interval is under about 200 ms (6/8 eighths at a dotted quarter of 0.6 s or less, or sixteenth-note runs), steps should stay at or under 3 semitones. Leaps over about 4 semitones belong on notes of 250 ms or more. This is the step-size form of Huron's pitch-proximity principle, here derived from the boundary rather than quoted.
- **OUR INFERENCE (vocal ceiling).** Every singer can choose the key, so a tune fits a singer if its range is at most that singer's range minus a comfort margin m at each end. Treating the measured range as roughly normal, the tune range that fraction F of occasional singers can manage is `R_max(F) = 18.52 − z_F · 4.56 − 2m` semitones:

  | Fraction of singers F | m = 0 | m = 1 semitone |
  |---|---|---|
  | 0.90 | **12.7** | 10.7 |
  | 0.75 | 15.4 | 13.4 |
  | 0.50 | 18.5 | 16.5 |

  For everyday singing (F = 0.9, m between 0 and 1), the ceiling is **11 to 13 semitones**. The Dutch vocal whole-song mean of about 12.5 (the brief's check value, TheSession-flagged in the earlier pass) and the waltz 10th percentile of 12 sit at this ceiling. Wider tunes (the waltz median of 14, form B's 17) assume trained or self-selected singers.
- **OUR INFERENCE (scale-geometry floor).** For a scale whose largest step is g semitones, the smallest span that contains every pitch class is `12 − g`. That is 10 for the diatonic scale (g = 2) and 9 for the pentatonic (g = 3). Within a diatonic span of R semitones the most distinct pitches available is about `⌊7R/12⌋ + 1`:

  | Range R | Most pitches | Check against the project |
  |---|---|---|
  | 9 | 6 | engine: range 9, 6 pitches |
  | 12 | 8 | waltz 10th percentile: 12 and 8 |
  | 14 | 9 | first package: range 14, 8 pitches, so one pitch unused |
  | 17 | 10 or 11 | form B: 17 and 11 |

  So the project's **range and pitch-count marks are one constraint, not two**.
- **OUR INFERENCE (why the whole tune is wider than a phrase).** One phrase lasts about one breath (~5 s, ~9.5 notes). It has room only for a contour around a local centre, and 9 semitones is exactly the span that holds a full pentatonic set or six diatonic degrees. Section 2's optimal distribution gives every degree of the scale a non-zero share. The phrase-final tonic sits low (arch and descent), and the low-skip bias puts leaps low. Together these force the **union** of phrases to reach at least the 10 to 12 semitones that hold every degree with the tonic or fifth at both registral boundaries. The vocal ceiling caps that union at about 12.7. A tune of 10 to 13 semitones made of phrases of about 9 needs phrase centres 1 to 4 semitones apart. That is form B's mechanism (moving section centres), derived rather than fitted.

### Gaps
- No measured **comfortable tessitura** for untrained singers was found. The margin m is assumed.
- Register-break (passaggio) locations and the rise of effort with pitch were not obtained. The phonation-threshold-pressure document opened ([Titze, NCVS](https://vocology.utah.edu/_resources/documents/phonation_threshold_pressure_titze.pdf)) gives no equation for pressure against fundamental frequency in its text. Sundberg's subglottal-pressure work was not read.
- Van Noorden's 1975 boundary values at song-rate onset intervals (over 250 ms) were not obtained numerically.

---

## 4. Accent and duration in 3/4 and 6/8 (Q1)

### Takeaway
Hearing fixes the **order** and the **direction**, not the size:
- **3/4.** Beat 1 is above beats 2 and 3, which tie metrically. Beat 3 is lifted above beat 2 as a lead-in because lengthening and accent group the bar anacrustically.
- **6/8.** The slots rank 1 > 4 ≫ {2, 3, 5, 6}, with 3 and 6 as lead-ins and 2 and 5 the weakest.
- **Tempo.** Beat 1's advantage grows as tempo rises. In 6/8, slot 4 approaches slot 1 as tempo falls.

The size depends on the pulse-salience curve's peak, which the sources give inconsistently. With a peak at 0.6 s and a 3/4 quarter of 0.4 s, the beat-1 share of stresses comes out 0.42 to 0.52. The borrowed K3 line of 0.45 falls in that range (a check only).

### Cited Findings
- **MEASURED [summary].** "A louder sound tends to mark the beginning of a group" and "a lengthened sound or interval between sounds tends to mark the end of a group" (Bolton 1894; Woodrow 1909). For loud-soft sequences, English listeners grouped loud-first 68% of the time and Japanese listeners 91%. For duration-varied sequences, English listeners grouped short-long 89% of the time, while Japanese listeners showed no group preference (p = 0.39), and 45% of them individually preferred long-short. The authors conclude that the duration principle is **not universal** while the amplitude principle is ([Iversen, Patel & Ohgushi 2008, JASA, author PDF](https://sccn.ucsd.edu/~jiversen/pdfs/iversen_etal_perception_2008.pdf)).
- **THEORY ONLY [summary; equation garbled in extraction].** Parncutt's 1994 pulse-salience model is a Gaussian in log period: `PS = k·exp(−0.5·((log P − log M)/log S)²)`. One 2019 paper gives "M = 2 s and S = 1.65," set "by trial and error." The same paper cites earlier work that "pulses closer to about 100 events per minute or 600 ms tend to be more salient" ([Frontiers in Psychology 2019, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6449458)). Listeners "tend to prefer tempi near a 'resonance' of ∼120 beats per minute" ([ISMIR 2004 paper](https://archives.ismir.net/ismir2004/paper/000197.pdf)). **These two peak values conflict**, so both were run.
- **MEASURED [summary].** Pauses "create primary accents on tones preceding pauses and secondary accents on tones following pauses (cf. Povel & Essens, 1985)" ([Pfordresher 2003, Music Perception](https://www.acsu.buffalo.edu/~pqp/pdfs/Pfordresher2003MP.pdf)).
- **MEASURED (earlier pass).** Phrase-final notes are long, with a relative duration of 1.58 against 0.93 in Essen ([Tierney et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665)). Beat 3 behaves as a lead-in in several triple traditions ([SUMMARY finding 2](/home/claude/zeneng-pipeline/reports/world_music/SUMMARY.md)). In 6/8 the second and fifth eighths are the weakest (small samples; SUMMARY finding 5). **These are checks only.**

### Inferences
- **OUR INFERENCE (equation and computation, `q1_q2_metre.py`).** A slot's metrical weight is the sum of the salience of every pulse level it lies on: `w_j = Σ_{levels L ∋ j} s(P_L)`, with `s(P) = exp(−½ (ln(P/M)/ln S)²)`.
  - In 3/4 the levels are the eighth, the quarter and the bar. So `w1/w2 = 1 + s(3b)/(s(b) + s(b/2))` for a quarter of b seconds, and `w2 = w3`.
  - In 6/8 the levels are the eighth, the dotted quarter D and the bar 2D. So slot 1 > slot 4 > the four other slots, which tie.
  - Stress placement is taken as `P(beat j) ∝ w_j^κ`.

  Results in 3/4 with M = 0.6 s and S = 1.65:

  | Quarter (s) | w1/w2 | Beat-1 share, κ = 1 | κ = 2 | κ = 4 |
  |---|---|---|---|---|
  | 0.30 | 2.78 | 0.58 | 0.79 | 0.97 |
  | 0.40 | 1.47 | 0.42 | 0.52 | 0.70 |
  | 0.50 | 1.16 | 0.37 | 0.40 | 0.48 |
  | 0.60 | 1.07 | 0.35 | 0.36 | 0.39 |

  With M = 2 s, beat 1 takes 0.75 to 0.995 of stresses at every tempo tested (κ = 1). In 6/8 with M = 0.6, the slot-4 to slot-1 weight ratio is 0.55 at a dotted quarter of 0.45 s, 0.86 at 0.75 s and 0.97 at 1.10 s. In 6/8 with M = 2 s, slot 1 dominates throughout.
- **OUR INFERENCE (what is robust).** Under both parameter sets:
  1. Beat 1 is never below beats 2 and 3.
  2. **The beat-1 preference rises with tempo**, because a faster bar brings the bar period toward the salience peak while the beat moves away from it.
  3. In 6/8, slot 4 gains on slot 1 as tempo falls. Slow 6/8 is heard as two bars of 3/8; fast 6/8 is "one in a bar."

  The size (κ and M) is not fixed by hearing alone. A rule should take the beat-1 weight as a **function of tempo**. This agrees with the earlier pass's "the first-beat rule should depend on tempo" (SUMMARY finding 4), now derived.
- **OUR INFERENCE (breaking the ties with the grouping laws).** Loudness marks a group's start; that half of the law is universal. Lengthening marks a group's end, which holds for English listeners but is not universal. The lyrics here are English, so:
  - the **stressed syllable** belongs on beat 1, as a loudness accent opening the metrical group;
  - **long notes** belong at group ends;
  - a long note on beat 1 (half note or dotted half) therefore closes a group that began on beat 3 or on beat 2 of the bar before. The bar is heard anacrustically, as **(2) 3 | 1**.

  This lifts beat 3 above beat 2, ranking the 3/4 beats 1 > 3 > 2. In 6/8 it lifts slots 3 and 6 (leading into 4 and 1) above 2 and 5, ranking the slots 1 > 4 > {3, 6} > {2, 5}. Both rankings match the earlier pass's measured checks. They also predict that **notes starting on beat 1 are, on average, the longest in an English-texted 3/4 tune and notes on beat 3 the shortest**. For German, Italian or French text the duration half of the law may not carry over, because it isn't universal.

### Gaps
- Parncutt 1994's own parameter values were not read in the original; the 2 s and 0.6 s values conflict.
- Palmer & Krumhansl's measured metrical-hierarchy ratings for 3/4 and 6/8 were not opened, and would be the natural perceptual check on w_j.
- The κ linking weight to placement is a free parameter.

---

## 5. Early arrival: is it heard "on" the next beat, and how often can a tune afford it? (Q2)

### Takeaway
At song tempos an early arrival by one notated division is **perceptually early, never "on" the beat**. One eighth before the beat is at least 150 ms, about ten times the measured width of the beat's perceptual window (P-centre spread of 14 to 28 ms). So an early note must be scored at its moved position, as 749.253's fix requires.

In a clock-induction model, each 0.1 of strong beats arriving early costs the melody-carried metre roughly 5 to 15% of its clarity, relative to the same tune with no early arrivals, at rates up to 0.2. The loss accelerates beyond that. This gives a derived ceiling of **about 0.1 to 0.15 of strong beats** where the melody alone must carry the metre (unaccompanied or sparsely accompanied 3/4 and 6/8). Where a steady accompaniment supplies the clock, much higher rates are tolerable.

### Cited Findings
- **MEASURED [summary].** P-centres move later with slow attack, long duration and (for musical sounds) low frequency. The grand mean of P-centre variability was **20.37 ms for artificial and 14.04 ms for musical sounds**. A slow-attack, long, low sound had a mean P-centre of 34.46 ms (SD 28.05), against 6.85 ms (SD 16.82) for a fast, short one. The "beat bin" is "the perceived temporal width of a beat"; onsets inside it count as the same beat. In speech, the cues to P-centre location "appear to be complex and context sensitive," with initial-consonant duration a proposed cue (Marcus 1981; Scott 1998) ([Danielsen et al. 2019, JEP:HPP, JYX PDF](https://jyx.jyu.fi/bitstream/handle/123456789/63979/where%20is%20the%20beataccepted.pdf?sequence=1)).
- **MEASURED (title and record only).** Rhythm reproduction is drawn to integer-ratio categories across cultures ([Jacoby & McDermott 2017, PubMed record](https://pubmed.ncbi.nlm.nih.gov/28065607/)).
- **MEASURED [summary].** With an isochronous metrical tone added, 3:1 patterns were reproduced much more accurately than without it (mean ratio 2.86 against 2.70), while 2:1 patterns were similar under both conditions ([Essens & Povel 1985, P&P 37](https://link.springer.com/content/pdf/10.3758/BF03207132.pdf)).
- **THEORY ONLY (from the standard secondary account; the original was not read this pass).** In the Povel & Essens 1985 clock model, accents fall on isolated tones, on the second tone of a two-tone cluster, and on the first and last tones of longer clusters. A clock's counterevidence is 4 for each tick on silence and 1 for each tick on an unaccented tone ([Povel & Essens 1985, Music Perception 2: 411-440, Scilit record](https://scilit.com/publications/93815bc16bc97c91037068f3b4cedd40)). Pfordresher's summary that tones before and after pauses are accented agrees with these rules ([Pfordresher 2003](https://www.acsu.buffalo.edu/~pqp/pdfs/Pfordresher2003MP.pdf)).
- **MEASURED (earlier pass; a check only).** Early arrivals run from almost none in 1800s song to a third or a half of strong beats in rock, and they are common in English song and rare in German, Italian and French ([SUMMARY finding 3](/home/claude/zeneng-pipeline/reports/world_music/SUMMARY.md)).

### Inferences
- **OUR INFERENCE (perceptual position).** The shift Δ of a one-division early arrival is b/2 for an eighth in 3/4 and D/3 in 6/8. At every song tempo that is at least 150 ms (a quarter of 0.3 s or a dotted quarter of 0.45 s). The beat window's spread is about 14 to 28 ms and P-centre lags reach about 35 ms. Only shifts under about 40 ms can be heard as "on" the beat. Integer-ratio priors then file the shifted note under the eighth-subdivision category, so it is heard as a syncopation.
  - For the engine, an early-entry rhythm must be **scored where it sounds**, not where it would have been. This supports 749.253.
  - There is a converse point. A sung syllable's onset consonant precedes its P-centre (the vowel region), so a syllable notated on the beat is already "consonant-early." That is performance, not notation, and needs no rule.
- **OUR INFERENCE (computation, Povel-Essens clock).** We generated 8-bar phrases without any song table: each eighth slot sounds with probability proportional to its section 4 weight, scaled to 2.1, 3.0 or 3.9 notes a bar. Each strong-beat note was then moved one eighth earlier with probability e, leaving the strong slot silent (tied over). Each metre hypothesis (3/4, 6/8, 2/4 or 4/4, at every phase) was scored by mean counterevidence per tick at its beat level plus its bar level. The table gives the share of phrases whose best clock is the written metre at phase 0:

  | Metre | Notes a bar | e = 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
  |---|---|---|---|---|---|---|---|
  | 3/4 | 2.1 | 0.74 | 0.68 | 0.54 | 0.38 | 0.23 | 0.12 |
  | 3/4 | 3.0 | 0.44 | 0.28 | 0.14 | 0.07 | 0.03 | 0.01 |
  | 6/8 | 2.1 | 0.99 | 0.94 | 0.85 | 0.70 | 0.49 | 0.27 |
  | 6/8 | 3.0 | 0.65 | 0.60 | 0.55 | 0.43 | 0.29 | 0.14 |
  | 6/8 | 3.9 | 0.67 | 0.59 | 0.49 | 0.36 | 0.21 | 0.10 |

  A generator with a sharper downbeat (M = 2 s) gives 3/4 at 2.1 notes a bar 0.81, 0.69, 0.49, 0.31 and 6/8 0.67, 0.60, 0.57, 0.53 (in `q1_q2_output.txt`). The baselines depend on the generator. The **relative** loss does not:
  - at e = 0.1 the metre keeps 85 to 95% of its baseline clarity in the cases that start from a clear baseline (it keeps only 64% in 3/4 at 3.0 notes a bar, which starts unclear);
  - at e = 0.2 it keeps 60 to 86% (only 32% in 3/4 at 3.0 notes a bar);
  - from e = 0.3 the metre's win share falls below half its baseline in 3/4.

  Hence the derived ceiling for a melody-carried metre is **e ≈ 0.1 to 0.15**, with 0.2 the outer limit. This is consistent with 1800s song sitting near zero (a check). Rock's third to half is tolerable because the drum kit carries the clock and the melody need not.
- **OUR INFERENCE (3/4 against 6/8).** At low density, 6/8 tolerates early arrivals better than 3/4, because its second landmark (slot 4) still marks the bar when slot 1 is vacated. In 3/4 a vacated beat 1 leaves two equal beats, which a 2/4 or shifted-phase clock can explain. So the 3/4 early-entry share should be at or below the 6/8 share at like density.

### Gaps
- The clock model has no loudness, pitch or stress cues. Real listeners also use the lyric's stresses, harmony and accompaniment, so the absolute win shares are not predictions.
- The rhythm generator is deliberately table-free, which makes the baselines arbitrary; only the relative decline is used.
- No measured threshold for how much metric clarity loss is acceptable exists in the sources read. The "keep at least 85%" criterion is ours.

---

## 6. Derived equations, predicted values and falsification

### Takeaway
Q4 has a closed-form optimum: a tempered likelihood ratio against the nearest rival key, with its temperature set by notes per key-memory span. It predicts:
- a commonest pitch-class share of 0.25 to 0.31 (heptatonic) and 0.29 to 0.34 (major pentatonic);
- the fifth as the commonest pitch in major and the tonic in minor;
- a whole-tune range of 10 to 13 semitones over phrases of about 9.

Q1 and Q2 are reached in direction and order, with sizes bounded but tempo-dependent.

### Cited Findings
See sections 1 to 5. No new sources.

### Inferences

#### (a) Derived equations and predicted values (all OUR INFERENCE, built on the THEORY ONLY and MEASURED inputs cited above)

**Q4, the hierarchy.**
- Equation: `s_k(i) = cos( SPC(i), SPC(tonic triad of k) )`, using Milne's model c (12 harmonics, ρ = 0.67, σ = 5.95 cents, ω = 0.5).
- Assumptions: harmonic voices, and a tonic heard as a triad (Parncutt).
- Prediction: major 1 > 5 > 3 > 4 > 2 > 6 > 7; minor 1 > 3 > 5. A bare pentatonic or diatonic set is home on its relative major or minor pair. Parncutt's root support for the bare diatonic set points to its dominant.

**Q4, the share.**
- Equation: maximise `H(p)` subject to `Σ_i p_i ln(q_T(i)/q_k(i)) ≥ c` for every rival k. The solution is `p_i ∝ exp(Σ_k λ_k ln(q_T(i)/q_k(i)))`, which becomes `p_i ∝ (q_T(i)/q_R(i))^λ` when one rival R binds. Here `q_k ∝ s_k^γ`, and c is set by P(correct key) ≥ 0.9 after `N = r·τ` notes.
- Assumptions:
  - a listener that ignores note order and position;
  - a flat prior over 24 keys;
  - γ = 1 (ratings track time-on-tone);
  - τ = 15 to 20 s of key memory;
  - r = 1.4 to 2.1 notes a second, so N = 20 to 40.
- Prediction, by pitch class and duration-weighted: heptatonic major **0.26 to 0.31, on the fifth** (the tonic second at 0.18 to 0.21); minor **0.22 to 0.31, on the tonic**; major pentatonic **0.32 to 0.34, on the fifth** (the tonic close behind); minor pentatonic **0.23 to 0.29, on the tonic**. Fixing the key within one phrase (N = 10) needs 0.38 to 0.45.

**Q4, counting.**
- Equation: note weight `w(d) = min(1, d/0.1–0.15 s)`, multiplied by duration. Octave-specific share = pitch-class share × f, with f = 0.6 to 0.8.
- Assumptions: loudness integrates over 50 to 150 ms, and the hierarchy follows time-on-tone.
- Prediction: about 0.17 to 0.25 on the commonest octave-specific pitch when the range is at least 12.

**Q4, range ceiling.**
- Equation: `R_max(F) = 18.52 − z_F·4.56 − 2m`.
- Assumptions: occasional singers' range is roughly normal, every singer picks the key, and the comfort margin m is 0 to 1 semitone.
- Prediction: **11 to 13 semitones** for 90% of singers.

**Q4, range floor and pitch count.**
- Equation: smallest span holding every pitch class = `12 − g`, where g is the largest step. Distinct pitches ≈ `⌊7R/12⌋ + 1` for a diatonic span R.
- Assumption: the tune uses every scale degree, as the max-entropy optimum does.
- Prediction: 10 semitones (diatonic) or 9 (pentatonic) at the least. A range of 9 gives at most 6 pitches; 12 gives 8.

**Q4, phrase against tune.**
- Relation: tune range ≈ phrase range (about 9) plus the spread of phrase centres.
- Assumption: one phrase is one breath.
- Prediction: phrase centres 1 to 4 semitones apart.

**Q4, steps.**
- Relation: a step over the fission boundary (about 3 semitones) only between notes at least 250 ms apart.
- Assumption: van Noorden's boundaries, read through Brochard and ten Hoopen.
- Prediction: steps of 3 semitones or less between notes under about 200 ms apart, for example in fast 6/8 eighths.

**Q1, 3/4.**
- Equation: `w_j = Σ_{L ∋ j} s(P_L)`, with `s(P) = exp(−½(ln(P/M)/ln S)²)`, and `P(beat j) ∝ w_j^κ`.
- Assumptions: M = 0.6 to 2 s, S = 1.65, κ = 1 to 2.
- Prediction: beat 1 > 3 > 2 (beat 3 over beat 2 by the grouping law). The beat-1 share **rises with tempo**: 0.42 to 0.52 at a quarter of 0.4 s (M = 0.6). Notes on beat 1 are longest and notes on beat 3 shortest (English text).

**Q1, 6/8.**
- Equation and assumptions: as for 3/4.
- Prediction: slot 1 > 4 > {3, 6} > {2, 5}. The slot-4 to slot-1 weight ratio rises toward 1 as tempo falls: 0.55 at a dotted quarter of 0.45 s and 0.86 at 0.75 s (M = 0.6).

**Q2, position.**
- Relation: a shift Δ is heard as "on" the beat only if Δ is under about 40 ms.
- Assumption: Danielsen's measured beat-bin spreads.
- Prediction: every notated early arrival is heard early, so it must be scored at its moved position.

**Q2, rate.**
- Relation: Povel-Essens counterevidence, `C = mean(4·silent ticks + 1·unaccented ticks)` at the beat level plus the bar level.
- Assumptions: the melody carries the metre, the rhythm generator is table-free, and keeping at least 85% of baseline clarity is the criterion.
- Prediction: early-arrival share **0.1 to 0.15 of strong beats** (0.2 outer limit) without a clock-carrying accompaniment. 3/4 at or below 6/8.

#### (b) FALSIFICATION table

| # | Prediction | How to check it on data the project holds | Result that proves it wrong | 749 finding |
|---|---|---|---|---|
| 1 | In major-key tunes the commonest pitch class (by duration) is the **fifth** more often than the tonic; in minor it is the tonic | Key-annotated Essen (split by metre); Hooktheory 3/4 and 6/4 clips (key given); 3/4 and 6/8 lead sheets; OpenScore Lieder. Count tunes whose commonest pitch class is 5, 1 or other, by mode | In major, the tonic is commonest in more tunes than the fifth; or the minor-mode rate of "fifth commonest" equals or exceeds the major rate | 749.255 (identity of the capped pitch) |
| 2 | Duration-weighted pitch-class share on the commonest pitch: median about 0.26 to 0.30 for heptatonic folk tunes; major pentatonic higher than heptatonic major by about 0.03 to 0.06 | Essen by metre and by scale type (pentatonic set or not); lead sheets | Essen heptatonic median outside 0.20 to 0.36; or pentatonic-major tunes no higher than heptatonic-major tunes | 749.226 P6, 749.255 |
| 3 | Concentration falls as notes per key-memory span (`N = r·17.5 s`) rises: sparser or slower tunes lean harder on one pitch | Hooktheory clips (BPM given) and lead sheets with tempo marks: by-song correlation of commonest-pitch share with notes per 17.5 s | Correlation zero or positive | 749.226 (why 3/4 at 2.09 notes a bar may need a different cap from 4/4) |
| 4 | The fifth's lead in major is a key-discrimination effect: it should be largest where the relative minor is the live rival (tunes whose sixth degree is prominent) | Essen and lead sheets, major tunes: fifth-minus-tonic share against the sixth degree's share | No relation, or a negative one | 749.255 |
| 5 | The engine's 3/4 excess (0.39 to 0.42) is "one-phrase key fixing": its per-phrase share should be about as high as its whole-tune share, while folk per-phrase shares should exceed their whole-tune shares | Engine pool against Essen 3/4: commonest-pitch share computed per phrase and per tune | Folk per-phrase shares no higher than whole-tune shares (the key-memory window would then not be what folk tunes are spending) | 749.226 P6 |
| 6 | Octave-specific share is the pitch-class share × f (0.6 to 0.8) once range ≥ 12; at range ≤ 10 the two are nearly equal | Lead sheets and Essen: both shares by song, split at range 12 | The ratio is near 1 regardless of range, or lies below 0.5 | 749.226, 749.255 (which count the mark uses) |
| 7 | Pitch count ≤ ⌊7R/12⌋ + 1 for diatonic tunes; the engine's 6 pitches are forced by its range of 9 | Engine pool, lead sheets, Essen: pitch count against range | Many diatonic tunes exceed the bound without chromatic notes (would mean the counting is wrong); or engine tunes at range ≥ 12 still show ≤ 6 pitches (the deficit would then not be range) | 749.227 |
| 8 | Whole-tune range for tunes meant for everyday singers clusters at or under about 13 semitones; art song for trained voices is wider | Essen whole-tune range (median and 90th percentile) against OpenScore Lieder | Essen median over 15, or Lieder not wider than Essen | 749.227 (floor 12 for folk 3/4; wider only as a style choice) |
| 9 | Whole-tune range exceeds mean phrase range by the spread of phrase centres (1 to 4 semitones), not by wider phrases | Essen phrase markings; lead-sheet lines; engine lines: whole range, mean phrase range, SD of phrase mean pitch | Folk phrases as wide as their whole tunes (ratio near 1), or the extra range coming from wider single phrases rather than shifted centres | 749.227 (form B) |
| 10 | Steps over about 3 semitones are rarer between fast notes (under about 200 ms apart) than between slow notes (at least 250 ms apart) | Essen 6/8 and 3/4 and lead sheets: leap rate by onset interval, using tempo where given or note value as a proxy | Leap rate the same for fast and slow notes | 749.256 (interval tables per metre and tempo) |
| 11 | Beat-1 stress share in 3/4 rises with tempo | Worded 3/4 lead sheets with tempo marks; Hooktheory 3/4 clips if worded: correlation of first-beat stress share with bars per minute | Correlation zero or negative | 749.231; K3's borrowed 0.45 line |
| 12 | In 6/8, slot 4's share of onsets and stresses relative to slot 1 rises as tempo falls; slots 3 and 6 carry more onsets than 2 and 5 | 6/8 lead sheets (tempo marks); Essen 6/8 for the slot ranking (no tempo) | Slot-4 to slot-1 ratio flat across tempo; or slots 2 and 5 at or above 3 and 6 | 749.231, 749.256 |
| 13 | In English-texted 3/4, notes beginning on beat 1 are the longest on average and notes on beat 3 the shortest | Worded 3/4 lead sheets; Lieder (German) as the contrast where the duration law may not hold | Beat-3 notes as long as beat-1 notes in English-texted tunes | 749.252 (beat 3 as lead-in); K3 |
| 14 | Early arrival on strong beats is at most about 0.1 to 0.15 in melody-carried 3/4 and 6/8 (Essen, unaccompanied), with 3/4 at or below 6/8; accompanied pop 3/4 may run higher | Essen 3/4 and 6/8: share of strong beats left without an onset because the note came one division early; Hooktheory pop 3/4 for contrast | Essen 3/4 rate over 0.2; or 3/4 well above 6/8 at like density | 749.253 (the metre table's own share) |
| 15 | An early arrival is heard at its moved position (Δ ≥ 150 ms, far beyond the beat window of about 40 ms), so scoring it as if on the beat misstates K3 | No project data can test perception directly. The project can recompute K3 on the engine pool both ways to size the error; the perceptual claim needs a tapping test | A tapping test in which listeners tap an eighth-early sung syllable on the beat | 749.253 |
| 16 | Pentatonic and diatonic tunes end on degree 1 or 6 of their collection far more often than on 2, 3 or 5 (only the relative major/minor pair has a home triad) | Essen finals relative to each tune's pitch-class collection; NHS 118 transcriptions as an outside check (CC BY-NC-SA 4.0) | Finals on degrees 2, 3 or 5 as common as on 1 and 6 | 749.255 (which pitch is home) |

### Gaps
- None of the predictions has yet been counted. Rows 1, 2, 7 and 16 are the cheapest, needing only pitch and key from Essen and the lead sheets.
- Licences for Essen, the Hooktheory clips and the lead sheets remain unconfirmed (earlier pass). OpenScore Lieder is CC0.
- Q3 (how many bar rhythms a section uses) lies outside this field. The one hearing-based input is the 15 to 20 s key-memory span, which suggests a similar memory window for rhythm, but no rhythm-memory span was read this pass.
