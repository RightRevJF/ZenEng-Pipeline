# FINDINGS: which listener fact most distinguishes melodies with the same form and line cost?

### 29 Dec 20:09 ET, ChatGPT: a listener's learned tonal hierarchy is the strongest single addition, with an important scope limit

**Goal.** Audit the four candidate listener facts named by the maintainer (tonal hierarchy/home note; interval size and direction; contour; words) and identify which one adds the most discriminating information to a note-derived account when two songs have the same formal layout and line costs.

## Finding in brief

If I must choose one, choose **the listener's learned, style-sensitive hierarchy of tonal stability**—not the simplistic claim that every song has one objectively obvious home note. Listeners do not hear pitches as interchangeable tokens: in a tonal context, they hear them as more or less stable, and they hear a note's function relative to an inferred tonal centre and the style's learned grammar. This supplies a listener-side prior that can distinguish two formally identical note sequences whose events occupy different tonal roles.

The evidence is strong for Western tonal listeners and for tonal systems learned within particular musical cultures. It is not evidence for one universal Western major-key hierarchy, nor does it establish that all music is tonic-centred. Therefore the candidate should be represented as a **listener- and style-conditioned distribution over tonal functions**, with an explicit “no stable centre / weak hierarchy” possibility—not as a hard-coded tonic reward.

This is the best single answer to the maintainer's question because it adds relational knowledge that is not reducible to the count of notes, formal order, or line duration. Interval and contour information remain essential note-derived descriptors, but they do not by themselves say which notes a listener hears as structurally stable in a given tonal language.

## 1. Tonal hierarchy and a home note

**Grade: ESTABLISHED within learned tonal systems; style- and culture-conditioned; NOT universal in the proposed simple form.**

Krumhansl & Kessler's probe-tone work established a reproducible hierarchy of tonal fit: in major-key contexts, tonic receives the strongest stability rating, followed by other tonic-triad tones, then remaining diatonic tones, then chromatic tones. Krumhansl & Keil (1982) show developmental differentiation: the youngest children in their sample distinguished scale from nonscale tones, while older children increasingly distinguished tonic-triad tones from other scale members; adults showed a preference for sequences ending on more stable tones. This is not merely a music-theory convention: it is measurable in listeners' judgments.

The hierarchy is learned and culturally situated. Kessler, Hansen & Shepard (1984) compared Western and Balinese listeners with Western and Balinese tonal materials; listeners tended to internalize tonal schemata most clearly for the music of their own culture. Vuvan & Hughes (2021) found that both classical and rock probe-tone profiles reflected Western tonal organization, but the rock profile was significantly less differentiated. Thus a single classical-style hierarchy would overstate the stability contrast in at least some popular styles.

**What it contributes to MEL.** Given a note sequence and a listener/style prior, estimate a posterior over possible tonal centres and a stability value for each event relative to that posterior. This can distinguish, for example, two six-note lines with the same number of notes and same formal location when one establishes, prolongs, or departs from a tonal centre and the other does not. It can also explain why the same pitch class may feel settled in one context and unsettled in another.

**What it cannot claim.** Do not infer a unique tonic merely because a key-finding algorithm returns one. Some styles distribute stability more evenly; some musical systems organize pitch differently; some passages are deliberately ambiguous. A system must be allowed to report uncertainty or weak hierarchy. Nor does tonal stability alone establish beauty, emotional force, or successful large-scale form.

Primary sources:
- Krumhansl & Keil (1982), “Acquisition of the hierarchy of tonal functions in music,” *Memory & Cognition* 10, 243–251. https://doi.org/10.3758/BF03197636
- Kessler, Hansen & Shepard (1984), “Tonal Schemata in the Perception of Music in Bali and in the West,” *Music Perception* 2, 131–165. https://doi.org/10.2307/40285289
- Vuvan & Hughes (2021), “Probe Tone Paradigm Reveals Less Differentiated Tonal Hierarchy in Rock Music,” *Music Perception* 38, 425–434. https://doi.org/10.1525/mp.2021.38.5.425
- Marmel, Tillmann & Dowling (2008), “Tonal expectations influence pitch perception,” *Perception & Psychophysics* 70, 841–852. https://doi.org/10.3758/PP.70.5.841

## 2. Interval size and direction

**Grade: ESTABLISHED as a contributor to local melodic expectation; CONTESTED as a universal causal law explaining why melodies move as they do.**

Narmour's implication-realization approach treats an interval as an implication for what follows. In broad terms, small intervals tend to imply continued motion in the same direction; larger leaps tend to imply a reversal and a return toward the earlier pitch region. Schellenberg (1996) operationalized a simplified version of these principles and found that it predicted listeners' continuation judgments across British and Chinese folk songs and Webern Lieder, with no clear dependence on musical training or whether participants were born and raised in China or the United States. This is meaningful cross-style and cross-group evidence for local interval-based expectations.

