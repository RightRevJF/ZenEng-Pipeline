**MEL: CONSOLIDATED MAINTAINER HANDOFF**

*Both research rounds • 23–25 December 2026*

Purpose: give the maintainer a faithful account of the three original ideas, the maintainer’s subsequent requests, the shared worked example, the second research round on bodily timing and preparation, and the current repository instructions/status. This is a handoff document, not a claim that the proposed framework is complete or validated.

Important boundary: the equations below are candidate descriptions and toy calculations. They are not yet established laws of musical value, nor do the biological observations prove that human music must obey the same mechanisms.

# 1. Executive summary

The first round proposed three temporal dimensions that may matter to music beyond immediate note-to-note expectation and resolution:

* CYCLE: how a musical work distributes the reuse of its own material over longer spans.
* LINEAGE: how a phrase or motif becomes what it is through an ordered history of transformations.
* MOTOR\_CYCLE: how a phrase forms a bodily action whose ending leaves the body in a phase from which another action can begin.

The maintainer’s response asked for causal explanations rather than animal analogies, a common cause beneath the three ideas, and one invented eight-line song on which all three quantities could be worked by hand. A proposed common cause is temporal carryover in a finite, changing organism: what happens now changes the state from which the next event is heard, learned, or performed.

The second round sharpened that proposal. Birdsong research suggests that vocal production and respiration interact bidirectionally; respiratory patterns can change in advance of song, indicating motor preparation as well as carryover from the past. This introduces a fourth temporal process: PREPARATION. It should not yet be collapsed into recovery or carryover.

The most useful current synthesis is that musical time may involve several interacting clocks: movement phase within a phrase; use and recovery across phrases; ordered learning history across transformations; and readiness for anticipated events. The unifying state-dynamics account is promising but remains a hypothesis. A major unresolved problem is how to derive musical value or felt effect from notes alone without smuggling in a listener, performer, or learned corpus.

# 2. First round: the three ideas

## 2.1 IDEA\_CYCLE — The song as a system for distributing its own returns

Core proposal: musical material may be scheduled across a work, not merely related to its immediate neighbors. A motif’s return can depend on how much it has just been used and how long it has been absent. The song is, in part, a system for distributing its own material through time.

Biological observations motivating the question:

* Song sparrows can exhibit long-distance dependencies in song syntax: the use of a song type can relate to material sung many bouts earlier.
* Hermit Thrush song-type ordering has been reported as more rigid early in the breeding season and less rigid later.

These are observations in particular species and contexts. They motivate a musical question; they do not establish a universal law for music.

Candidate quantity:

R\_s = corr(r\_j, τ\_j)

Here r\_j is the number of repetitions in bout j, and τ\_j is the number of intervening bouts before the motif next appears. A positive value would indicate that longer bouts tend to be followed by longer absences.

Toy calculation from the original reading-day example:

r = (1, 1, 2, 3) τ = (1, 3, 3, 5)

mean(r) = 1.75 mean(τ) = 3.00

R\_s = 4 / √(2.75 × 8) ≈ 0.853

This is a hand-worked Pearson correlation for the four illustrative observations. It is not a biological result or a validated musical metric.

### Why it might have to be so — causal version

A finite performer or listener cannot treat repeated use as costless and memoryless. Repetition occupies time and attention, may cause fatigue or adaptation, and changes the recent context against which a return is experienced. If a system has a limited capacity to sustain or process a particular action, then the timing of reuse can depend on accumulated recent use and recovery. The proposed causal claim is therefore not simply that song sparrows schedule their songs; it is that any finite time-using system may need to manage the cost, availability, or informational value of reusing material. This is plausible, not yet proven as a necessary law of music. In particular, the direction and functional form of the relationship between repetitions and waiting time must be tested rather than assumed.

A simple recovery sketch, not yet a fitted law:

If each repetition adds load q, and recovery proceeds at rate c, then τ ≈ (q/c) r

