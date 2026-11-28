# Speech coupling: where stressed syllables fall in 3/4 and 6/8, and how early arrival arises

Derivation pass for Luthier's Q1 (beat-1 weight in 3/4, slot ranking in 6/8) and Q2 (one-division-early entry, 834), with short notes on Q3 and Q4. 28 November 2026.

**Labels.** **MEASURED**: a study reports data. **THEORY ONLY**: a published model states it. **OUR INFERENCE**: our derivation or simulation; no source states it. **TEAM FIGURE**: the project's own counts, quoted from `fixlist_v54.md` and `maintainer.md`, used only as checks.

**How the sources were read.** Every web source was read through a summarising fetch tool, not as the full original. Every figure quoted from them needs checking against the original before anything is hard-coded. Sources relayed from the project's last report (`Mathematics of fitting words to metre.md`) and not re-read here are marked "relayed". No TheSession.org data and no figure from the withdrawn studies is used. Measured values are used only as checks on the derivation. None of them sets a model parameter, except the speech inputs that define the model: the syllable-rate oscillator (4.5 Hz), English stressed and unstressed durations, and P-centre coefficients.

**Simulation.** All code is in `/home/claude/fp_sims/speech/` (README there). `aligner.py` is an exact dynamic-programming aligner. It places a string of stressed and unstressed syllables on an eighth-note grid, either by minimum cost or by maximum-entropy sampling. `derive.py` holds the closed-form parts. `run_all.py` and `run_early_late.py` produce the tables below. Rerun with `cd /home/claude/fp_sims/speech && python3 derive.py && python3 run_all.py > run_all.log && python3 run_early_late.py`. Runs are seeded and take about 20 minutes in all.

---

## Key question 1: What does speech science supply as the ingredients of a first-principles setting rule?

### Takeaway
Speech supplies four quantities. (1) A bank of coupled oscillators whose phase zeros attract stressed onsets: phase 0, then 1/2, then 1/3 and 2/3. (2) A syllable-rate oscillator near 4.5 Hz, whose half-cycle (about 111 ms) gives a natural timing tolerance. (3) English stressed syllables about 2.1 times as long as unstressed ones. (4) A beat point near the vowel onset that moves by only tens of milliseconds. One theorem follows directly. **No phase-locking potential built from symmetric pulses can tell beat 2 of 3/4 from beat 3.** Any preference between them has to come from durations, clash avoidance or line edges.

