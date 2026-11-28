# Neurochemical palette, colour 1: dopamine (wanting, anticipation, prediction and reward)

Scope and reading notes for the report writer:

- This pass **extends** `/home/claude/research_notes/Grammar of great music/expectation_reward.md` (sections 2, 4 and 5). That file already gives Salimpoor 2011 (caudate ~15 s before a chill, NAcc at the chill), the Ferreri 2019 headline, Cheung 2019/2023, Gold 2019 JNeurosci and Gold 2023, the de Fleurian chills work, Sloboda 1991, Grewe, Kathios 2024 and Madison & Schiölde 2017. Those are **pointed to, not repeated**. New in this pass: Mas-Herrero et al. 2021 (TMS), Shany et al. 2019, Salimpoor et al. 2013, Mas-Herrero et al. 2014, Martínez-Molina et al. 2016, Gold et al. 2019 PNAS (press account only), Solberg & Dibben 2019 (the EDM drop) and Egermann et al. 2015 (cross-cultural).
- **Reading route.** Every source in this pass went through a summarising fetch tool. Full text went through it for Mas-Herrero 2021, Shany 2019, Salimpoor 2013, Mas-Herrero 2014, Martínez-Molina 2016, Solberg & Dibben 2019 and Egermann 2015. **Ferreri 2019 and Gold 2019 PNAS were read only through press releases**, because PMC and doi.org were blocked. **Every exact figure below is to be checked against the original before it goes into a rule file.**
- **Title correction.** "Musical reward prediction errors engage the nucleus accumbens and motivate learning" is **Gold, Mas-Herrero, Zeighami, Benovoy, Dagher & Zatorre, PNAS 116(8): 3310–3315 (2019)** ([PolyPublie record](https://publications.polymtl.ca/43352/)). It is not the 2019 J Neurosci paper, which is the inverted-U study already in expectation_reward.md.
- **Labels.** MEASURED = a study reports data. THEORY ONLY = a published model states it. OUR INFERENCE = derived here; no source states it. **Location tags:** [NOTES] = pitch, rhythm, harmony, form, tempo. [SOUND/PERF] = loudness, timbre, texture, production, performance timing. [CONTEXT] = familiarity, preference, trait, culture, setting. [MIXED] = cannot be separated in the study.
- No TheSession.org data was opened or used. No figure from the project's withdrawn studies (judging run 10, `studies/session_lab`, `studies/gates_strengthened`, `studies/transfer`, `studies/next_tests` t4) appears here. Nothing was downloaded.

---

## 1. Causal evidence that dopamine and reward circuits drive musical pleasure, its size, and its time course

### Takeaway
Three kinds of causal evidence now agree: drugs (Ferreri 2019), brain stimulation (Mas-Herrero 2021) and lesion-like natural variation (specific musical anhedonia). Reward-circuit function moves musical pleasure, chills and willingness to pay in both directions. The effects are moderate, not huge. Fronto-striatal TMS shifted liking with d ≈ 0.8, and wanting and chills with d ≈ 0.5. Chill time went from about 4.9% of rating time under inhibition to 7.4% under excitation. Wanting and liking separate in time. NAcc activity in the ~10 s **before** a pleasure change predicts willingness to pay. NAcc activity **at** the change predicts liking. NAcc coupling with auditory cortex carries the value of the music.

### Cited Findings

**Pharmacology (Ferreri 2019; the headline is in expectation_reward.md, details only via press)**
- 27 participants; three sessions at least a week apart (levodopa, risperidone, lactose placebo). Stimuli were the participants' own favourite songs plus ten Spanish and international pop singles (Alejandro Sanz, Katy Perry, Taylor Swift, One Direction and others). A monetary win/lose task was the non-music control. Levodopa raised electrodermal arousal and risperidone lowered it, relative to placebo. Willingness to spend own money was higher under levodopa than under risperidone. Risperidone, unlike levodopa, impaired chills. MEASURED [MIXED: real recordings, own favourites]. **Press release only: no doses, means or effect sizes were available** — [UB Institute of Neurosciences press page](https://www.neurociencies.ub.edu/?p=828); [PubMed record](https://pubmed.ncbi.nlm.nih.gov/30670642/)

**Brain stimulation (Mas-Herrero, Dagher, Farrés-Franch & Zatorre 2021, J Neurosci 41(17): 3889–3899)**
- Design: 18 non-musicians recruited, 17 analysed. Within-subject excitatory iTBS, inhibitory cTBS and sham over left DLPFC, at least 24 h apart, combined with fMRI. Each session used 5 self-selected favourites and 10 experimenter-selected pop songs (songs a participant owned were dropped). Excerpts were 45 s, rated in real time: 1 neutral, 2 low, 3 high, 4 chill. Experimenter-selected songs could be bought in an auction. MEASURED — [Mas-Herrero et al. 2021, full text PDF (CC BY-NC-SA 4.0)](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download); [record](https://diposit.ub.edu/items/1c19c804-6f7f-489d-ae16-b88dd9e16c0c/full)
- Liking (duration-weighted rating, % change from sham): main effect of stimulation F(1,16) = 7.85, p = .01, **d = 0.81**. It did not differ between self-selected and experimenter-selected music (F = 1.15, p = .30). MEASURED [CONTEXT-independent within this sample] — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- Share of rating time at each level (none / low / high / chill): iTBS 22.18 / 37.3 / 33.14 / **7.38%**; sham 21.96 / 39.10 / 33.79 / **5.17%**; cTBS 25.73 / 36.77 / 32.62 / **4.87%**. MEASURED — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- Wanting (willingness to pay), iTBS vs. cTBS relative to sham: t(16) = 2.04, p = .029 one-tailed, **d = 0.50**. Number of chills d = 0.51; time in chills d = 0.57. MEASURED — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- **Time windows.** "Experience" = events locked to each button press marking a pleasure change. "Pre-experience" = the **10 s before** the press. The window was chosen to match the mean duration of a rating level, **14.94 s (SD 4.64)**. MEASURED (design parameter) — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- **Wanting/liking dissociation in time.** Pre-experience NAcc change (iTBS minus cTBS) predicted the change in willingness to pay: **R² = 0.47**. Experience-phase NAcc change predicted the change in liking: **R² = 0.44**. Pre-experience NAcc predicted wanting better than experience NAcc did (Steiger Z = 1.73, p = .042). Experience NAcc predicted liking better than it predicted wanting (Z = 1.72, p = .042). Only the NAcc, among the reward ROIs, showed these links. Largest single ROI effect: **left caudate in the pre-experience window**, t(16) = 3.40. MEASURED — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- **Auditory–reward coupling carries the hedonic change.** Right STG–right NAcc coupling during experience predicted the change in liking (R² = 0.40). The pre-experience effect was not significant (R² = 0.19). DLPFC coupling with NAcc, caudate and vmPFC in the pre-experience phase predicted liking change (R² 0.41–0.59). Dopamine was not measured directly (authors' caveat). MEASURED — [same](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)

**Value of new music (Salimpoor et al. 2013, Science 340: 216–219)**
- 60 **unfamiliar** 30-s excerpts, chosen with recommendation software (Pandora, Last.fm) to suit each participant, "to minimize explicit predictions". In an iTunes-like auction participants bid their own money ($0, $0.99, $1.29, $2). **Right NAcc activity accounted for 33% of the variance in amount bid; right caudate added about 10%.** Auditory cortex (STG) activity alone did **not** predict value, but **NAcc–STG coupling rose with bid**, as did caudate–posterior STG coupling. MEASURED [NOTES+SOUND of real tracks; CONTEXT: unfamiliar]. **N is unclear in the summary (19 recruited; 11 or 13 analysed): check** — [Salimpoor et al. 2013 PDF](https://www.zlab.mcgill.ca/publications/docs/Science-2013-Salimpoor-216-9.pdf)

**Reward prediction errors (Gold et al. 2019 PNAS; press account only)**
- 20 volunteers in fMRI. They chose between arbitrary cues (a colour, then a direction), each with a probability of yielding a **consonant (pleasant) or dissonant (unpleasant)** music excerpt. A learning model computed a reward prediction error (RPE) per choice. NAcc activity tracked the music-elicited RPEs, and how closely it tracked them explained individual differences in learning rate. Participants learned to choose the cues that led to consonant music. MEASURED [NOTES if dissonance was made by pitch changes; the press account does not say how]. **No statistics available in what was read** — [Neuroscience News press account](https://neurosciencenews.com/music-reward-unexpected-10724/); [record](https://publications.polymtl.ca/43352/)
- The press release calls this the first evidence that music-elicited RPEs "cause" pleasure. The abstract (as relayed) states a correlation with NAcc activity, so read it as **music works as a reinforcer, like money or food**. MEASURED (relayed) — [same](https://neurosciencenews.com/music-reward-unexpected-10724/)

**Within-music surprise in the NAcc (Shany et al. 2019, SCAN 14(4): 459–470; reanalysis of Singer et al. 2016)**
- 40 volunteers, 28–31 usable fMRI datasets per piece. Three solo piano works: Glass "The Hours", Mussorgsky "Night on Bald Mountain" (piano) and Ligeti *Musica Ricercata* 1–2. Surprise was **not modelled**: 20 trained musicians marked surprising onsets, and the number of judges marking an event was its surprise rank. Event-related design with 1-s events. MEASURED [MIXED: the authors say surprises came from "musical structure and/or performance cues"] — [Shany et al. 2019 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)
- Surprises raised continuous **arousal** in all three pieces (e.g., Glass χ²(2) = 19.32, p < .001). They modulated **valence increases** in all three, and valence decreases in two. MEASURED — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)
- NAcc main effect of surprise: Ligeti ηp² = 0.26, Glass ηp² = 0.12, Mussorgsky n.s. **Pleasantness group × surprise interaction** in the NAcc: Glass ηp² = 0.15, Mussorgsky ηp² = 0.13. Only the **high-pleasantness** listeners (k-means on valence ratings) showed a NAcc surprise response. Their group difference for high-surprise events in Mussorgsky was g = 1.21. Right STG showed no such interaction. Surprise-related NAcc–STG coupling was stronger in the high-pleasantness group in Glass only (g = 1.28). Caudate body responded to surprise in Glass and Ligeti. MEASURED — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)
- Authors' limits: three Western piano pieces; subjective surprise of the scanned listeners was never measured; ratings came from a later repeated hearing; groups were not randomised; several contrasts were uncorrected. MEASURED (limitations) — [same](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)

**Time course, already established (pointed to)**
- Caudate dopamine/BOLD rises in the ~15 s before a chill, and NAcc peaks at the chill. Caudate binding change correlated with the number of chills (r ≈ .71) and NAcc change with pleasure (r ≈ .84). MEASURED, 10 selected listeners, own music — [Salimpoor et al. 2011](https://www.zlab.mcgill.ca/publications/docs/salimpoor_2011_nn.pdf), via expectation_reward.md §4–5

### Inferences
- The two time scales in the literature converge. Salimpoor 2011's caudate ramp is ~15 s. Mas-Herrero 2021 chose a 10-s anticipatory window to match a mean pleasure-level duration of ~15 s, and its largest TMS effect sat in the caudate in that window. A working **anticipation time constant τ_A ≈ 10–15 s** for the "wanting" ramp is reasonable. It is a design choice and a correlational window, not a fitted constant. OUR INFERENCE
- The palette should keep **two dopamine channels**. **Wanting** (caudate/NAcc, pre-event, measured by willingness to pay) is driven by a build towards an expected arrival. **Liking at the event** (NAcc at the moment, measured by real-time pleasure) is driven by the prediction error and its resolution. They respond to different note-level features and can be dosed separately. OUR INFERENCE, from the MEASURED dissociation in Mas-Herrero 2021
- **Reward value lives in coupling, not in auditory cortex alone** (Salimpoor 2013; Mas-Herrero 2021; Shany 2019; Martínez-Molina 2016, below). For a notes-only engine this means a structurally rich passage is not rewarding in itself. Reward needs a listener for whom the auditory model's predictions are connected to value. That is an individual gain term, not a property of the notes. OUR INFERENCE
- **Dose scale.** The strongest non-drug manipulation available (fronto-striatal TMS) moved chill time by about 2.5 percentage points (4.9% to 7.4%) and liking by d ≈ 0.8. Any note-level effect on chills is likely to be of this order or smaller, consistent with the de Fleurian AUC of 0.597. OUR INFERENCE

### Gaps
- Ferreri 2019 doses, pleasure means, willingness-to-pay amounts and effect sizes were **not read**: PMC was behind a browser check, and the doi link was blocked. They must be taken from the original (doi: 10.1073/pnas.1811878116) before any figure is used.
- Gold 2019 PNAS statistics, the learning model (Rescorla-Wagner or Q-learning), learning rates and the way dissonance was produced were **not read**. Only the press account was available.
- No PET study was found that measures dopamine release at note or event resolution. PET time resolution is minutes. The ~15 s caudate ramp is fMRI BOLD and is correlational.

---

## 2. Note-level triggers of dopaminergic reward: which are in the NOTES, which in SOUND/PERFORMANCE, and how big

### Takeaway
The triggers with neural or physiological evidence divide in two. **Notes-level:** prediction error of melodic and harmonic events (IC under low entropy, low IC under high entropy), consonance versus dissonance as an outcome, sudden harmonic change, the appoggiatura, and the rhythmic signal of an arrival (snare roll, polyrhythm, withheld downbeat). **Sound-level:** loudness, spectral flux, filter opening, bass removal and return, new instruments and solo entries. In the one controlled study of the EDM "drop", skin conductance at the drop tracked **spectral flux (ρ = .83)** and amplitude (ρ = .61), sound features, more than mode or beat clarity. The notes-level drivers are real but small and heavily gated by the listener: Shany's NAcc surprise effect appeared only in listeners who found the piece pleasant.

### Cited Findings
- **Already established (pointed to):** sudden harmonic change → shivers and appoggiatura → tears (Sloboda 1991) [NOTES]; solo-voice entry and loud-to-quiet shifts → chills (Grewe) [SOUND/PERF + NOTES]; melodic entropy as the top chill predictor, with IC rising at onset (de Fleurian 2024, AUC 0.597) [NOTES]; loudness, roughness and flux rising round chill onsets but discriminating poorly [SOUND]; surprise × uncertainty surface (Cheung 2019/2023; Gold 2019/2023) [NOTES]. MEASURED — see [expectation_reward.md](/home/claude/research_notes/Grammar%20of%20great%20music/expectation_reward.md) §2, §4, §5
- **Unexpected events in real piano music** raise arousal, modulate valence and engage the NAcc and caudate, but the NAcc effect is conditional on the listener's pleasantness (effect sizes in section 1). The events mixed structural and performance causes and were not typed (harmonic vs. rhythmic). MEASURED [MIXED] — [Shany et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)
- **Consonant vs. dissonant outcomes** work as reward and punishment in a learning task that recruits NAcc RPEs. MEASURED [NOTES: harmony/interval quality; implementation unconfirmed] — [Gold et al. 2019 PNAS, press account](https://neurosciencenews.com/music-reward-unexpected-10724/)
- **The EDM break, build-up and drop** (Solberg & Dibben 2019, Music Perception): 24 listeners, seated, headphones. Four commercial tracks with a break routine plus one control (Madeon "Icarus", 32-s break; Disclosure remix of "Running", 47-s build-up; Vanilla Ace "Ladykiller", 47-s build-up; deadmau5 "Strobe", 97-s break, 69-s build-up). MEASURED — [Solberg & Dibben 2019 PDF](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
  - The authors' definitions: **breakdown** reduces dynamics, texture and structure, often removing the rhythmic framework; **build-up** adds layers back gradually; **drop** is the full groove's return and the musical peak. THEORY ONLY (definitions) — [same](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
  - Build-up devices: "uplifters" that rise in pitch, then fall at the drop [SOUND, with a pitch direction]; drum rolls with rising volume ending in syncopated snare hits and a 5-against-4 polyrhythm [NOTES: rhythm]; withholding the drop by repeating the final measures [NOTES: form]; a long low-pass filter opening and the removal and return of bass and kick [SOUND/texture]; a pause in the groove just before the drop [NOTES: rhythm/rest]. A U-shaped amplitude profile across the four tracks. MEASURED (description) — [same](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
  - **Skin conductance:** main effect of section (drop > breakdown, p < .05; drop > build-up, p < .01; breakdown = build-up). **No track × section interaction.** The ANOVA degrees of freedom as relayed look wrong: check. MEASURED [MIXED] — [same](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
  - SCR correlations with acoustic features across tracks: **spectral flux ρ = .832, amplitude ρ = .607, spectrum ρ = .615**. RMS energy, brightness, roughness, **beat clarity and mode were not significant**. MEASURED [SOUND] — [same](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
  - Pleasure ratings did not differ by track (Friedman n.s.; Track 2, the one with the most explicit build cues, had the highest mean, 3.17). Pleasant bodily sensations were reported by 25–46% depending on track; 11 of 13 who described sensations for Track 2 tied them to the build-up and drop. BMRQ did not predict pleasure or SCR. 75% expected stronger feelings dancing in a club. **The study did not test whether a longer build-up gives a bigger response.** MEASURED [CONTEXT: lab setting] — [same](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
- **Culture-independent arousal drivers:** tempo raised subjective arousal in both Canadian and Mbenzélé (Congo) listeners. Spectral centroid, pitch and tempo raised skin conductance level in both groups (details in section 4). MEASURED [NOTES: tempo, pitch height; SOUND: centroid] — [Egermann et al. 2015](https://frontiersin.org/articles/10.3389/fpsyg.2014.01341/full)

**Trigger ledger**

| Trigger | Location | Best evidence | Size (as reported) | Label |
|---|---|---|---|---|
| Melodic IC rise under high melodic entropy (chill onset) | NOTES | de Fleurian 2024 (prior notes) | AUC 0.597 | MEASURED |
| High IC when entropy low / low IC when entropy high (pleasure) | NOTES | Cheung 2019/2023, Gold 2019/2023 (prior notes) | β_IC ≈ −0.31, β_H ≈ −0.14, β_IC×H ≈ −0.10 to −0.12 (Cheung 2023) | MEASURED |
| Musician-annotated surprise in real piano music (NAcc) | MIXED | Shany 2019 | ηp² 0.12–0.26 main; group g ≈ 1.2 | MEASURED |
| Consonant vs. dissonant outcome as reward (NAcc RPE) | NOTES (probably) | Gold 2019 PNAS | not read | MEASURED (press) |
| Sudden harmonic change → shivers; appoggiatura → tears | NOTES | Sloboda 1991 (prior notes) | % not read | MEASURED (self-report) |
| Drop after break/build-up (SCR) | MIXED, mostly SOUND | Solberg & Dibben 2019 | flux ρ = .83; amplitude ρ = .61; mode and beat clarity n.s. | MEASURED |
| Solo entry, loud→quiet, new instrument | SOUND/PERF (entry partly NOTES: texture/form) | Grewe; de Fleurian review (prior notes) | not read | MEASURED |
| Tempo, pitch height → arousal (cross-cultural) | NOTES | Egermann 2015 | model coefficients not relayed | MEASURED |
| Delayed resolution (dominant prolongation), rising pitch line, increasing note density, theme return | NOTES | **No direct reward-circuit study found** | none | THEORY ONLY (Huron/Meyer, prior notes) |

### Inferences
- The **drop** can be split. Its notes-level skeleton is a form event (a withheld downbeat, repeated final bars), a rhythmic event (a roll accelerating in density, a polyrhythm, a rest just before beat one) and a register event (pitch rising through the build, then a fall or reset at the arrival). Its sound-level body is texture, filter and bass. The best physiological correlate (spectral flux) is a sound feature. Luthier can write the skeleton, but the measured physiological dose mostly comes from the arrangement. OUR INFERENCE
- In notation, the nearest analogues of a "break" are (a) thinning the melody to long notes and removing the rhythmic drive, (b) a rest or held note on the beat before the arrival, and (c) a harmonic pedal or dominant prolongation that raises entropy about *when* the tonic arrives without changing *what* arrives. OUR INFERENCE
- **Surprise is not reward until the listener is already enjoying the piece** (Shany's gating). In the equation (section 5) this becomes a multiplicative hedonic-state term: a surprise inside a passage the listener dislikes adds arousal but no NAcc reward. OUR INFERENCE, from MEASURED
- Delayed resolution, a rising line, increasing density and theme return are mainstays of music theory, but **this pass found no study tying them to a dopaminergic or NAcc measure at the note level**. Their place in the palette rests on theory plus the general anticipation-window result. OUR INFERENCE

### Gaps
- No study found that types reward-circuit responses by event class (harmonic vs. melodic vs. rhythmic surprise) within the same listeners.
- No study found on appoggiaturas or delayed cadences with fMRI, PET or SCR at the event.
- No controlled manipulation of a build-up in *notes* (same timbre, same loudness, pitch line and density varied) with physiological outcomes was found.

---

## 3. Dose-response: anticipation length, surprise size, satiation with repetition, habituation within a song

### Takeaway
The dose-response curves are mostly **unmeasured**. For surprise size, the best available curve is the IC × entropy surface. Its main IC effect is inverted-U in Gold 2019 but linear negative in Gold 2023 (both in prior notes). For **anticipation length**, no study varies build-up duration and measures reward. The only constraints are the ~10–15 s windows in section 1 and the 47–69-s commercial EDM build-ups, which were not compared. For **repetition**, liking falls across massed repeats (Gold 2019 Study 2) and follows an inverted-U over 0–16 spaced exposures (Kathios 2024), but rises monotonically over 28 spaced daily-life exposures (Madison & Schiölde 2017). **Within-song habituation of wanting has not been measured.**

### Cited Findings
- **Surprise size:** liking is inverted-U on mean duration-weighted IC (linear β = −0.21, quadratic β = −0.09, R² = .263), and on entropy (Gold 2019). In fMRI (Gold 2023) the IC effect was linear negative only (quadratic n.s.), with the IC × entropy saddle replicated (R² = .496). MEASURED [NOTES] — [Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811); [Gold et al. 2023](https://frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1209398/pdf) (both via expectation_reward.md §2)
- **Massed repetition:** across 7 successive hearings liking fell, with no IC × repetition interaction (p = .38). MEASURED [CONTEXT: exposure] — [Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811) (via prior notes)
- **Spaced repetition:** inverted-U in liking over 0–16 exposures to novel-scale melodies, in US and Chinese samples ([Kathios et al. 2024](https://par.nsf.gov/servlets/purl/10516817)). Monotonic rise over 28 daily-life exposures, no complexity interaction ([Madison & Schiölde 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5374342)). MEASURED [CONTEXT] (via prior notes)
- **Familiarity is not required for striatal value signals:** NAcc predicted 33% of the bid variance for music chosen to be unfamiliar ([Salimpoor 2013](https://www.zlab.mcgill.ca/publications/docs/Science-2013-Salimpoor-216-9.pdf)). The TMS effect did not differ between own favourites and experimenter-chosen songs (F = 1.15, p = .30) ([Mas-Herrero 2021](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)). MEASURED [CONTEXT]
- **Chill-eliciting studies select familiar favourites:** Salimpoor 2011 used participants' own music, and Grewe's chills were more likely in listeners who knew the music. MEASURED [CONTEXT] (via prior notes)
- **Build-up length:** commercial EDM build-ups of 47–69 s were all followed by a drop-phase SCR increase with no track × section interaction, and length was not tested as a factor. MEASURED (null of a different question) — [Solberg & Dibben 2019](https://eprints.whiterose.ac.uk/145911/1/Solberg%26Dibben2019.pdf)
- **Anticipation window:** ~15 s caudate ramp (Salimpoor 2011); 10-s pre-experience window matched to 14.94-s mean rating-level duration, carrying wanting (R² = .47) (Mas-Herrero 2021). MEASURED (correlational windows) — [Mas-Herrero 2021](https://diposit.ub.edu/bitstreams/bce14833-c6f3-412b-9e41-4e4d10c535f2/download)
- **Theory:** prediction errors are only useful where things are predictable, so pleasure peaks in "optimal zones" of predictability and uncertainty (precision weighting). THEORY ONLY — [Vuust et al. 2022](https://discovery.ucl.ac.uk/10148463/8/Friston_Vuust_et_al_NRN.pdf) (via prior notes)

### Inferences
- **Anticipation length should saturate, not grow without limit.** A leaky integrator with τ_A ≈ 10–15 s reaches about 63% of its ceiling at τ_A and about 95% at 3τ_A (≈ 30–45 s). On this model a build longer than ~45 s adds little wanting unless it raises the build rate. The 47–69-s EDM build-ups sit at or past saturation, which may be why their lengths made no difference. OUR INFERENCE (testable; section 5)
- **Precision weighting implies an optimum:** a build too long or too uniform lowers entropy about the arrival's timing (the listener knows exactly when it comes), so the arrival's prediction error shrinks. A build too short never charges the wanting channel. The optimum is where the build makes the arrival's **content** certain but its **moment** slightly uncertain. Examples: a withheld downbeat, an extra repeated bar, a rest. OUR INFERENCE, from THEORY ONLY (Vuust) and MEASURED (Solberg & Dibben's withholding devices)
- **Habituation within a song** can be modelled two ways: (a) automatically, through IDyOM-STM learning, which lowers the IC of each repeat; (b) through an explicit gain decay on repeated build-arrival patterns. Gold's null IC × repetition interaction suggests (b) is needed as a separate term: liking fell across repeats beyond what any IC change explains. OUR INFERENCE
- Massed versus spaced repetition gives two time constants: a fast within-session satiation (minutes; Gold Study 2) and a slow across-days familiarity gain (weeks; Madison & Schiölde) that eventually turns down (Kathios). OUR INFERENCE

### Gaps
- **No study found** that manipulates build-up duration, surprise size at a fixed context, or the number of chorus repeats within a song, and measures NAcc/caudate response, chills or willingness to pay.
- **No study found** on how fast dopaminergic wanting habituates within one song (for example, the second against the fourth chorus).
- The Kathios inverted-U peak (number of exposures at maximum) was not extracted in the prior or present reading.

---

## 4. Individual and cultural variation: anhedonia, familiarity, preference, unfamiliar music from another culture

### Takeaway
Variation between listeners is large, and part of it is a **music-specific** reward gain. People with specific musical anhedonia recognise musical emotions normally, show normal monetary reward responses, yet show no skin-conductance or heart-rate link to musical pleasure, a weaker NAcc response to music and weaker NAcc–right STG connectivity. Reward sensitivity (BMRQ) explains about 23–40% of the variance in pleasure measures. Across cultures, **arousal** responses to tempo and pitch height are shared, but **valence** responses are not. Nothing in this pass tests whether *anticipatory* (caudate) responses arise for an unfamiliar culture's music.

### Cited Findings
- **Musical anhedonia, behaviour and physiology (Mas-Herrero et al. 2014, Current Biology).** 1,029 students screened with the BMRQ. 30 selected: 10 anhedonic, 10 average, 10 hyperhedonic, with BMRQ means 58.3, 72.4 and 89.8. In anhedonics, skin conductance did not rise with pleasure rating (t(9) = 0.88, n.s.) and neither did heart rate (t(9) = 0.24), against t ≈ 3.3–6.0 in the other groups. Monetary-reward SCR showed no group difference. All groups recognised happy, sad, scary and peaceful music above chance, with no group differences. BMRQ predicted chill intensity (R² = .30) and liking (R² = .29). MEASURED [CONTEXT: trait]. **Prevalence was not reported in this paper** — [Mas-Herrero et al. 2014 PDF](https://www.ub.edu/brainvitge/wp-content/uploads/2014/12/Mas_Current_Biology_2014.pdf)
- **Musical anhedonia, brain (Martínez-Molina et al. 2016, PNAS).** 45 non-musicians, 15 per group (anhedonic BMRQ ≤ 65; average 66–87; hyperhedonic > 87). Group × task (music vs. gambling) interaction in bilateral NAcc (ROI p = .03). Anhedonics differed from average (t(28) = 2.65) and hyperhedonic (t(28) = 2.44) listeners for music. Monetary feedback did not differ (all p > .2). STG activation to music did not differ. NAcc–right STG connectivity: hyperhedonic > anhedonic, p = .02. BMRQ against pleasure: R² = .40 (% high-pleasure responses), .38 (liking), .29 (chill intensity), .13 (chill duration), .11 (SCR slope). BMRQ test–retest r = .94. The paper says only "a small percentage" of people are affected. The screening numbers as relayed (2,600 screened, 111 retested) should be checked. MEASURED [CONTEXT: trait] — [Martínez-Molina et al. 2016 PDF (mirror)](https://Www.Gwern.net/doc/music/music-distraction/2016-martnezmolina.pdf); [PubMed](https://pubmed.ncbi.nlm.nih.gov/27799544/)
  - Cohen's d ≈ 1.0 and 0.9 for the NAcc group differences were computed from the t values by the summarising tool, not reported in the paper. OUR INFERENCE (derived; check)
- **Preference gating within a piece:** listeners who found a piece pleasant showed NAcc responses to its surprises; those who did not showed none ([Shany 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6523415)). Pleasantness groups did not differ in musical experience. MEASURED [CONTEXT]
- **Cross-cultural physiology (Egermann, Fernando, Chuen & McAdams 2015, Frontiers in Psychology).** 40 Canadian and 40 Mbenzélé (Congo) listeners heard 8 Pygmy vocal pieces and 11 Western orchestral or film excerpts (29–99 s). Measures: continuous valence and arousal, SCL, SCR, heart rate, respiration and EMG. MEASURED — [Egermann et al. 2015](https://frontiersin.org/articles/10.3389/fpsyg.2014.01341/full)
  - **Shared:** Canadians' arousal ratings of Western music predicted Mbenzélé arousal ratings. High-arousal Western music raised SCL and respiration in both groups (heart rate in both, a trend in Mbenzélé). Tempo raised subjective arousal in both. Spectral centroid, pitch and tempo raised SCL in both. MEASURED [NOTES: tempo, pitch; SOUND: centroid]
  - **Not shared:** valence (no cross-group relationship). Mbenzélé music produced no cross-group similarity. SCR and zygomatic responses appeared only in Canadians. Each group rated its own music as more arousing. MEASURED [CONTEXT: culture]
  - The authors conclude that arousal responses "appeared to be based on rather universal, culturally independent response mechanisms", while valence is culturally learned. Chills were not measured. THEORY ONLY (authors' interpretation) — [same](https://frontiersin.org/articles/10.3389/fpsyg.2014.01341/full)
- **Prediction → liking survives removal of enculturation:** with a novel (Bohlen-Pierce) scale, grammatical endings were preferred, and the same shapes held in a Chinese sample (Kathios 2024). MEASURED [NOTES, statistical learning] — [Kathios et al. 2024](https://par.nsf.gov/servlets/purl/10516817) (via prior notes)
- IC is culture-relative: a Western-trained model finds Chinese folk song more surprising (1.72 vs. 1.34 bits/note) (Pearce 2018, via prior notes). MEASURED [NOTES × CONTEXT] — [Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749)

### Inferences
- The palette needs an explicit **listener gain s_i ≥ 0** on the dopamine channel, separate from arousal. Anhedonia shows that the auditory model (emotion recognition, STG response) can be intact while the reward gain is near zero. Music written "from the notes alone" can therefore only promise a reward *conditional on a listener with normal s_i*. OUR INFERENCE, from MEASURED
- For unfamiliar music from another culture, the evidence predicts: **arousal-type build cues** (tempo rise, pitch height, density) will act; **prediction-error reward** will act only to the extent that the listener's schema (LTM) or the piece's own repetition (STM) makes the events predictable. This suggests that **in-piece statistical learning (STM) is the culture-neutral route to dopamine**: a song that teaches its own patterns quickly can reward a foreign listener, while one that relies on corpus-specific expectations cannot. OUR INFERENCE, from MEASURED (Egermann; Kathios; Pearce)
- Familiarity enters twice: it raises veridical predictability (more accurate anticipation, more chills; Grewe, Salimpoor 2011) and lowers prediction error (satiation; Gold Study 2). That is the root of the inverted-U over plays. OUR INFERENCE

### Gaps
- **Prevalence of specific musical anhedonia** was not found in the papers read. A figure often quoted elsewhere (a few percent) is not used here because no source read in this pass states it.
- No study found that measures caudate/NAcc anticipation, or chills, in listeners hearing an unfamiliar culture's music.
- No study found on musical anhedonia with symbolic (score) analysis of which note events fail to reward.

---

## 5. Proposed notes-to-response equations, parameters, and testable ideas

### Takeaway
Everything in this section is **OUR INFERENCE** unless a parameter is marked as taken from a source. The model has two dopamine channels: a slow **wanting** integrator driven by build cues, with a ~10–15 s time constant, and a fast **event reward** driven by the IC × entropy surface. Anticipation multiplies the event reward, and a habituation gain and a listener gain scale the whole. Every parameter can be fitted on open listener data. On the project's own corpora, which hold notes but no listener responses, the model can be tested only through **composition-side predictions**: if composers write for this response, its signatures should be enriched in real music compared with shuffled controls.

### (a) Proposed equations (OUR INFERENCE throughout)

**Inputs computed from the notes alone** (per note or chord event k at onset time t_k, in seconds at the score's tempo):
- IC_k = −log₂ p(event_k | context), and H_k = entropy of the predictive distribution before event k. Both come from an IDyOM-style PPM model, combining a long-term model (corpus LTM, culture-specific) and a short-term model (STM, the piece so far). Melodic and harmonic streams are computed separately: IC_k^mel, IC_k^harm, H_k^mel, H_k^harm. [NOTES]
- b(t) = **build drive**, a weighted sum of notes-level build cues in a sliding window of about 4 s:
  - b(t) = w_p · max(0, pitch slope) + w_d · max(0, onset-density slope) + w_h · harmonic tension (for example, time since the last tonic arrival, or dominant prolongation) + w_r · rhythmic intensification (subdivision level rising, roll-like repetition) + w_H · H^timing(t) (uncertainty about *when* the arrival comes, as distinct from *what*).
  - [NOTES] All of these are computable from a score. Loudness, filter and texture terms (w_L, w_flux) are kept as optional SOUND inputs for arranged audio.

**1. Wanting (caudate/NAcc anticipatory channel)**

  dA/dt = −A(t)/τ_A + g_b · b(t) − Σ_k A(t_k⁻) · ρ · a_k · δ(t − t_k)

- A(t) is the anticipation state. It rises with build drive and decays with time constant τ_A. At an **arrival** event k (a_k = 1 for a structurally marked arrival: a section downbeat, a cadence, a melodic peak; otherwise 0), a fraction ρ of A is "spent".
- Wanting at time t: W(t) = s_i · A(t). Its proxy is willingness to pay or caudate BOLD.
- **τ_A ≈ 10–15 s.** Taken from Salimpoor 2011 (~15 s) and Mas-Herrero 2021 (10-s window; 14.94-s mean level duration). These are correlational windows, so treat τ_A as a prior to be fitted.
- ρ ≈ 0.6–1. A full arrival resets most anticipation (a guess to fit).

**2. Event reward (NAcc consummatory channel)**

  r_k = β₁·IC_k + β₂·H_k + β₃·IC_k·H_k + β₄·IC_k² + β₅·H_k²  (all z-scored within piece)

- Priors from the literature, all standardised and Western-tonal. Cheung 2023 reanalysis of chord pleasantness: β₁ ≈ −0.31, β₂ ≈ −0.14, β₃ ≈ −0.10 to −0.12. Gold 2019 melodies: quadratic terms β₄ ≈ −0.09 and β₅ ≈ −0.06 (Gold 2023: β₄ ≈ 0).
- The negative β₃ encodes the rule "surprise rewards when you were confident; resolution rewards when you were uncertain".
- Separate β sets for melody and harmony. Cheung 2023 found a sensory roughness/dissimilarity term of opposite sign (+0.19), which enters as β_s · S_k [NOTES-derived sensory term] when chords are voiced.

**3. Anticipation-weighted payoff and hedonic gating**

  R_k = s_i · G(n_k) · P(t_k) · r_k · (1 + κ · a_k · A(t_k⁻)/A_max)

- **κ** (anticipation multiplier): how much a charged build amplifies the reward at the arrival. Motivated by caudate anticipation predicting the number of chills and NAcc predicting their intensity (Salimpoor 2011), and by the temporal wanting/liking dissociation (Mas-Herrero 2021). No published value; it must be fitted. **κ = 0 is the null hypothesis** that builds add nothing beyond IC/H.
- **P(t)** (hedonic-state gate, 0–1): a running average of recent r_k, or the listener's current pleasantness. It encodes Shany 2019: surprise drives the NAcc only in listeners already enjoying the piece. With P = 1 it reduces to the plain surface.
- **G(n)** (habituation gain): n_k is how many times the same build-arrival pattern (same section type, same approach) has already occurred in this listening. G(n) = exp(−n/N_hab). It is separate from STM-driven IC decline, because Gold 2019 Study 2 found no IC × repetition interaction. N_hab is unknown; a prior of 3–6 repeats is a guess.
- **s_i** (listener reward gain): a BMRQ-like trait. It is about 0 for specific musical anhedonia and leaves arousal intact. BMRQ explains R² ≈ .23–.40 of the pleasure measures (Martínez-Molina 2016).

**4. Predicted momentary reward signal and song-level summaries**

  R(t) = Σ_k R_k · h(t − t_k) + λ · W(t)

- h is a short response kernel (a canonical HRF if fitting BOLD; a 1–4-s window if fitting continuous ratings, as Shany used).
- λ weights the wanting channel in the combined pleasure signal.
- Song-level dopamine "dose" summaries for Luthier:
  - D_want = ∫ W(t) dt / duration (mean wanting);
  - D_peak = Σ_k R_k over arrivals (payoff);
  - chill-likelihood = logistic(c₀ + c₁·max_k R_k + c₂·H^mel in the 4 s before the peak), with c₂ > 0 matching de Fleurian 2024 (entropy as the top predictor).

**5. Across plays (repeat listening)**

  Liking(m) ∝ (1 − e^(−m/m_learn)) · e^(−m/m_sat)

- m = number of spaced exposures. This is an inverted-U in m when m_sat is finite (Kathios 2024) and near-monotonic when m_sat ≫ the range tested (Madison & Schiölde, 28 spaced exposures). Massed repeats use the within-session G(n) instead.

**How each parameter could be fitted**

| Parameter | Meaning | Prior / source | Fit on |
|---|---|---|---|
| τ_A | wanting time constant | 10–15 s (Salimpoor 2011; Mas-Herrero 2021) | continuous pleasure ratings or chill timestamps against build drive b(t): maximise the likelihood of chill onsets over τ_A in 2–60 s |
| g_b, w_p, w_d, w_h, w_r, w_H | build gain and weights | none | the same, with L1 penalty; compare a notes-only fit against notes + loudness |
| β₁–β₅ | event-reward surface | Cheung 2023; Gold 2019/2023 | event-level ratings (Cheung/Gold style) |
| κ | anticipation multiplier | 0 (null) | chill intensity or rating jump at arrivals, regressed on A(t_k⁻) controlling for r_k |
| ρ | anticipation spent at arrival | 0.6–1 | rating decay after arrivals |
| N_hab | within-listen habituation | 3–6 repeats (guess) | rating at the n-th chorus arrival, controlling for STM IC |
| P(t) | hedonic gate | Shany 2019 | interaction of running pleasantness × IC in event-level NAcc or ratings |
| s_i | listener reward gain | BMRQ | per-listener random slope |
| m_learn, m_sat | exposure curve | Kathios 2024; Madison & Schiölde 2017 | multi-session liking data |

**Open listener datasets that could fit these (licences unconfirmed, not downloaded):**
- the de Fleurian et al. 2024 chills dataset (1,019 pieces, 1,806 timestamped chill onsets; audio-based, melody auto-extracted) — [bioRxiv](https://www.biorxiv.org/content/10.1101/2024.10.02.616280.full.pdf); **licence unconfirmed**;
- the ChiM chills corpus (track list) — [de Fleurian & Pearce 2021](https://rcastoragev2.blob.core.windows.net/0695c63ed1e5b482bf323b2bf1d15ab4/PMC8323431.pdf); **licence unconfirmed**;
- the Gold 2019/2023 and Cheung 2019 stimulus and rating sets, if shared; **availability and licence unconfirmed**.

None of these was found paired with scores or MIDI under a confirmed licence. **No dataset was found pairing physiological or neural recordings with symbolic scores under a confirmed machine-processing licence.** This is a gap.

### (b) TESTABLE IDEAS

The project's corpora (Hooktheory clips, Essen, the 3/4 and 6/8 lead sheets, OpenScore Lieder) hold **notes but no listener responses**. The corpus rows therefore test the *composition-side* prediction: if songs are shaped by this response, its signatures should appear more often than in matched shuffles. Licences: OpenScore Lieder CC0 (confirmed in the project's SUMMARY); Essen, the Hooktheory clips' source and the lead sheets **licence unconfirmed** (per SUMMARY). Use for internal analysis only until confirmed.

| # | Variable | Expected direction or value | How to count or test | What would refute it | Label |
|---|---|---|---|---|---|
| 1 | Duration (s, at notated tempo) of the build window before a section arrival or global melodic peak: the contiguous span with positive pitch slope and/or rising onset density | Mode near 8–20 s (≈ τ_A to 1.5 τ_A); few builds > 45 s in song melodies | Hooktheory clips with section labels; Lieder (tempo marks to seconds); compare with random windows ending on non-arrival downbeats | No mode, or mode indistinguishable from random windows, or mode < 4 s | OUR INFERENCE (τ_A prior from MEASURED windows) |
| 2 | Arrival IC dip after raised entropy: IC of the first strong-beat melody note of a chorus or cadence minus mean IC of the preceding 8 notes, split by preceding mean entropy (top vs. bottom tercile) | Arrival IC lower than baseline, and the dip larger when preceding entropy is high (the "resolve when uncertain" quadrant) | IDyOM-style PPM (LTM on Essen + Lieder, STM per song) on Hooktheory and Lieder; control = shifted pseudo-boundaries | No dip, or dip unrelated to preceding entropy | OUR INFERENCE, from MEASURED (Cheung/Gold surface; Sears 2018 in prior notes) |
| 3 | Rewarding-quadrant share: fraction of note duration with (IC top quartile & H bottom quartile) or (IC bottom quartile & H top quartile) | Above the value for pitch-shuffled-within-bar and bar-shuffled versions of the same melodies | Essen (German and Chinese separately), Lieder, Hooktheory | Real ≤ shuffled in all corpora | OUR INFERENCE |
| 4 | Appoggiatura enrichment at melodic peaks: share of phrase or song high points that are accented non-chord tones resolving by step, divided by the same share for all strong-beat notes | Ratio > 1 | Lieder (harmony from the piano part); Hooktheory (melody + chords) | Ratio ≤ 1 | MEASURED trigger (Sloboda, self-report); corpus prediction OUR INFERENCE |
| 5 | Unexpected-harmony placement: harmonic IC of each chord against harmonic entropy over the preceding 4 chords | High-IC chords occur after low-entropy (stable) stretches more often than chance (negative correlation of IC_k with H_{k−4..k−1} among top-decile IC chords) | Hooktheory chords; Lieder piano reductions | Correlation ≥ 0, or no different from chord-order shuffles | OUR INFERENCE, from MEASURED (Cheung) |
| 6 | Timing uncertainty before arrivals: rest, held note or extra repeated bar in the bar before a chorus or final-cadence downbeat ("withheld arrival") | Enriched before section arrivals against other phrase starts | Hooktheory; lead sheets (3/4, 6/8); Lieder | No enrichment | MEASURED device (Solberg & Dibben, EDM audio); notes-level analogue OUR INFERENCE |
| 7 | Rising line + densifying rhythm before the global melodic high point: pitch slope and onset-density slope in the 4 bars before it | Both positive, above random 4-bar windows | Lieder, Hooktheory, Essen | Slopes ≤ random | THEORY ONLY (build-up), corpus prediction OUR INFERENCE |
| 8 | Theme return as veridical reward: STM IC at the return of the opening phrase after a contrasting section, minus STM IC at its first statement | Large negative (the return is the most predictable stretch), with LTM IC unchanged | Lieder in ABA or strophic-with-contrast forms | Return STM IC not below that of other repeated phrases | OUR INFERENCE |
| 9 | Within-song counter-habituation: melodic or harmonic novelty (LTM IC, or edit distance to the first chorus) of the last chorus against middle choruses | Last chorus more novel (modulation, extension, new harmony), as if offsetting G(n) | Lead sheets and Hooktheory songs with ≥ 3 choruses | Last chorus no more novel than middle ones | OUR INFERENCE (N_hab untested) |
| 10 | Build-length saturation (listener test) | Rated pleasure or chill probability at the arrival rises with build length up to ~30–45 s, then plateaus | Listening study with notes-only builds rendered in one fixed timbre and loudness (pitch line and density varied); no project data holds this | Monotonic rise past 60 s, or no length effect at all | OUR INFERENCE |
| 11 | Anticipation multiplier κ | κ > 0: chill onsets at arrivals preceded by high A(t⁻) more than by low A(t⁻), with r_k held fixed | de Fleurian 2024 chill timestamps (melody auto-extracted; **licence unconfirmed**) | κ CI includes 0, or AUC gain < 0.01 over IC/H alone | OUR INFERENCE |
| 12 | Notes-only against sound share of the drop response | Notes-only build drive explains less SCR or chill variance than spectral flux and loudness, but more than zero | Requires arranged audio + scores; Solberg & Dibben-type design | Notes-only terms explain nothing once flux and loudness are in | MEASURED (flux ρ = .83) + OUR INFERENCE |
| 13 | Cross-cultural build shape: pitch-slope and density-slope profile before phrase climaxes in German against Chinese Essen songs | Same sign and similar shape in both (arousal cues shared), while arrival IC dips depend on which LTM is used | Essen German and Chinese subsets (**licence unconfirmed**) with culture-specific and swapped LTMs | Build shapes differ in sign between cultures | OUR INFERENCE, from MEASURED (Egermann 2015; Pearce 2018) |
| 14 | STM learning speed as culture-neutral reward: drop in STM IC between the first and second statement of a motif | Steeper in songs that travel across cultures, if a usable survival label exists | Essen tunes found in more than one regional collection against single-region tunes | No difference | OUR INFERENCE |
| 15 | Hedonic gating P(t) (listener test) | IC × running-pleasantness interaction positive for NAcc or ratings; surprise in disliked passages raises arousal only | Event-level rating study; Shany-type design | Surprise reward equal regardless of pleasantness | MEASURED (Shany 2019); model term OUR INFERENCE |

### Inferences
- Rows 1–9 and 13–14 can be run on the project's own symbolic data now. They test whether music is *written* to this model, not whether listeners *respond* to it. Rows 10–12 and 15 need listener data that the project does not hold.
- For Luthier's judge, the first usable outputs are probably three numbers per song: D_want (build charge), D_peak (anticipation-weighted payoff at arrivals) and the rewarding-quadrant share. Each would be weighted only after rows 1–5 show the signatures exist in real songs.

### Gaps
- No published value exists for κ, N_hab, ρ, the build weights or the build-length optimum. Only τ_A and the β surface have literature priors, and those are correlational, Western and small-sample.
- No licence-confirmed dataset pairs listener physiology with scores. The equation's response side cannot be fitted on anything the project holds.
- Every β prior comes from isochronous chord progressions or monophonic flute melodies without words. Sung melody with lyrics, Luthier's actual object, is untested.