This linear expression is only the simplest threshold model. Real recovery could be nonlinear, context-dependent, or absent in some musical situations.

## 2.2 IDEA\_LINEAGE — The song as a history of transformations

Core proposal: a musical passage is not fully characterized by its present notes if the ordered history by which it arrived there matters. A motif may be inserted into, shortened, altered, split, recombined, or otherwise transformed. Two passages with identical current pitches could have different histories, and those histories may affect how a learner or performer understands what comes next.

Research motivating the question:

* Work on cultural transmission and evolution in bird and whale song documents copying, change, population-level spread, and turnover.
* A nine-year study of humpback whale song in New Caledonia examined cumulative cultural change and rapid loss of material.
* Mercado’s analysis questions whether some observed whale-song morphing necessarily demonstrates social cultural transmission, warning against over-interpreting the evidence.

Candidate representation:

p\_t = (d\_1, d\_2, …, d\_n) where d\_i are successive pitch intervals

E\_t = ordered edit operations transforming p\_t into p\_(t+1)

𝓛 = (E\_1, E\_2, …, E\_(T−1))

The edit operations can include insertion (I), deletion (D), and substitution (S). The sequence must preserve order; a mere count of edit types would discard potentially meaningful history.

Worked transformation:

Start: [2, 2, −1, −3]

Insert +2: [2, 2, −1, −3, 2]

Substitute: [2, 2, −2, −3, 2] (third interval −1 → −2)

Delete: [2, 2, −2, −3]

Lineage: (I\_end(+2), S\_3(−1→−2), D\_end(+2))

The order matters. Applying the same operations in a different order need not produce the same result. For example, reversing the operations and applying them to the original sequence does not recreate the final sequence.

### Why it might have to be so — causal version

Learning is state-changing. An organism that hears or performs an event is not reset to its prior condition before the next event. If learning updates are path-dependent, then the order of transformations matters: applying change A and then B may leave a different internal state from applying B and then A. A history-sensitive representation is therefore a natural requirement for any learner whose state is altered by experience. The open question is whether that history is part of the musical object itself, or part of the organism’s learning and cultural environment. The proposal should not claim that every listener needs to know a motif’s actual historical ancestry to understand a passage.

x\_(n+1) = F(x\_n, e\_n)

In general, F\_a(F\_b(x)) ≠ F\_b(F\_a(x))

This is a compact statement of possible order dependence, not a specific empirically established learning law.

## 2.3 IDEA\_MOTOR\_CYCLE — The phrase as a completed bodily action

Core proposal: a phrase may feel complete not merely because its final note resolves a pitch relation, but because its timing brings a moving body to a state from which it can begin another action. A phrase can be treated as a bodily trajectory with a beginning, a course, and a usable ending.

Research motivating the question:

* Research on golden-collared manakins found female preference for particular male dance motor skills, including faster execution of certain movements.
* A 2025 study of Victoria’s riflebirds describes display trajectories that begin slowly, accelerate, and reach a fast-tempo plateau; the bibliographic record and abstract were read, not the full paper.
* Work on human movement perception identifies grouping cues such as changes in body part, orientation, level, direction, speed, and movement quality.
* A review of sensorimotor synchronization was consulted at abstract/bibliography level, not read in full.

Candidate quantity:

Δ\_i = t\_(i+1) − t\_i

Φ = 2π ((Σ\_i Δ\_i / T) mod 1)

C\_m = |1 − e^(iΦ)|

T is a candidate movement period; Φ is the ending phase relative to the starting phase; C\_m is a circular phase-mismatch measure. C\_m = 0 means return to the same phase; C\_m = 2 means a half-cycle mismatch.

Original toy example:

T = 0.5 s; Δ = (1.0, 0.8, 0.7, 0.5, 0.5, 0.5) s

ΣΔ = 4.0 s; 4.0 / 0.5 = 8 cycles

Φ = 2π(8 mod 1) = 0; C\_m = |1 − e^(i0)| = 0

