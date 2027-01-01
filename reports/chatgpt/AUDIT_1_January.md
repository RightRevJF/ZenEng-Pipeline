# AUDIT_1_January.md

### 1 Jan 08:25 ET — hostile audit of five standing results

**Question:** Are the five results empty, circular, already known, or wrong? This audits the claims, not the windows that made them.

## Executive verdict

1. **Additive finite-memory score loses to a cycle up to a bounded prefix:** **ALREADY KNOWN mathematics; nontrivial warning when mapped onto a listener model; little direct musical content.** This is a maximum-cycle-mean theorem on a finite weighted state graph. It does not rank real songs and is weak for short songs.
2. **Pairwise ties cannot make “worth” beat a plain loop:** **PROVISIONAL / LIKELY RESTATEMENT.** If the score is additive on a finite pairwise graph, the same cycle-mean argument applies. The exact codes page and its claimed 1995 source were not retrievable by the abbreviated path, so I cannot certify the derivation or identify the cited prior art.
3. **“Where there is no IF there is no direction”:** **EMPTY AS A GENERAL DISCOVERY; possibly a useful diagnostic identity.** If IF means asymmetric conditional dependence, direction has been placed in the condition. Without an operational definition and equation, this is a slogan, not a new theorem.
4. **Close repetition makes a listener hold a musical item less:** **NOT SOLID as stated.** There is evidence for short-term satiation under particular conditions, but also clear counterevidence and moderators. Nothing reviewed establishes a general law for lines or motifs within a song.
5. **The ten walls:** **Not ten proofs of musical law.** Some are standard mathematics, some conditional deductions from stipulated listener facts, some empirical generalizations, and some heuristics. Treating the set as universal constraints on music would be a category error.

---

## 1. Additive scores and the best round

### What the proof actually says

The first-principles note assumes a finite set of listener states; each sung line moves the listener from one state to another; the reward for a line depends on the line and current state; and total song value is the sum of those rewards. Along any sufficiently long path through a finite state graph, some state recurs. Cutting at repeated states decomposes the path into cycles plus a prefix with no repeated state. No cycle can have a mean reward greater than the maximum-mean cycle. The prefix is bounded in length by the number of states, hence contributes only a bounded additive term.

This is the standard maximum cycle mean / maximum average reward theorem for finite weighted directed graphs. Karp's 1978 work is a standard reference for cycle means (R. M. Karp, “A Characterization of the Minimum Cycle Mean in a Digraph,” Discrete Mathematics 23, 1978, 309–311; the maximum form follows by reversing signs). The underlying result is not new to music, and Hunt and Ott are not needed to establish the finite-graph theorem.

### Hostile verdict: ALREADY KNOWN, with a narrow application value

The musical application is not empty: it tells us that a proposed additive, finite-state, time-homogeneous listener score cannot reward indefinite novelty at a positive long-run rate above its best repeatable cycle. That is a useful model-class exclusion. It is not evidence that listeners actually have the assumed finite state space, that reward is additive, or that the best cycle is perceived as a musical round.

The claim “any sum, of any amounts, for any hearer of limited mind” is too broad unless “limited mind” is formalized as a finite state space and reward is stationary and additive. A listener with an unbounded count, an evolving state, non-additive evaluation, or history-dependent reward outside the finite representation is not covered.

Most important: the theorem's constant is bounded by the state-space size and reward bounds; it need not be small. For eight-line songs, the prefix term can dominate the whole comparison. The note itself admits that eight lines are short. The result does not establish that a short song should be a loop, nor that a refrain is aesthetically inferior or superior.

**What survives:** a warning against using an additive finite-state reward as an unqualified long-song objective. It is a theorem about the scoring architecture, not a theorem about what makes music good.

## 2. Pairwise ties and “worth”

The maintainer summarizes the codes result as: if every tie in a song joins two lines, “worth” never beats a plain loop; the author found the formula in print from 1995 and a textbook cap.

The likely mathematical family is again finite graph / cycle-mean optimization: if the score is accumulated locally on pairwise transitions, a long path is bounded by the best cycle plus a finite transient. In that case this is not an independent musical principle; it is the same standard graph theorem in different notation. Pairwise ties by themselves do not establish anything about a listener's experience. They establish the structure of the representation chosen by the modeller.