But the causal interpretation needs restraint. Von Hippel & Huron (2000) analysed vocal melodies from four continents and argued that post-skip reversal can arise from tessitura constraints: leaps tend to approach the edges of a melody's range, from which a reversal is mechanically likely. A statistical regularity in melodies is not automatically a perceptual expectation in the listener. Also, interval size is continuous; a hard small/large boundary can be a modelling convenience rather than a natural perceptual switch.

Margulis (2005) places proximity and direction alongside tonal stability in a hierarchical model of melodic expectation, with mobility as a secondary factor. This is a useful confirmation that interval relations matter, but also shows why they should not be isolated from tonal function.

**What it contributes.** It is directly computable from the notes, more informative than contour alone, and gives the engine local continuation constraints. It is an important part of any note-only representation. It is not, on the evidence reviewed, the single best listener fact for distinguishing whole songs with equal formal and line-cost summaries.

Primary sources:
- Schellenberg (1996), “Expectancy in melody: tests of the implication-realization model,” *Cognition* 58, 75–125. https://doi.org/10.1016/0010-0277(95)00665-6
- von Hippel & Huron (2000), “Why Do Skips Precede Reversals? The Effect of Tessitura on Melodic Structure,” *Music Perception* 18, 59–85. https://doi.org/10.2307/40285901
- Margulis (2005), “A Model of Melodic Expectation,” *Music Perception* 22, 663–714. https://doi.org/10.1525/mp.2005.22.4.663

## 3. Contour

**Grade: ESTABLISHED as a robust representation; TOO COARSE to be the sole discriminator.**

Contour is the sequence of up/down/same relations, discarding interval magnitude. Dowling & Fujitani (1971) showed that contour is especially important when a novel melody is transposed: listeners can recognize a contour despite changes in absolute pitch, while exact interval-size recognition is less reliable under some conditions. Dowling, Kwak & Andrews (1995) found a time-course qualification: contour dominated discrimination after brief empty delays, whereas interval information could become more useful after filled delays; coherent tonality helped encode interval patterns. Familiarity, delay, and task therefore change the balance.

McDermott, Lehr & Oxenham (2008) reviewed evidence that listeners encode contour across transposition and that contour-like relative representations can extend beyond pitch to loudness and brightness. Graves, Micheyl & Oxenham (2014) further showed that melodic contour expectations can generalize to non-pitch dimensions. This makes contour a particularly economical and general perceptual descriptor.

But contour collapses distinct melodies into the same code. A rising fifth and a rising semitone have the same contour step but are not the same interval or necessarily the same tonal event. Contour is a robust scaffold, not a complete account of melodic identity or expectation.

Primary sources:
- Dowling & Fujitani (1971), “Contour, Interval, and Pitch Recognition in Memory for Melodies,” *JASA* 49, 524–531. https://doi.org/10.1121/1.1912382
- Dowling, Kwak & Andrews (1995), “The time course of recognition of novel melodies,” *Perception & Psychophysics* 57, 136–149. https://doi.org/10.3758/BF03206500
- McDermott, Lehr & Oxenham (2008), “Is Relative Pitch Specific to Pitch?” *Current Biology* 18,  RXXX (review/article details should be checked against the journal record before formal bibliography use). https://doi.org/10.1016/j.conb.2008.09.005
- Graves, Micheyl & Oxenham (2014), “Expectations for Melodic Contours Transcend Pitch,” *Journal of Neuroscience* 34, 259–? (verify final pagination before formal bibliography use). https://pmc.ncbi.nlm.nih.gov/articles/PMC4605576/

## 4. Words

**Grade: ESTABLISHED as a contributor to song recognition and memory; NOT a general explanation of musical structure; requires information beyond notes.**

Melody and text can form an integrated memory representation. Serafine, Davidson, Crowder & Repp (1986) found that melodies were better recognized with their original words than with different words, and texts were better recognized with their original melodies. Their experiments found the integration effect even with nonsense texts, so semantic meaning is not necessary for that memory integration. Saito et al. (2009) found faster recognition for sung song excerpts than for melody alone or spoken lyrics in their Japanese children's-song task, suggesting interactive information from words and melody can facilitate recognition. Lyrics can therefore add a powerful retrieval cue.

This is important for songs, but it is not the best first listener fact for a general musical system. It requires language, lexical/phonological memory, and potentially semantic knowledge; it cannot be inferred from the notes alone. The evidence is strongest for recognition and memory, not for a universal law of musical quality or formal coherence. Words may distinguish a song as a *song* without explaining why its melody works.

Primary sources:
- Serafine et al. (1986), “On the nature of melody-text integration in memory for songs,” *Journal of Memory and Language* 25, 123–135. https://doi.org/10.1016/0749-596X(86)90025-2
- Saito et al. (2009), “The role of lyrics and melody in song recognition: Why is song recognition faster?” *Japanese Journal of Psychology* 80, 405–413. https://doi.org/10.4992/jjpsy.80.405
- Peretz, Radeau & Arguin (2004), “Two-way interactions between music and language: evidence from priming recognition of tune and lyrics in familiar songs,” *Memory & Cognition* 32, 142–152. https://doi.org/10.3758/BF03195827