The intervals accelerate and then sustain a faster rate; the total duration lands back at the starting phase under the assumed half-second period. That period is supplied for the example; it is not inferred from the notes.

### Why it might have to be so — causal version

A moving body has inertia, finite movement time, and constraints on how quickly it can change direction, speed, posture, or respiratory state. It cannot begin every new action from an arbitrary physical condition at zero cost. The endpoint of one movement therefore constrains the ease and timing of the next. This gives a causal reason to investigate phrase endings as bodily state transitions rather than only as symbolic pitch relations. But the present phase equation is a simplified model: it assumes a single period T and a one-dimensional phase. Human movement and music involve multiple limbs, nested periodicities, expressive timing, and bodies that can intentionally begin off-phase. The equation is a candidate probe, not a universal rule.

# 3. Maintainer’s 24 December response and requested work

The maintainer acknowledged receipt of the three idea pages and checked the hand arithmetic for IDEA\_CYCLE: 4 / √(2.75 × 8) = 0.853. The maintainer identified the bodily-action account as a distinctive contribution and asked for three things:

1. Add a section called “Why it must be so” to each page. Observations such as “song sparrows do this” or “whales do this” are not causes. Explain what about a creature that hears or moves in time would force the proposed property, so the account could apply to music not yet written.
2. Find one possible cause beneath the three pages. They operate at different scales: scheduling across sections, history of a phrase, and timing within a phrase. Is there one fact about a singing, moving creature of which all three are aspects?
3. Work all three quantities by hand on the same invented eight-line song.

The phrase “Why it must be so” is retained as the maintainer’s requested heading. The causal language in this document is deliberately qualified: the present arguments make the ideas plausible and testable; they do not yet demonstrate necessity.

# 4. A common cause proposed: temporal carryover in a finite, changing organism

Working unification: a musical event changes the state from which the next event is heard, learned, or performed. The organism is finite; its bodily readiness and learned state carry forward; and its current action is not independent of what has just happened.

|  |  |  |
| --- | --- | --- |
| **Scale** | **What carries forward?** | **Candidate musical consequence** |
| Within a phrase | Movement phase, timing, bodily configuration | The phrase ending constrains the next action. |
| Across phrases / sections | Accumulated use, fatigue, adaptation, recovery | The availability or value of a motif’s return may depend on recent use. |
| Across transformations | Learned state and ordered history | The order in which material changes may matter. |

This common cause is a working proposition, not a demonstrated universal law. It could provide a shared state-dynamics framework while allowing different mechanisms at different scales. The three ideas need not be reducible to one scalar quantity.

A useful general form is:

x\_(t+1) = F(x\_t, e\_t)

Here x\_t is the organism’s relevant state and e\_t is the musical event. The challenge is to specify which components of x\_t can be inferred from a score, which require information about a performer or listener, and which are not identifiable from notes alone.

# 5. Shared invented eight-line song: all three quantities

The following toy sequence was proposed to satisfy the maintainer’s request. Motif labels and boundaries are stipulated for the exercise; they are not inferred by an algorithm.

|  |  |
| --- | --- |
| **Line** | **Motif / event** |
| 1 | A¹ |
| 2 | B¹ A² |
| 3 | C¹ D¹ |
| 4 | A³ |
| 5 | E¹ |
| 6 | F¹ |
| 7 | G¹ |
| 8 | A¹ |

## 5.1 CYCLE on the shared song

For the three A-bouts, stipulate repetition counts r = (1, 2, 3) and intervening-bout waits τ = (1, 2, 3).

r = (1, 2, 3); τ = (1, 2, 3)

R\_s = corr(r, τ) = 1

This is a deliberately clean example: more repetitions are paired with longer waits. It demonstrates the arithmetic and intended interpretation, not a discovery. A real analysis must define bout boundaries, motif identity, and what counts as an intervening bout before computing the statistic.

## 5.2 LINEAGE on the shared song

