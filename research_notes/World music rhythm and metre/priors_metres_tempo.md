# Cross-cultural rhythm priors, additive metres, and beat-rate limits (rhythm-and-metre pass)

Reading conventions for this file. Every claim carries a label: **MEASURED** (a study or corpus count reports it), **THEORY ONLY** (a published model or analyst states it with no data behind that point), **OUR INFERENCE** (worked out here; no source states it). Every web source in this pass was read through a summarising fetch tool, not as a full original. Treat every exact figure as "to be checked against the original before hard-coding". Items reused from the project's earlier notes (`Grammar of great music/rhythm_metre.md`, `universals_dialects.md`) are marked **[reused]**. Where this pass re-opened the source they are also marked **[rechecked]**. Where it could not, they are marked **[not rechecked]**. Nothing here comes from TheSession.org or from the project's withdrawn studies. The previous report (`Mathematics of fitting words to metre.md`: the level trees, Hayes/maxent, Tan-Lustig-Temperley q table, de Clercq 6/8 tempi, SRDC repeat arithmetic) is assumed and not repeated. It is only pointed to.

## 1. What the integer-ratio priors are, which are universal, and what they imply for triple and compound metre

### Takeaway
In 39 groups across 15 countries, every group's rhythm prior had discrete peaks at small-integer ratios. Isochrony (1:1:1) and 1:1:2 in all three rotations were present everywhere. So were a preference to hear the long interval as the *end* of a cycle and to start after it. Culture-specific peaks (3:3:2, 2:2:3, 7:2:3) are large in standardised terms (d ≈ 2.2 to 2.6) but small in absolute probability mass, at about 1 to 4 percentage points. The universal layer is "few categories, small integers, long interval closes the group". The dialect layer is "which extra categories, and how much weight". For Luthier this means one rule set across metres, with dialect weights on a short list of extra categories.

