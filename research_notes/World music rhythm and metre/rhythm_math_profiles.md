# Mathematics of rhythm and measured beat-position profiles in triple and compound metres

Scope and reading notes:
- **Builds on:** `/home/claude/wm_context/Mathematics of fitting words to metre.md` (the "prior report"). That report already covers Hayes's grammar, maximum-entropy weights, level-indexed strength trees, the LHL tree weights for 3/4, 6/8, 4/4 and 12/8, Temperley 2010's cross-entropy table, Tan, Lustig & Temperley's rock anticipation table, and some repeat rates. None of that is repeated here except where a number is re-derived or extended.
- **Labels on every claim:** MEASURED (a study or corpus count reports it), THEORY ONLY (a published model states it, with no data behind that point), OUR INFERENCE (worked out here; no source states it).
- **How sources were read:** most were read through a summarising fetch tool, not as full PDFs. Exact figures marked "check" must be confirmed against the original before they are hard-coded.
- **Not used:** no TheSession.org data was opened or used. No figure from the project's withdrawn studies is used (judging research run 10, studies/session_lab, studies/gates_strengthened, studies/transfer, studies/next_tests t4).
- **Team figures:** numbers taken from `fixlist_v54.md` are labelled TEAM FIGURE. They are the project's own counts and are not published.
- **Reused sources:**
  - Re-checked this pass: Toussaint 2005, Witek et al. 2014, Sioros et al. 2014, Song's QMUL thesis (which also re-checks Song et al. 2013), and Murphy 2020.
  - Not re-checked: Matthews et al. 2019 (its PMC page sat behind a browser check), Stupacher et al. 2015, Toiviainen & Eerola 2005, Fitch & Rosenfeld 2007, and Tan, Lustig & Temperley 2019. Treat their numbers as carried over from earlier notes.
- **Access failures:** several key PDFs could not be opened this pass.
  - Prince & Schmuckler 2014, full text.
  - Palmer & Krumhansl 1990.
  - Huron, *Sweet Anticipation*.
  - Janata et al. 2012.
  - London 2002 (text layer empty).
  - Nettheim, "The Pulse in German Folksong" (redirect loop).
  - The PMC copy of Spiech et al. 2025.
  - Two fetches were refused because the user's approval could not be obtained (Murdoch full-text page; Wikipedia GTTM page). Sending a message would allow them to be retried.

---

## 1. Toussaint's geometry of rhythm: maximal evenness, Euclidean rhythms, timelines; what is measured and what is only theorised

### Takeaway
The Euclidean/maximal-evenness account is a generative rule plus a catalogue: E(k,n) spreads k onsets over n pulses as evenly as possible and reproduces many named timelines. Its claim that these rhythms are "good" rests on their survival in traditions; no listener data stands behind it in Toussaint's papers. The first large listener test (Milne & Herff 2020; 1,252 rhythms, 177 listeners) does find that evenness and balance affect both memory and liking. Only the abstract was read, so no effect size is available.