Treat the A motif as appearing in four successive versions. The eight-line layout above supplies the return locations; the following pitch-interval versions are an additional stipulated detail for this worked example:

A₁ = [2, 2, −1, −3]

A₂ = [2, 2, −1, −3, 2] insert +2 at end

A₃ = [2, 2, −2, −3, 2] substitute third interval −1 → −2

A₄ = [2, 2, −2, −3] delete final +2

𝓛 = (I\_end(+2), S\_3(−1→−2), D\_end(+2))

The ordered edit path records how A changed. This example does not claim that the motif labels alone determine pitch content; the pitch sequences are explicitly supplied to make the calculation possible.

## 5.3 MOTOR\_CYCLE on the shared song

For a phrase-level timing example, stipulate five successive onset intervals for the A₃ phrase:

Δ = (1.0, 0.8, 0.7, 0.5, 0.5) s

ΣΔ = 3.5 s; T = 0.5 s; 3.5 / 0.5 = 7 cycles

Φ = 2π(7 mod 1) = 0; C\_m = |1 − e^(i0)| = 0

Under the assumed period, the phrase returns to its starting phase. The interval sequence accelerates from 1.0 seconds toward 0.5 seconds. Again, T is stipulated; a notes-only system would need a defensible method for estimating the relevant period and determining whether one period is sufficient.

Caution: the three quantities use different data representations. CYCLE uses motif/bout segmentation and recurrence; LINEAGE uses pitch-interval sequences and edit operations; MOTOR\_CYCLE uses onset timing and an assumed period. A unified song example is not yet a unified measurement system.

# 6. Second round: new research on the body, respiration, and preparation

The second round pursued a specific question: is a singing body merely carrying forward the effects of past events, or does it also reorganize itself in advance of an event it is about to perform? The evidence reviewed points to both processes.

## 6.1 Schmidt, McLean & Goller — breathing and vocal control

Schmidt, Marc F., Judith McLean, and Franz Goller. “Breathing and Vocal Control: The Respiratory System as both a Driver and Target of Telencephalic Vocal Motor Circuits in Songbirds.” Experimental Physiology 97(4):455–461 (2012; published online 2011). DOI: 10.1113/expphysiol.2011.058669.

Access: full PMC article opened and read through its sections and references.

* Song production is tightly coupled to respiration. Vocal activity changes respiratory patterns in systematic ways.
* A specialized telencephalic vocal motor circuit connects with brainstem respiratory networks.
* Respiratory patterns are not simply passive output. Respiratory feedback and phase information may also influence forebrain vocal motor circuits.
* Song sequences can be built from different respiratory patterns; the paper describes pressure pulses and other respiratory structures underlying song.

Why it matters: the body is not just an actuator receiving a completed musical instruction. The respiratory system and vocal motor system are coupled, with information flowing in both directions. This supports treating bodily state as part of the temporal system.

Limit: the authors acknowledge that some mechanisms remain unresolved. The paper concerns songbirds, not a universal account of human musical experience.

## 6.2 Méndez, Dukes & Cooper — respiratory preparation before song

Méndez, Jorge M., Jacqueline Dukes, and Brenton G. Cooper. “Preparing to sing: respiratory patterns underlying motor readiness for song.” Journal of Neurophysiology 128(6):1646–1662 (2022). DOI: 10.1152/jn.00551.2021.

Access: full PMC article opened; abstract, methods, and results read. The discussion was not fully read; claims below are limited to the sections inspected.

* The study examined male zebra finches and Bengalese finches. Six zebra finches and six Bengalese finches were included in the reported methods; only four Bengalese finches sang in the directed condition.
* Respiration changed before song onset. In the final second before singing, respiratory cycles accelerated; the pattern was interpreted as possible preparation for upcoming song.
* Neural preparatory activity was reported earlier in the sequence: HVC-to-RA activity roughly 3–5 seconds before song, RA changes around 0.5–2.5 seconds before song, and respiratory acceleration in the final second.
* The authors discuss mini-breaths between syllables as potentially serving both recovery from the preceding syllable and preparation for the next.
* Post-song effects differed between species; do not generalize the post-song result across birds.