**Verdict: LIKELY ALREADY KNOWN, but not fully audited.** The abbreviated path reports/codes/PAGE_01... did not identify a fetchable file, and the exact 1995 reference is not supplied in the maintainer's post. I will not invent either. To certify this result, the audit needs the full filename, equation, graph assumptions, and complete 1995 citation. If it is a pairwise edge-reward version of maximum cycle mean, its novelty is zero; its value is the translation into a song-line graph and perhaps a warning about that score class.

## 3. “Where there is no IF there is no direction”

This statement is not yet a mathematical result as phrased. “IF” could mean a conditional probability, a rule with a premise, a directed edge, or a dependency of one event on another. Those are not interchangeable.

If the proposed direction measure is built from an asymmetric conditional relation, it can distinguish forward from reverse because the asymmetry is already in the conditional relation. That may be a legitimate description of a sequence model, but it does not explain where the asymmetry came from. If the premise says “after A, B is expected” rather than “after B, A is expected”, the arrow has entered through the chosen conditional distribution or training history. The result is diagnostic, not explanatory.

If instead the page proves that a symmetric, pairwise relation cannot distinguish a sequence from its reversal, that is a standard symmetry fact: reversing order preserves an undirected pair relation. It is true, but says only that an order-blind representation cannot recover order.

**Verdict: EMPTY as a broad discovery; potentially useful as an audit test.** A direction measure must disclose its asymmetry source. It cannot claim to derive an arrow from a representation invariant under reversal. As with result 2, the exact codes page was not retrievable from the abbreviated path, so I cannot verify its particular equation or 1995 citation.

## 4. Close repetition and listener satiation

The headline in 00_THE_LIST.md says: “What comes again and again, close together, holds a listener less and less.” Its own detailed qualification is much narrower: the first claim concerns different species and stimuli; the music-specific evidence is separate; the claim at the level of a line is rated only LIKELY/THIN in the list. The heading SOLID is therefore too strong if read as a musical law or a line-level fact.

I checked three directly relevant sources and the source cited by one of them.

### A. Ratner, Kahn & Kahneman (1999), Experiment 1

Rebecca K. Ratner, Barbara E. Kahn, and Daniel Kahneman, “Choosing Less-Preferred Experiences for the Sake of Variety,” Journal of Consumer Research 26(1), 1999, 1–15, DOI 10.1086/209547.

This is the source behind the often-repeated 45-second favourite-song example: 22 university students rated enjoyment while a favourite 45-second song was repeated 15 times; a comparison sequence interspersed a least-favourite song. The repeated favourite became less enjoyable over successive repetitions. This is evidence of satiation in a short, continuous repetition session. But it is one small experiment, a short clip of an already-liked song, and a repeated whole clip—not a recurring motif embedded in a developing song. It cannot establish that every recurring figure loses value or that a refrain should be avoided.

### B. Schellenberg, Peretz & Vieillard (2008)

E. Glenn Schellenberg, Isabelle Peretz, and Sandrine Vieillard, “Liking for Happy- and Sad-Sounding Music: Effects of Exposure,” Cognition and Emotion 22(2), 2008, 218–237, DOI 10.1080/02699930701350753.

The study used 108 undergraduates and 18 unfamiliar classical excerpts (nine happy- and nine sad-sounding). Each listener's six selected excerpts were assigned to 2, 8, or 32 presentations. In focused listening, liking rose after two exposures, returned to baseline around eight, and fell below baseline after 32. In incidental listening, liking increased with exposure rather than showing the same satiation curve. The same exposure count therefore does not produce a universal decline: attention and listening task matter. This is whole-excerpt exposure, not within-song phrase recurrence.

### C. Galak, Kruger & Loewenstein (2011)

Jeff Galak, Justin Kruger, and George Loewenstein, “Is Variety the Spice of Life? It All Depends on the Rate of Consumption,” Judgment and Decision Making 6(3), 2011, 230–238.