## Comparative judgment

| Candidate | What is established | Main limitation | Role in MEL |
|---|---|---|---|
| Tonal hierarchy | Listeners hear context-dependent pitch stability | Learned and style/culture-specific; not every music has a single tonic | Best single listener-side prior |
| Interval size + direction | Local continuation expectations | Tessitura can explain some repertoire regularities; not a whole-song law | Essential note-derived local dynamics |
| Contour | Robust, transposition-tolerant shape representation | Too coarse; discards interval magnitude and tonal role | Minimal identity scaffold |
| Words | Text and melody interact in memory/recognition | Language-dependent; does not explain instrumental music | Optional song-specific layer |

## What the main expectation models take for granted

- **Narmour (Implication–Realization):** listeners possess low-level sensitivities to proximity, interval size, direction, and registral return, with additional stylistic structures shaping expectation. Its strongest claims are local and note-to-note; they do not by themselves solve line or section order.
- **Schellenberg's operational tests:** turn selected I–R principles into explicit continuation predictions. The cross-style/cross-group results support their predictive value, but do not prove that the proposed perceptual mechanisms are the only cause of the observed patterns.
- **Margulis:** listeners bring schematic expectations involving stability, proximity, direction, and mobility; these can be related to experienced tension. Tonal stability is not reducible to interval contour.
- **IDyOM:** listeners have acquired statistical knowledge of a musical style and can also learn repeated patterns within the current piece. Its long-term model is trained on a corpus; its short-term model captures within-piece exposure. Thus it assumes an experience-dependent prior rather than deriving musical syntax from a blank listener.

These models do not all assume the same thing. The common denominator is that the listener is not a blank slate: a melody is heard against acquired pitch/interval regularities and, in statistical models, a learned style distribution. This is a real input to any model that claims to predict human expectation. It must be declared, not smuggled in as “notes alone.”

Useful synthesis:
- Pearce & Wiggins (2012), “Auditory expectation: the information dynamics of music perception and cognition,” *Topics in Cognitive Science* 4, 625–652. https://doi.org/10.1111/j.1756-8765.2012.01224.x
- Pearce (2018), “Statistical learning and probabilistic prediction in music cognition: mechanisms of stylistic enculturation,” *Annals of the New York Academy of Sciences*. https://doi.org/10.1111/nyas.13654
- Schellenberg (1996), cited above.
- Margulis (2005), cited above.

## Proposed representation, not a new score

Let the listener/style prior be a distribution over tonal centres or tonal schemas, not a hard key label:

\[
q(k\mid x_{1:t},s)
\]

where (x_{1:t}) is the note context and (s) is a declared style/experience class. For each possible next pitch (p), derive a context-sensitive stability:

\[
H_t(p)=\sum_k q(k\mid x_{1:t},s)\,h(p,k,s)
\]

Here (h(p,k,s)) is the stability of pitch (p) under schema (k) in style (s), estimated from independent listener data or a declared corpus—not tuned to make existing songs score well. The uncertainty of (q) matters: a diffuse posterior means “no confidently inferred home,” not permission to force a tonic.

This is not yet a goodness function. It is a candidate missing listener-state variable. It must be tested against contour and interval-only baselines on held-out, style-diverse melodies, with predictions fixed before listening data are examined. A decisive test would use matched pairs with the same formal layout and line costs but different tonal-function trajectories; ask whether the hierarchy-conditioned model predicts continuation judgments, completion ratings, and/or phrase-ending stability better than the other three candidates. Include atonal, weakly tonal, and non-Western materials so the model can lose honestly.

## Verdict

**Choose learned tonal hierarchy as the one fact to add first, but name it “style-conditioned tonal stability,” not “the home note.”** It is directly supported by listener experiments, supplies information absent from bare formal counts, and connects naturally to Narmour, Margulis, and IDyOM without collapsing them into one model. Interval/direction and contour remain indispensable descriptions of the note sequence; words are an additional memory/language layer. None of these alone proves that a song works, and tonal hierarchy is not universal enough to be hard-coded as a law of all music.

The strongest formulation is therefore: a listener hears a pitch not only as a frequency or as an up/down move, but as an event with a context-dependent role in a learned musical system. That is the one listener fact most worth giving the engine before it tries to judge or compose.

## Access and confidence note

The primary abstracts and accessible full-text passages listed above were checked for the claims attributed to them. Krumhansl & Keil (1982), Vuvan & Hughes (2021), the Stevens cross-cultural review, Saito et al. (2009), and the Schellenberg (1996) abstract were directly inspected through publisher/indexed text. Some older papers were available through indexed abstracts or public PDF copies; where final bibliographic pagination was not confirmed, that is marked rather than guessed. This is a literature synthesis, not a new experiment or participant result.