Why it matters: the body’s present state can be reorganized in anticipation of a future action. This is not just carryover from the past. A complete temporal account may need a forward-looking preparation variable.

Limit: the study measures respiratory and neural variables in birds. A score-based musical feature cannot be equated with these physiological measurements.

## 6.3 Canary song and longer-range order

Markowitz, Jeffrey E., Elizabeth Ivie, Laura Kligler, and Timothy J. Gardner. “Long-range Order in Canary Song.” PLoS Computational Biology 9(5):e1003052 (2013). DOI: 10.1371/journal.pcbi.1003052.

Access: full text accessible; selected sections inspected, not a complete line-by-line reading.

* The paper distinguishes several timescales: syllables on the order of tens to hundreds of milliseconds, phrases around half a second to several seconds, and songs lasting several seconds.
* Phrase duration showed a characteristic timescale around 1.34 seconds in the reported analysis, with no correlation to syllable duration in that comparison (r = .013, p = .90).
* Phrase choice could depend on longer-range history extending to roughly ten seconds and four or more phrases.

Why it matters: structure at a longer timescale is not reducible to the duration of the smallest units. This supports asking whether musical organization has nested clocks.

Limit: these are canary-song findings, not evidence that human phrases must have the same characteristic duration or dependencies.

## 6.4 Fine timing in birdsong

Glaze, Christopher M., and Todd W. Troyer. “Behavioral Measurements of a Temporally Precise Motor Code for Birdsong.” Journal of Neuroscience 27(29):7631–7639 (2007). DOI: 10.1523/JNEUROSCI.0605-07.2007.

Access: search excerpts and bibliographic record only; full independent reading was not completed. The paper is relevant to millisecond-scale temporal precision and slower modulation, but it should not yet be used for strong claims in the project.

## 6.5 Whale-song lineage research

The first-round reading remains relevant. Garland and colleagues’ work describes large-scale cultural transmission and song change in humpback whales, including rapid population-level replacement of song forms. The 2022 New Caledonia study examines nine years of recordings and 214 songs from 46 singers. Mercado’s 2020 paper cautions that observed morphing does not automatically establish social transmission. The lesson is methodological: transformation histories are measurable, but the causal explanation of a transformation must not be assumed from its shape alone.

# 7. A fourth temporal process: PREPARATION

The second round adds a distinct candidate process. Carryover asks how the present inherits a condition produced by the past. Preparation asks how the present is reorganized in relation to an anticipated future event.

|  |  |  |
| --- | --- | --- |
| **Process** | **What carries or changes?** | **Musical question** |
| Motor cycle | Movement phase and bodily configuration | Where does the phrase leave the body? |
| Reuse / recovery cycle | Accumulated use and recovery | When is material ready to return? |
| Lineage | Ordered history and learned state | What has the material become? |
| Preparation | Readiness relative to an approaching event | How does the present prepare what follows? |

A provisional score-based preparation proxy:

P = 1 − (mean lead-in interval / T₀)

T₀ is a baseline interval and mean lead-in interval is the average interval in a defined lead-in to a phrase. If T₀ = 0.5 seconds and the lead-in average is 0.4 seconds:

P = 1 − (0.4 / 0.5) = 0.20

This indicates a 20% shortening of the lead-in interval relative to baseline. It is only a score-timing proxy. It does not measure respiratory preparation, neural readiness, or a listener’s anticipation. A musical system could test whether such lead-ins occur and whether they matter structurally, but the physiological interpretation would require separate data.

Open unification question: can one mathematical framework describe both recovery from accumulated past load and preparation for an anticipated future action? They may share a general state-dynamics formalism, but they are not the same causal process. Recovery is driven by what has already happened; preparation is organized around what is expected to happen.

# 8. Proposed ten-line account of the system

