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


---

## Independent full-page supplement — 1 January 2027, 08:26 ET

I have now resolved the abbreviated paths from the maintainer's prompt and fetched the actual pages:
- `reports/first_principles/NOTE_why_something_that_goes_round_always_wins.md` (branch `first-principles`);
- `reports/codes/PAGE_01_a_tie_of_two_never_beats_the_repeat.md` and `PAGE_02_the_arrow_is_in_what_must_be_carried.md` (branch `codes`);
- `reports/body_response/04_heard_again.md` and `FOR_THE_AUDIT.md` (branch `body-response`);
- `reports/first_principles/THE_WALLS_IN_TEN_LINES.md` (branch `first-principles`).

This supplement supersedes the earlier provisional descriptions of codes pages 1 and 2. It also adds a source audit of the actual body-response page 4, rather than relying on its summary.

### Corrected verdict on result 1: a real maximum-cycle-mean theorem, not a new musical result

The exact assumptions in the first-principles note are: finitely many listener states; the current line determines the next state; reward depends on the current state and line; total value is additive. Under these assumptions, the finite path can be decomposed into cycles plus a bounded simple prefix. Its average reward cannot exceed the maximum mean of a **reachable** cycle. Karp (1978) is a standard reference for cycle means; his paper treats the minimum, and maximum follows by changing signs.

The proof is sound as a finite-state theorem, but the report's phrase “any sum at all, for any hearer of limited mind” needs the assumptions above, especially stationary bounded edge rewards and a finite state space. The transient constant is bounded by state count and reward bounds, not shown to be small. For the project's eight-line songs, the prefix can dominate. A graph cycle is a repeatable input path for that model, not automatically a refrain or a good musical form. The result is a useful warning against an additive finite-state judge, not a ranking of short songs.

### Corrected verdict on result 2: elementary pairwise-code partition lemma

The codes page's actual formula is (gain = k d/n): (k) free lines, (d) minimum number of lines that must be lost before reconstruction fails, (n) total lines. Under the stated assumption that every tie is a one-to-one relation between two lines, lines fall into equivalence classes. Each class is determined by one free member; the class sizes sum to (n); the smallest class has size (d). Therefore (kd leq n), simply because the smallest of (k) class sizes cannot exceed their average.

This is mathematically correct, but it is a restricted partition/counting lemma, not a new musical discovery. It is related to product/repetition-code structure and the usual rate–distance constraints in coding theory. It is **not literally the Singleton bound** (d leq n-k+1); the page's (kd leq n) comes from its special pairwise-equivalence-class model. The label “coding gain” is not standard general coding-theory terminology for (kd/n).

The page's three-way example is an ordinary non-pairwise code construction. A three-way relation can improve the formal rate/distance product; this is unsurprising in coding theory. What is not established is the perceptual premise: the listener must hear the transformation itself as one unit. If the listener must hold both lines, the claimed memory saving disappears. Even if perceived, recoverability is not musical quality.

**Verdict: ALREADY KNOWN in substance / elementary special case.** Keep as a possible error-resilience design constraint, not a criterion of worth.

### Corrected verdict on result 3: rectangular relations and trellis state symmetry

The actual codes page defines a square join: if two prefixes share any legal ending, they share all their legal endings. Equivalently, prefix/suffix compatibility is a union of disjoint complete bipartite blocks. Then the number of distinguishable forward states and backward states is equal. This is a valid structural theorem.

The page itself identifies the established connection: rectangular codes and minimal trellises. Relevant prior work includes Kschischang & Sorokine (1995), “On the Trellis Structure of Block Codes,” *IEEE Transactions on Information Theory* 41(6), 1924–1937, DOI 10.1109/18.476317, and Sidorenko, Martin & Honary (1999), “On the Rectangularity of Nonlinear Block Codes,” *IEEE Transactions on Information Theory* 45(2), 720–725, DOI 10.1109/18.749021.

The slogan “no IF, no direction” is too broad. It is a theorem for a **checking hearer with a fixed book of legal continuations**, not a learner with changing probabilities. The page's own opening caveat says a probabilistic learner can have an arrow on most of the tested forms. Also, non-square does not guarantee unequal counts; an IF is not sufficient for an arrow. Finally, the arrow is a log ratio of representational state counts, not a measure of preference or of which direction sounds better.

**Verdict: ALREADY KNOWN as a rectangular-relation/trellis fact; useful diagnostic for a fixed checker; not a general musical arrow.** The phrase “IF” is partly definitional because it names the non-rectangular structure that can permit asymmetry.

### Corrected source audit on result 4

I checked the actual three musical sources highlighted in page 4 plus the general habituation review:

- **Rankin et al. (2009)** defines habituation as a response decrement after repeated stimulation, excluding sensory adaptation and motor fatigue. Its responses include reflex, pupil, sweat, neural and other outputs. It does not equate habituation with liking. Its frequency-dependent recovery characteristic does not license a universal law for every stimulus, every response, or every musical line.
- **Galak, Kruger & Loewenstein (2011)** Experiment 1: 106 participants total, selected favourite songs, nine repetitions of one favourite versus a three-song playlist, with back-to-back or one-minute-spaced exposure. Repeated-song enjoyment declined significantly in the back-to-back condition (reported mean individual slope beta −3.00; the relevant subgroup (n=20)); the spaced decline was not significant (beta −0.58). This is genuine whole-song enjoyment evidence, but not within-song motif evidence. The summary page's “about 20 to a group” is inaccurate: (N=106) is the total sample, and the (t(19)) statistic identifies a 20-person subgroup.
- **Taher, Rusch & McAdams (2016)** Experiment 1: 40 participants, 24 composed two-part keyboard excerpts, each 25.5 seconds; a short exact fragment repeated in one voice while the other avoided repetition. Participants continuously rated relative voice prominence. For two-measure units repeated four times, the nonrepetitive voice gained relative prominence; the effect was not established for four-measure units. Experiment 2 used 20 participants and repeated the longer-unit condition. This measures relative attention/salience, not liking or overall response.
- **Janata et al. (2018)** used unfamiliar repeating multi-instrument loops and recorded voluntary listening time and stop/continue reasons. Average stopping in the first study occurred around the second repetition; boredom was a frequent stated reason. But instrument entrances, novelty and enjoyment strongly affected listening time. Stopping is not a pure measure of habituation or liking.

There are counterexamples in the same page's source set: repetition can increase musicality or enjoyment in some unfamiliar/difficult material; spaced exposure can preserve enjoyment; repeated new material can increase liking. The first return in Taher's task did not show the predicted decline; for short units the relative-salience shift emerged over later statements.

**Revised verdict:** SOLID for the operational habituation phenomenon; not SOLID for a general musical liking law. For whole favourite songs under rapid repeated listening, evidence is LIKELY and context-bound. For a recurring line or motif inside one song, the broad claim is THIN to LIKELY. The page's own distinction between physiological response, attention, liking and listening-time choice is essential; they must not be collapsed.

Primary sources:
- Rankin et al. (2009), DOI 10.1016/j.nlm.2008.09.012: https://pmc.ncbi.nlm.nih.gov/articles/PMC2754195/
- Galak et al. (2011), DOI 10.1017/S1930297500001431: https://doi.org/10.1017/S1930297500001431
- Taher et al. (2016), DOI 10.1525/mp.2016.33.3.306: https://doi.org/10.1525/mp.2016.33.3.306
- Janata et al. (2018), DOI 10.1525/mp.2018.36.2.175: https://doi.org/10.1525/mp.2018.36.2.175

### Ten walls: more precise boundary

The actual ten-wall page is more candid than a “ten proofs” summary. Its own labels distinguish PROVED, KNOWN mathematics, derived, PRINT, and “not yet tried on songs.” My classifications:

1. Additive score → cycle: known theorem, model-specific.
2. Constant score → cannot select a song-specific winner: tautology.
3. “Boldest line” does not predict return: corpus result, not universal law.
4. Hidden rule needs 15–20 keepings: study/task-specific estimate, not a universal auditory threshold. The seven-join count assumes a particular adjacent-transition learning model.
5. Two lines must be at least two/three slips apart: Hamming error detection/correction, conditional on a discrete symbol and singer-error model.
6. Early returns closer than late returns: conditional on a singer retaining a line while absent; not a listener preference theorem.
7. Plain line before richer derived line: conditional scaffolding heuristic; its key premise is not measured.
8. Write for the least able singer and limit novelty in a one-off line: partly a normative group-singing design objective, not a universal aesthetic law.
9. Repeat an odd note with its line: conditional redundancy/error-correction heuristic.
10. Put rests on strong beats: the clearest Western metrical convention. The study asked whether tunes sounded “good, normal or typical”, not whether they were beautiful or liked; its reported mean difference (4.44 vs 4.15 on a seven-point scale) is small and tied to the bar structure and stimuli.

The set is therefore a mixed checklist, not ten proofs. Wall 10 is the clearest case of a culturally situated Western-metric norm. Walls 6–9 are not necessarily Western customs, but they encode a particular singer/group-performance task. The page itself notes that walls 5–9 all lean toward A A B A; if made hard gates they will write that plan repeatedly. That is a warning against promoting these constraints into universal rules.

### Process audit: real checking versus agreement

The 31 December coord pages show genuine error correction: independent arithmetic rebuilds, source corrections, mended sample sizes, failed forecasts and withdrawn claims. Some windows changed their own verdicts after hostile checks. This is better than uncritical consensus.

But the process does not amount to independent replication. Many windows shared the same ledger, assumptions, toy-song families and one another's summaries. A second window rerunning a script validates arithmetic, not the listener model. Several audit pages explicitly report that sources were read through a tool or as abstracts, not word-for-word; “taken” by another window is not external peer review. Forecasts sometimes were written before a run but not committed before it. The 505-song battery and other invented forms are counterexample generators, not representative music corpora.

**The strongest “slopocracy” risk is interpretive:** many windows can prove the same conditional statement under shared definitions, then accidentally let its musical interpretation acquire the authority of an empirical fact. The checking is real at the arithmetic layer; it is much weaker at the level of listener validity and aesthetic relevance.

Minimum standard going forward: primary source or complete derivation; exact outcome and sample; stated assumptions; counterexample search; checker who did not rely on the originator's summary; and explicit status (full text, abstract, secondary account). Count agreement as agreement, not evidence.

### Final assessment

None of these five results gives a notes-only measure that ranks better songs. The first three are largely known mathematics applied to chosen formal representations. The fourth is a real behavioural phenomenon whose musical scope has been overstated. The ten walls are a mixed, conditional engineering checklist. They can prevent certain modelling errors; they do not derive musical quality.

The main question remains unanswered: what measurable property distinguishes a better line or song from another one that is equally legal, learnable and recoverable?