### Cited Findings
- THEORY ONLY (definition): E(k,n) is the binary string of length n with k onsets "distributed as evenly as possible". Bjorklund's algorithm builds it with the same repeated-subtraction structure as Euclid's GCD algorithm, in O(n) operations. — [Toussaint 2005, "The Euclidean algorithm generates traditional musical rhythms"](https://cgm.cs.mcgill.ca/~godfried/publications/banff.pdf)
- MEASURED (as a catalogue, not an experiment): Toussaint matches E(k,n) strings to named timelines, re-checked this pass:
  - E(3,8) = x..x..x. (tresillo / habanera)
  - E(5,8) = x.xx.xx. (cinquillo)
  - E(7,12) = x.xx.x.xx.x. (West African bell; Ashanti Mpre)
  - E(5,12) = x..x.x..x.x. (Venda clapping)
  - Further strings he attributes to traditions: E(3,7) Bulgarian; E(4,9) Turkish aksak; E(5,9); E(5,16) Brazilian; E(2,3); E(3,4).
  - The only 12-pulse (ternary) examples in this paper are E(7,12) and E(5,12). Ternary timelines are treated in a separate BRIDGES 2003 paper, not read here.
  — [Toussaint 2005](https://cgm.cs.mcgill.ca/~godfried/publications/banff.pdf)
- THEORY ONLY (a tentative pattern, no statistics): Toussaint sorts the strings into three classes.
  - Euclidean strings (E(2,5), E(3,7), E(4,9), E(5,11), E(5,16)) are said to be "favoured in classical, jazz, Bulgarian, Turkish and Persian music, but are not popular in African music".
  - Strings that are neither Euclidean nor reverse-Euclidean (E(5,8), E(7,12), E(9,16), E(13,24)) are said to be used "only" in sub-Saharan African music.
  - The paper contradicts itself here: E(5,8) is introduced earlier as the Cuban cinquillo.
  - The paper reports no perceptual or statistical test and says it "would be interesting to explore empirically the relation between Euclidean strings and world music rhythms".
  — [Toussaint 2005](https://cgm.cs.mcgill.ca/~godfried/publications/banff.pdf)
- THEORY ONLY: Toussaint's book defines a "good" rhythm as one effective as a timeline "as judged by cultural traditions and the test of time" (reused from earlier notes, via a review). — [Gotham review, MTO 19.2](https://mtosmt.org/issues/mto.13.19.2/mto.13.19.2.gotham.php)
- THEORY ONLY (off-beatness, from Toussaint's group-theoretic approach as formalised by Gómez et al.):
  - In a 12-pulse cycle, the regular sub-patterns are the 2-, 3-, 4- and 6-gons (period 6, 4, 3 and 2 pulses).
  - Pulses 1, 5, 7 and 11 lie on none of these, so they are "off-beat".
  - Off-beatness = the number of onsets on such pulses. For general n, the off-beat pulses are the totatives of n (the numbers below n sharing no factor with it), so the maximum is φ(n).
  — [Gómez, Melvin, Rappaport & Toussaint 2005, "Mathematical Measures of Syncopation"](https://archive.bridgesmathart.org/2005/bridges2005-73.pdf)
- MEASURED (listener test of evenness): Milne & Herff 2020 (*Cognition* 203:104233) presented 1,252 periodic rhythms to 177 listeners, collecting recognition responses and liking ratings.
  - Balance and evenness were defined through the discrete Fourier transform of the onset pattern placed on a circle. Interonset-interval (IOI) entropy was also tested.
  - The authors report "very strong evidence" that all three have distinct effects on memory and on liking.
  - **Read through the abstract only.** The direction and size of each effect were not available; check the paper.
  — [Milne & Herff 2020](https://researchers.westernsydney.edu.au/en/publications/the-perceptual-relevance-of-balance-evenness-and-entropy-in-music/)
- MEASURED (cross-cultural support for small-integer, ternary and non-isochronous categories; reused from earlier notes, not re-checked): 2:2:3 grouping in Turkey, Bulgaria and Botswana; 3:3:2 grouping in Africa and its diaspora; Malian non-isochronous subdivisions performed as precisely as isochronous ones. — earlier notes `rhythm_metre.md` §2, citing [Polak, London & Jacoby 2016](https://www.frontiersin.org/articles/10.3389/fnins.2016.00285/full)

### Inferences
- OUR INFERENCE: for 3/4 and 6/8 the Euclidean rule is nearly trivial inside one bar. E(3,6) is the 3/4 beat layer and E(2,6) the 6/8 beat layer, and both are perfectly even. The rule only becomes informative at the level of a bar's onset pattern (for example E(4,6), E(5,6), E(5,12)) and for hemiola (E(3,6) against E(2,6)). An evenness score is therefore best treated as a per-bar or per-two-bar feature, not as a metre definition.
- OUR INFERENCE: Milne & Herff supply a metre-free evenness variable. It is the magnitude of the first non-trivial Fourier coefficient of the onset pattern on the bar (or two-bar) circle. Balance is the magnitude of the zeroth-order "centre of mass" term. Both are defined identically for 6, 12 or 16 pulses. This is the kind of variable the project wants: one rule, with only its target band changing by style.

### Gaps
- No published distribution of evenness or balance values for melodies (as opposed to timelines) in any metre was found.
- No listener test of Euclidean rhythms specifically in 3/4 or 6/8 contexts was found.
- The effect sizes and directions in Milne & Herff 2020 are unread.
- Toussaint's 2003 ternary-timeline paper and *The Geometry of Musical Rhythm* (2013) were not read this pass.

---

## 2. Syncopation measures: definitions, generalisation to 3/4, 6/8 and additive metres, and which match listeners

### Takeaway
The hierarchical (tree) measures generalise to any metre that can be written as a product or sum of 2s and 3s: Longuet-Higgins & Lee (LHL), Pressing (PRS) and Toussaint's metrical complexity (TMC). They also match listeners best, with Spearman ρ of 0.86 to 0.95 in 4/4 and 0.67 to 0.76 in 6/8. Keith's measure works only where the beat count is a power of two. Off-beatness breaks for prime cycle lengths and confuses the metres hidden in a 12-pulse cycle. The weighted note-to-beat distance (WNBD) is the only common measure that handles polyrhythm, but it matches listeners only moderately (about 0.5). Every measure fits listeners less well in 6/8 than in 4/4, and the same pattern is rated more syncopated in 6/8. A syncopation target must therefore be set separately for each metre.

### Cited Findings
- THEORY ONLY (definitions):
  - **WNBD.** For consecutive strong beats eᵢ and eᵢ₊₁, a note x starting between them has T(x) = min{d(x, eᵢ), d(x, eᵢ₊₁)}, measured as a fraction of the beat. D(x) = 0 on a beat. D(x) = 1/T(x) if the note ends by eᵢ₊₁, and 2/T(x) if it ends after eᵢ₊₁ but by eᵢ₊₂. WNBD = Σ D(x)/n. The weights are a free choice, and the paper's last case is typeset ambiguously.
  - **Keith.** Each note scores 0, 1, 2 or 3 according to whether its onset S and its end S + δ fall on or off the beat (hesitation, anticipation, syncopation). "On the beat" is tested by divisibility by δ rounded down to a power of 2.
  - **Arom's rhythmic oddity.** A rhythm has the property if no two onsets split the cycle into two equal halves.
  — [Gómez et al. 2005](https://archive.bridgesmathart.org/2005/bridges2005-73.pdf)
- THEORY ONLY (applicability):
  - Keith is "limited to meters composed of n beats, where n is a power of 2" and "cannot be used for measuring irregular rhythms".
  - Off-beatness is "limited in its applicability, since for meters with a prime number of notes all notes are off-beat". It works best for even n, and it can miss heavy syncopation in 12/8 when nothing falls on pulse 11.
  - Oddity is useless for odd-length cycles.
  - WNBD's only stated drawback is its arbitrary weights.
  — [Gómez et al. 2005](https://archive.bridgesmathart.org/2005/bridges2005-73.pdf)
- MEASURED (values on real timelines, no listeners):
  - Twelve-pulse ternary timelines (12/8 context), off-beatness / WNBD: Bembé 3 / 3; Yoruba 2 / 3; Ashanti 2 / 3; Sorsonet 1 / 3; Soli, Tonada and Asaadua 1 / 2.142; Classical motifs 2 / 1.5.
  - Binary claves, Keith / off-beatness / WNBD: Son 2 / 1 / 2.8; Rumba 2 / 2 / 3.6; Bossa-nova 3 / 2 / 4; Shiko 1 / 0 / 1.2.
  - The authors say WNBD "correctly detects" that the classical motifs are less syncopated than the claves, and off-beatness does not.
  — [Gómez et al. 2005](https://archive.bridgesmathart.org/2005/bridges2005-73.pdf)
- THEORY ONLY (12-pulse handling in a comparison study): for 12-pulse rhythms, metrical complexity, LHL and Pressing were averaged over the metrical hierarchies given by the distinct orderings of the prime factors (2·2·3, 2·3·2, 3·2·2). WNBD and directed swap distance were computed with fixed beats of 2, 3, 4 and 6. — [Thul 2008, MSc thesis, McGill](https://escholarship.mcgill.ca/downloads/rn301491t)
- MEASURED (against human data, all binary or 16-pulse):
  - Beat-tapping difficulty and reset counts (Fitch & Rosenfeld data): Toussaint's metrical complexity, normalised, gave r = 0.834 and 0.793, the highest in the thesis. WNBD gave 0.808 and 0.777.
  - Reproduction difficulty: Smith & Honing's LHL variant was best on Povel & Essens's patterns (0.800, with LHL at 0.787 and WNBD at 0.747). Metrical complexity and Keith tied best on Essens's patterns (0.687).
  - Perceived complexity: LHL was best on Shmulevich & Povel's ratings (0.755, WNBD 0.738). On Essens's perceptual set only "oddity" reached significance (0.397).
  - Keith "is not appropriate for rhythms of 12 pulses".
  — [Thul 2008](https://escholarship.mcgill.ca/downloads/rn301491t) (check every table cell against the thesis)
- MEASURED (listener ratings in 4/4 and 6/8; Song's QMUL thesis, which includes Song et al. 2013). Spearman ρ between model and mean rating:

| Model | 4/4 patterns | 6/8 patterns |
|---|---|---|
| LHL | 0.86 | 0.68 |
| TMC | 0.92 | 0.67 |
| PRS | 0.95 | 0.76 |
| SG (Sioros & Guedes) | 0.88 | 0.73 |
| Off-beatness (TOB) | 0.36, not significant | 0.17, not significant |
| WNBD | 0.52 | 0.47 |
| Keith (KTH) | 0.79 | not applicable |

  - For polyrhythms only TOB, WNBD and KTH apply. WNBD gave ρ = 0.41; KTH gave −0.23, not significant.
  - Agreement between listeners was modest: average pairwise Spearman 0.47.
  - Same rhythms in 6/8 were "more highly rated than 4/4" (Wilcoxon W = 1, Z = −2.55, p < 0.01, r = 0.81).
  - Off-beatness's on-beat set for 12 pulses, {0, 2, 3, 4, 6, 8, 9, 10}, is "the union of the on-beat positions of two meters", so it "confuses time-signatures".
  - The thesis suggests some 6/8 patterns may be re-heard as 3/4 under "an implicit 6/8 metronome".
  - Keith requires a beat count that is a power of two.
  - Prose and figures disagree in places. The text claims PRS reached r = 0.95 in 6/8, but the figure shows 0.76, and the text's statement of which models "handle triple meter" omits SG although SG is scored in 6/8. Check the originals.
  — [Song, QMUL thesis](https://core.ac.uk/download/77042192.pdf)
- MEASURED (tempo): the tempo range over which syncopation is felt was wider in 4/4 than in 6/8, by "about 23 QPM" (W = 27, Z = 2.20, p < 0.05). — [Song, QMUL thesis](https://core.ac.uk/download/77042192.pdf)
- MEASURED (Povel & Essens clock model as a complexity score; reused, the page itself re-read this pass):
  - The C-score is a weighted combination of clock ticks falling on silence (s) and ticks falling on unaccented events (u). Lower means stronger clock induction.
  - Shmulevich & Povel's measure, built on it, correlated 0.83 with judged complexity, against 0.26 for Lempel-Ziv.
  - The parameters were fitted to the same data, so 0.83 is optimistic.
  — [MMM 2003, "Complexity measures of musical rhythms"](https://www.mcg.uva.nl/mmm-2003/papers/mmm-16/mmm-16.html)

### Inferences
- OUR INFERENCE: for Luthier, the measure to state once and re-weight by metre is the LHL tree score, or Pressing's prototype score (best by ρ in both metres) on the prior report's level-indexed tree. The tree is ⟨1, 3, 2⟩ for 3/4 and ⟨1, 2, 3⟩ for 6/8; additive metres take ordered sums such as 2+2+3. Off-beatness should not be used: it scores 6/8 and 3/4 identically because both are 12-pulse at sixteenth resolution. Keith should not be used either: it is undefined in 3/4.
- OUR INFERENCE: because one rhythm is rated more syncopated in 6/8 than in 4/4, and models track listeners less well there (about 0.7 against about 0.9), the "off the beat" mark (0.26 in pop 3/4) and any syncopation band should be set from that metre's own corpus distribution, never carried over from 4/4. This matches the direction of the 4/4-figures-outside-4/4 problem (749.256).
- OUR INFERENCE: an anticipation is a note on the last division before a beat, held through that beat. On the 3/4 eighth grid it scores (beat level − division level) = 1 in LHL terms; on the 6/8 grid the gap is also 1 level. So a level-indexed LHL treats "one division early" identically in both metres, which is what the two-step model in the prior report needs.

### Gaps
- No syncopation-measure validation in 3/4 was found; Song's tests are 4/4 and 6/8 only.
- None was found in additive metres (7/8, 9/8 aksak) either.
- Gómez et al.'s 2007 human comparison was not read.
- Thul's full tables 6.4 and 6.5 were not read.

---

## 3. Groove: the inverted U, its measures, and what non-4/4 evidence exists

### Takeaway
The inverted U between syncopation and "wanting to move" or pleasure is well replicated in 4/4 at 96 to 120 bpm: drums, piano with drums, and melodies, in three labs, plus an fMRI study. Almost no non-4/4 evidence exists. The one study that tests other metres is Spiech et al. 2025. Its title reports that "rhythmic complexity more strongly predicts groove in common meters", and its conference abstract found no pupil difference by metre. Neither its numbers nor its exact metres could be read. In melodies, placement matters more than amount: one salient phrase-final anticipation is worth as much as many syncopations.

### Cited Findings
- MEASURED (re-checked):
  - Stimuli: 50 drum breaks, a two-bar phrase looped four times (16 s each), "in 4/4 time at 120 bpm". Syncopation index 0 to 81. N = 66.
  - The quadratic fit on mean ratings gave R² = .3474 for wanting to move (F(1,48) = 25.56) and .4267 for pleasure (F(1,48) = 35.73). The syncopation coefficients were negative, which is the inverted U.
  - The paper's text does not give the syncopation value at the peak; the Low, Medium and High category values sit in Table S1.
  — [Witek et al. 2014](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0094446)
- MEASURED (re-checked):
  - Melodies all in 4/4 at 120 BPM. Experiment 1: 12 melodies, N = 28. Experiment 2: 10 melodies, N = 22.
  - Phrase-final anticipation: the last note of each phrase is moved to an earlier, weaker position and tied to the strong beat.
  - Experiment 2 effect sizes against the quantised original: 8D (phrase-final anticipation only) 0.601; 8A (plus weak-quarter anticipations) 0.597; maximum syncopation (every note anticipated by an eighth) 0.439; density controls 0.208 and 0.233.
  - Maximum syncopation differed from all other transforms. 8A and 8D did not differ, even though 8A has many more syncopations.
  - Triple metre is not mentioned.
  — [Sioros et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01036/full)
- MEASURED (reused, not re-checked this pass):
  - 4/4 at 96 bpm; five-onset 3+2 patterns in three syncopation levels × three harmony levels; N = 201.
  - Strong rhythmic inverted U (wanting to move: LR χ²(2) = 280.46). Pleasure fully mediated the effect of harmony on wanting to move but only partly mediated the effect of rhythm.
  — [Matthews et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6328141)
- MEASURED (abstract only):
  - Musicians and non-musicians rated groove-based stimuli under fMRI. Medium-complexity rhythms received the highest ratings of pleasure and wanting to move.
  - Nucleus accumbens, caudate and putamen activity was associated with both ratings.
  - The PubMed page did not state the metre, the tempo or N.
  — [Matthews et al. 2020, NeuroImage, "The sensation of groove engages motor and reward networks"](https://pubmed.ncbi.nlm.nih.gov/32217163/)
- MEASURED (title and conference abstract only):
  - Spiech, Romkey, Alexander & Penhune recorded pupil size while participants heard "26 musical clips in either 4/4 or an uncommon meter" (7/8 is the example given).
  - Preliminary sustained pupil dilation "show[ed] no difference by meter".
  - The published version is titled "4/4 and more, rhythmic complexity more strongly predicts groove in common meters". No numbers were read; check the paper.
  — [RPPW 2025 abstracts (Jyväskylä)](https://www.jyu.fi/en/file/rppw20programmeandabstracts-5pdf); [PubMed 41402552](https://pubmed.ncbi.nlm.nih.gov/41402552/) / [PMC12708351](https://pmc.ncbi.nlm.nih.gov/articles/PMC12708351/) (not readable this pass)
- MEASURED (via Sioros et al.'s summary; secondary):
  - Madison 2006 defined groove as the "sensation of wanting to move some part of the body in relation to some aspect of the sound pattern".
  - Madison et al. 2011 found that beat salience, event density and fast metrical levels correlate with groove.
  - Madison & Sioros 2014 found that moving notes to faster metrical levels raised groove.
  — earlier notes, from [Sioros et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01036/full)
- MEASURED (reused, not re-checked): across 80 folk, jazz, rock and soul clips, groove correlated with RMS variability (r = .57) and, in a 22-clip subset, with beat salience (r = .49). — [Stupacher, Hove & Janata 2015](https://escholarship.org/content/qt2sw3r2dw/qt2sw3r2dw.pdf?t=nzi8vc)
- Not retrieved: Janata, Tomic & Haberman 2012. The Zenodo PDF returned binary content only, so no number from it is reported. — [Zenodo 997607](https://zenodo.org/record/997607)

### Inferences
- OUR INFERENCE: carry the inverted U into 3/4 and 6/8 as a *rank* target ("the middle of that metre's own corpus band"), not as an absolute syncopation value. Two reasons: each study's index has a different range, and the one non-4/4 study reports a weaker complexity-to-groove link in uncommon metres.
- OUR INFERENCE: Sioros's result gives a direct, metre-free rule. One anticipation of a phrase-final strong beat per phrase is the high-value syncopation; anticipating everything costs groove. In 3/4 the phrase-final target is normally beat 1 of the cadence bar. In 6/8 it is beat 1 or the dotted-quarter beat 4.

### Gaps
- No groove experiment in 3/4 or 6/8 melodies was found.
- Spiech et al.'s numbers are unread.
- Janata 2012 is unread.
- No study links groove to the rate of anticipation in triple-metre song.

---

## 4. How grouping in 2s and 3s organises stress: well-formedness, accent models, metric hierarchies, probe ratings

### Takeaway
Every formal account builds metre by stacking groups of 2 or 3. In GTTM, beats at each level are two or three apart at the next level down; London adds tempo limits and a maximal-evenness rule for non-isochronous beats. Povel & Essens add accent rules from grouping. Palmer & Krumhansl measured probe ratings for 2/4, 3/4, 4/4 and 6/8, and Prince & Schmuckler found corpus frequencies correlate with those ratings at a mean r of .87. Neither set of per-position numbers was readable this pass: they exist only in figures.

### Cited Findings
- THEORY ONLY (GTTM; definitions given from background knowledge, since the source page could not be fetched this pass; check against Lerdahl & Jackendoff 1983):
  - MWFR 1: every attack point is associated with a beat at the smallest metrical level.
  - MWFR 2: every beat at a given level is also a beat at all smaller levels.
  - MWFR 3: at each level, strong beats are spaced two or three beats apart.
  - MWFR 4 (tactus and immediately larger levels): beats are equally spaced.
  - MWFR 3 is the formal statement of "grouping in 2s and 3s", and MWFR 4 is relaxed for additive metres.
  — [Generative theory of tonal music (overview page; not fetched)](https://www.wikiwand.com/en/Generative_theory_of_tonal_music)
- THEORY ONLY: Temperley & Sleator formalised the metrical preference rules and limited well-formed hierarchies to five levels. A ternary metre such as 3/4 is drawn with three middle-level beats per bar and two lowest-level beats per beat. — [van der Weij, Pearce & Honing 2024, Oxford Handbook of Music and Corpus Studies chapter](https://www.marcus-pearce.com/assets/papers/VanDerWeijEtAl2024.pdf)
- THEORY ONLY (Povel & Essens 1985; rules from background knowledge, the original was not read):
  - Accents fall on isolated tones, on the second tone of a two-tone cluster, and on the first and last tones of clusters of three or more.
  - A clock (beat of a given period and phase) scores C = W·s + u, where s = ticks on silence and u = ticks on unaccented tones (W = 4 in the original; check).
  - The weighted s and u structure of the C-score is confirmed by [MMM 2003](https://www.mcg.uva.nl/mmm-2003/papers/mmm-16/mmm-16.html).
  - An independent study supports the clock-induction model as an account of metric processing. — [Hébert & Cuddy 2002](https://link.springer.com/article/10.3758/BF03196795)
- THEORY ONLY (London, *Hearing in Time*, via the book introduction; reused):
  - Metre is "a musically particular form of entrainment".
  - Perceived metre type depends on tempo ("tempo-metrical types").
  - Chapters 7 and 8 give one set of well-formedness constraints covering isochronous and non-isochronous metres, including maximal evenness of the beat layer.
  - The numeric limits (shortest subdivision, preferred and maximal beat period, maximal cycle) from London 2002 were not extractable; the PDF has no text layer.
  — [London, Hearing in Time intro](https://musikwissenschaft.univie.ac.at/fileadmin/user_upload/i_musikwissenschaft/Forschung/Vortragsreihen/J_London_Hearing_in_Time_Intro.pdf); [London 2002 PDF (no text)](https://cdn.carleton.edu/uploads/sites/721/2021/12/London-2002-MP-Cog-Constraints.pdf)
- MEASURED (Palmer & Krumhansl 1990, as described secondhand):
  - They counted event frequency by metric position in classical works by four composers and collected goodness-of-fit probe ratings from North American listeners.
  - Ratings reflected the metrical hierarchy, and "musicians show[ed] deeper hierarchical differentiation".
  - No per-position numbers appear in any secondary source read.
  — [van der Weij, Pearce & Honing 2017](https://pure.uva.nl/ws/files/13011148/fpsyg_08_00824.pdf); [Ladinig et al. 2009](https://mcg.uva.nl/mcg-2023/papers/ladinig-et-al-2009a.pdf); [London, Polak & Jacoby 2017 (PBR)](https://link.springer.com/article/10.3758/s13423-016-1093-7)
- MEASURED (Prince & Schmuckler 2014, *Music Perception* 31(3):254–270; abstract and figure caption only):
  - Bach, Mozart, Beethoven and Chopin; occurrences of the 12 pitch classes tallied at each metric position.
  - Figure 2 plots "frequency of occurrence and Palmer-Krumhansl (1990) goodness of fit ratings, all standardized to maximum of 1" for 2/4, 3/4, 4/4 and 6/8.
  - Corpus distributions correlated with the Palmer & Krumhansl hierarchies at a **mean r = .87**, against a mean inter-composer correlation of .92.
  - Per-position values are in the image only. **Not read; must be digitised from Figure 2 of the original.**
  — [Murdoch research portal record](https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/The-tonal-metric-hierarchy-A-corpus-analysis/991005541603407891); [ResearchGate figure page](https://www.researchgate.net/figure/Metric-hierarchy-values-frequency-of-occurrence-and-Palmer-Krumhansl-1990-goodness-of_fig2_260095089)
- MEASURED (tonal-metric coupling, abstract): "tonally stable pitch classes and metrically stable temporal positions co-occurred beyond their simple joint probability". Pitch distributions at metrically stable positions matched the tonal hierarchy more closely. This held across composers, time signatures and modes. — [Prince & Schmuckler 2014](https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/The-tonal-metric-hierarchy-A-corpus-analysis/991005541603407891)
- MEASURED (Western onset-frequency profiles do not hold across cultures):
  - Corpus: 15 Malian jembe performances, about 42,297 onsets, in a four-beat cycle with ternary subdivision (like 12/8).
  - "onbeat positions … are articulated less frequently than the upbeat metrical positions that immediately precede them" (except beats 3 and 4 in Maraka).
  - The most frequent onset locations are not periodically spaced (2+3+3+4 in Manjanin and Woloso).
  - The authors conclude that onset frequency "does not correspond to patterns of metrical accent". The values are in Fig. 5 only.
  — [London, Polak & Jacoby 2017, Psychonomic Bulletin & Review](https://link.springer.com/article/10.3758/s13423-016-1093-7)
- MEASURED (same point, other traditions, qualitative): for Turkish makam and Malian jembe, onset distributions are "more spread out" and metrical salience patterns are not evident (Holzapfel 2015; London, Polak & Jacoby 2017, as summarised). — [van der Weij, Pearce & Honing 2024](https://www.marcus-pearce.com/assets/papers/VanDerWeijEtAl2024.pdf)

### Inferences
- OUR INFERENCE: the cross-cultural invariant is the *tree*: groups of 2 or 3, levels indexed relative to the felt beat. The *onset profile on the tree* is a style variable. Classical and Essen music fill strong slots most. Jembe music fills the slot just before the beat more than the beat itself. Pop sits between (rock anticipates about half its beat-1 stresses; prior report). So "how often a melody arrives one division early" is properly one style weight on a fixed tree. This is exactly the two-step model of the prior report, and Mali is a natural third style row at the extreme.
- OUR INFERENCE: Prince & Schmuckler's coupling gives a principled answer to "how strongly a melody may lean on one pitch". The lean should be *metrically placed*: concentration of the tonic or commonest pitch is expected to be higher on beat 1 than elsewhere. A global commonest-pitch ceiling (K5, 749.255) could then be paired with a positional check.

### Gaps
- Per-position Palmer & Krumhansl ratings and Prince & Schmuckler frequencies for 3/4 and 6/8 remain unread; they need the originals and figure digitisation.
- London's numeric tempo limits are unread.
- Povel & Essens's original accent rules and W are unverified this pass.

---

## 5. Measured beat-position profiles in corpora by metre (3/4, 6/8, 2/4, 4/4)

### Takeaway
The only fully numeric per-slot profile found is for 4/4: Huron's Essen tally, as published in Murphy 2020. On it, beat 1 takes 25.5% of onsets, beat 3 19.0%, beat 4 17.9% and beat 2 13.6%. Beat 1 takes 33.6% of on-beat onsets against an even-spread 25%. No numeric onset or duration profile for 3/4 or 6/8 was found in any readable source. Palmer & Krumhansl and Prince & Schmuckler chart them only as figures, and Huron's *Sweet Anticipation* profiles were not accessible. So the beat-1 advantage in triple metre is an open number.

### Cited Findings
- MEASURED (Essen 4/4; counts from Huron and Ommen's Essen tally as quoted by Murphy; re-checked this pass). Sixteenth-note slot counts, total 75,242 onsets:
  - Beats: beat 1 19,221; beat 2 10,226; beat 3 14,280; beat 4 13,458.
  - Off-beat eighths: inside beat 1 2,116; inside beat 2 5,661; inside beat 3 2,380; inside beat 4 5,964.
  - Sixteenth positions: 24, 412, 25, 430, 24, 348, 39 and 634, in order through the bar; the last sixteenth before the next downbeat is the largest.
  — [Murphy 2020, Journal MusMat](https://musmat.org/wp-content/uploads/2020/06/05-Scott.pdf). The paper covers 4/4 only and lists 2/4, 3/4, 6/8, 9/8 and 12/8 as future work.
- MEASURED (listener salience in 4/4, from the prior report): beat 2 (1.86) > beat 3 (1.69) > beat 4 (1.33). That ordering differs from the Essen onset ordering. — [Ladinig & Honing](https://eprints.illc.uva.nl/id/document/1077)
- MEASURED (metre shares in Essen):
  - Essen holds 8,473 songs (Germany 5,365, China 2,246, other Europe 848). — [KernScores data page](https://kernscores.stanford.edu/help/data)
  - Of 5,592 melodies, duple-type metres are about 55% and 3/4, 6/8, 3/8 and 6/4 together about 43% (reused, not re-checked). — [Toiviainen & Eerola 2005](https://archives.ismir.net/ismir2005/paper/000049.pdf)
  - A German Essen subset (4,966 songs) has 4/4, 2/4, 3/4 and 6/8 as its commonest signatures. The per-metre histogram is in Fig. 2 only. In the "empirical" training split, 3/4 is 296 of 1,136 German training rhythms but only 24 of 1,136 Chinese. — [van der Weij, Pearce & Honing 2017](https://pure.uva.nl/ws/files/13011148/fpsyg_08_00824.pdf)
- MEASURED (pop corpus metre shares, drum MIDI): in 48,176 MIDI files (4,765,947 bar tokens), 4/4 is 90.3% of bars, 3/4 3.9%, 2/4 2.3%, 6/8 1.1% and 12/8 0.4%. — [Mauch & Dixon 2012, ISMIR](https://ismir2012.ismir.net/event/papers/163_ISMIR_2012.pdf)
- MEASURED (correlational, no per-slot values):
  - Prince & Schmuckler: mean r = .87 between corpus position frequencies and Palmer & Krumhansl ratings across 2/4, 3/4, 4/4 and 6/8 (§4).
  - Essen downbeat probabilities and average durations correlate "moderately to highly" with a corpus of 38 North American children's songs for diatonic scale degrees. The Essen corpus matches those songs more closely than the Billboard Hot 100 does. — [Verosky 2023, EMR](https://doaj.org/article/204c0bcf8368424f9de55d7d15c60137)
- MEASURED (Temperley's level model, from the prior report): four level parameters capture most of the onset structure of Essen 4/4 (cross-entropy 42.47 against 62.37 uniform). — [Temperley 2010](https://davidtemperley.com/wp-content/uploads/2015/11/temperley-mp10.pdf)
- Not found: Huron's *Sweet Anticipation* Essen onset profiles for 3/4 and 6/8, Temperley's *Music and Probability* triple-metre parameters, and any duration-by-position table for triple metre. No readable copy was located.

### Inferences
- OUR INFERENCE (arithmetic on the Essen 4/4 counts):
  - On-beat onsets are 57,185 of 75,242 (76.0%), off-beat eighths 16,121 (21.4%), sixteenths 1,936 (2.6%).
  - Beat 1's share of on-beat onsets is 19,221 / 57,185 = **0.336**, which is 1.34 times the even-spread 0.25.
  - Beat 1 is 1.88 times beat 2, 1.35 times beat 3 and 1.43 times beat 4.
  - **The beat before the downbeat (beat 4) carries 1.32 times as many onsets as beat 2**, although the tree gives them equal weight.
- OUR INFERENCE: the off-beat eighth *inside a weak beat* (inside beat 2 or beat 4, so just before a strong beat) carries (5,661 + 5,964) / (2,116 + 2,380) = **2.6 times** as many onsets as the off-beat eighth inside a strong beat.
  - Folk 4/4 therefore keeps strong beats long ("strong is long", prior report) and fills the weak beat before the next strong one.
  - This is the same neighbour effect as Temperley's hierarchical model. It does not show anticipation: whether the following beat is empty cannot be read from slot totals.
- OUR INFERENCE (a transfer guess for 3/4, weak):
  - If the 4/4 folk ratio of beat-1 share to an even spread (1.34) held in 3/4, beat 1 would take 1.34 × 1/3 ≈ **0.45** of on-beat onsets. That coincides with the K3 first-beat line (0.45) cut from the 3/4 standards (TEAM FIGURE, fixlist "K3's first-beat line is borrowed").
  - This is onsets, not stressed syllables, and one metre, not three. It is a plausibility check only.
  - By the beat-4 analogy, beat 3 of 3/4 (the beat before the downbeat) would carry more onsets than beat 2. Ladinig & Honing's listener salience, which decays through the bar, points the other way. This is the open beat-2-versus-beat-3 question of 749.252, and Essen 3/4 can settle it in an hour.

### Gaps
- No numeric 3/4 or 6/8 onset or duration profile in any readable source. Exact Prince & Schmuckler and Palmer & Krumhansl figures need the originals.
- No duration-weighted (as opposed to onset) profile by metre.
- No profile of where melodic notes fall in 3/4 or 6/8 pop at all.

---

## 6. How often melodies arrive one division early (anticipation and syncopation rates) in triple and compound metres

### Takeaway
No published study reports an anticipation or syncopation rate for melodies in 3/4 or 6/8, in any style. Every measured rate is 4/4 or 2/4:
- Rock: 22.8% of stressed syllables at the eighth level, about three quarters of syncopations being anticipations (prior report).
- Chart pop: 1.5% of syllables in 1900 rising to 19.3% in 1999 (prior report).
- American popular music 1890 to 1939: syncopations per sampled passage roughly doubled, from just over one to nearly two.
- 19th-century published vocal music: "fourth-position" (anticipatory) syncopation is absent.

Cross-culturally, the opposite extreme is measured: Malian jembe drumming articulates the slot just before a beat more often than the beat. The rate is a style variable on a fixed tree, and for threes it must be counted.

### Cited Findings
- MEASURED (American popular recordings, 1890 to 1939):
  - One randomly chosen bar was transcribed from each of 437 works. A syncopation was defined as a "lacuna", an onset sustained through a stronger, empty position.
  - Syncopation density "nearly doubled, from just over one syncopation to nearly two" per sampled passage across the 50 years. Pattern variety peaked in the 1910s.
  - Per-decade values are in Figures 3 and 4 only. No metre split was reported in the summary read.
  — [Huron & Ommen 2006, via the course page summary](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/syncopation.html) (secondary; check against *Music Theory Spectrum* 28:211–31)
- MEASURED (historical, abstract only):
  - Temperley separates "second-position" from "fourth-position" syncopation (accent on the 2nd or 4th quarter of a unit) and notes that fourth-position syncopation tends to be anticipatory.
  - It "appears to be absent from published 19th-century vocal music, British or American". It is first notated in ragtime around 1900 and was sung by African-American performers before it was notated.
  — [Temperley 2021, *Popular Music* 40(1):18–41](https://cambridge.org/core/journals/popular-music/article/origins-of-syncopation-in-american-popular-music/941F3ADA4C6254F1D26025152F4806F3)
- MEASURED (rock, 4/4 only; reused from the prior report, not re-checked):
  - SQ = 0.228 at the eighth level.
  - Share of stressed syllables arriving early, by target beat: beat 1 0.504, beat 3 0.554, beat 2 0.439, beat 4 0.351.
  - 0.772 of eighth-level syncopations are early rather than late.
  - 17 of the top 100 songs were dropped for non-4/4 or 2/4 metre.
  — [Tan, Lustig & Temperley 2019](https://davidtemperley.com/wp-content/uploads/2019/04/tan-lustig-temperley.pdf)
- MEASURED (cross-cultural extreme, drums not melody): in jembe performances (4 × 3 pulses, about 42,000 onsets), on-beat positions are articulated less often than the upbeat position that immediately precedes them. — [London, Polak & Jacoby 2017](https://link.springer.com/article/10.3758/s13423-016-1093-7)
- MEASURED (perception): the same syncopated pattern is rated more syncopated in 6/8 than in 4/4 (r = 0.81). — [Song, QMUL thesis](https://core.ac.uk/download/77042192.pdf)
- MEASURED (listener value of one anticipation per phrase, 4/4): see §3. — [Sioros et al. 2014](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01036/full)
- TEAM FIGURES (fixlist):
  - Hooktheory pop 3/4 against the lead-sheet waltz, by song: onsets on a beat 0.68 against 0.84 (749.233).
  - Deduced pop 3/4 stress table: 0.50 on the first beat, 0.29 on another beat, 0.21 off the beat (the deduction-method check).
  - Off-beat stress mark 0.26 (K3 ruling).
  - Engine early entry fires at 4/4's 0.2 outside 4/4 (749.253).

### Inferences
- OUR INFERENCE: the measured range of "one division early" runs from about 0 (19th-century song, and by inference Essen folk) to 0.35–0.55 of stressed beat targets (rock), and to "more often than the beat" (jembe). That range is why the rate must be a style weight and not a metre constant.
- OUR INFERENCE: in 3/4 the natural anticipation targets, by analogy with rock, are beat 1 (the phrase or bar head) and secondarily the other beats. In 6/8 they are the two dotted-quarter beats, and the early slot is the third eighth of the previous beat. The rock pattern (strong-beat targets anticipated more: 0.50 to 0.55, against 0.35 to 0.44 for weak beats) predicts that in pop 3/4 most anticipations land just before beat 1. That would *lower* the first-beat stress share, which is consistent with the clips' syncopated windows pulling K3 down (749.236).
- OUR INFERENCE: a share of on-beat onsets of 0.68 in Hooktheory 3/4 pop, against 0.84 in waltz standards (TEAM FIGURE), implies an off-beat onset share of about 0.32. Only part of that is anticipation; a beat-empty test is needed.

### Gaps
- No published anticipation or syncopation rate for any 3/4, 6/8 or 12/8 melody corpus (pop, folk or art song).
- No early-versus-late split outside 4/4 rock.
- Huron & Ommen's metre split, if any, is unread.

---

## 7. How many distinct bar rhythms a section or tune uses (rhythmic vocabulary and repetition)

### Takeaway
No published count of "distinct bar rhythms per 16-bar section" exists for any melody corpus or metre. The nearest measured numbers:
- Drum MIDI: 656,798 bar types in 4.77 million bar tokens; 6.23% of tokens are one-off types; a local repetition index of 33%.
- Pop melodies (POP909): 2 to 3 distinct phrases per song, from the prior notes.
- Folk-song similarity work: rhythm groups the variants of a tune, and metre notation dominates rhythmic dissimilarity.

The team's own counts (ours about 10 against pop 3/4 about 6 per 16 bars) are therefore the only metre-specific figures. A chance baseline and an SRDC baseline must come from arithmetic.

### Cited Findings
- MEASURED (drum MIDI, pop, all metres pooled):
  - 48,176 files, 4,765,947 bar tokens (about 99 bars per song), 656,798 bar types.
  - Productivity (types seen once / tokens) = 6.23%.
  - Repetition indices R_loc = 33% and R_sw = 74% for full patterns.
  - The frequency-of-frequencies plot is roughly a straight line in log-log ("scale-free"). No per-metre type counts.
  — [Mauch & Dixon 2012](https://ismir2012.ismir.net/event/papers/163_ISMIR_2012.pdf)
- MEASURED (reused from earlier notes, not re-checked): in POP909, repeated phrases cover about 50% to 90% of most songs, and more than 90% of songs have two or three distinct melodic phrases. — [Dai, Zhang & Dannenberg 2020](https://arxiv.org/abs/2010.07518)
- MEASURED (Dutch folk, rhythm similarity):
  - Corpus: 141 melodies from *Onder de groene linde*.
  - Melodies notated in a different metre from the query ranked lowest; "a very different rhythmic structure expressed by a different meter notation" was the main cause.
  - Metre-specific subgroups ranked far better than whole tune groups (Frankrijk 2b 3/4 subgroup mean rank 6.81 against 45.51; Deze morgen 6/8 subgroup 11.08 against 42.94).
  — [Volk et al. 2007, ISMIR](https://archives.ismir.net/ismir2007/paper/000293.pdf)
- MEASURED (folk segmental patterns):
  - 1,192 pieces and 5,955 phrase segments, mostly Essen (German *kinder*, Alsatian, Swiss, Austrian, Yugoslavian, Chinese Shanxi), plus Bach chorales and Nova Scotia songs.
  - The German children's songs contain "extensive duplication of musical material", enough that they were down-weighted. No repetition figures are given.
  — [Conklin & Anagnostopoulou 2006](https://www.ehu.eus/cs-ikerbasque/conklin/papers/1526-5528-2006-18-03-0285.pdf)
- MEASURED (from the prior report): 7% of phrases in 348 older American popular songs use the same rhythm in every bar, and a further 28% follow a strict layout such as abab. — [Dai et al., arXiv 2209.00182](https://arxiv.org/pdf/2209.00182)
- TEAM FIGURES:
  - A section's first 16 sung bars use a median of 10 different bar rhythms in ours (middle half 8 to 12) against 6 in pop 3/4 clips (4 to 8).
  - Bars on a rhythm already sung: 0.375 in ours against 0.625 in the clips (749.259).
  - Two-bar exact repeat two back: 0.231 in the clips against 0.012 to 0.014 in ours (749.257).
  - Rhythm again, by song: pop 3/4 0.55 against lead-sheet waltz 0.85 (749.233).

### Inferences
- OUR INFERENCE (algebra linking the two team counts): if a section has B sung bars and D distinct bar rhythms, the share of bars on a rhythm already sung is (B − D)/B. For B = 16: D = 6 gives 0.625 and D = 10 gives 0.375. These are exactly the paired team figures, so they are one statistic, not two. A target on either fixes the other.
- OUR INFERENCE (SRDC baseline for 16 bars of four-bar phrases):
  - If S and R share rhythm, D, and C each add new bar rhythms, and each phrase holds about 2.5 distinct bars with one cadence-bar type shared across phrases, then D ≈ 2.5 (S = R) + 2 (D, minus the shared cadence bar) + 1 to 2 (C, partly returning) ≈ 5.5 to 6.5. That matches the clips' 6.
  - An engine drawing each line's window freshly from hundreds of candidates will tend toward 1 to 1.5 new types per two bars, about 8 to 12, which is what is observed.
- OUR INFERENCE (chance): at eighth-note resolution a 3/4 bar has at most 2⁶ = 64 onset patterns, and a 6/8 bar also 64, against 2⁸ = 256 for 4/4. So equal rhythmic "freedom" gives more chance coincidences in threes, and targets must be set per metre (agreeing with the prior report's point about two-bar patterns).
- OUR INFERENCE: Mauch & Dixon's scale-free type distribution suggests a Zipf-type bar-rhythm vocabulary within songs too. A useful metre-free summary per section is the share of bars covered by the commonest bar rhythm, with the type-token ratio D/B beside it.

### Gaps
- No published per-tune or per-section bar-rhythm vocabulary count for Essen, hymns, lieder or pop melodies in any metre.
- Nettheim's Essen bar-rhythm study could not be fetched.
- R_loc and R_sw are not defined in the summary read; check Mauch & Dixon before reuse.

---

## 8. Licences of every corpus and archive named

### Takeaway
Clear open licences: OpenScore Lieder (CC0), Lakh MIDI (CC BY 4.0) and CoCoPops (CC BY 4.0), the last two from the prior report. The HookTheory data released with Sheet Sage is CC BY-NC-SA 3.0, which allows non-commercial machine processing with attribution and share-alike. The licences of Essen and KernScores are unconfirmed. TheSession.org stays excluded.

### Cited Findings
| Corpus / archive | Licence | Machine processing? | Source |
|---|---|---|---|
| Essen Folksong Collection (EsAC; KernScores copy, 8,473 songs) | **Licence unconfirmed.** The KernScores data page states none. The CCARH wiki notes only that Schaffrath's data were transferred to Ewa Dahlig-Turek | Unconfirmed | [KernScores](https://kernscores.stanford.edu/help/data); [CCARH ESAC](https://wiki.ccarh.org/wiki/ESAC) |
| HookTheory dataset released with Sheet Sage (about 50 h of melody and harmony annotations) | **CC BY-NC-SA 3.0** (data and models); code MIT | Yes, non-commercial, with attribution and share-alike. Whether the project's 3/4 and 6/4 clips come from this release is not confirmed here | [Sheet Sage README](https://github.com/edychat/sheetsage) |
| OpenScore Lieder | CC0 (from the prior report; not re-checked) | Yes | [repo](https://github.com/OpenScore/Lieder) |
| Meertens Tune Collections / *Onder de groene linde* (Volk et al. 2007) | CC BY-NC-SA 3.0 for MTC (prior report; not re-checked) | Non-commercial | [MTC](https://www.liederenbank.nl/mtc/) |
| Lakh MIDI | CC BY 4.0 on the collection (prior report) | Yes; songs are in copyright | [LMD](https://colinraffel.com/projects/lmd/) |
| Mauch & Dixon drum MIDI corpus (48,176 files) | Licence unconfirmed | Unconfirmed | [paper](https://ismir2012.ismir.net/event/papers/163_ISMIR_2012.pdf) |
| Conklin & Anagnostopoulou datasets (CCARH Nova Scotia, Bach; Essen) | Licence unconfirmed | Unconfirmed | [paper](https://www.ehu.eus/cs-ikerbasque/conklin/papers/1526-5528-2006-18-03-0285.pdf) |
| Malian jembe recordings (London, Polak & Jacoby) | Licence unconfirmed | Unconfirmed | [paper](https://link.springer.com/article/10.3758/s13423-016-1093-7) |
| Huron & Ommen 437-recording sample | Licence unconfirmed (not released as far as seen) | n/a | [summary](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/syncopation.html) |
| Rolling Stone stress files (Tan, Lustig & Temperley) | None stated at source; CC BY 4.0 as redistributed in CoCoPops (prior report) | Yes via CoCoPops | prior report |
| 3/4 and 6/8 lead sheets (Wikifonia standards, project-held) | Licence unconfirmed; songs largely in copyright | Unconfirmed; store aggregates only | (no source read) |
| Milne & Herff 2020 rhythm data | A Western Sydney research-data record exists; licence unconfirmed | Unconfirmed | [data record](https://research-data.westernsydney.edu.au/published/82033dc0da7611eda18a3d1ddaa0821f) |
| TheSession.org | Licence forbids AI processing: **not used**. McBride & Fitch 2026 (arXiv 2607.12673), which relies on it, appeared in a search and is **flagged, not relied on** | No | [arXiv 2607.12673](https://arxiv.org/pdf/2607.12673) |

### Inferences
- OUR INFERENCE: if the Hooktheory clips are from the CC BY-NC-SA release, counting them for an internal engine is non-commercial use. Any table derived from them that is redistributed would need to be share-alike. This is not legal advice.

### Gaps
- The Essen licence needs a direct statement from its custodians or the EsAC site.
- The provenance of the project's Hooktheory clips should be confirmed against the Sheet Sage release.

---

## 9. Candidate TESTABLE IDEAS

### Takeaway
The cheapest new results come from counting beat-position profiles in Essen 3/4 and 6/8 and in the Hooktheory clips. These would supply the triple- and compound-metre numbers the literature never published. Three variables bear directly on open findings: the beat-1 ratio (749.231, 749.252, K3), the beat-empty anticipation rate (749.253, 749.236), and distinct bar rhythms per section (749.259, 749.257).

### Cited Findings
- The rows below rest on the findings in §§1 to 8. Each row's label says whether its expected value is MEASURED somewhere, THEORY ONLY, or OUR INFERENCE.

### Inferences
| # | Variable | Expected direction or value | How to count (data already held or a named open source) | 749 finding | Label |
|---|---|---|---|---|---|
| 1 | Beat-1 share of on-beat onsets, and the ratio of beat 1 to the mean of beats 2 and 3, in 3/4 | Above 1/3. If 4/4 folk's 1.34 × even-spread ratio holds, about 0.45 | Essen 3/4 (licence unconfirmed), Hooktheory 3/4 clips, 3/4 lead sheets, Lieder 3/4: onsets per eighth slot per metre; report raw and duration-weighted | 749.231, 749.252, K3 line | OUR INFERENCE (Essen 4/4 counts MEASURED) |
| 2 | Beat 3 against beat 2 in 3/4 (onsets and stressed syllables) | Beat 3 ≥ beat 2 by the 4/4 folk analogy (beat 4 is 1.32 × beat 2). Listener salience predicts the reverse | Same counts as row 1. For stressed syllables, the worded 3/4 lead sheets and Lieder; likelihood-ratio test of a beat-2/beat-3 feature (prior report row 5) | 749.252 ("whether the stress score prefers beat one over beats two and three") | OUR INFERENCE |
| 3 | 6/8 slot profile: positions 1 and 4 against 2, 3, 5 and 6; third eighth (pre-beat) against second | 1 > 4 ≫ others; the pre-beat eighths (3 and 6) above 2 and 5, as the pre-strong-beat eighth is 2.6 × in 4/4 folk | Essen 6/8, 6/8 lead sheets, Hooktheory 6/4 (scaled), Lieder 6/8 | 749.231 (6/8 first-beat stress 0.26 against lead sheets' 0.509) | OUR INFERENCE |
| 4 | Beat-empty anticipation rate: note on the last division before a beat, beat not re-struck, per beat target | Essen and standards near 0; Hooktheory pop well above; most anticipations aimed at beat 1 in 3/4 and at beats 1 and 4 in 6/8 | Notes-only scan of each corpus by metre; split by target beat; early versus late (rock gives 0.772 early) | 749.253 (early entry at 4/4's 0.2), 749.236 | OUR INFERENCE (rock rates MEASURED, 4/4 only) |
| 5 | LHL (or Pressing) syncopation per bar on the level-indexed tree, distribution by metre and style | Pop 3/4 above waltz standards; 6/8 needs its own band (rated more syncopated than 4/4 for equal patterns) | Compute per bar on all held corpora; set marks at each metre's own interquartile range | 749.256 (4/4 figures borrowed), off-beat mark 0.26 | MEASURED (model and listener fit) + OUR INFERENCE (bands) |
| 6 | Phrase-final anticipations per phrase | About 1 per phrase in pop; about 0 in folk and hymn; never "every note" | Mark phrase ends (line ends or rests) and test whether the final strong-beat note arrives one division early | 749.244, 749.232, 749.235 (title-line entry) | MEASURED in 4/4 (Sioros) + OUR INFERENCE for threes |
| 7 | Distinct bar rhythms D per 16 sung bars, and the share of bars on a rhythm already sung, (16 − D)/16 | Clips about 6 (0.625); Essen 3/4 folk probably fewer (more repetition); an SRDC baseline gives about 5.5 to 6.5 | Count per section in Hooktheory 3/4 and 6/4, Essen 3/4 and 6/8 (per tune), lead sheets; add a shuffled-bar chance baseline | 749.259, 749.257 | TEAM FIGURE + OUR INFERENCE |
| 8 | Share of bars covered by the commonest bar rhythm per section, with the type-token ratio | A concentrated, Zipf-like vocabulary (scale-free in drum MIDI) | Same counts as row 7; rank-frequency slope per metre | 749.259, 749.248 (title-line commonest share) | MEASURED (drums, pooled metres) + OUR INFERENCE |
| 9 | Commonest pitch or tonic share on beat 1 against other slots | Higher on beat 1 (tonal-metric coupling beyond joint probability) | Essen, Lieder, lead sheets: pitch-class distribution by metric level; compare the engine | K5, 749.255 (commonest-pitch ceiling) | MEASURED (Prince & Schmuckler, classical, abstract) + OUR INFERENCE |
| 10 | Onset evenness and balance (DFT magnitudes) per bar and per two bars | Engine inside the clips' interquartile range; extreme evenness or unevenness rarer in corpora | Compute on all held corpora, metre-free | 749.257 (rhythm variety) | MEASURED (affects liking and memory; direction unread) + OUR INFERENCE |
| 11 | Metre clarity in 6/8 builds: duration-weighted onset autocorrelation at a lag of 3 eighths against 2 | 6/8 builds favour 3-eighth periodicity (otherwise heard as 3/4) | Engine output against 6/8 lead sheets and Essen 6/8 (notes-only classifier was 83% to 97% accurate) | 749.231 (6/8 first-beat stress low) | MEASURED (classifier) + OUR INFERENCE |
| 12 | Onset share in the slot just before each beat, compared across styles (folk, pop, and an external jembe reference) | Folk lowest; pop middle; jembe above on-beat. One tree, one style weight | Held corpora for folk and pop; jembe figures need digitising from London, Polak & Jacoby (2017) Fig. 5 | 749.253 (style weight on fixed tree) | MEASURED (jembe, qualitative) + OUR INFERENCE |

### Gaps
- Rows 1 to 3 need Essen's licence confirmed before Essen counts are relied on; until then, use the project-held lead sheets, Hooktheory clips and CC0 Lieder.
- Rows 9 and 10 need the full Prince & Schmuckler and Milne & Herff papers for direction and size.
- No row can be scored against a published triple-metre pop figure, because none exists. The hold-out design in the prior report remains the error bar.