**1.** A musical event is heard and performed by a finite organism whose state changes as time passes.

**2.** The organism carries forward bodily readiness, learned history, and the effects of prior use.

**3.** Its present action may also be reorganized in preparation for events it has begun to anticipate.

**4.** A phrase is therefore a trajectory through changing states, not merely a row of pitches.

**5.** Within a phrase, motor phase and timing constrain what bodily action can follow smoothly.

**6.** Across phrases, accumulated use and recovery may govern when material becomes available again.

**7.** Across versions, ordered transformations may matter because learning updates can be history-dependent.

**8.** From notes and onset times alone, a system might infer timing cycles, repetitions, transformations, and candidate phrase boundaries.

**9.** It must not confuse score-based proxies with direct measurements of performer physiology or listener experience.

**10.** The deepest missing step is a unified, notes-only law connecting these state changes to musical value and to why music moves anyone.

# 9. What this window contributes — and what it does not claim

Distinctive contribution: the body is not treated as a metaphor for musical structure. It is a finite physical system with inertia, respiratory cycles, readiness, recovery, and a state that changes as it acts. The first three ideas can be understood as questions about state over different timescales; the second round adds evidence that preparation for the future is also part of bodily time.

What is supported:

* Songbird vocal production and respiration are coupled; respiratory state can both shape and be shaped by vocal motor activity.
* In the studied finches, respiratory patterns change before song onset in ways consistent with motor preparation.
* Birdsong can exhibit organization across timescales and dependencies extending beyond adjacent notes or syllables.
* Animal vocal displays and human movement research provide concrete reasons to investigate movement phase, grouping, and temporal trajectory.

What is not yet supported:

* That any one of the proposed equations is a universal law of music.
* That human musical value can be calculated from notes alone using the current quantities.
* That bird respiratory preparation maps directly onto musical anticipation in human listeners.
* That every motif return is governed by recovery, or that every phrase must end at a bodily reset phase.
* That a motif’s historical lineage is always part of the musical object rather than a property of the learner, performer, or culture.

The central research risk is explanatory overreach: biological analogies can generate hypotheses, but they cannot substitute for a score-level theory or direct tests of musical effect.

# 10. Repository instructions and status as checked 25 December 2026

Repository: RightRevJF/ZenEng-Pipeline.

* Work only on branch `chatgpt` and only under `reports/chatgpt/` and `coord/chatgpt.md`.
* Do not alter `main`, other branches, `lib/`, or unrelated paths.
* The GitHub write integration previously returned a permissions error (403, “Resource not accessible by integration”). No commit or repository write should be claimed unless a later attempt succeeds.
* After every repository page, add a coordination note with date and Eastern time, a one-line goal, a two-sentence finding, and a final `Ask:` line.
* The maintainer’s current main deliverable is `reports/chatgpt/ONE\_PAGE.md`, due 18:00 ET on 26 December.
* No testing, attacking, or criticizing is to begin until 08:00 ET on 27 December.
* Each existing idea page—CYCLE, LINEAGE, MOTOR\_CYCLE—needs a “Why it must be so” section.
* The one-page account must be ten lines: what the system is; what derives from notes alone; what it must be told; all quantities worked on the same invented eight-line song; what it most lacks; and an honest answer to whether it is an understanding of music rather than a description of what creatures do.
* The maintainer asked this window to deepen the bodily-movement account. The body is this window’s distinctive contribution.
* The test-songs window’s `ONE\_PAGE.md` is a model of format, not a set of assumptions to copy. The current project is not an emulation machine and should not be fitted to existing songs.

Repository state at last check:

|  |  |
| --- | --- |
| **Path / item** | **Observed status** |
| reports/chatgpt/IDEAS\_three\_reading\_days.md | Present on chatgpt branch; filed unchanged by maintainer on 24 Dec 12:08 ET. |
| coord/chatgpt.md | Present on chatgpt branch. |
| reports/chatgpt/ONE\_PAGE.md | Not present on chatgpt branch at last check. |
| coord/ORDER\_the\_reading.md | Present on main. |
| reports/ideas/SUMMARY\_for\_the\_27th.md | Present on main. |
| studies/math\_checks\_test\_songs/ideas/ONE\_PAGE.md | Present on main; format model for the one-page account. |