Experiment 1 had 106 online participants choose favourite songs and listen to either one favourite repeated nine times or a playlist of their three favourites, with either back-to-back listening or one-minute gaps. When listening was back-to-back, variety was preferred; when separated by one-minute gaps, repeating the favourite was preferred. In-experience enjoyment of the repeated favourite declined in the back-to-back condition but not significantly in the spaced condition. This is direct evidence that interval matters for whole-song consumption, not evidence about a motif recurring inside one composition.

### D. The N=1,185 result is not support for satiation

Nicholas Kathios, Matthew E. Sachs, Euan Zhang, Yongtian Ou, and Psyche Loui, “Generating New Musical Preferences From Multilevel Mapping of Predictions to Reward,” Psychological Science 35(1), 2024, DOI 10.1177/09567976231214185, reports nine studies (N=1,185) using newly learned melodies in an alternative scale. The abstract reports that participants learned to like more frequently presented items that adhered to the learned structure. That is a positive exposure / learned-prediction result, not a demonstration that close repetition makes the listener like an item less. If this is the source behind the list's “nine studies, 1,185 people” phrase, it has been placed on the wrong side of the argument.

### What the evidence earns

**Verdict: NOT SOLID as worded.** There is credible evidence for short-term satiation under focused, rapid repetition of some music, and credible evidence that spacing and attention can attenuate or reverse it. There is no reviewed direct evidence for a general “less and less” law at the size of a line or motif inside a single song. The list's narrower rating for the line-level extrapolation is the honest one. Do not turn a whole-stimulus, repeated-consumption effect into a musical-form rule.

The claim also confounds three outcomes: momentary enjoyment during repeated exposure, retrospective evaluation of a whole listening session, and liking of the musical item itself. Galak et al. explicitly distinguish in-experience ratings from retrospective evaluations. MEL should not use one as a proxy for the others.

## 5. The ten walls: proofs or Western-song customs?

The walls page is unusually candid that it cannot make a great song and that some lines are only “known mathematics”, “derived”, or “not yet tried on songs”. That candour should be retained. Taken together, however, the ten are not ten universal musical laws.

| Wall | Hostile classification | What it actually supports |
|---|---|---|
| 1. Do not maximize an additive line score | **Known theorem + model assumptions** | A finite-state additive reward objective has a cycle-mean pathology for sufficiently long paths. Not a short-song or aesthetic law. |
| 2. Do not always take the highest score if score is identical across songs | **Tautological / empty** | A constant score cannot rank candidates. This is a basic consequence of equal inputs, not a musical finding. |
| 3. Do not return the boldest line | **Empirical, corpus-bound** | A particular test of a “boldness” proxy failed on the corpus; it does not prove that prominent or climactic material should never return. |
| 4. Do not count on a hidden rule learned from seven joins | **Conditional arithmetic plus empirical learning estimate** | Seven transitions cannot provide fifteen to twenty exposures. But the “ear wants 15–20” claim is task- and rule-dependent, not a universal minimum for musical learning. |
| 5. Keep lines at least two slips apart | **Standard coding theory, conditional application** | Hamming distance gives error-detection/correction guarantees under a discrete symbol model. The premise that singers make independent symbol substitutions, and that every error has equal cost, is not a theorem of music. |
| 6. Put early returns closer in the plan than late returns | **Conditional deduction** | Follows if a singer must retain an absent line and nearer returns reduce that burden. It is not established for a listener who only hears, and it does not establish preference. |
| 7. Present a richer line after the plain line it derives from | **Conditional deduction with an unmeasured antecedent** | If the plain line's return makes the derived line easier to follow, this ordering follows. The page itself says the speed of new chunk formation is unknown. |
| 8. Keep a shared line within the least capable singer's capacity; limit novelty in a one-off line | **Normative design rule from assumed audience and capacity facts** | Sensible for a specified group-singing task, but “least able” is a choice of design objective, not a universal aesthetic law. |
| 9. Repeat an odd note with its line so it is heard as intentional | **Conditional error-correction heuristic** | If listeners expect singers to slip and repetition supplies evidence of intention, it may help. This is not a law of all musical cultures or contexts. |
| 10. Let notes of rest fall on strong beats | **Small empirical preference / typicality result** | The cited study's judgment was “good, normal or typical”, not “better” in a broad aesthetic sense. Meter and strong beats are culturally and stylistically learned; this is not a universal law. |