### Cited Findings
**Jacoby et al. 2024, *Nature Human Behaviour* (39 groups, 15 countries)** [reused, rechecked]
- MEASURED. Task: a three-click cycle whose three intervals sum to 2,000 ms, seeded at random. The listener taps it back, and the tapped version becomes the next stimulus, for 5 iterations. A fast replication at a 1,000 ms cycle was run in 13 groups. — [Jacoby et al. 2024 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. Every one of the 39 groups had modes at 1:1:1 and 1:1:2. The three rotations 1:1:2, 1:2:1 and 2:1:1 were "about equally prominent" within each group. All groups sat closer to small-integer ratios than chance (P < 0.001), at both the 2 s and the 1 s cycle. — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. Long interval last: the rotation with the long interval at the end was the most frequent in **31 of 39** groups, and first taps came immediately after the long interval in **33 of 39**. — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. Isochrony pull: **9 of 22** integer-ratio categories were slightly but significantly displaced toward isochrony. The short interval was lengthened relative to the medium one, for example in 1:2:3, 2:1:3 and 2:2:3. The size is described only as "slight", with no ms or ratio figure in the part read. — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. Culture-specific categories, as mean difference in prior weight [95% CI], Cohen's d:
  - 3:3:2, African and Afro-diasporic groups against the rest: **0.043** [0.035, 0.051], **d = 2.60**.
  - 2:2:3, groups with that rhythm in their tradition (Turkey, Botswana, Bulgaria): **0.011** [0.003, 0.02], **d = 2.17**.
  - 7:2:3, the three Malian groups: **0.0082** [0.007, 0.01], **d = 2.33**.
  — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. The between-group structure has two dimensions, which explain **85.9%** of inter-group divergence (Jensen-Shannon, MDS).
  - Dimension 1 tracks 3:3:2 (r = 0.90) [reused].
  - Dimension 2 correlates with 1:2:3 and 1:3:2 (r = 0.56 and 0.62). The authors say it "partially" embodies the strength of 6/8 rhythms.
  — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED. Other group effects [reused, not rechecked this pass]:
  - University and online samples looked more like the US than local non-student groups did.
  - Musicianship mattered little, except that local musicians differed from students in Mali, Uruguay and Turkey.
  - There was no strong evidence of a language effect.
  — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED (limitation stated by the authors) [reused]: the study used only cyclic three-interval rhythms of about 1 to 2 s, with no melody and no metre longer than one cycle. — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- Licence: the article is **CC BY 4.0**. The licence of its data and code repository is **unconfirmed**: the Methods and data-availability section lay past the part of the page read.

**Jacoby & McDermott 2017, *Current Biology* (US vs Tsimane')**
- MEASURED, read only through a press summary [reused, not rechecked: the PubMed abstract page returned a CAPTCHA]:
  - US and Tsimane' listeners both had priors at simple integer ratios, but different sets of them.
  - The Tsimane' priors matched features of Tsimane' music.
  - US musicians and non-musicians had the same priors.
  — [MIT News 2017](https://news.mit.edu/2017/how-brain-perceives-rhythm-1205); paper record: [PubMed 28065607](https://pubmed.ncbi.nlm.nih.gov/28065607/)
- Gap flagged: which ratios differed between the two groups, the tempo conditions, and the effect sizes were not recovered. Do not cite numbers from this paper until the original is read.

**Corroborating corpus figure** [reused, not rechecked]
- MEASURED. In song recordings from 86 societies, the ratios 1:1, 2:1 and 3:1 make up **86%** of rhythmic bigrams, and every other ratio is under 1%. — [Mehr et al. 2019](https://stevenpinker.com/publications/universality-and-diversity-human-song)

### Inferences
- OUR INFERENCE. Mapping onto Luthier's metres:
  - The universal three-interval categories fill a *cycle of 3 or 4 equal units*. 1:1:1 is a 3/4 bar of quarters, or a 6/8 beat of three eighths. 1:1:2 is a 4-unit cycle (a 4/4 bar of q q h). In 6/8 it fills 4 eighths, so it does not fit inside one dotted-quarter beat or one 6-eighth bar without crossing a beat.
  - Inside triple time, the *two*-interval forms are what matter: 1:2 and 2:1 (q h and h q in 3/4; ♩♪ and ♪♩ in a 6/8 beat). These are exactly the "2:1" bigram that is 86% of the world corpus together with 1:1 and 3:1.
  - So a waltz or 6/8 vocabulary built from 1:1, 1:2, 2:1 and 1:1:1 sits entirely inside the universal layer. No dialect weight is needed for plain 3/4 or 6/8.
- OUR INFERENCE. The second MDS dimension (1:2:3 and 1:3:2, "6/8-like") is the only part of the 2024 result that speaks directly to compound time. Its strength varies by culture, so the *weight* on mixed long-short-medium cells inside a 6/8 beat is a dialect parameter. That is the same "weights change by style" structure the project wants.
- OUR INFERENCE: the long-interval-last bias and triple-metre stress. The bias says a group is heard as *ending* on its longest interval, with the next onset as the start of the next group. In 3/4:
  - In a bar of h q (2:1), the long interval is first. The beat-3 quarter is then grouped with the following downbeat as a pickup.
  - In q h (1:2) the long interval is last, and the bar is self-contained.
  - This supplies a principled reason for **beat 3 of 3/4 to behave as an upbeat to beat 1, more than beat 2 does**. That is exactly the beat-2 vs beat-3 question the previous report left open (its row 5).
  - It predicts that stressed syllables avoid beat 3 more than beat 2, and that phrase-initial unstressed syllables favour beat 3.
  - Not tested in any source read.
- OUR INFERENCE. The isochrony pull (the short interval lengthened) means that sung or performed triple rhythms drift toward evenness. A notes-only judge should not penalise a notated 2:1 that would be *performed* as about 1.8:1. That is performance, not notation.
- OUR INFERENCE: the size of dialect effects. The culture-specific categories move about 1 to 4 percentage points of prior mass with very large d. For a scorer this means dialect terms should be *small additive bonuses* on a shared base distribution. They are not replacements for it.

### Gaps
- The Jacoby & McDermott 2017 original was not opened (CAPTCHA). Its ratio-by-ratio US/Tsimane' differences and any tempo results are missing.
- The 2024 paper's per-group prior weights for 1:1:2 against 1:2:1 against 2:1:1, and the size of the long-last advantage (only counts of groups were read), sit in figures or supplements that were not reached.
- No iterated-reproduction study using *metres* (multi-bar 3/4 or 6/8 cycles) or *melodies* was found.

## 2. Additive and asymmetric metres: how stress and grouping are organised inside the cycle, and what is universal

### Takeaway
Across Balkan aksak, Turkish usul, North Indian tāl and West African timelines, four things recur:
- the cycle is built from beats of 2 and 3 units only;
- groupings are as even as the cycle length allows (7 = 3+2+2 or 2+2+3, or 3+4; 5 = 2+3);
- the cycle has one privileged return point;
- that point need not be the loudest or densest place (rūpak tāl begins on an "empty" khālī beat; jembe onbeats are struck less than the positions just before them).

Simplicity has a processing advantage for every listener group tested. Competence in complex metres comes from exposure, and in infancy that exposure works fast. Where the "one" lies, which position is dense, and whether the beat is divisive or additive are dialect matters.

### Cited Findings
**Balkan and Turkish aksak, listeners**
- MEASURED [reused, not rechecked]:
  - Stimuli were Balkan dance tunes; non-isochronous bars had 7 counts in a 3:2 long:short beat ratio.
  - Western 11 to 12-month-olds detected metre-violating changes only in isochronous tunes (looking 22.67 vs 18.37 s, P < .01; non-isochronous 24.54 vs 24.3 s, P > .87).
  - After two weeks of home exposure they detected them in non-isochronous tunes too (24.07 vs 19.31 s, P < .01).
  - Adults stayed at chance (mean 0.22, P > .25).
  — [Hannon & Trehub 2005, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC1194930)
- MEASURED, described secondhand. Hannon & Trehub 2005 (*Psychological Science* 16:48–55):
  - Western 6-month-olds detected violations in both simple and complex Balkan metres.
  - Western adults detected them only in simple metres.
  - Balkan adults did well on complex metres.
  - No numbers were given in the describing paper. — [Kalender, Trehub & Schellenberg 2013](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/KalenderEtAl2013.pdf)
- MEASURED. Kalender, Trehub & Schellenberg 2013 (*Psychological Research* 77:196–203):
  - Participants: 56 Canadian students, 23 "bimusical" (Western plus Indian exposure) and 33 Western-only.
  - Stimuli: Turkish folk songs in 2/4 and in 5/8 (2+3).
  - Western-only listeners, 5/8: meter-violating changes were rated *no more* different than meter-preserving ones (2.9 vs 3.4 on a 1–7 scale, p = .061, in the wrong direction).
  - Bimusical listeners, 5/8: they did detect violations (3.8 vs 3.0, p = .015) and beat the Western-only group (F(1,54) = 13.68, p < .001). The bilingualism effect vanished once musical culture was controlled.
  - All groups processed the simple metre better.
  - So exposure to *any* non-isochronous tradition transferred to an unfamiliar one.
  — [Kalender et al. 2013](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/KalenderEtAl2013.pdf)
- MEASURED [rechecked via Jacoby 2024]: 2:2:3 is a prior category in traditional musicians from Turkey, Bulgaria and Botswana (d = 2.17; see §1). — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)

**Turkish usul, corpus**
- MEASURED, secondhand:
  - Holzapfel (2015) studied 913 notated Turkish makam compositions in six usul.
  - Note-onset distributions follow the usul's *stroke pattern* closely, but their shape does not match a stratified metrical-accent hierarchy, and some pieces have other prominent positions.
  - Holzapfel concludes that Turkish metre is "less stratified" than Western metre.
  - No per-usul numbers appeared in the describing text.
  — summarised in [London, Polak & Jacoby 2016, *Psychonomic Bulletin & Review*](https://core.ac.uk/download/83231804.pdf); original record [Holzapfel, JNMR](https://informahealthcare.com/doi/full/10.1080/09298215.2014.939661)
- Licence: the 913-score corpus (the SymbTr collection is presumed) is **licence unconfirmed**.

**North Indian tāl: rūpak (7 = 3+2+2)**
- MEASURED. Clayton 2020 (MTO 26.1) analysed 42 recordings (10 core multitrack khyāl recordings from 2006–2014, plus 32 others).
  - **Structure.** Rūpak is 3+2+2 mātrās. *Sam*, the cycle's first beat and point of return, falls on the **khālī** ("empty") group: it is light and has no bass stroke, and it is marked by a wave, not a clap.
  - **Timing.** The mātrās are close to isochronous. The largest mean deviation is about **1.5%**, on mātrā 1. The 3-group is *not* systematically shortened toward 2.5, although some performances shorten mātrā 3.
  - **Onsets and subdivision.** Almost every mātrā carries a tablā stroke, so the *subdivision* rate is the informative signal. Mātrās 3, 5 and 7 are subdivided more than **95%** of the time; mātrā 1 only about **28%**. Mātrā 3 is the densest, and Clayton reads mātrās 1 and 4 as the main emphases, with 3 driving into 4.
  - **Tempo.** Overall 61–229 bpm per mātrā; vocal khyāl about 22–129. The slowest example has a cycle of about 18.6 s.
  - **Subdivision ratio.** It rises as tempo falls: above 8:1 only below 45 bpm, and about 4:1 near 120–130 bpm. In slow khyāl the felt beat can move to the half-mātrā.
  — [Clayton 2020, MTO](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- THEORY ONLY (as reported by Clayton):
  - Under maximal evenness a 7-cycle has nine forms: 3+4, 3+2+2, 2+2+2+1 and their rotations.
  - In South Asian practice 7 is always split 3+4 and 5 as 2+3.
  - Clayton argues that London's beat-rate constraints fit Balkan and Turkish aksak but fail for Indian tāl at very slow tempi, and that learned cycles can outlast the roughly 5–6 s "psychological present".
  — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- Licence: the core media, onset annotations and R scripts are "freely shared for research purposes" on OSF ("NIRP1 Rupak Tal Khyals"). The article names no licence, so it is **licence unconfirmed**. Check the OSF page before any machine processing.
- Not covered: the cited rūpak article does not give numbers for adi, misra chapu or khanda (Carnatic) talas, or for jhaptāl. Clayton's book *Time in Indian Music* ([OUP](https://academic.oup.com/book/49788)) was not opened.

**West African standard bell pattern (12/8)**
- THEORY ONLY / ethnographic. Agawu 2006 (*JAMS*):
  - **Shape.** The standard pattern is 2+2+1+2+2+2+1 eighths over 12, seven strokes, grouped 5+7 and not 6+6 ("slight offcenteredness").
  - **Felt beat.** The beat is "at or near the dotted-quarter level", giving four beats per cycle. "No dancer thinks in cycles of 12." Metre is set by "the dancer's feet".
  - **Additive readings.** Agawu calls the claim that additive rhythm is the hallmark of African music "in all likelihood a colossal error". He rewrites the pattern *divisively* over four dotted-quarter beats.
  - **Where "one" is.** Following Anku, an Anlo-Ewe listener hears the regulative beat start on element 1 and a Yoruba listener on element 4. Agawu finds that evidence thin.
  — [Agawu 2006](https://music.arts.uci.edu/abauer/6.2/readings/Agawu_JAMS_06.pdf)
- THEORY ONLY:
  - Pressing maps the pattern ⟨2212221⟩ onto the diatonic scale's step pattern (a "cognitive isomorphism"). Agawu calls it "analogy, not homology".
  - Maximal evenness has "no corroboration in indigenous discourse".
  — [Agawu 2006](https://music.arts.uci.edu/abauer/6.2/readings/Agawu_JAMS_06.pdf)
- THEORY ONLY [reused, not rechecked]: Toussaint lists E(7,12) as the West African bell / Ashanti pattern and E(4,9) as a Turkish aksak, among other Euclidean examples. — [Toussaint 2005](https://cgm.cs.mcgill.ca/~godfried/publications/banff.pdf)
- MEASURED [rechecked via Jacoby 2024]: 3:3:2 is the largest single axis of cross-cultural prior variation, strongest in African and Afro-diasporic groups (§1). — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)

**Malian jembe timing**
- MEASURED. London, Polak & Jacoby 2016 (*Psychonomic Bulletin & Review*):
  - Corpus: 15 live performances of Manjanin, Maraka and Woloso; about 50 minutes; **42,297** onsets, about 5.6% removed as ornaments or trimmed.
  - Tempo rises from about 120 to about 180 bpm within pieces, while onset positions stay stable.
  - In Manjanin the subdivisions sit at about 25% and 60% of the beat (non-isochronous).
  - The commonest onset positions are aperiodic: 2+3+3+4 in Manjanin and Woloso, 2+4+3+2+1 in Maraka.
  - **The beat positions (2, 3, 4) are struck *less* often than the upbeat positions just before them**, except beats 3 and 4 in Maraka.
  - The authors argue that onset histograms alone are "inherently equivocal" about metre.
  — [London, Polak & Jacoby 2016](https://core.ac.uk/download/83231804.pdf)
- MEASURED [reused, not rechecked]: in Polak, London & Jacoby 2016 (*Frontiers*), non-isochronous subdivision was as precise as isochronous, with timing SD about 2.5–3.5% of the beat, and endings near 185 bpm gave subdivisions of about 108 ms. — [Polak, London & Jacoby 2016](https://www.frontiersin.org/articles/10.3389/fnins.2016.00285/full)
- Licence: the jembe recording and onset corpus is **licence unconfirmed**.

**Arabic iqāʿāt (maqsūm, samāʿī thaqīl, aksak)**
- No source was read in this pass. See Gaps.

### Inferences
- OUR INFERENCE: a cross-tradition invariant set, stateable once for every metre.
  1. Beats are 2 or 3 units of the fastest regular pulse (aksak 2s and 3s; tāl vibhāgs 2, 3, 4; bell 1s and 2s on a 12-pulse grid felt as 4 × 3).
  2. Groupings are maximally even for the cycle length (Clayton's 7 and 5 rules; London's maximal evenness; the bell's 5+7).
  3. There is one return point per cycle that everything else is heard against.
  4. Density sits on and *just before* strong points: rūpak mātrā 3 "drives into" 4; jembe upbeats outnumber beats.
- OUR INFERENCE: what varies and should be a style weight.
  - Whether the return point is also the densest or stressed point: no in rūpak, where sam is khālī.
  - Whether the pre-beat position is denser than the beat: yes in jembe, sometimes in rock (Tan et al., previous report), never in nineteenth-century English song.
  - Additive or divisive beat tracking, and which rotation is "one".
- OUR INFERENCE. Under the level-tree form of the previous report, an aksak metre is a tree whose beat level has *unequal* children (7/8 = ⟨1, (2,2,3)⟩). The same constraints ("stress avoids weakest level"; "strong is long") apply unchanged, but the long beat of 3 offers a "beat + two weak siblings" slot exactly like a 6/8 beat. A rule written for 6/8's three-way beat therefore already covers the 3-beat of any aksak. Untested.
- OUR INFERENCE for the project. The engine's strong first-beat pull in pop 3/4 (K3) is a style choice, not a metric universal. The cross-cultural record contains cycles whose first beat is deliberately light (rūpak) and styles whose densest spot is just before the beat (jembe). It also shows (Holzapfel) that onset distributions can mirror a *stroke pattern* rather than a strength hierarchy.

### Gaps
- No source read on Arabic iqāʿāt (maqsūm 8 = 3+3+2-like dum/tek pattern; samāʿī thaqīl 10/8; Arabic aksak 9/8). No measured stress or onset-position data was found for them in this pass.
- No numbers for Carnatic adi (8 = 4+2+2), misra chapu (7 = 3+2+2), khanda chapu (5 = 2+3) or Hindustani jhaptāl.
- Snyder, Hannon, Large & Christiansen 2006 ("Synchronization and continuation tapping to complex meters", *Music Perception* 24:135) was located but could not be read. Its fetch needed an approval that could not be given (see the final report). Whether North American tappers regularise 3:2 toward 2:1 is therefore unconfirmed here.
- Hannon, Soley & Ullal 2012 (Turkish and American listeners) was not found in readable form.
- Holzapfel's per-usul onset numbers sit in figures that were not reached.

## 3. Comfortable beat rates, tempo limits, and how 3/4 and 6/8 map to the felt beat

### Takeaway
The best-sourced measured anchors from this pass are these:
- Young adults' spontaneous tapping period is about **630 ms** (about 95 bpm). It runs about 300 ms in 4 to 7-year-olds and about 650–700 ms past 75.
- Preferred tapping is about 120–130 bpm in large samples (Moelants, secondhand).
- Preferred *listening* tempo spans about 67–150 bpm.
- Synchronisation becomes bimodal or difficult above about **1,800 ms** between beats.
- Subdividing helps only when the parts are at least about **200–250 ms**.
- The fastest steady tapping in adults is about **170 ms**, and expert drummers hold subdivisions near **108 ms**.

London's own numbers could not be read in the original. As relayed by Clayton, his window for aksak beats is 400–1,200 ms with cycles of 1.4–2.8 s.

For Luthier: a 6/8 pop dotted-quarter at 50–64 bpm (940–1,200 ms) is near the slow edge of the beat window, so its eighths (310–400 ms) are a strong alternative beat. A 3/4 bar is felt "in one" only when the bar itself falls inside the beat window, that is at about 50–150 bars a minute. At ordinary song tempi (quarter 80–130) the bar is 1.4–2.25 s and the quarter is the beat.

### Cited Findings
- MEASURED. McAuley et al. 2006 (305 participants, aged 4–95):
  - Mean spontaneous motor tempo (ms): 4–5 y **312**; 6–7 y **300**; 8–10 y 521; 10–12 y 549; **18–38 y 630**; 39–59 y 522; 60–74 y 632; 75+ y 648.
  - Preferred perceptual tempo tracked spontaneous tempo (r = .75).
  - Fastest unpaced tapping: **169 ms** at 18–38 y, 262 ms at 4–5 y.
  - Slowest unpaced tapping: **2,532 ms** at 18–38 y, 731 ms at 4–5 y.
  - With pacing at 150 ms, adults produced 173–196 ms; at 1,709 ms, adults produced about 1,700 ms, while 4–5-year-olds produced 926 ms.
  - Both the "preferred period slows with age" and the "entrainment region is narrowest at the extremes" hypotheses were supported.
  - The paper does not state Fraisse's 600 ms.
  — [McAuley et al. 2006](https://pages.ucsd.edu/~rbelew/courses/cogs260_s10/readings/mcauley_etAl_2006.pdf)
- MEASURED, secondhand. Moelants 2002:
  - Performed-tempo data from over 70,000 pieces put listeners' preferred tempo at about 67–150 bpm.
  - Preferred tapping tempo is usually 120–130 bpm.
  - In 23 participants, Hine et al. found preferred tapping at mean 104.6 bpm (SD 25.3, range 54–170) and preferred music tempo at mean 99.3 bpm (SD 12.7), with day-to-day test-retest r = .90.
  — [Hine et al. 2022, *Frontiers in Psychology*](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2022.952488/full)
  - Check the Moelants figures against the original before use.
- MEASURED (review). Repp & Su 2013 (*Psychonomic Bulletin & Review* 20:403–452; authorship inferred from the journal details):
  - The asynchrony distribution "becomes increasingly bimodal when the IOI exceeds about 1,800 ms", and synchronisation "becomes subjectively difficult" there (Bååth & Madison 2012). With instructions to predict, no upper limit appeared up to 3,500 ms.
  - Subdivision lowers asynchrony variability "only as long as those parts are at least 200–250 ms long" (Repp 2008).
  - Phase correction is "clearly reduced" when the preceding IOI is under 300 ms.
  - The negative mean asynchrony is about −20 ms in drummers and about −50 ms in others.
  — [Repp & Su 2013](https://link.springer.com/article/10.3758/s13423-012-0371-2)
  - This review's lower synchronisation limit (about 100–120 ms in Repp's earlier work) was not in the part read.
- THEORY ONLY, relayed. London's constraints as cited by Clayton: beats of 400–1,200 ms, subdivisions at "150–300 bpm" (200–400 ms), and cycles of 1,400–2,800 ms. These appear to be London's window for *non-isochronous* (aksak) metres, not his general limits. — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- THEORY ONLY [reused]: London's "tempo-metrical types" say the perceived metre of one notated rhythm can change with tempo. — [London, *Hearing in Time*, introduction](https://musikwissenschaft.univie.ac.at/fileadmin/user_upload/i_musikwissenschaft/Forschung/Vortragsreihen/J_London_Hearing_in_Time_Intro.pdf)
- London's general bounds (a shortest subdivision of about 100 ms; a longest beat of about 1.5–2 s; a longest cycle of about 5–6 s; from London 2002, *Music Perception* 19(4):529) could **not** be extracted. The copy reached held only page headers. Paper: [London 2002 (Carleton copy)](https://cdn.carleton.edu/uploads/sites/721/2021/12/London-2002-MP-Cog-Constraints.pdf). Do not cite these bounds as read.
- MEASURED, a practical lower bound in performance [reused, not rechecked]: Malian drummers keep non-isochronous subdivisions near **108 ms** at about 185 bpm with SD 2.5–3.5% of the beat. — [Polak, London & Jacoby 2016](https://www.frontiersin.org/articles/10.3389/fnins.2016.00285/full)
- MEASURED [reused, from the previous report]: 6/8 pop dotted-quarter tempi average 50–64 bpm, and pop bars last about 2 s in any metre. — [de Clercq 2015](https://www.midside.com/presentations/declercq_2015_ann_arbor_slides.pdf)
- MEASURED, from Indian practice: in slow khyāl the felt beat can move *down* to the half-mātrā, and subdivision ratios rise as tempo falls (about 4:1 at 120–130 bpm, above 8:1 only below 45 bpm). — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- THEORY ONLY (ethnographic): in the 12/8 bell context the felt (danced) beat is the dotted quarter, four per cycle. — [Agawu 2006](https://music.arts.uci.edu/abauer/6.2/readings/Agawu_JAMS_06.pdf)

### Inferences
- OUR INFERENCE: a working beat window. Combining the 1,800 ms synchronisation edge, the roughly 630 ms adult spontaneous period, the 67–150 bpm preference band, and the 200–250 ms useful-subdivision floor:
  - comfortable beat **≈ 400–1,000 ms (60–150 bpm), peak ≈ 500–650 ms**;
  - possible beat **≈ 250–1,800 ms**;
  - subdivisions **≥ ≈ 100 ms**, with 200–250 ms or more needed for them to *help* timing.
- OUR INFERENCE: 3/4 in one vs in three.
  - Felt in one: needs the bar inside the beat window. A bar of 400–1,000 ms is quarter = 180–450 bpm, so realistically quarter ≥ about 170–180 bpm (bar ≤ about 1,050 ms).
  - Ambiguous zone: quarter about 140–180 (bar 1.0–1.3 s). Both levels are available, and the engine should expect the bar to act as the beat.
  - Felt in three: quarter 70–130 bpm (bar 1.4–2.6 s). This is the usual sung waltz or ballad tempo, and the quarter is the beat.
  - Consequence for K3: "first-beat stress" matters *more* the faster the 3/4, because at one-in-a-bar tempi beats 2 and 3 become subdivisions. A tempo-conditioned K3 is more principled than one fixed line.
- OUR INFERENCE: 6/8.
  - At pop 6/8 tempi (dotted quarter 50–64 bpm = 940–1,200 ms) the dotted-quarter beat is at the slow edge.
  - The eighth (310–400 ms, 150–190 bpm) is near the fast edge of comfort.
  - Listeners can lock to either level, so 6/8 pop melodies plausibly behave partly like a slow 3/4 or 9/8 at the eighth level. This matches the prior report's observation that a 250 ms anticipation equals about 0.8 of an eighth there.
  - At folk 6/8 tempi (jig-like, dotted quarter about 100–120) the dotted quarter sits at the preferred period and the six eighths are subdivisions near 170–200 ms, close to the useful-subdivision floor. So folk 6/8 is felt firmly in two.
  - Prediction: metre-level rules for 6/8 should be indexed by tempo band, with the dotted-quarter treated as T in fast 6/8 and the eighth level gaining weight in slow 6/8.
- OUR INFERENCE: a cross-metre variable. "Beat period in ms" is the metre-free quantity. Every level-indexed rule (stress target level, anticipation size, repeat unit) can be keyed to the level whose period falls nearest about 600 ms, instead of to the notated beat.

### Gaps
- Fraisse's "600 ms" was not found stated in any source read; McAuley's 630 ms is the measured stand-in.
- The Moelants 2002 original was not read (figures are secondhand).
- London 2002's numeric limits were not readable.
- Repp's lower synchronisation limit (about 100–120 ms) was not in the part of the review read.
- No study was found that measures directly the tempo at which listeners switch between 3/4 felt in one and in three, or between 6/8 in two and in six.

## 4. In triple metre, how strongly is beat one favoured, and how often do melodies arrive one division early?

### Takeaway
No source read in this pass gives a numeric onset or stress profile for beat 1 against beats 2 and 3 in 3/4 or 6/8 songs. The gap noted in the previous report stands.
- What exists: Western keyboard and folk corpora show a "robust" correlation between onset frequency and metrical position (no triple-metre numbers recovered). Turkish and Malian corpora show that onset frequency can follow a stroke pattern rather than a hierarchy, and that the position *just before* a beat can out-number the beat.
- Cross-culturally, "arriving one division early" is a dialect habit with a measured high-density instance (jembe upbeats). It is not a universal.
- The universal piece that bears on it is grouping: the long interval closes a group (Jacoby), which favours beat 3 of 3/4 as an upbeat.

### Cited Findings
- MEASURED, secondhand, no triple numbers:
  - Palmer & Krumhansl (1990) found onset frequency in classical keyboard music strongly correlated with metrical accent in 2/4, 3/4, 4/4 and 6/8. The histograms are in a figure only.
  - Huron & Ommen (2006) report a "similarly robust correlation" across 1,537 Essen folk songs.
  — [London, Polak & Jacoby 2016](https://core.ac.uk/download/83231804.pdf)
- MEASURED: jembe onbeats 2, 3 and 4 are struck less often than the upbeats just before them (Maraka beats 3 and 4 excepted). — [London, Polak & Jacoby 2016](https://core.ac.uk/download/83231804.pdf)
- MEASURED: in rūpak, the cycle's first mātrā is subdivided only about 28% of the time against more than 95% for mātrās 3, 5 and 7. Its first beat is the *sparsest*, and the densest beat (3) leads into the second emphasis (4). — [Clayton 2020](https://www.mtosmt.org/ojs/index.php/mto/article/view/462/60)
- MEASURED: Turkish usul onset distributions follow stroke patterns, not a stratified accent hierarchy. — [via London, Polak & Jacoby 2016](https://core.ac.uk/download/83231804.pdf)
- MEASURED: in every one of the 39 groups, cycles are heard as ending on the long interval (31/39 most frequent rotation; 33/39 first tap after it). — [Jacoby et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)
- MEASURED [reused from the previous report, not rechecked here]:
  - Essen 4/4: 25.5% of onsets on beat 1, 19.0% on beat 3, 17.9% on beat 4, 13.6% on beat 2 ([Murphy 2020](https://musmat.org/wp-content/uploads/2020/06/05-Scott.pdf)). Whether Murphy also tabulates 3/4 could not be checked: the fetch needed approval.
  - Piano-book songs: stressed syllables on strong beats 50.8% in 3/4 vs 65.7% in 4/4 ([arXiv 2412.04202](https://arxiv.org/html/2412.04202v1); small unreviewed preprint).
  - Rock anticipation shares q = 0.35–0.55 by beat ([Tan, Lustig & Temperley 2019](https://www.jurispro.com/files/articles/anticipatorysyncopationinrockacorpusstudymusicperception364353370_8745.pdf)).
- MEASURED: 6/8 patterns are rated more syncopated than matched 4/4 patterns (p < .01), possibly from a listener bias toward binary subdivision or a re-hearing as 3/4 [reused, not rechecked]. — [Song et al. 2013](https://core.ac.uk/download/77129987.pdf)
  - Note: the URL is as recorded in the earlier notes, abbreviated there. Re-verify before citing.

### Inferences
- OUR INFERENCE: a prior for beat 1 vs beats 2 and 3 in 3/4, to be replaced by counts.
  - The level tree gives beat 1 one level above beats 2 and 3, and beats 2 and 3 equal.
  - The 4/4 Essen profile shows the top level taking about 1.3 to 1.9 times a beat-level slot's onsets (25.5 against 13.6–19.0).
  - Carried by level to 3/4: beat 1 ≈ 1.3–1.9 × each of beats 2 and 3 in onset share.
  - Splitting 2 vs 3 by the long-last grouping bias: beat 3 slightly below beat 2 for *stressed* syllables, and slightly above it for *any* onset (pickups).
  - For a pop style, the first-beat stress share should sit below the standards' 0.45 line by roughly the rock "early" share for the downbeat (q ≈ 0.5 of downbeat-targeted stresses), unless the clips show otherwise. This is the same two-step model as the previous report, here with a grouping reason for the beat-2/beat-3 asymmetry.
- OUR INFERENCE: early arrival as a universal or a dialect. The record contains:
  - "pre-beat denser than beat" (jembe);
  - "beat denser than pre-beat" (Western song, Essen);
  - "first beat lightest" (rūpak).

  So early arrival is best modelled as a **style operator with a weight**, applied by level. The universal constraint on it is perceptual: an anticipation has to be shorter than the useful-subdivision floor's multiple and land on a level the listener tracks. That means one division at the level nearest about 150–300 ms, so in slow 6/8 pop a sixteenth as well as an eighth (§3).
  - This supports 749.253's ruling that early entry outside 4/4 fires only at the metre table's own share.
- OUR INFERENCE: repetition (749.257 and 749.259). Three findings argue for a small bar-rhythm vocabulary within a section in every tradition read:
  - priors concentrate on a handful of categories (Jacoby);
  - 86% of world bigrams fall in three ratios (Mehr);
  - cyclic traditions repeat a fixed stroke pattern (usul, tāl ṭhekā, bell).

  The engine's 10 distinct bar rhythms in 16 bars against pop 3/4's 6 is a departure from a cross-cultural norm, not a quirk of the clips. No source gives a numeric cross-cultural "distinct bar rhythms per 16 bars" figure.

### Gaps
- No numeric 3/4 or 6/8 onset or stress profile by beat was found. The candidates still to read are Palmer & Krumhansl 1990 (figures only), Murphy 2020's possible 3/4 table (blocked by the approval), and Huron & Ommen 2006.
- No cross-cultural measure of how often *melodies* (not drums) anticipate the beat was found.
- Pitch concentration ("lean on one pitch", 749.255) was not in this pass's sources. See the previous report's 1.7–2.8 bit entropy band.

## 5. Candidate testable ideas

### Takeaway
Ten countable variables follow, each stated so it can be computed on data the project holds or on a named open source. Every row is **OUR INFERENCE** unless marked otherwise.

### Cited Findings
Each row's basis is cited in sections 1 to 4. The table lists them.

| # | Variable | Expected direction or value | How to count it (data) | 749 item | Label |
|---|---|---|---|---|---|
| T1 | Share of within-bar IOI pairs in {1:1, 1:2, 2:1, 1:3, 3:1} at bar level, plus the share of bar rhythms that are rotations of 1:1:1 or 1:2 | ≥ about 0.85 in every metre and style; engine output equal to corpus within ±0.05 ([Mehr](https://stevenpinker.com/publications/universality-and-diversity-human-song); [Jacoby 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11132990/)) | Hooktheory 3/4 and 6/4 clips, Essen 3/4 and 6/8, the project's lead sheets, engine builds | 749.257, .259 | OUR INFERENCE (basis MEASURED) |
| T2 | Long-last share: of bars or two-bar cells, the fraction whose longest IOI is the last one | Above 1/k chance (k = onsets per cell) in corpora; the engine should match. The Jacoby bias predicts that phrase-final cells especially end long | Essen, the lead sheets, the Hooktheory clips (cells ending at a section or phrase boundary vs mid-section) | 749.244 (title-line windows), .259 | OUR INFERENCE (basis MEASURED 31/39) |
| T3 | Beat-2 vs beat-3 asymmetry in 3/4: P(stressed syllable on beat 2) − P(on beat 3), and P(phrase-initial unstressed syllable on beat 3) | Positive for stress (beat 3 avoided); beat 3 over-represented as a pickup onset | The project's worded 3/4 lead sheets and hymns (stress), Hooktheory 3/4 (pickup onsets only); likelihood-ratio test as in the previous report's row 5 | 749.231, .236, .252, K3 | OUR INFERENCE |
| T4 | Tempo-conditioned first-beat stress: K3 share by tempo band (quarter < 100, 100–140, 140–180, > 180 bpm) | Rising with tempo; strongest when the bar is ≤ about 1.05 s (felt in one) | Worded 3/4 lead sheets with tempo marks; OpenScore Lieder 3/4 (CC0) with tempo words mapped to bands; Hooktheory clips for onsets on beat 1 by tempo | K3 line, 749.231 | OUR INFERENCE (basis MEASURED beat-window data) |
| T5 | Felt-beat level index: for each piece, the metrical level whose period is nearest 600 ms. Then recompute the onset-by-level profile using that level as T | Profiles align better across metres (lower cross-metre divergence) when indexed by felt level than by notated beat | Essen (3/4, 6/8, 2/4, 4/4) and Hooktheory, with tempo; compare Jensen-Shannon divergence between metres under both indexings | 749.231, .253, .256 | OUR INFERENCE |
| T6 | Early-arrival rate by level and tempo: note on the last division before a beat with the beat empty, split by whether that division is ≥ or < about 150 ms | Pop > folk/standard in every metre. In slow 6/8 pop a share of anticipations at the sixteenth. Folk 6/8 close to zero | Hooktheory 3/4 and 6/4; Essen 6/8; the 6/8 lead sheets | 749.253 | OUR INFERENCE |
| T7 | Pre-beat vs on-beat onset ratio for each beat of the bar | < 1 in Essen and the lead sheets (Western song). Higher in the pop clips. The engine should match its style table, not 4/4's | Same sets; the jembe corpus is a reference for a > 1 dialect only after its licence is confirmed | 749.253, .256 | OUR INFERENCE (contrast MEASURED in [London, Polak & Jacoby 2016](https://core.ac.uk/download/83231804.pdf)) |
| T8 | Distinct bar rhythms per 16 sung bars, and the share of bars reusing a rhythm already sung in the section, normalised by the number of possible bar patterns in the metre | Corpus near 6 (3/4 pop) and at most about 8 across styles. Normalised values similar across 3/4, 6/8 and 4/4 if "few categories" is universal | Hooktheory sections; Essen (phrase-segmented); OpenScore Lieder as a third style | 749.259, .257 | OUR INFERENCE (basis MEASURED priors) |
| T9 | Duration-category count per section, the number of distinct notated durations each carrying ≥ 5% of notes | < 5 in all metres (Savage, reused); 6/8 may add a dotted category without raising the count past 4 | All held sets plus engine builds | 749.259 | OUR INFERENCE |
| T10 | Three-onset cells of unequal length (1:2:3 and 1:3:2-like) spanning one or two 6/8 beats at sixteenth resolution, as a share of 6/8 cells | Small but style-dependent: Jacoby's "6/8" dimension varies by culture, so treat it as a style weight; folk 6/8 lower than pop 6/4 | Essen 6/8 vs Hooktheory 6/4 vs the 6/8 lead sheets | 749.244, .256 | OUR INFERENCE (basis MEASURED MDS dimension 2) |
| T11 | Aksak readiness check: whether the level-tree rules written for a 3-child beat give the same stress-placement predictions for the 3-unit beat of 7/8 or 9/8 | The same rule, with no new weight, predicts the long-beat profile | Essen contains some 5/8 and 7/8 tunes (counts unconfirmed). OpenScore Lieder may contain a few. Licences: Essen **licence unconfirmed** (the project already holds it); Lieder CC0 | none yet (future metres) | OUR INFERENCE |

Licences for the sets named:
- Hooktheory clips and the project's lead sheets: as held by the project. Hooktheory's own terms are not re-checked here.
- Essen Folksong Collection: **licence unconfirmed**. No licence was stated on the pages read.
- OpenScore Lieder: **CC0** (per the previous report).
- Clayton rūpak corpus: research sharing, **licence unconfirmed**.
- Jembe corpus: **licence unconfirmed**.
- Turkish makam corpus: **licence unconfirmed**.

Do not process any of the unconfirmed sets until their licence is confirmed.

### Inferences
- The cheapest high-value rows are **T3** (settles the beat-2/beat-3 question with data already held) and **T4** (turns the borrowed 0.45 line into a tempo-indexed figure). T5 tests whether "felt-beat level" is the metre-free variable the owner wants.

### Gaps
- None of these rows has been run, and none of the expected values is a published figure for 3/4 or 6/8.