### Cited Findings
**Coupled oscillators and the harmonic timing effect**
- MEASURED: in Cummins & Port's speech-cycling task, speakers repeated "Dig for a duck" with the final stress cued at target phases spread uniformly from 0.20 to 0.80 of the repetition cycle. They "were strongly biased to locate their onsets near just 3 locations in the cycle: 1/3 for all the early phase angle targets, 1/2 for targets near the middle of the cycle and 2/3 for most target phases later than about 0.57". The data were 8 speakers and 8,640 tokens in bins of 1/40 cycle, as described in [Port 2003, "Meter and speech"](https://legacy.cs.indiana.edu/~port/teach/641/Port.meter.speech.JPhon.pdf). The original 1998 paper was not read; this is Port's account of it.
- MEASURED: in the 1996 pilot (6 speakers, "Take a pack of cards", a 1.5 s cycle, targets 0.30 to 0.65, 2,160 data points), the produced phases were "strongly trimodal". The strongest mode was at 0.5, with weaker modes near 0.36 and 0.6. The authors note "the consistent deviation away from actual harmonic predictions". No per-mode variances are given ([Cummins & Port 1996, ICSLP](https://www.isca-archive.org/icslp_1996/cummins96_icslp.pdf)).
- MEASURED: in a related task ("take on a spa", metronome tones 700 ms apart, 8 subjects, targets 0.3 to 0.7), "the Φ0.5 condition incurs the lowest rhythmic variability", and only "a partial harmonic timing effect was observed" ([Tilsen 2009, Cognitive Science](https://escholarship.org/content/qt59m4g8jj/qt59m4g8jj.pdf)).
- THEORY ONLY: Port models the effect with the Haken-Kelso-Bunz (HKB) potential V(φ) = −cos φ − k cos 2φ, which gives attractors at 0 and 1/2. For three beats he proposes V(φ) = −cos φ − k cos 3φ with k = 1, which has minima at 0, 1/3 and 2/3. His hypothesis H2 is that "phase zero of any of these oscillations attracts perceptually prominent motor events". He predicts that "an attractor at 1/2 may be expected to be less stable than the attractor at 0 and 1/3 less stable than 1/2", calls this "partially confirmed", and gives no numbers ([Port 2003](https://legacy.cs.indiana.edu/~port/teach/641/Port.meter.speech.JPhon.pdf)).
- THEORY ONLY: Tilsen's multitimescale model couples phrase, foot and syllable oscillators at integer frequency ratios (phrase : foot : syllable = 1 : 2 : 4 in his simulations). The coupling force is the negative derivative of a potential, weighted by coupling strengths ([Tilsen 2009](https://escholarship.org/content/qt59m4g8jj/qt59m4g8jj.pdf)).
- THEORY ONLY: in O'Dell and Nieminen's model, as summarised by Barbosa, a stress-group oscillator is coupled to a syllable oscillator. The coupling strength equals the ratio of the intercept to the slope when stress-group duration is regressed on the number of syllables in the group. "The higher the strength of coupling, the more stress-timed a language would be", and the strength "can vary with speech rate" ([Barbosa 2001, Eurospeech](https://www.isca-archive.org/eurospeech_2001/barbosa01_eurospeech.pdf)). No fitted English values were recovered.
- MEASURED (relayed by Port): English speakers "acted more as though they were attempting to regularize the inter-stress intervals", while Japanese speakers regularised all vowel onsets ([Port 2003](https://legacy.cs.indiana.edu/~port/teach/641/Port.meter.speech.JPhon.pdf)).

**Neural rates**
- MEASURED: speech-motor coupling to heard syllables is "enhanced at ~4.5 Hz". Rates of 2.5 to 6.5 syllables per second were tested, and auditory-motor synchrony was significant only at 2.5, 3.5 and 4.5. The authors model speech-motor cortex "with a natural frequency close to 4.5 Hz" ([Assaneo & Poeppel 2018, Science Advances](https://pmc.ncbi.nlm.nih.gov/articles/PMC5810610)).
- MEASURED: in about 25 hours of speech in nine languages, the amplitude-modulation spectrum peaks "between 4 and 5 Hz" (averages 4.3 to 5.4 Hz). Music peaks "below 2 Hz" overall, and rock (the only genre with vocals) peaks "around 2-3 Hz". Music's peaks sit at 1 and 2 times the tempo ([Ding et al., bioRxiv 059683](https://www.biorxiv.org/content/10.1101/059683v1.full-text); later published in Neuroscience & Biobehavioral Reviews 2017).

**Beat point (P-centre)**
- MEASURED: a syllable's perceptual centre is P = αx + βy + k, where x is the duration of the onset consonant(s) and y the duration of the vowel plus coda. A fixed compromise fit of α = .65 and β = .25 explained 88% and 96% of the variance in two stimulus sets. P-centres of spoken digits spread over about 80 ms (−30 to +50 ms in one set, −47 to +33 ms in another). Lengthening a vowel moved the P-centre by 29 to 36% of the added duration ([Marcus 1981, Perception & Psychophysics](https://link.springer.com/content/pdf/10.3758/BF03214280.pdf)).
- MEASURED (relayed by Port): finger taps align "close to the onset of the vowel in the stressed syllable" (Allen 1972, 1975). P-centre shifts from consonant clusters are "small (5–15 ms) relative to the repetition cycle (typically about 500 ms)" ([Port 2003](https://legacy.cs.indiana.edu/~port/teach/641/Port.meter.speech.JPhon.pdf)). Port's 5 to 15 ms and Marcus's 80 ms spread differ in stimuli (clusters against different digits), and the two are not directly comparable.

**English durations, foot shape, clash**
- MEASURED: excluding stresses before a pause, English stressed syllables average 300 ms and unstressed 140 ms. The Swedish figures are 290 and 125 ms, the French 220 and 130 ms. Phrase-internal minor accents add 100 to 150 ms in English and Swedish, against about 50 ms in French ([Fant, Kruckenberg & Nord, ICPhS 1991](https://www.coli.uni-saarland.de/Phonetics/icphs/ICPhS1991/12_ICPhS_1991_Vol_4/p12.4_118.pdf)). The ratios (English 2.1, Swedish 2.3, French 1.7) are our arithmetic.
- MEASURED: in 190,000 words of spontaneous British English conversation, 90% of lexical (content) words begin with a strong syllable, against about 85% predicted from dictionary counts ([Cutler & Carter 1987](https://www.mpi.nl/node/50041)). English text is overwhelmingly left-headed (trochaic or dactylic) at the word level.
- MEASURED: stress shift to avoid a clash (the rhythm rule, thirteen → THIRteen MEN) is frequent but optional. In 16 Australian English speakers it occurred in 75% of clash and 68% of no-clash double-focus contexts (not significantly different), 89 to 90% when the target was given, and 16% in isolation. A final focused accent blocked it ([Schauffler, Zellers & Zerbian, ICPhS 2019](https://assta.org/proceedings/ICPhS2019Microsite/pdf/full-paper_629.pdf)).
- MEASURED (abstract only): the Scotch snap (a sixteenth on the beat, then a dotted eighth) is common in Scottish and English songs and "virtually nonexistent" in German and Italian ones. British English speech has a much higher share of very short stressed syllables (under 100 ms) than German or Italian. Four vowels account for much of both the very short stressed syllables and the snaps ([Temperley & Temperley 2011, Music Perception](https://www.sciencegate.app/document/10.1525/mp.2011.29.1.51)). No percentages were read.

**Motor anticipation**
- MEASURED: the negative mean asynchrony in tapping to a metronome is about −20 ms for drummers and around −50 ms for others (at an 800 ms interval). Musicians on their own instruments show −13 to 0 ms or −2 ms. The asynchrony "typically increases as the metronome IOI increases" for non-musicians, while musicians' stays small and nearly constant ([Repp & Su 2013, Psychonomic Bulletin & Review](https://link.springer.com/article/10.3758/s13423-012-0371-2)). That review reports no asynchrony data for singing.

### Inferences
- OUR INFERENCE, **the cost model.** A setting s of a line on a grid of eighth slots costs C(s) = Σ phase + Σ duration + Σ clash.
  - **Phase.** Every syllable onset at slot j costs λ_O·(1 − M(j)). A stressed syllable adds λ_S·(1 − M(j)). An unstressed one adds λ_U·Bar(j), where Bar is the bar oscillator's pulse alone (Hayes's "no stressless syllable in S").
  - **The pulse bank M.** M(j) = Σ_n A_n·exp(−d_n(j)²/2w²) / Σ_n A_n, where n runs over the metre's harmonics (3/4: n = 1, 3, 6; 6/8: n = 1, 2, 6). The bank adds the one speech-intrinsic harmonic the written metre lacks, with weight α: n = 2 in 3/4, which is Cummins and Port's 1/2 attractor, and n = 3 in 6/8. d_n is the distance in milliseconds to the nearest phase zero of harmonic n, and A_n = n^(−γ). This is Port's H2 with Large-and-Jones-style pulses. Port's ordering (0, then 1/2, then 1/3) needs γ > 0, and γ = 0 gives back the plain metrical tree (dot counts).
  - **Duration.** λ_D·(ln d − ln(c·d_nat))², where d is the grid length in slots and d_nat is 300 ms stressed or 140 ms unstressed (Fant et al.). c, the song-to-speech stretch, is latent and marginalised. The final syllable is lengthened (F = 2) and counted at half weight.
  - **Clash.** λ_C if two adjacent stressed syllables are less than a beat apart.
  - **Defaults.** w = 111 ms, half a 4.5 Hz cycle. γ = 0.5, α = 0.5, λ_O = 0.5, λ_S = λ_U = λ_C = 1, λ_D = 0.5, sampling temperature T = 0.3. The λ's and T are not measured. They are swept, and the conclusions below are the ones that survive the sweeps.
- OUR INFERENCE, **symmetry theorem.** Let the phase potential be V(φ) = −Σ_n A_n·g(nφ), with each pulse g even and of period 1 (cosines, von Mises pulses, Gaussians in time). Then V(φ) = V(1 − φ), so V(1/3) = V(2/3) for every choice of A_n and pulse width. `derive.py` confirms the difference is 0 to 12 decimals for random banks. Phase-locking alone therefore cannot rank beat 2 against beat 3 in 3/4, or the 3rd against the 5th eighth in 6/8, or the 2nd against the 6th. The metrical tree's equality of beats 2 and 3, noted in the last report, is not a quirk of tree notation. It holds for any oscillator account without a built-in direction of time. Only a time-directed term can break it: detuning (a tilt, dφ/dt = Δω − V′), the duration of what follows, or the line's start and end.
- OUR INFERENCE: the 1996 modes at 0.36 and 0.6 both lean toward 1/2. That fits a duple attractor (n = 2) sitting inside the triple task, the α term above. It predicts that, in performance, singers will drift beat-2 stresses later and beat-3 stresses earlier, toward the bar's midpoint. That is sub-notational timing, not notation.
- OUR INFERENCE, **scale.** The P-centre spread (about 80 ms) and the motor lead (−13 to −50 ms) are one to two orders of magnitude below a notated division at song tempi (an eighth of 150 to 430 ms). They set the width of the timing window, not the grid position.

### Gaps
- Cummins & Port 1998 and Port, Tajima & Cummins were not read in the original. No per-mode token counts or variances were recovered, so the relative depth of the 1/2 and 1/3 wells (that is, γ) cannot be fitted from speech data here. γ is swept from 0 to 1 instead.
- Giraud & Poeppel 2012, Ghitza's TEMPO model, O'Dell & Nieminen 1999 (the original) and Hayes's metrical stress theory were not read this pass. Abercrombie's disyllabic foot types (short-long, equal, long-short, often described as English feet in "triple time") could not be retrieved from a readable source, so they are not used as an input.
- I found no study of a singer's (as against a tapper's) asynchrony to a beat. The σ = 40 ms timing spread used in one check below is an assumption.
- No measured distribution of English foot sizes (stressed syllable plus 0, 1 or 2 unstressed) was found. The "mixed English" text (a 20/55/25% mix of 1-, 2- and 3-syllable feet, with 0 to 2 upbeat syllables) is our assumption.

---

## Key question 2 (Q1): Where should stressed syllables fall in 3/4, how strongly is beat 1 favoured, and how do the six eighths of 6/8 rank?

### Takeaway
Beat 1 of 3/4 is favoured by a structural factor, not a fixed share. Each bar has one downbeat, so the share of stresses on beat 1 is about **o / s**: o is the downbeat occupancy (0.75 to 0.85 for mixed English under songbook coupling; 0.92 to 0.95 for dactylic or anapestic text), and s is the number of *counted* stressed syllables per bar. For typical English at waltz density (2.3 syllables a bar), lexical stresses give **0.8 to 0.9 on beat 1**. If a dictionary also counts stressed function words, the share falls to **0.45 to 0.6**, which straddles the lead sheets' 10th and 25th (0.471, 0.583). **Mid-line, beats 2 and 3 are equal** (the theorem). Over whole lines **beat 3 exceeds beat 2**, because line edges put final and pickup stresses there. In 6/8 the ranking for stresses is **1 > 4 > 5 > 3 > 6 > 2**. The 5th eighth is the strongest weak eighth, which contradicts the earlier pass's "2nd and 5th weakest".

### Cited Findings
- TEAM FIGURE (check only): the 3/4 lead sheets' by-song first-beat stress has a 10th of 0.471 and a 25th of 0.583 (504 songs). The 6/8 lead sheets' 10th is 0.324 and their median 0.509 (`fixlist_v54.md` 749.231; `maintainer.md` lines 706 and 1044). The Wikifonia 3/4 middle half is 2.06 to 2.70 notes a bar, and the lead-sheet waltz median is 2.33. Essen 6/8 runs 3.60 to 4.33 notes a bar, the 6/8 lead sheets 2.86 to 3.95 (749.226, .233, .243). The engine borrows 0.45 on beat 1 for pop 3/4. It is "watched, not a mark" since 28 Nov 08:38 ET.
- TEAM FIGURE: how "first-beat stress" counts a stressed syllable (lexical stress, or a dictionary's mark on every monosyllable) was not found in the files read. It changes the predicted value by up to 0.35 (below).
- MEASURED (relayed): Girardi & Plag's maximum-entropy fit to one 3/4 Haydn song put weight 5.00 against an unstressed syllable on the downbeat and 0.00 for either kind on beats 2 and 3 ([Girardi & Plag 2019](https://www.anglistik.hhu.de/fileadmin/redaktion/Fakultaeten/Philosophische_Fakultaet/Anglistik_und_Amerikanistik/Ang3_Linguistics/Dateien/Detailseiten/Plag/2019/Girardi_Plag_Textsetting_2019-09-19.pdf)). That fits beats 2 and 3 being equal.
- MEASURED (relayed, small samples): the earlier world-music pass reported the 2nd and 5th eighths of 6/8 as the weakest (`reports/world_music/SUMMARY.md`, finding 5). This concerns onsets or perception, not stressed syllables.

### Inferences
**Derivation of the beat-1 share (OUR INFERENCE).** Under strong phase coupling, the optimum puts a stress on every downbeat it can. Each further stress in the bar then goes to a beat (2 or 3) or, if the text forces it, an off-beat. With B bars and N_lex lexical stresses, the share is at most min(1, B/N_lex). Finite temperature (looser coupling), line edges and pickups reduce it by the occupancy factor o. If the count uses N_c ≥ N_lex counted stresses, where monosyllabic function words are counted but phonetically weak, the counted share is

  **share₁ ≈ min(0.95, o / s_lex) × (N_lex / N_c)**,  with s_lex = N_lex / B.

Here o is read from the simulation (`results_q1.json`; o = share₁ × s).

**Simulated 3/4 shares**, at crotchet = 100 and defaults. The six eighth slots run beat 1, and-of-1, beat 2, and-of-2, beat 3, and-of-3. Lexical stresses only.

| Text | ρ syl/bar | stresses/bar | beat 1 | beat 2 | and-of-2 | beat 3 | other off-beats |
|---|---|---|---|---|---|---|---|
| dactylic | 2.33 / 2.75 | 1.00 / 1.00 | **0.94 / 0.93** | 0.004 / 0.013 | 0.002 / 0.000 | 0.038 / 0.030 | ≤ 0.024 |
| anapestic | 2.33 / 2.75 | 0.71 / 0.71 | **0.94 / 0.93** | 0.008 / 0.009 | 0.015 / 0.008 | 0.024 / 0.041 | ≤ 0.013 |
| iambic | 2.33 / 2.75 | 1.00 / 1.16 | **0.92 / 0.80** | 0.015 / 0.053 | 0.010 / 0.086 | 0.023 / 0.044 | ≤ 0.018 |
| trochaic | 2.33 / 2.75 | 1.00 / 1.27 | **0.79 / 0.58** | 0.043 / 0.082 | 0.079 / 0.155 | 0.074 / 0.162 | ≤ 0.010 |
| mixed English | 2.33 / 2.75 | 0.92 / 1.09 | **0.83 / 0.71** | 0.048 / 0.087 | 0.039 / 0.083 | 0.067 / 0.104 | ≤ 0.013 |

Sensitivity for mixed English at ρ = 2.33 (and 2.75), beat-1 share:

| Swept | Values |
|---|---|
| Coupling (temperature) | T = 0 (optimum): 0.91 (0.77); T = 0.3: 0.83 (0.71); T = 0.6: 0.57 (0.51) |
| Level decay | γ = 0 (tree): 0.78 (0.65); γ = 0.5: 0.83; γ = 1: 0.86 (0.72) |
| Duration weight | λ_D = 0.25 to 1: 0.82 to 0.83 (0.69 to 0.74); insensitive |
| Short stressed syllables | 30% of stresses short: 0.80 (0.70) |
| Function words counted as stressed | 30% of unstressed: **0.61 (0.53)**; 60%: **0.48 (0.41)** |

- OUR INFERENCE, **beat 1 against beats 2 and 3.** Mid-line (first and last stress of the line excluded), the beat-2 and beat-3 shares are 0.058 and 0.065 for mixed English at ρ = 2.33, and 0.111 and 0.099 at ρ = 2.75. With the tree (γ = 0) they are 0.084 and 0.086. They are equal within noise, as the theorem requires. Over whole lines beat 3 exceeds beat 2: 0.067 against 0.048 for mixed English, and 0.162 against 0.082 for trochaic at ρ = 2.75. `diag_beat23.py` shows the excess is line-final stresses squeezed onto beat 3 and quarter-early entries onto the pickup's beat 3. So Cummins and Port's 1/3 and 2/3 attractors do **not** predict a preference between beats 2 and 3. Duration and edges predict beat 3 ≥ beat 2 at line edges only. This differs from the earlier pass's guess that "stressed syllables should avoid beat 3 more than beat 2". That guess came from the long-last grouping bias, which acts on notes, not on stressed syllables.
- OUR INFERENCE, **the and-of-2 signature.** Among off-beats in 3/4, the and-of-2 (bar phase 1/2) carries 0.039 to 0.155 of stresses, while the and-of-1 and and-of-3 carry 0.01 or less. Without the speech duple harmonic (α = 0) it falls to 0.015 at ρ = 2.33 (no excess) but stays at 0.054 at ρ = 2.75, where dense duple-foot text needs the and-of-2 anyway. At a fixed density, then, the and-of-2's excess over the other off-beats measures α, the strength of speech's own 1/2 attractor, which pulls 3/4 toward a 6/8-like two-pulse bar. It also accounts for part of pop 3/4's off-beat stress (the 0.26 mark, 749.236).
- OUR INFERENCE, **text type decides much of the answer.** Triple-foot text (dactyls, anapests) sets one foot per bar and keeps about 0.93 on beat 1 at any density tried. Duple-foot text (trochees, iambs) loses beat-1 share as density rises, because two feet do not fit a three-beat bar. That is the 3/4 cost of English's trochaic bias (Cutler & Carter's 90% strong-initial words). For typical waltz density the derived prediction is a band, not a point: **lexical counting 0.80 to 0.90 (songbook coupling), 0.55 to 0.75 (loose, pop-like coupling); dictionary counting 0.45 to 0.62.** The engine's borrowed 0.45 sits at the bottom of the dictionary-counting band. It is consistent with loose coupling or heavy function-word counting, not with lexical stresses in a songbook style.
- OUR INFERENCE, **as a weight rather than a share.** With sharp pulses, the cost gap between beat 1 and beats 2 or 3, divided by the gap between a beat and an off-beat, is A₁/A₃ = **3^γ in 3/4** (1.0 for the tree, 1.73 at γ = 0.5, 3.0 at γ = 1). In 6/8, slot 1 against slot 4, divided by slot 4 against a weak eighth, is **2^γ** (1.0, 1.41, 2.0). Port's ordering requires γ > 0, so the bar-level weight should be 1.4 to 3 times the beat-level weight, not equal to it as in a pure tree. If the engine's stress score is a maximum-entropy model, it can test this by fitting separate bar and beat weights and comparing them with a likelihood-ratio test.

**Simulated 6/8 shares**, at dotted crotchet = 70 and defaults, lexical stresses. Slots are the six eighths.

| Text | ρ | slot 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| dactylic | 3.0 | **0.96** | 0.004 | 0.002 | 0.003 | 0.023 | 0.012 |
| anapestic | 3.0 | **0.97** | 0.003 | 0.005 | 0.007 | 0.009 | 0.011 |
| trochaic | 3.0 / 3.6 | **0.55 / 0.49** | 0.002 / 0.006 | 0.054 / 0.047 | 0.237 / 0.247 | 0.151 / 0.203 | 0.009 / 0.009 |
| iambic | 3.0 / 3.6 | **0.68 / 0.69** | 0.003 / 0.002 | 0.018 / 0.033 | 0.226 / 0.222 | 0.058 / 0.049 | 0.008 / 0.006 |
| mixed English | 3.0 / 3.6 | **0.65 / 0.55** | 0.007 / 0.009 | 0.028 / 0.049 | 0.228 / 0.248 | 0.075 / 0.110 | 0.012 / 0.033 |

- OUR INFERENCE, **the 6/8 ranking.** For stressed syllables the ranking is **1 > 4 > 5 > 3 > 6 > 2**. The order holds for mixed English in every sweep (γ 0 to 1, α 0 to 1, λ_D 0.25 to 1) and mid-line as well as overall (mid-line at γ = 0: 0.549, 0.288, 0.086, 0.044, 0.026, 0.006). Slots 1 and 4 are 0 and 1/2 of the bar, which are speech's two strongest attractors. That makes 6/8 the more speech-natural home for two stresses a bar, and 3/4 the home for one.
  - The 5th eighth outranks the 3rd because a stress there can last a quarter into the next downbeat. On the 3rd it gets one eighth before beat 4, unless it anticipates.
  - The 2nd is weakest because a stress there follows the downbeat at an eighth's distance, which is a clash or an unstressed downbeat.
  - The prediction that the 5th eighth is not among the weakest **conflicts** with the earlier pass's onset finding. It can be tested (row P4 below).
- OUR INFERENCE, **6/8 beat-1 share.** With lexical stresses: 0.55 to 0.65 for mixed English at ρ = 3.0 to 3.6, about 0.5 for trochaic, about 0.96 for triple-foot text. With function words counted (30% or 60%): 0.48 or 0.38. The 6/8 lead sheets' median of 0.509 falls inside this band (a check, not a fit). The same o/s rule holds with two strong attractors a bar: slot 1 takes about one stress a bar and slot 4 most of the second.
- OUR INFERENCE, **tempo.** The beat-1 share in 3/4 falls slowly with tempo once the eighth nears the 111 ms window. Under defaults, mixed English goes from 0.82 to 0.84 at crotchet 60 to 150, to 0.76 at 180 and 0.74 at 210. With w = 160 ms it reaches 0.57 to 0.67 at 180 to 210 (`results_q2.json`). The earlier pass argued that first-beat stress should matter *more* at one-in-a-bar tempi. Within this model it does not: at fast tempi the pull toward beat 1 holds, but syllables leak into the pre-beat eighth (see Q2). The two accounts differ, and only a tempo-split count can decide between them (row P2).

### Gaps
- The text model is synthetic. Real lyric statistics (foot mix, lines per stress count, function-word share) should be read off the lead-sheet lyrics before any value is used. The o/s formula can take them directly.
- How "first-beat stress" counts stresses in the project files was not confirmed, and it moves the predicted value by up to 0.35.
- λ_O, λ_S, λ_U, λ_C and T are not measured anywhere. Only the duration inputs and w come from speech data. The qualitative results (the theorem, the o/s dependence, the 6/8 ranking, the and-of-2 signature) survive the sweeps. The exact shares do not.

---

## Key question 3 (Q2): How does early arrival arise, and when is a notated one-division-early entry predicted?

### Takeaway
Three mechanisms, at three scales. (1) **Motor lead and P-centre offsets** (tens of ms) never produce a notated eighth-early entry at song tempi: the chance is under 2%. They can produce apparent sixteenth-early entries only in audio-derived transcriptions. (2) **Overflow, or phase reassignment**: when a stress-initial line is denser than its bars allow, its first stress moves onto the pickup's beat (a quarter early in 3/4, onto the 5th eighth in 6/8). This is tempo-free and rises with density: 0.13 to 0.28 of stress-initial lines in 3/4 and 0.22 to 0.52 in 6/8 under the defaults. (3) **True anticipation by one division**: lengthening a stressed syllable by starting it one division early pays off once the division falls inside one syllable cycle. Its log-odds rise as exp(−Δ²/2w²), with w ≈ 111 ms, half of a 4.5 Hz cycle. In 3/4 it is negligible below about crotchet 130 and grows above 150. In 6/8 the threshold is a dotted crotchet of about 90 to 110 for eighths, but already about 50 to 64 for sixteenths. Early beats late, 0.6 to 0.87 of off-beat stresses, in every metre, because only the early shift lengthens the stressed syllable.

### Cited Findings
- MEASURED (relayed; check only): in 80 rock songs (4/4), the share of stressed beat-targets anticipated by an eighth is 0.504 (beat 1), 0.554 (beat 3), 0.439 (beat 2) and 0.351 (beat 4). About 0.772 of eighth-level syncopations are early rather than late. The logistic tempo coefficient is 0.0119 per BPM, and a typical shift is about 250 ms ([Tan, Lustig & Temperley 2019](https://davidtemperley.com/wp-content/uploads/2019/04/tan-lustig-temperley.pdf)). Nineteenth-century English song has 0 of 602 such syncopations (same source).
- MEASURED (relayed): in 1,028 Appalachian songs, about 10.4% of lines borrow slots from a neighbouring line to hold extra syllables. Backward borrowing takes at most the previous line's last strong beat and stays fixed through the song ([Hayes & MacEachern 1996](https://www.brucehayes.org/papers/HayesAndMacEachern1996AreThereLinesInFolkPoetry.pdf)).
- MEASURED (abstract only): the Scotch snap tracks English's short stressed syllables ([Temperley & Temperley 2011](https://www.sciencegate.app/document/10.1525/mp.2011.29.1.51)).
- MEASURED: motor lead is −13 to −50 ms ([Repp & Su 2013](https://link.springer.com/article/10.3758/s13423-012-0371-2)). P-centres spread over about 80 ms with α = .65 on the onset consonants ([Marcus 1981](https://link.springer.com/content/pdf/10.3758/BF03214280.pdf)).
- TEAM FIGURE: 834 moves a stress-initial line an eighth or a quarter early at 0.2, which is 4/4's figure. Outside 4/4 it now fires only at the metre table's own share (749.253). The pop clips have no entry shares.

### Inferences
- OUR INFERENCE, **mechanism 1, motor lead.** If sung onsets lead the beat by μ = −40 ms with spread σ = 40 ms (σ assumed), the chance an onset is closer to the previous division than to the beat is Φ((−Δ/2 + 40)/40). That is 0.003 for an eighth at crotchet 100 (300 ms) and 0.017 at 120 (250 ms). It is 0.29 for a sixteenth at 120 (125 ms) and 0.14 for a sixteenth of slow 6/8 at dotted crotchet 60 (167 ms) (`derive.py`). Marcus's formula adds a consonant-dependent offset: a 150 ms onset cluster moves the beat point about 100 ms after the acoustic onset. So symbolic scores (lead sheets, Essen, Hooktheory, which are transcribed by ear at the P-centre) should show essentially no motor-driven eighth-level anticipation. Audio-derived MIDI could show spurious sixteenth-level early onsets, most of all on syllables that begin with consonant clusters.
- OUR INFERENCE, **mechanism 2, overflow.** For a stress-initial line, the setter compares the line set on time with its first stress moved into the pickup. In 3/4 the pickup slot a quarter early is beat 3, which has beat-level strength M(beat). So the phase cost of the move is (λ_O + λ_S)·[1 − M(beat)], the same as any beat-3 stress, and independent of tempo. The gain is room: every later syllable gets longer, and later stresses can reach downbeats. The probability is σ([λ_D·G(density) − (λ_O + λ_S)(1 − M(beat))]/T), which rises with syllables per bar. Simulated, for stress-initial lines (all early entries, of which eighth-early is a small part):

| Metre | Text and density | Early entry, any | of which an eighth early |
|---|---|---|---|
| 3/4, crotchet 60 to 150 | mixed, ρ 2.33 | 0.14 to 0.23 | 0.00 to 0.03 |
| 3/4 | mixed, ρ 2.75 | 0.28 | small |
| 3/4 | trochaic, ρ 2.33 / 2.75 | 0.09 / 0.26 | 0.01 to 0.03 |
| 6/8, dotted crotchet 45 to 110 | mixed, ρ 3.0 / 3.6 | 0.34 / 0.52 | 0.03 to 0.08 |
| 4/4, crotchet 70 to 170 | mixed, ρ 3.2 | 0.13 to 0.27 | 0.00 to 0.04 |

  This is "borrowing backward", derived rather than stipulated. It explains why a fixed 0.2 is the wrong form: the right rate depends on the line's own density. It also explains why a quarter-early entry in 3/4 is a *beat-3 stress*, not an anticipation. Real cases exist: "Happy Birthday" opens with its stressed first syllable in a beat-3 pickup. This is an illustration only, not data.
- OUR INFERENCE, **mechanism 3, the anticipation law.** Moving a stressed onset one division Δ early, with the beat left empty, costs phase (λ_O + λ_S)(1 − a_div)(1 − e^(−Δ²/2w²)), where a_div is the division pulse's share. It gains a duration term G_D, because the stressed syllable now runs through the beat. So

  **logit q(Δ) = β₀ + κ·exp(−Δ²/(2w²))**, with κ = (λ_O + λ_S)(1 − a_div)/T and β₀ = [G_D − (λ_O + λ_S)(1 − a_div)]/T,

  and w = 1/(2·4.5 Hz) ≈ 111 ms from the speech-motor rate. The half-way division is Δ₅₀ = w·√(2 ln 2) ≈ 131 ms. Thresholds and pulse factors e^(−Δ²/2w²) follow:

| Metre and division | Reaches Δ₅₀ at | Pulse factor at song tempi |
|---|---|---|
| 3/4 or 4/4, eighths | crotchet 229 | 0.001 at 70; 0.026 at 100; 0.12 at 130; 0.24 at 160; 0.40 at 200 |
| 4/4, sixteenths | crotchet 115 | 0.33 at 90; 0.53 at 120 |
| 6/8, eighths | dotted crotchet 153 | 0.002 at 50; 0.019 at 64; 0.135 at 90; 0.26 at 110 |
| 6/8, sixteenths | dotted crotchet 76 | 0.20 at 50; 0.37 at 64 |

  - **Derived tempo rule.** Eighth-level anticipation is not licensed by speech timing at ordinary 3/4 tempi (crotchet 70 to 130). Where it occurs there, it is a learned style term β₀, which is why nineteenth-century song can have none and rock half.
  - **6/8.** At folk jig tempi (dotted crotchet 100 to 120, eighths 167 to 200 ms) eighth anticipation becomes cheap. In slow pop 6/8 (50 to 64) the cheap shift is a sixteenth, not an eighth. This derives the last report's guess (a).
  - **Simulation.** Anticipation shares follow the law. At w = 111 ms in 3/4, stressed anticipations are 0.04 to 0.09 at crotchet 60 to 120 and 0.12 to 0.17 at 180 to 210. In 4/4 they go from 0.068 to 0.131 over crotchet 70 to 170 (trochaic). At w = 160 ms they go from 0.074 to 0.217.
- OUR INFERENCE, **check against rock (not a fit).** The implied slope of logit q per BPM at crotchet 120 in 4/4 is κ·0.00336. Rock's 0.0119 needs κ ≈ 3.55. The defaults give κ = 3.87, chosen before this check. In the simulation the 4/4 tempo slope is 0.0073 per BPM at w = 111 and 0.0125 at w = 160. The measured slope therefore implies a timing window of about 120 to 160 ms, 1.1 to 1.4 times the half syllable cycle set from Assaneo & Poeppel. The magnitude is consistent. The level is not: songbook coupling gives 0.07 to 0.13 anticipations against rock's 0.228. So rock's level is a style term β₀, while the tempo dependence is the speech term.
- OUR INFERENCE, **early beats late.** The phase cost is symmetric in time. The duration term is not: an early shift lengthens the stressed syllable, while a late shift shortens it and stretches the unstressed one before it. With line-initial syllables excluded from "late", E/(E+L) is 0.71 to 0.87 (trochaic) and 0.62 to 0.74 (mixed) in 3/4, 0.64 to 0.79 in 6/8, and 0.60 to 0.80 in 4/4 (`results_early_late.json`). Rock's 0.772 lies inside (check).
- OUR INFERENCE, **snap and short-long cells.** Natural English ratios favour long-short settings (300:140). A short-long setting (stressed shorter) wins when the stressed-to-unstressed ratio r falls below the geometric midpoint of the available notated ratios. That is r* = 1/√3 = 0.58 in a binary beat (1:3 against 1:1), but r* = 1 in a ternary beat or across a 3/4 bar (1:2 against 2:1). With unstressed syllables at 140 ms, a 4/4 snap needs a stressed syllable under about 81 ms, while a 6/8 or 3/4 short-long cell needs one under 140 ms. So English short stressed vowels should show up in 6/8 and 3/4 as eighth-quarter (or quarter-half) cells more readily than as snaps in 4/4. In simulation, with 30 to 60% of stresses short, short-long settings of short stresses are 0.18 in 6/8, 0.15 in 4/4 and 0.11 to 0.13 in 3/4. The 4/4 grid has no sixteenths, so a true snap is not represented, and the comparison is rough.

### Gaps
- No measured early-entry or anticipation rate exists for 3/4 or 6/8 in any style (the earlier pass also found none), so mechanisms 2 and 3 are untested in threes.
- No singing-synchrony data were found, so mechanism 1's spread is assumed.
- The simulation's 4/4 grid lacks sixteenths. The sixteenth-level predictions come from the closed form only.
- Whether the Hooktheory clips carry tempo, which the tempo tests need, was not checked.

---

## Key question 4 (Q3, Q4): Does speech science bear on rhythm variety per section or on recitation-like pitch?

### Takeaway
Only weakly. This pass reached no derivation for Q3. For Q4, the speech-to-song literature says stable pitch within syllables, not a regular beat, is what turns repeated speech into song. That suggests one testable link: sitting on one pitch should go with a speech-like syllable rate.

### Cited Findings
- MEASURED (abstract only): in the speech-to-song transformation, "stable tonal targets that allowed for the perception of a musical melody led more often and quickly" to the transformation than scalar intervals did. Recurring durational contrasts that favour a metrical reading also helped. A regular beat structure within and across repetitions did not ([Falk, Rathcke & Dalla Bella 2014](https://kar.kent.ac.uk/42796)).
- MEASURED: the speech envelope peaks at 4 to 5 Hz and song and music at 2 Hz or below, rock at 2 to 3 Hz ([Ding et al.](https://www.biorxiv.org/content/10.1101/059683v1.full-text)).

### Inferences
- OUR INFERENCE, Q4: recitation (chant, psalm-tone) moves syllables at near-speech rates over one pitch. If the 4.5 Hz speech-motor channel is the constraint, then the closer a passage's syllable rate comes to 4 to 5 per second, the more of its time should sit on one pitch. One measurable prediction follows: within songs, the share of time on the commonest pitch rises with syllables per second (row P11). This only points at how to count Q4 (by time and alongside syllable rate, as the earlier pass proposed). It derives no target value.
- OUR INFERENCE, Q3: nothing in speech rhythm fixes a number of distinct bar rhythms. The one link is the o/s rule above. Lines of equal stress count and density get equal settings, so a lyric with regular line lengths should repeat bar rhythms more. This is not quantified.

### Gaps
- Q3 is not derived. Q4 has no target value.

---

## Key question 5: Derived equations, predicted values and the falsification table

### Takeaway
Two equations carry the result: the beat-1 share rule (o/s) and the anticipation law (a theta-width pulse in division milliseconds). Together with the symmetry theorem, they give eleven predictions. Each can be checked on data the project holds, and each names the result that would refute it.

### Cited Findings
- Inputs are as cited in Key questions 1 to 3: Port 2003, Cummins & Port 1996, Assaneo & Poeppel 2018, Fant et al. 1991, Marcus 1981, Repp & Su 2013, Cutler & Carter 1987, Ding et al. Checks are as cited (Tan, Lustig & Temperley 2019, relayed; team figures).

### Inferences
**(a) Derived equations and predicted values (all OUR INFERENCE)**

1. **Phase potential and symmetry.** M(φ) = Σ_n n^(−γ)·g_w(nφ) / Σ_n n^(−γ), with even pulses g_w of width w in ms, and harmonics {1, 3, 6} plus α·{2} in 3/4, or {1, 2, 6} plus α·{3} in 6/8. Then M(1/3) = M(2/3) exactly.
   - *Assumptions:* stresses couple to phase zeros (Port's H2); there is no detuning term.
   - *Prediction:* mid-line stresses on beats 2 and 3 of 3/4 are equal. In simulation the ratio is 0.89 to 1.12 for mixed English, and 0.8 to 1.4 for other text types where counts allow. Over whole lines, beat 3 is 1.1 to 2 times beat 2, from edges.
2. **Level premium.** (bar premium) / (beat premium) = 3^γ in 3/4 and 2^γ in 6/8, with 0 < γ ≤ 1 by Port's stability ordering.
   - *Prediction:* the bar-level maximum-entropy weight is 1.4 to 3 times the beat-level weight, not equal as in a tree.
3. **Beat-1 share.** share₁ ≈ min(0.95, o / s_lex) × N_lex / N_c, with o ≈ 0.75 to 0.85 for mixed English (songbook coupling, T 0 to 0.3), about 0.52 at loose coupling (T = 0.6), and about 0.93 for triple-foot text.
   - *Assumptions:* English trochaic-biased text; lines fill whole bars; downbeats attract the most.
   - *Predicted values, 3/4 at 2.3 syllables a bar:* dactylic or anapestic 0.93; iambic 0.8 to 0.92; trochaic 0.58 to 0.79; mixed English 0.71 to 0.83 (lexical, T = 0.3) or 0.77 to 0.91 (T = 0); dictionary-counted 0.45 to 0.62; loose (pop-like) coupling 0.5 to 0.57 lexical.
   - *6/8:* slot 1 0.55 to 0.65 lexical, 0.38 to 0.48 dictionary-counted.
4. **6/8 ranking for stresses:** 1 > 4 > 5 > 3 > 6 > 2. Typical shares (mixed English, ρ 3.0 to 3.6): 0.55 to 0.65, 0.23 to 0.25, 0.075 to 0.11, 0.03 to 0.05, 0.01 to 0.03, under 0.01.
5. **The and-of-2 signature in 3/4:** off-beat stresses concentrate on bar phase 1/2. The and-of-2 is at least 3 times the and-of-1 or the and-of-3 when α ≥ 0.5. At α = 0 it is 1.0 to 1.8 times at density 2.33, but still 4 times or more at 2.75. So the ratio estimates α only when density is held fixed.
6. **Overflow early entry.** P(early | stress-initial line) = σ([λ_D·G(ρ) − (λ_O + λ_S)(1 − M(pickup slot))]/T). It is tempo-free and increasing in syllables per bar.
   - *Predicted:* 0.13 to 0.28 in 3/4 (density 2.33 to 2.75), 0.22 to 0.52 in 6/8 (3.0 to 3.6). It is mostly **quarter-early** (onto pickup beat 3 in 3/4, the 5th eighth in 6/8). The eighth-early part is at most 0.04 at crotchet ≤ 150 in 3/4.
7. **Anticipation law.** logit q(Δ) = β₀ + κ·exp(−Δ²/2w²), with w = 1/(2 f_θ) ≈ 111 ms (f_θ = 4.5 Hz) and Δ₅₀ ≈ 131 ms. Here β₀ is the style's learned level (≈ −∞ in nineteenth-century song, high in rock) and κ ≈ 3.5 to 4 (from the defaults, matching rock's tempo slope).
   - *Predicted:* eighth-level anticipation in 3/4 is flat at crotchet 70 to 130 (pulse factor ≤ 0.12) and rises above 150. Sixteenth-level anticipation is already steep at crotchet 90 to 150. In 6/8 the eighth-level rise comes above a dotted crotchet of about 90, the sixteenth-level from about 50.
8. **Early against late:** E/(E+L) between 0.6 and 0.87 in 3/4, 6/8 and 4/4.
9. **Motor lead:** P(notated eighth early) = Φ((−Δ/2 + |μ|)/σ) < 0.02 at crotchet ≤ 120, with μ ≈ −40 ms and σ ≈ 40 ms (assumed). It is non-negligible only for sixteenths, and only in audio-derived data.
10. **Short-long threshold:** r* = 1/√3 in binary beats and 1 in ternary beats or across a 3/4 bar. Short-long cells of stressed syllables are commoner in 6/8 and 3/4 than snaps in 4/4. English shows more than German.

**(b) Falsification table**

| # | Prediction | How to check on data the project holds | What would prove it wrong | 749 finding it bears on |
|---|---|---|---|---|
| P1 | Mid-line, stressed syllables on beats 2 and 3 of 3/4 are equal; over whole lines beat 3 ≥ beat 2 from line edges | 3/4 lead sheets (worded): count stresses by beat, split into first, middle and last stress of each line | Mid-line beat2/beat3 outside 0.7 to 1.4 with the 95% interval excluding 1; or the whole-line beat-3 excess not concentrated in line-first and line-last stresses | 749.231; 749.252 ("whether the table's stress score prefers beat one over beats two and three") |
| P2 | Beat-1 share ≈ o / s: falls with stresses per bar, about 0.8 to 0.9 with lexical counting at 2.3 syllables a bar, 0.45 to 0.62 with dictionary counting | 3/4 lead sheets: per song, beat-1 share against counted stresses per bar; recount with monosyllabic function words demoted; split by tempo where marked | Per-song correlation of share with 1/s ≤ 0; or demotion changes the median by < 0.05; or the lexical median < 0.65 | 749.231; K3 (749.236, .251, .252, .254) |
| P3 | Triple-foot lines (dactyl, anapest) about 0.93 on beat 1; trochaic lines lowest (0.58 to 0.79) | 3/4 lead sheets: classify each line by its stress pattern and compare beat-1 shares | Trochaic lines at or above dactylic lines | 749.231; 749.233 (lyric chooses the table) |
| P4 | 6/8 ranking for stresses 1 > 4 > 5 > 3 > 6 > 2; the 5th eighth is not among the two weakest | 6/8 lead sheets (worded, 85 to 99 songs); OpenScore Lieder in 6/8 (German, as a language contrast); Essen 6/8 and Hooktheory 6/4 onsets (notes only, for the onset version) | Stressed share on the 5th eighth below the 2nd or the 6th in the worded 6/8 lead sheets | 749.231 (6/8 part); the world-music summary's finding 5 (which this contradicts) |
| P5 | In 3/4, off-beat stresses concentrate on the and-of-2; its ratio to the and-of-1 or and-of-3 estimates α | 3/4 lead sheets mid-line; Hooktheory 3/4 note onsets as a notes-only proxy | And-of-2 ≤ and-of-1 for mid-line stresses | 749.236 (off-beat 0.26 line); 749.231 |
| P6 | Early entry of a stress-initial line is mostly a quarter early (pickup beat 3 in 3/4; 5th eighth in 6/8) and rises with the line's syllables per bar; eighth-early ≤ 0.05 at crotchet ≤ 150 in 3/4 | 3/4 and 6/8 lead sheets: lines whose first syllable is stressed; logistic regression of starting before the bar line on syllables per bar; split eighth-early from quarter-early | Logistic slope on density ≤ 0; or eighth-early ≥ quarter-early in 3/4 at crotchet ≤ 130 | 749.253 (834); 749.232, 749.250 (pickup room for title lines); 749.256 (771's entry weights) |
| P7 | Eighth-level anticipation follows logit q = β₀ + κ·e^(−Δ²/2w²) with w 110 to 160 ms: flat at crotchet 70 to 130 in 3/4, rising above 150; sixteenth level steeper at 90 to 150 | Hooktheory 3/4 clips (beat-empty onsets one division before a beat, by tempo bin), if tempo is stored; 4/4 Billboard or Hooktheory as the in-metre control | The rate rises as steeply at 70 to 130 as above 150, or falls with tempo; or the fitted w is under 60 ms or over 250 ms | 749.253; 749.256 |
| P8 | Early beats late: E/(E+L) 0.6 to 0.87 in every metre | Hooktheory 3/4 and 6/4 (notes: onset just before or just after an empty beat); worded lead sheets for stresses | E/(E+L) ≤ 0.5 in 3/4 or 6/8 | 749.253 |
| P9 | In slow 6/8 (dotted crotchet ≤ 64), sixteenth-level early onsets outnumber eighth-level ones | Hooktheory 6/4 clips at slow tempi; 6/8 lead sheets with tempo marks | Eighth-level early onsets ≥ sixteenth-level ones in slow clips | 749.253 (6/8 arm); 749.245 (rests drawn from 4/4) |
| P10 | Short-long cells on stressed syllables: English > German; 6/8 and 3/4 short-long ≥ 4/4 snap rate | OpenScore Lieder (German) against English 6/8 and 3/4 lead sheets; English 4/4 worded sources (Billboard) for snaps | German rate ≥ English; or the English 6/8 short-long rate below the English 4/4 snap rate | 749.233 (style and language); 749.253 (language term) |
| P11 | Time on the commonest pitch rises with syllables per second | OpenScore Lieder and lead sheets: per section, commonest-pitch time share against syllable rate | Correlation ≤ 0 | 749.255; 749.227 (narrow 3/4 tunes) |

### Gaps
- The λ weights and T are not anchored to speech data. Only the duration ratio, the theta width and the P-centre scale are. The predictions that do not depend on them are the theorem (P1), the rank orders (P4, P5, P8) and the forms of the laws (P2, P6, P7). The numeric bands do depend on them.
- Every figure from the web was read through a summarising tool and should be checked against the original before it is used.