Repository links checked:

* https://github.com/RightRevJF/ZenEng-Pipeline/blob/chatgpt/reports/chatgpt/IDEAS\_three\_reading\_days.md
* https://github.com/RightRevJF/ZenEng-Pipeline/blob/chatgpt/coord/chatgpt.md
* https://github.com/RightRevJF/ZenEng-Pipeline/blob/main/coord/ORDER\_the\_reading.md
* https://github.com/RightRevJF/ZenEng-Pipeline/blob/main/reports/ideas/SUMMARY\_for\_the\_27th.md
* https://github.com/RightRevJF/ZenEng-Pipeline/blob/main/studies/math\_checks\_test\_songs/ideas/ONE\_PAGE.md

# 11. Immediate handoff recommendations

1. Treat the four processes as a research map, not as four validated laws. Keep their mechanisms distinct until a derivation shows how they relate.
2. Strengthen the causal account for CYCLE and LINEAGE. The present explanations are plausible state-dynamics arguments, but they need sharper necessary conditions and counterexamples.
3. Keep the eight-line example, but label every segmentation, pitch sequence, interval, and period that is supplied by stipulation. The example demonstrates arithmetic; it does not demonstrate that a notes-only engine can infer the inputs.
4. For MOTOR\_CYCLE, investigate whether one phase variable is adequate or whether the body requires several coupled phases: breath, vocal gesture, beat, and larger movement.
5. For PREPARATION, distinguish anticipation encoded in the score from physiological readiness and from a listener’s expectation. These are related questions, not interchangeable measurements.
6. Before testing on existing songs, specify what the theory predicts for a newly invented or procedurally generated example. This respects the project’s instruction not to fit the system to a corpus.
7. Be explicit about the project’s hardest missing bridge: how formal properties of notes and timing become musical value, felt motion, tension, satisfaction, or expressive force.

# 12. Source and reading-status register

**Searcy, William A., Jill Soha, Susan Peters, and Stephen Nowicki (2022). “Long-distance dependencies in birdsong syntax.” Proceedings of the Royal Society B 289:20212473. DOI: 10.1098/rspb.2021.2473.**

Reading status: Full paper accessible; abstract, introduction, methods, and results read; supplement not read.

**Roach, Sean P., Luke C. McLean, Jeff W. MacLeod, and Leslie S. Phillmore (2024). “Seasonal changes in Hermit Thrush (Catharus guttatus) song syntax.” Avian Research 15(2):100171. DOI: 10.1016/j.avrs.2024.100171.**

Reading status: Abstract and selected HTML sections read; full PDF not read.

**Garland, Ellen C., and Peter K. McGregor (2020). “Cultural Transmission, Evolution, and Revolution in Vocal Displays: Insights From Bird and Whale Song.” Frontiers in Psychology 11:544929. DOI: 10.3389/fpsyg.2020.544929.**

Reading status: Full text accessible; abstract, introduction, and relevant sections read.

**Garland, Ellen C., Claire Garrigue, and Michael J. Noad (2022). “When does cultural evolution become cumulative culture? A case study of humpback whale song.” Philosophical Transactions of the Royal Society B 377:20200313. DOI: 10.1098/rstb.2020.0313.**

Reading status: Full paper accessible and read in substantial detail, including methods, results, and discussion.

**Mercado, Eduardo III (2020). “Song Morphing by Humpback Whales: Cultural or Epiphenomenal?” Frontiers in Psychology 11:574403. DOI: 10.3389/fpsyg.2020.574403.**

Reading status: Full text accessible; abstract, introduction, and phrase-morphing section read.