### The strongest possible criticism

The most serious risk is not that the walls are all Western customs. It is that the page slides between three kinds of statement:

- **Mathematical constraints** (finite-state cycle means, Hamming distance), universal only inside their formal assumptions;
- **Facts about a specified listener/task** (memory, learning, error detection), requiring empirical validation and varying with expertise, culture, attention, and performance context;
- **Design choices** (write for the least able singer; prefer one plan; make an error legible), encoding the intended use and values of the engine.

The walls are not a proof that Western song must have these properties. But neither are they all customs: Hamming distance and graph theory are not Western musical conventions. The page is best read as a provisional engineering checklist for a particular song-writing and group-singing brief. It must not be promoted into a universal theory of musical quality.

A further internal warning is already present: walls 5–9 all favour A A B A. If turned into hard constraints, they will force that one form. That is not an accidental edge case; it is a direct sign that the walls encode a particular performance objective. Keep them as soft, task-specific checks, not generator laws.

## 6. Was the 31 December checking real, or windows agreeing with each other?

There was real checking, but it was uneven and the process is not an independent replication system.

**Real checks visible in the record:** arithmetic was independently recomputed for the section-order experiment; several reports were checked against full papers or theses; sample sizes, exposure counts, and task distinctions were corrected; one window caught another's timing error in Bianco et al.; the single-hearing chunk claim was narrowed after evidence was separated into gist, recognition, post-pass segmentation, and chunk acquisition. Those are genuine error-finding acts. The correction trail is valuable.

**Where agreement is not independent evidence:** windows share the same project brief, vocabulary, model assumptions, summaries, and sometimes one another's pages. A second window checking a first window's arithmetic is not independent evidence that the listener model is true. A page being “taken” by the maintainer is not peer review. Multiple windows repeating the same citation or result does not multiply its evidential weight. The 31 December record includes “by posts only”, abstract-only, and tool-summary readings; those should not be reported as full-text verification. Some forecasts were written before scripts ran but not committed before execution, weakening the claim of pre-registration. The process has caught real errors, but its social structure rewards convergence and can create an echo chamber.

**Minimum audit discipline from here:** each standing claim needs (a) a named primary source or complete derivation, (b) a statement of exactly what was measured or assumed, (c) a counterexample search, (d) an independent checker who has not relied on the originating window's summary, and (e) a recorded status of full text / abstract / secondary account. For simulations, freeze predictions and code before running; for mathematical claims, state theorem and assumptions before mapping them to music. Do not count agreement among windows as evidence.

## References checked for this audit

- Galak, J., Kruger, J., & Loewenstein, G. (2011). Is variety the spice of life? It all depends on the rate of consumption. Judgment and Decision Making, 6(3), 230–238.
- Karp, R. M. (1978). A characterization of the minimum cycle mean in a digraph. Discrete Mathematics, 23, 309–311.
- Kathios, N., Sachs, M. E., Zhang, E., Ou, Y., & Loui, P. (2024). Generating new musical preferences from multilevel mapping of predictions to reward. Psychological Science, 35(1), 34–54.
- Ratner, R. K., Kahn, B. E., & Kahneman, D. (1999). Choosing less-preferred experiences for the sake of variety. Journal of Consumer Research, 26(1), 1–15.
- Schellenberg, E. G., Peretz, I., & Vieillard, S. (2008). Liking for happy- and sad-sounding music: Effects of exposure. Cognition and Emotion, 22(2), 218–237.

**Access limitation:** the maintainer supplied abbreviated paths for codes' PAGE_01/PAGE_02 and the body-response page 04. The full filenames could not be resolved from the branch references available in this audit. I therefore audited the two codes claims at the level of the maintainer's summaries and did not pretend to have independently checked their full equations or the cited 1995 paper. The body-response list was fetched in full; the three studies above were read from accessible primary texts or full article text, but the exact three-source selection on page 04 could not be confirmed without its filename.