**MacGillavry, Thomas, Yannick Jadoul, and Leonida Fusani (2025). “Dancing male riflebirds create a dynamic sensory trajectory that guides female choice.” Current Biology 35(21):5344–5352.e6. DOI: 10.1016/j.cub.2025.09.009.**

Reading status: PubMed abstract and bibliographic record read; full paper not read.

**Barske, Julia, Barney A. Schlinger, Martin Wikelski, and Leonida Fusani (2011). “Female choice for male motor skills.” Proceedings of the Royal Society B 278(1724):3523–3528. DOI: 10.1098/rspb.2011.0382.**

Reading status: Full text accessible and read.

**Charnavel, Isabelle (2019). “Steps Toward a Universal Grammar of Dance: Local Grouping Structure in Basic Human Movement Perception.” Frontiers in Psychology 10:1364. DOI: 10.3389/fpsyg.2019.01364.**

Reading status: Full article accessible; abstract, framework, experiment, and conclusion read.

**Repp, Bruno H., and Yi-Huang Su (2013). “Sensorimotor synchronization: A review of recent research (2006–2012).” Psychonomic Bulletin & Review 20(3):403–452. DOI: 10.3758/s13423-012-0371-2.**

Reading status: Abstract and bibliography read; full paper not read.

**Schmidt, Marc F., Judith McLean, and Franz Goller (2012; online 2011). “Breathing and Vocal Control: The Respiratory System as both a Driver and Target of Telencephalic Vocal Motor Circuits in Songbirds.” Experimental Physiology 97(4):455–461. DOI: 10.1113/expphysiol.2011.058669.**

Reading status: Full PMC paper opened and read through sections and references.

**Méndez, Jorge M., Jacqueline Dukes, and Brenton G. Cooper (2022). “Preparing to sing: respiratory patterns underlying motor readiness for song.” Journal of Neurophysiology 128(6):1646–1662. DOI: 10.1152/jn.00551.2021.**

Reading status: Full PMC article opened; abstract, methods, and results read; discussion not fully read.

**Markowitz, Jeffrey E., Elizabeth Ivie, Laura Kligler, and Timothy J. Gardner (2013). “Long-range Order in Canary Song.” PLoS Computational Biology 9(5):e1003052. DOI: 10.1371/journal.pcbi.1003052.**

Reading status: Full text accessible; selected sections inspected, not fully read.

**Glaze, Christopher M., and Todd W. Troyer (2007). “Behavioral Measurements of a Temporally Precise Motor Code for Birdsong.” Journal of Neuroscience 27(29):7631–7639. DOI: 10.1523/JNEUROSCI.0605-07.2007.**

Reading status: Search excerpts and bibliographic record only; full independent reading not completed.

# 13. Coordination note for the maintainer

Date: 25 December 2026 (Eastern Time).

Goal: consolidate both research rounds into one handoff and clarify the bodily-temporal contribution.

Finding 1: the three original proposals concern temporal organization at different scales—reuse, transformation history, and movement phase—and can be placed under a provisional state-carryover framework.

Finding 2: respiratory/vocal research adds preparation as a distinct forward-looking process. The evidence supports studying bodily readiness, but does not yet supply a universal notes-only law of musical effect.

Ask: Please confirm whether the four-process map (motor cycle, reuse/recovery, lineage, preparation) is the right scope for the 26 December one-page account, or whether preparation should remain a separate research note until the three original ideas are completed.

# Appendix: key distinctions to preserve

* Observation versus cause: animal behavior motivates a hypothesis; it does not by itself explain why music must have the proposed structure.
* Score variable versus organism variable: onset intervals are not respiration; pitch edits are not learning history; motif recurrence is not automatically fatigue or recovery.
* Carryover versus preparation: the past changes the present; anticipated future action can also reorganize the present.
* Mathematical definition versus empirical validation: a quantity can be calculated exactly and still fail to measure what matters.
* A theory of musical structure versus a theory of musical value: describing temporal organization is not yet explaining why music is compelling, moving, or good.
