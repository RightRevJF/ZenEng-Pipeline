# What counts as “one thing” in a listener's memory for melody?

**31 December 2026, 16:18 ET**

## Executive answer

There is no defensible universal number of notes that a listener holds as one melodic “thing.” Three different capacities are often conflated:

1. **Acoustic-item capacity:** retaining isolated pitch values with no useful musical organization. This is small: one study estimated roughly two detailed tone items after a six-second delay, rising to just over three when categorical information (such as timbre) was available.
2. **Serial melody memory:** retaining the order of a sequence. Performance declines as the number of notes increases, but tonal organization, grouping, training, task, and response format alter the curve. It is not a fixed “four-note” or “seven-note” limit.
3. **Chunked/structural memory:** representing several notes through a known or newly inferred pattern, such as a triad, cadence, scale fragment, or hierarchical rule. This can make longer sequences easier to recall, but it is not evidence that every such pattern is literally stored as one indivisible item.

The crucial distinction is between **segmentation** (grouping events together) and **compression** (using learned knowledge to represent several events with a compact code). Lörch (2022) explicitly separates these. A phrase can be segmented without being compressed into a familiar schema; a familiar motif can be retrieved as a compact long-term-memory pattern.

**Bits versus items:** none of the reviewed musical studies establishes a general information-theoretic “bit capacity” for melody. The numerical capacities above are task-specific item estimates (or note-count thresholds), not bits. A bit measure would require a specified code, uncertainty distribution, precision criterion and distortion cost—for example, how many bits are retained about exact pitch, interval, contour, timing and order, separately. A 2-item estimate cannot be converted into a universal bit budget by multiplying by a nominal number of possible pitches: the stimuli, discriminability, category structure and errors are not equivalent to independent, equally likely symbols. A bits-based MEL representation is possible, but it would be a model choice requiring a defined encoding and empirical validation, not a result supplied by these studies.

## 1. How many “things” for tones and melodies?

### 1.1 Isolated, nonverbal sound capacity: about two detailed tones, or just over three with categorical cues

Li, Cowan & Saults (2013), “Estimating Working Memory Capacity for Lists of Nonverbal Sounds,” *Attention, Perception, & Psychophysics*, 75, 145–160, DOI 10.3758/s13414-012-0383-z.

**Full article text and author manuscript consulted.** All participants were University of Missouri undergraduates without special music training. Experiment 1 tested 27 participants on lists of 2–6 pure sine-wave tones drawn from a nonmusical 12-pitch set spanning roughly four octaves; a mask and six-second delay separated study from a single-tone probe. The highest group mean capacity estimate was **2.01 ± 0.42** at set size 6; the mean of each participant's maximum estimates across conditions was 3.11 (SD .94). Experiment 2 tested 24 participants with a full-list probe; this did not improve capacity (mean individual maximum 2.68, SD .81). Experiment 3 tested 109 participants using the same frequencies but with 12 distinct instrument timbres. The mean individual maximum was **3.28 sounds (SD .94)**; the mean k at set size 6 was 2.27 ± .19. Timbre reduced the influence of pitch-change magnitude, though participants reported limited use of instrument labels. This is a useful nonverbal-auditory baseline, not a melody-span estimate. It concerns isolated acoustic items, not structured musical sequences; the categorical cue was timbre, not a learned musical phrase.

**Status: SOLID for this narrow task; not a universal musical chunk count.**

### 1.2 Tone-sequence working memory: note count matters; no single span number

Ding, Gray, Forrence, Wang & Huang (2018), “A behavioral study on tonal working memory in musicians and non-musicians,” *PLOS ONE*, 13(8), e0201765, DOI 10.1371/journal.pone.0201765.

**Full open-access article read.** Experiment 1 recruited 16 musicians (at least five years of training; mean 11.83 years) and 16 non-musicians from Johns Hopkins. Participants compared pairs of tone sequences and detected a one-semitone change. Sequences contained 1–6 measures: 2–12 notes in quarter-note form or 4–24 notes in eighth-note form. The two note-duration conditions were matched for total sequence duration at a given measure count, so note count differed; critically, when the number of notes was held fixed, performance did not differ simply because the notes were longer or shorter. Some participants did not meet the validity criterion: the MTS analysis included 13 musicians and 15 non-musicians, and the RTS analysis included 11 and 11, respectively. Experiment 2 recruited 21 musicians and 18 non-musicians for an N-back probe task; 16 musicians and 16 non-musicians completed sufficient testing to enter the analysis. Sequences had 9–12 notes and tested N=2 through N=6.

The authors' above-chance criterion gave an estimated maximum of 16 notes for musicians' tonal sequences, 8 for musicians' random sequences, and 8 for non-musicians in either sequence type. These are task-specific thresholds from a paired-sequence discrimination paradigm, not the number of independent “things” consciously held. In the N-back task, musicians could effectively manipulate five intervening notes and non-musicians two. The article explicitly interprets this as a distinction between immediate maintenance and running-memory manipulation.

**Status: SOLID for note-count and expertise effects in these tasks; THIN for a universal capacity figure.**

### 1.3 Direct comparison of tone span with digits and words

Benassi-Werke, Queiroz, Araújo, Bueno & Oliveira (2012), “Musicians' working memory for tones, words, and pseudowords,” *Quarterly Journal of Experimental Psychology*, 65(6), 1161–1171, DOI 10.1080/17470218.2011.644799.

**Abstract and publisher record consulted; full methods/results not verified.** The authors adapted forward and backward digit-span tests to sung tone, melodic-contour, pseudoword and digit sequences, comparing amateur singers, professional singers and an absolute-pitch group. The abstract reports that musical schooling had a slight positive influence on exact tone recall but not verbal material; contour reproduction was generally better than exact-pitch-sequence reproduction; backward span was lower than forward span for every material, and disproportionately lower for tones than verbal material. The accessible record does not provide sample sizes or numerical span means. I therefore do not report a numeric tone-versus-digit span ratio.

Williamson, Baddeley & Hitch (2010), “Musicians' and nonmusicians' short-term memory for verbal and musical sequences: comparing phonological similarity and pitch proximity,” *Memory & Cognition*, 38, 163–175, DOI 10.3758/MC.38.2.163.

**Abstract and publisher record consulted.** Three experiments used a visual-grid serial-recall response to compare letter and tone sequences in musicians and nonmusicians. Tone memory showed limited capacity, and pitch proximity affected nonmusicians; musicians showed a different strategy pattern. The abstract supports a limited correspondence between auditory-verbal and musical short-term memory, not identical storage units or a common numerical span.

**Status: LIKELY that exact-tone serial recall is generally more difficult and more expertise-sensitive than digit/word span; exact numeric comparison is THIN from accessible sources.**

### 1.5 Can capacity be expressed in bits instead?

**Not from these studies as they stand.** Li et al. (2013) estimate a number of retrievable tone items with a change-detection model; Ding et al. (2018) report performance over note-sequence lengths; Deutsch (1980) measures correctly recalled notes and order; Lörch (2022) tests recall of structured cells. None estimates a general bit rate or total bits stored in a melody representation.

Information in bits could be estimated for a tightly specified task if the probability distribution over notes/intervals is known and the listener's response precision or error distribution is measured. But melody carries multiple correlated dimensions—pitch identity, interval, contour, timing, order, tonal function, timbre—and compression may preserve some while losing others. A chord-label memory, for example, may preserve category while losing exact note order. A single bit count would conceal that structure unless the code and distortion measure were made explicit.

For MEL, treat “bits” as a possible implementation-level measure, not an established human capacity constant. The evidence supports task-dependent item limits and learned compression, not a universal musical bit budget.

### 1.4 The answer to “how many?”

- For isolated, acoustically unstructured tones, a useful empirical range is roughly **2 detailed items**, potentially around **3** when categorical cues are available (Li et al., 2013).
- For melodies, “number of notes” is a poor stand-alone capacity measure. Structured sequences can be represented more efficiently, and serial recall performance varies with note count, tonal context, rhythm, training, and task (Deutsch, 1980; Ding et al., 2018; Lörch, 2022).
- The familiar “three or four things” rule from working-memory research cannot simply be assigned to musical phrases. It applies to particular task definitions and item types; it is not a fixed note limit.

## 2. Chunking in melody: when does a figure become one unit?

### 2.1 Deutsch (1980): rule-based hierarchy improves immediate recall

Deutsch, D. (1980), “The processing of structured and unstructured tonal sequences,” *Perception & Psychophysics*, 28, 381–389, DOI 10.3758/BF03204881.

**Full primary article read.** In Experiment 1, 12 university students with at least eight years of musical training heard 12-tone sequences in G and notated them. Structured sequences could be described hierarchically: a higher-level four-element sequence acted on a lower-level three-element sequence. Unstructured controls used the same set of tones rearranged haphazardly. Each sequence appeared three times in different random orders, under no pause segmentation, groups of three, or groups of four. Recall was much more accurate when the sequence was structurally parsimonious and temporal segmentation agreed with the hierarchy. In the compatible three-note segmentation condition, recall approached ceiling; incompatible grouping damaged performance. Experiment 2 (10 additional trained students) manipulated whether structural group size and temporal grouping aligned, again supporting interaction between temporal segmentation and tonal hierarchy.

This is important evidence that several notes can be encoded through a compact rule-based representation. But it is a small trained-listener study, uses explicit notation recall, and does not show that listeners spontaneously chunk arbitrary new melodies after one hearing.

**Status: SOLID for immediate structured-recall advantage in trained Western listeners; CONTESTED as a universal account of all melody memory.**

### 2.2 Deutsch & Feroe (1981): a model, not a direct capacity experiment

Deutsch, D., & Feroe, J. (1981), “The internal representation of pitch sequences in tonal music,” *Psychological Review*, 88(6), 503–522, DOI 10.1037/0033-295X.88.6.503.

**Full public author manuscript text consulted.** The model proposes hierarchical networks: at each level, structural units are organized by proximity and good continuation; higher-level elements are elaborated into lower-level sequences using different pitch alphabets and rules. This offers a principled explanation for how a long sequence could be retained without storing each note as an unrelated item. It is a theoretical model supported by related experiments, not an experiment that measures how many notes fit in working memory or how quickly a new figure becomes a chunk.

**Status: LIKELY as a useful model family; not independent proof of a literal memory architecture.**

### 2.3 Lörch (2022): explicit evidence for melodic cells as memory units

Lörch, L. (2022; first published online 2021), “Chunking in tonal contexts: Information compression during serial recall of visually presented musical notes,” *Psychology of Music*, 50(3), DOI 10.1177/03057356211013396.

**Full open-access article read.** Two preregistered online experiments recruited musically experienced participants: 87 in the triad experiment and 73 in the cadence experiment (after preregistered exclusions, 79 and 67 remained). Participants saw musical note symbols sequentially, one second per note with a half-second gap, then immediately recalled exact note names in serial order. They completed 32 trials. List lengths were 6 or 9 notes in the triad experiment, and 4 or 8 notes in the cadence experiment. Chunk-supportive sequences stayed in one clear diatonic key and formed recognizable major triads or authentic cadences; chunk-obstructive sequences used less coherent pitch collections and cells without clear conventional labels.

Recall was more accurate for supportive sequences. In the 9-note triad condition, correct-note recall was .77 for supportive versus .64 for obstructive sequences; correct-cell recall was .69 versus .50. Transitional-error patterns showed local dependencies within cells and relative independence at cell starts, consistent with participants encoding melodic cells as units. Musical sophistication correlated positively with recall, and the interaction with tonal structure varied by list length and experiment.

**Critical limitation:** these were visually presented note symbols, not heard melodies; participants were already musically experienced (Gold-MSI scores around the 80th–85th percentile of norms). It demonstrates immediate use of familiar tonal labels and cells, not spontaneous auditory chunk formation in novices.

**Status: SOLID for structure-supported cell grouping in experienced, musically literate adults; THIN for generalization to ordinary listeners hearing sound.**




### 2.4 What about scales, arpeggios and familiar motifs?

The studies above support recognizable triads, cadences and rule-based pitch alphabets. They do not establish that every scale run, arpeggio or repeated motif is automatically one item for every listener. The key condition is whether the sequence matches a representation the listener already knows or can infer. “A C-major triad” can be a single label for a trained listener; the same three pitches may remain three separate or weakly related items for a novice. Repeated motif identity is another possible chunk, but should not be assumed without evidence that the listener has learned or recognized it.




### 2.5 Halpern & Bower (1982): a learned chord category can compress notes, sometimes at a cost to order

**Full primary article read.** The pilot used 12 musicians and 12 nonmusicians. Participants saw ten-note notated melodies for five seconds and recalled them after a 15-second retention interval. In Experiment 2, six musicians with 10–18 years of music-reading experience and six nonmusicians saw ten-note melodies for four seconds and immediately recalled them. The musicians recalled musically “good” melodies better than visually matched “bad” melodies; nonmusicians did not distinguish the two. In Experiment 3, seven fluent music readers and seven nonmusicians marked perceived groups in the same ten-note melodies. For musicians, more consistently groupable melodies were recalled better immediately (rho=.36), and melodies with fewer groups were recalled better (rho=−.45); these relations did not hold for nonmusicians.

The authors describe a revealing error: some musicians remembered a five-note F-major-triad pattern as the category “F-major chord” but permuted the order of the component notes. This is evidence that a familiar musical category can compress several notes, while also showing that chunking may preserve identity and lose exact serial order. This was visual notation recall, not auditory perception, and the expert sample was very small.

**Status: SOLID for expertise-related grouping in notation recall; LIKELY for compression into familiar musical categories; THIN for generalization to novice listeners hearing a song.**

Reference: Halpern, A. R., & Bower, G. H. (1982). “Musical expertise and melodic structure in memory for musical notation.” *The American Journal of Psychology*, 95(1), 31–50. https://doi.org/10.2307/1422658. Full text read.

## 3. How quickly does a new figure become one piece?

**Single-hearing answer: NOT SHOWN.** No study located demonstrates that a novel figure becomes a compressed, reusable memory unit during one uninterrupted hearing of a single piece. One hearing can support gist, recognition or post-pass motif identification; those are not evidence of chunk formation.
### 3.1 Thompson, Balkwill & Vernescu (2000): three exposures can change expectation, but do not prove chunk formation

**Full primary article read.** Experiment 1 tested 20 York University students (mean age 23; musical training ranged from none to more than ten years, average about six years). Thirty unfamiliar isochronous tone sequences, each four to nine notes long, were presented three times in randomized order. During exposure, listeners counted the notes rather than being told to memorize the pitch pattern. After a ten-minute pause, they rated how well the final note of each sequence continued its preceding notes. The exposed and comparison sequences were identical except for the final note. Expectedness ratings were higher for exposed sequences (mean 4.46/7) than matched unexposed sequences (4.11/7), a small but statistically reliable difference. Experiment 2 (15 new listeners) showed no such difference without exposure. Experiment 3 (20 new listeners) found above-chance explicit recognition of exposed sequences, but recognition was unrelated to the expectancy judgments. Experiment 4 replicated the exposure effect after four presentations of 15 sequences while listeners performed a distracting noun/verb task; listeners did not report using sequence recognition to make their expectancy judgments.

**Interpretation:** three exposures can alter continuation expectancy, even without deliberate study of the pitches. But the study does not measure whether the whole figure becomes a single memory unit, whether the listener can reproduce it, whether it transfers to another key/context, or whether a later occurrence within one song becomes cheaper to process. Expectancy learning is not the same dependent variable as chunk compression.

**Status: SOLID for exposure-based expectancy change after three presentations in this paradigm; THIN for a claim that three hearings make a motif one chunk.**

Reference: Thompson, W. F., Balkwill, L. L., & Vernescu, R. (2000). “Expectancies generated by recent exposure to melodic sequences.” *Memory & Cognition*, 28(4), 547–555. https://doi.org/10.3758/BF03201245. Full text read.

**The direct answer is currently THIN.** The core chunking studies above test immediate recall of sequences whose structure is already familiar or is readily inferable. They do not measure a learning curve across one, two, three, or more hearings of a novel motif and then test whether it is retrieved as one unit later in the same song.

Relevant but indirect evidence:

- Purnell-Webb & Speelman (2008), “Effects of music on memory for text,” *Perceptual and Motor Skills*, 106(3), 927–957, DOI 10.2466/pms.106.3.927-957. Two experiments, each with 100 undergraduates, tested learning a four-verse ballad under familiar/unfamiliar melody, rhythm-only, and spoken conditions; the second experiment included pre-exposure to an unfamiliar melody. Familiarity with rhythm or melody facilitated text recall. This is about text attached to musical structure, not whether a motif itself becomes a single chunk after a known number of exposures.
- McAuley, Stevens & Humphreys (2004), “Play it again: did this melody occur more frequently or was it heard more recently?,” *Acta Psychologica*, 116, 93–108, DOI 10.1016/j.actpsy.2004.02.001. Participants made frequency and recency judgments for novel and familiar melodies over two days. For novel melodies, frequency and recency were confused; for familiar melodies, recency was more accurate and frequency helped rather than harmed. This shows familiarity changes the memory trace, but does not isolate the acquisition of a motif as a chunk.
- Szpunar, Schellenberg & Pliner (2004), “Liking and memory for musical stimuli as a function of exposure,” *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 30(2), 370–381, DOI 10.1037/0278-7393.30.2.370. Three experiments found recognition generally improved with repeated exposure for focused listeners, while incidental exposure produced weaker or absent recognition gains. This concerns whole excerpts and recognition, not motif-level chunk formation.

Thus: do not write “a new figure becomes one thing after N repetitions.” The reviewed evidence does not supply N. It is plausible that a simple, well-grouped motif can be encoded quickly, but that is a hypothesis, not an established rate.

**Status: THIN for a numeric within-song acquisition rate.**




## 4. What is held versus what is expected?
### 4.1A Vuvan, Podolak & Schmuckler (2014): expectation biases later tone memory

**Full open-access article read.** Three experiments each tested 20 University of Toronto Scarborough participants. Listeners heard melodies with target notes at different levels of tonal expectancy and then made recognition judgments about single probe tones. In Experiment 1, the major-key context produced expectancy-related memory effects: highly expected and unexpected target tones were better recognized than moderately expected tones, while expected notes also produced more false alarms when they had not occurred. In Experiment 2, minor-key context weakened the hit-based expectancy effect, though false alarms to expected notes remained. In Experiment 3, atonal melodies largely removed the expectancy-related pattern.

This shows that prediction is not merely an item stored in active memory: a tonal schema can bias later reports of what was heard. It also means a strongly expected note can be falsely remembered. MEL should keep sensory evidence and schema-based completion distinct.

**Status: SOLID for expectancy-dependent recognition and false-memory effects in these paradigms; THIN for implications about whole-phrase chunk capacity.**

Reference: Vuvan, D. T., Podolak, O. M., & Schmuckler, M. A. (2014). “Memory for musical tones: The impact of tonality and the creation of false memories.” *Frontiers in Psychology*, 5, 582. https://doi.org/10.3389/fpsyg.2014.00582. Full open-access article read.

Memory load and expectation are related but not interchangeable.

- **Held / maintained:** Ding et al. (2018) explicitly measured maintaining pitch information across a sequence and online comparison/manipulation using forward discrimination and N-back tasks. Li et al. (2013) measured how many acoustic items could be retained across a delay. These tasks concern retention and comparison.
- **Expected:** Prince & Loo (2017), reviewed in the companion whole-song structure report, asked listeners to rate the expectedness of a second melodic phrase after hearing a first. Tonal context and rhythmic pattern in the first phrase shaped expectedness of the next phrase. That is an expectancy judgment, not a direct count of how many notes were held in working memory.
- **Learned associations:** Verosky & Morgan (2021), also discussed in the companion report, model melodic expectations using scale-degree associations across time with activation/decay. This is a learned predictive association, not proof that every associated note is simultaneously held in working memory.
- **Familiarity / recognition:** repeated exposure can improve recognition or familiarity even if the listener cannot reproduce the exact notes. Recognition, recall, expectation and preference must remain separate outcomes.

A useful architecture therefore needs at least two conceptually distinct operations: a limited active maintenance process, and a learned predictive state that weights likely continuations. A compact learned motif may reduce maintenance demand, but a highly expected note need not be consciously held as an item.

**Status: SOLID that these are operationally distinct tasks; LIKELY that an integrated listener model needs both state types.**

## 5. Is this about people generally or trained Western listeners?

| Evidence | Population | What it permits us to say |
|---|---|---|
| Li et al. (2013) | Adult participants; simple nonverbal sounds | There is a small acoustic WM limit beyond music-specific knowledge. Not a melody or cross-cultural result. |
| Ding et al. (2018) | 16 musicians + 16 non-musicians in Exp 1; 16 + 16 in Exp 2, Johns Hopkins community | Both groups show note-count effects; training advantage depends on tonal structure and task. |
| Deutsch (1980) | 12 trained university students in Exp 1; 10 trained in Exp 2 | Hierarchical tonal recall advantage in trained listeners, using Western tonal materials and notation. |
| Lörch (2022) | 79 and 67 analysed musically experienced adults | Tonal cells can function as recall units when participants know the relevant musical labels; not a novice sample. |
| Trehub, Schellenberg & Nakata (2008) | Canadian children aged 5–10; Japanese children aged 5–6 | Memory for pitch level of familiar songs differs by age and cultural/linguistic background. Japanese 5–6-year-olds distinguished semitone-shifted familiar songs; Canadian 5–8-year-olds did not, while Canadian 9–10-year-olds did. This is pitch-level memory, not chunk capacity. |
| Williamson et al. (2010) | Musicians and non-musicians | Tone sequence memory is limited; strategies differ by expertise. |
| Benassi-Werke et al. (2012) | Amateur and professional singers plus absolute-pitch group | Musical schooling slightly benefits exact-tone span; contour recall is generally better than exact-pitch recall. Numeric sample/results not verified from abstract. |

The strongest chunking evidence is concentrated in trained or highly musically experienced adults using Western tonal materials. General auditory working-memory limits are broader, but they do not tell us how listeners from different musical cultures chunk a melody. Trehub et al. show that even familiar-pitch memory varies with age and culture; they do not test hierarchical chunking. No cross-cultural study retrieved here directly tests whether non-Western listeners treat familiar motifs, scales or arpeggios as one working-memory unit.

**Status: SOLID that expertise and culture matter for some pitch-memory tasks; THIN for universality of specific melodic chunks.**

## 6. Implications for MEL: one thing is not always one note or one phrase

1. Do not set a fixed memory capacity in notes or bits. Keep note count, acoustic discriminability, learned tonal category, grouping and expertise separate. If MEL uses bits, specify the code and distortion criterion rather than importing a generic bit budget.
2. Represent a candidate chunk as a **compressed description plus retrieval path**, not as a magical single item. If a listener recognizes a triad label, the notes can be reconstructed from the label and its tonal anchor; if not, the individual notes remain costly.
3. Distinguish perceptual segmentation from long-term-knowledge compression. A pause or contour boundary can group notes without making them a known motif.
4. Do not infer chunk learning from repetition alone. The reviewed literature shows familiarity and recognition improve with exposure, but the exact number of exposures needed for a novel melodic cell to become a reusable one-unit representation remains unmeasured here.
5. Keep expectation separate from maintenance. A note can be strongly predicted without being held in active memory; an earlier motif can be retained or recognized without being the most likely continuation.
6. Treat “one thing” as listener- and context-dependent: the same figure may be one chunk for an expert, several items for a novice, and a different unit after the surrounding tonal context changes.

## 7. Evidence ledger

| Claim | Status | Reason |
|---|---|---|
| Isolated nonverbal auditory WM is limited to roughly two detailed tones; categorical cues can raise capacity to around three | **SOLID** | Direct change-detection studies, but narrow stimulus/task domain |
| Musical sequence memory is limited and worsens as note count increases | **SOLID** | Direct tonal WM experiments; not a universal span constant |
| Familiar tonal structure and temporal grouping improve melodic serial recall | **SOLID** | Replicated lines of evidence; strongest in trained Western listeners |
| A familiar triad/cadence can behave as a recall unit | **SOLID** | Lörch's cell-boundary error analysis, but visually presented notes and experienced adults |
| Every familiar motif or scale run is automatically one item for all listeners | **CONTESTED** | Depends on learned labels, context and expertise |
| A new melodic figure becomes one chunk after a specific number of hearings | **THIN** | No direct exposure-curve study identified in this review |
| Memory capacity and melodic expectation are the same mechanism | **CONTESTED** | Different tasks operationalize maintenance, prediction and recognition |
| Specific Western tonal chunks are universal across cultures | **THIN** | Cross-cultural pitch-memory evidence exists, but direct chunking comparisons are lacking |

## 8. References and reading status

- Deutsch, D. (1980). The processing of structured and unstructured tonal sequences. *Perception & Psychophysics*, 28, 381–389. https://doi.org/10.3758/BF03204881. **Full primary article read.**
- Deutsch, D., & Feroe, J. (1981). The internal representation of pitch sequences in tonal music. *Psychological Review*, 88(6), 503–522. https://doi.org/10.1037/0033-295X.88.6.503. **Full public author manuscript text consulted.**

- Halpern, A. R., & Bower, G. H. (1982). Musical expertise and melodic structure in memory for musical notation. *The American Journal of Psychology*, 95(1), 31–50. https://doi.org/10.2307/1422658. **Full primary article read.**
- Thompson, W. F., Balkwill, L. L., & Vernescu, R. (2000). Expectancies generated by recent exposure to melodic sequences. *Memory & Cognition*, 28(4), 547–555. https://doi.org/10.3758/BF03201245. **Full primary article read.**
- Vuvan, D. T., Podolak, O. M., & Schmuckler, M. A. (2014). Memory for musical tones: The impact of tonality and the creation of false memories. *Frontiers in Psychology*, 5, 582. https://doi.org/10.3389/fpsyg.2014.00582. **Full open-access article read.**
- Ding, Y., Gray, K., Forrence, A., Wang, X., & Huang, J. (2018). A behavioral study on tonal working memory in musicians and non-musicians. *PLOS ONE*, 13(8), e0201765. https://doi.org/10.1371/journal.pone.0201765. **Full open-access article read.**
- Li, D., Cowan, N., & Saults, J. S. (2013). Estimating working memory capacity for lists of nonverbal sounds. *Attention, Perception, & Psychophysics*, 75, 145–160. https://doi.org/10.3758/s13414-012-0383-z. **Full article text and author manuscript consulted.**
- Lörch, L. (2022; online 2021). Chunking in tonal contexts: Information compression during serial recall of visually presented musical notes. *Psychology of Music*, 50(3). https://doi.org/10.1177/03057356211013396. **Full open-access article read.**
- Benassi-Werke, M. E., Queiroz, M., Araújo, R. S., Bueno, O. F. A., & Oliveira, M. G. M. (2012). Musicians' working memory for tones, words, and pseudowords. *Quarterly Journal of Experimental Psychology*, 65(6), 1161–1171. https://doi.org/10.1080/17470218.2011.644799. **Abstract and publisher record consulted; full methods/results not verified.**
- Williamson, V. J., Baddeley, A. D., & Hitch, G. J. (2010). Musicians' and nonmusicians' short-term memory for verbal and musical sequences: Comparing phonological similarity and pitch proximity. *Memory & Cognition*, 38, 163–175. https://doi.org/10.3758/MC.38.2.163. **Abstract and publisher record consulted.**
- Trehub, S. E., Schellenberg, E. G., & Nakata, T. (2008). Cross-cultural perspectives on pitch memory. *Journal of Experimental Child Psychology*, 100(1), 40–52. https://doi.org/10.1016/j.jecp.2008.01.007. **Abstract and PubMed record consulted.**
- Purnell-Webb, P., & Speelman, C. P. (2008). Effects of music on memory for text. *Perceptual and Motor Skills*, 106(3), 927–957. https://doi.org/10.2466/pms.106.3.927-957. **Abstract and publisher record consulted.**
- McAuley, J. D., Stevens, C., & Humphreys, M. S. (2004). Play it again: Did this melody occur more frequently or was it heard more recently? The role of stimulus familiarity in episodic recognition of music. *Acta Psychologica*, 116(1), 93–108. https://doi.org/10.1016/j.actpsy.2004.02.001. **Abstract and publisher record consulted.**
- Szpunar, K. K., Schellenberg, E. G., & Pliner, P. (2004). Liking and memory for musical stimuli as a function of exposure. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 30(2), 370–381. https://doi.org/10.1037/0278-7393.30.2.370. **Abstract and PubMed record consulted.**


## 9. Additional primary-source audit: the exposure curve and the expectation/memory split

This addendum adds two full-text studies that sharpen sections 3 and 4. It preserves the parallel window's work above (including Li et al. and Ding et al.); it does not replace or rewrite those findings.

### 9.1 Repetition can build item memory without learning the musical rule — Loui, Wessel & Hudson Kam (2010)

**Loui, P., Wessel, D. L., & Hudson Kam, C. L. (2010). “Humans rapidly learn grammatical structure in a new musical scale.” *Music Perception*, 27(5), 377–388. DOI: 10.1525/mp.2010.27.5.377. Full open-access article read.**

This paper is a particularly useful controlled complement to the 2008 Loui & Wessel set-size study:

- **Experiment 1:** 22 trained undergraduates heard five eight-note melodies in a novel Bohlen–Pierce musical system, each melody repeated 100 times over 25 minutes. They recognized trained melodies, but failed to generalize the grammar to novel melodies. The authors interpret this as overlearning a small set of exemplars rather than acquiring the generative structure.
- **Experiment 2:** 24 trained undergraduates heard 400 different eight-note melodies, with no repeats, over 30 minutes. They showed recognition and generalization to novel grammatical melodies.
- **Experiment 3:** 24 adults with no formal music training heard the same varied 30-minute exposure and also performed above chance on recognition and generalization. The trained and untrained groups did not differ reliably on the learning measures.

**What it answers:** a new musical rule can be learned in a half-hour of passive exposure, including by non-musicians, when the listener hears many varied examples. One hundred repetitions of five exemplars instead built item recognition without successful grammar generalization. This does not establish the number of repetitions needed for a single motif to become a chunk inside one song; it demonstrates that exemplar variety and item repetition have different effects.

**Status: SOLID for this artificial-grammar contrast; THIN for within-song motif chunk formation.**

### 9.2 Expectation can be structured before explicit sequence memory is strong — Agres, Abdallah & Pearce (2018)

**Agres, K., Abdallah, S., & Pearce, M. (2018). “Information-Theoretic Properties of Auditory Sequences Dynamically Influence Expectation and Memory.” *Cognitive Science*, 42(1), 43–76. DOI: 10.1111/cogs.12477. Full open-access article read.**

- **People:** 23 Cornell students, mean age 21; average 1.61 years of instrumental experience in the preceding five years and 5.82 lifetime years.
- **Stimuli:** 24 unique, 24-tone isochronous piano sequences, each 12 seconds long, using seven diatonic pitches. Every sequence was heard once in each of three approximately 15-minute sessions.
- **Expectation measure:** during each listening session, participants rated the expectedness of a probe tone within the sequence.
- **Memory measure:** after each session, participants completed old/new recognition tests on 16 sequences (16 old and 8 new) and rated confidence.
- **Results:** expectedness ratings tracked the information content of individual probe tones in the first session; the strength of that relationship depended on the predictability of the sequence context. Recognition memory was modest overall: old-item hit rates were .67, .63 and .70 across sessions, and correct rejections for new items were .64, .65 and .65. The effect of sequence predictability on recognition became significant by the third session, while there was no overall main effect of session on recognition accuracy.

**What it answers:** expectation and retention are empirically separable. A listener can form meaningful expectations about events in a sequence even while explicit recognition of whole sequences remains weak. Conversely, better memory for a sequence is not itself a measure of the listener's next-event distribution. The study does not measure the number of simultaneously maintained notes or chunks, but it is direct evidence against collapsing expectancy into a memory-item count.

**Status: SOLID that expectation and explicit sequence recognition are distinct measured outcomes; LIKELY that MEL should model them as separate state variables.**

### 9.3 Updated MEL constraint

The evidence now supports a more precise statement than “a familiar thing counts as one item”:

> A listener can use a learned schema or a newly acquired rule to encode a multi-note sequence more compactly, but whether this happens depends on the listener's prior knowledge, the sequence's organization, and the variety of exposure. The compact retrieval cue and the detailed recoverable sequence are not necessarily the same representation.

This suggests a hierarchical memory code with (i) a retrieval key for a recognized cell, (ii) its recoverable internal pitch/interval detail, and (iii) a separate predictive distribution over continuations. Do not assume that the key is available to every listener, that it is learned after one hearing, or that expectation consumes the same resource as detailed maintenance.



### 9.4 Additional auditory evidence and corrections

This audit adds three primary-source readings to the report's earlier parallel-window findings:

- **Halpern & Bower (1982)** directly observed expert musicians using familiar chord categories to compress a short notated sequence, but sometimes losing exact within-chunk order. This strengthens the distinction between a chunk's retrieval label and its full recoverable detail.
- **Thompson, Balkwill & Vernescu (2000)** found that three exposures to unfamiliar sequences altered final-note expectancy. This is not a measured chunk-acquisition curve; it does not show that a motif becomes one memory item after three repetitions.
- **Vuvan, Podolak & Schmuckler (2014)** showed that tonal expectancy biases later recognition, including false alarms to expected-but-absent tones. Expectation is therefore neither identical to maintenance nor independent of memory judgments.

I also corrected the Ding et al. (2018) method description: Experiment 2 recruited 21 musicians and 18 non-musicians, but 16 and 16 completed enough testing for analysis; Experiment 1's valid-response analyses used smaller subsets of the 16+16 recruited sample. The article's estimated above-chance thresholds (16 notes for musicians' tonal sequences, 8 for musicians' random sequences and 8 for non-musicians in either condition) are task-specific sequence-discrimination thresholds, not a literal count of independent chunks. At fixed note count, quarter/eighth note duration did not itself alter performance; sequence duration and note count were manipulated through the measure structure.

The direct within-song motif-chunk acquisition curve remains unmeasured in the sources reviewed. The new evidence strengthens the case for a learned retrieval key and a distinct expectation distribution, but it does not supply a fixed repetition count.

### References added in this addendum

- Agres, K., Abdallah, S., & Pearce, M. (2018). Information-theoretic properties of auditory sequences dynamically influence expectation and memory. *Cognitive Science*, 42(1), 43–76. https://doi.org/10.1111/cogs.12477. **Full open-access article read.**
- Loui, P., Wessel, D. L., & Hudson Kam, C. L. (2010). Humans rapidly learn grammatical structure in a new musical scale. *Music Perception*, 27(5), 377–388. https://doi.org/10.1525/mp.2010.27.5.377. **Full open-access article read.**


### 9.5 Within-piece motif tracking and sparse implicit sequence learning

Two additional studies sharpen the “within one song” question, but neither supplies a universal motif-learning threshold.

**Burunat, I., Alluri, V., Toiviainen, P., Numminen, J., & Brattico, E. (2014). “Dynamics of brain activity underlying working memory for music in a naturalistic condition.” *Cortex*, 57, 254–269. DOI: 10.1016/j.cortex.2014.04.012. Journal abstract and the associated open thesis methods/results consulted.**
- **Naturalistic stimulus:** an approximately eight-minute recording of Piazzolla's *Adiós Nonino*. Only two of the 11 fMRI participants reported familiarity with the piece.
- **Motif analysis:** a separate perceptual segmentation sample of 26 at-least-amateur musicians first heard the whole piece once, then segmented ten excerpts presented twice each. Two salient motifs were identified from the resulting boundaries: motif A appeared 11 times and motif B 23 times in the piece. The motifs varied in tempo, contour, ornamentation, and (for motif A) featured instrument; both recurred under transposition.
- **fMRI task:** 11 trained musicians listened continuously to the complete piece while neural activity was recorded. A time-course regressor for motif repetitions/variations was related to distributed activity associated with working-memory processing.
- **What this establishes:** motif recurrence and variation can be tracked as working-memory-relevant events during a real, unfolding piece, including by listeners who do not know the composition. This is the closest naturalistic evidence located for within-song motif tracking.
- **What it does not establish:** it does not measure the moment at which a brand-new motif becomes one chunk, compare one versus several exposures, or show that motif repetition reduces a quantified memory load. The perceptual group heard the piece before segmenting excerpts, and the neural sample is small and musically trained. The fMRI association identifies recruitment, not a causal mechanism or a literal one-slot representation.

**Bianco, R., Harrison, P. M. C., Hu, M., Bolger, C., Picken, S., Pearce, M. T., & Chait, M. (2020). “Long-term implicit memory for sequential auditory patterns in humans.” *eLife*, 9:e56073. DOI: 10.7554/eLife.56073. Full open-access article read.**
- **Material/task:** listeners detected a repeating 20-tone pattern embedded in fast sequences of 50-ms tone pips. Patterns were made from the same pool of 20 frequencies and differed only in order. Three target patterns per participant recurred roughly every three minutes; most sequences were novel.
- **Learning curve:** in Experiment 1A (N=19), the repeated-pattern advantage was not significant in block 1 (three reoccurrences). It became significant by the end of block 2, after six reoccurrences (about 140 ms, equivalent to 2.8 tone-pips), and grew further. Across a pooled sample of 147 participants from several experiments, 88.4% showed a reaction-time advantage after nine target-pattern presentations (about 25 minutes of listening).
- **Retention:** the advantage persisted across a 24-hour and seven-week retest. Explicit familiarity judgments were weak, indicating that the memory was largely implicit.
- **A direct test of rigid chunking:** Experiment 4 (N=20) introduced a phase shift to the onset of six learned patterns. The reaction-time advantage persisted despite the changed starting point; the authors argue that the pattern was not stored as a fixed chunk with a privileged boundary, but as a set of sequential predictions that could be flexibly retrieved. This is an interpretation of the behavioural result, not a direct read-out of the representation.
- **What this establishes:** the auditory system can form durable implicit representations of arbitrary sequential patterns after sparse repetitions distributed over minutes; it need not be a familiar tonal figure. Immediate short-term integration mattered for later memory formation, and interruption reduced learning.
- **What it does not establish:** this is not melody or a natural song, and it is not a direct measure of musical working-memory span or conscious chunk labels. It shows that a sequence can acquire an implicit long-term trace without being represented as a rigid, fixed-boundary chunk.

**Schellenberg, E. G., Stalinski, S. M., & Marks, B. M. (2014). “Memory for surface features of unfamiliar melodies: Independent effects of changes in pitch and tempo.” *Psychological Research*, 78, 84–95. DOI: 10.1007/s00426-013-0483-y. Full open-access article read.**
- **Experiment 1:** 96 undergraduates (32 in each of three between-subjects conditions) heard 12 unfamiliar Western-sounding melodies twice, then completed a recognition test with 12 old and 12 new melodies. **Experiment 2:** 32 new undergraduates completed a within-subjects version. The melodies were approximately 30 seconds long; exposure listeners rated each melody's emotionality after each presentation, then completed a 10–15-minute distractor interval before recognition.
- Recognition was better when old melodies retained their original key and tempo. Music training (dichotomized at two years of lessons) did not explain the effect. Thus **two exposures** can establish memory for surface features of unfamiliar melodies; the study did not test a single exposure.
- This is evidence for early encoding, not for a multi-note motif being compressed into a reusable unit. It also cautions against assuming that only abstract interval relations survive: surface features can be remembered after limited exposure.

**Updated learning-rate verdict:** two exposures can leave measurable memory for a whole melody's surface features; after six to nine sparse occurrences, arbitrary tone patterns can leave implicit long-term traces; and motifs can be tracked in a natural piece as they recur. None of these findings yet measures the exact transition from “several notes” to “one chunk” for a novel motif in a listener's active memory. The report's THIN rating for a numerical within-song chunk-formation rate therefore stands.

### References added

- Bianco, R., Harrison, P. M. C., Hu, M., Bolger, C., Picken, S., Pearce, M. T., & Chait, M. (2020). Long-term implicit memory for sequential auditory patterns in humans. *eLife*, 9:e56073. https://doi.org/10.7554/eLife.56073. **Full open-access article read.**
- Burunat, I., Alluri, V., Toiviainen, P., Numminen, J., & Brattico, E. (2014). Dynamics of brain activity underlying working memory for music in a naturalistic condition. *Cortex*, 57, 254–269. https://doi.org/10.1016/j.cortex.2014.04.012. **Journal abstract and associated open thesis methods/results consulted.**
- Schellenberg, E. G., Stalinski, S. M., & Marks, B. M. (2014). Memory for surface features of unfamiliar melodies: Independent effects of changes in pitch and tempo. *Psychological Research*, 78, 84–95. https://doi.org/10.1007/s00426-013-0483-y. **Full open-access article read.**


## 10. The single-hearing question: can a new figure become one unit inside one uninterrupted piece?

**Direct answer: not shown.** I found evidence that listeners encode a schematic gist from one presentation of a short unfamiliar melody, and evidence that listeners can identify motifs after hearing a whole unfamiliar piece once. I did not find a study that demonstrates the intervening claim: that a novel multi-note figure becomes a reusable, compressed *single memory unit* during that one continuous hearing.

Three near-matches clarify exactly what is and is not known.

### 10.1 One presentation of a short melody can leave a schematic trace — Agres (2013)

Agres, K. R. (2013). *The Learning Trajectory of Musical Memory: From Schematic Processing of Novel Melodies to Robust Musical Memory Representations*. Doctoral dissertation, Cornell University. Open full dissertation consulted: https://ecommons.cornell.edu/bitstream/1813/33890/1/kra9.pdf.

Chapter 2, Experiment 1 tested 26 listeners: 15 Cornell undergraduates with little or no current musical activity (mean prior study 2.9 years) and 11 professional Indianapolis Symphony musicians (mean 44.9 years' musical experience). They heard 72 unfamiliar, newly composed two-measure melodies (four seconds each). Each trial presented one melody once, a 500-ms noise interval, then either the same melody or a version with one pitch changed while preserving contour. The task was immediate same/different confidence rating. Both groups detected changes in stylistic tonal melodies; professionals were better overall. Performance deteriorated as musical structure became less conventional; non-musicians performed poorly on non-stylistic and random melodies.

**What this establishes:** a single four-second presentation can leave enough short-term schematic information to support comparison of a second presentation. Tonal and metrical organization, plus expertise, shape what is retained.

**What it does not establish:** the listener was not asked to recognize or reproduce a motif later in the same piece; the task repeats the same short melody immediately, and it does not measure compression into one retrievable chunk. The dissertation itself calls the representation a *gist*—schematically consistent tones, not a complete verbatim trace.

Status: **SOLID** for single-presentation gist in this short, immediate comparison task; **THIN** for single-hearing chunk acquisition.

### 10.2 Motifs can be identified after one whole-piece pass — Burunat et al. (2014)

The naturalistic study already described in section 9.5 is the closest match to the requested listening situation. Its separate perceptual group of 26 at-least-amateur musicians first heard the complete approximately eight-minute *Adiós Nonino* once. They then segmented ten excerpts, each presented twice. Four of the 26 reported prior familiarity. The researchers identified two recurring motifs (11 and 23 occurrences in the piece), which varied in tempo, contour, ornamentation and instrumentation.

This shows that a first pass through a whole piece can provide enough global context for listeners to locate and label recurring material when subsequently asked to segment excerpts. But the segmentation task included two presentations of each excerpt, and the study did not test whether a listener had stored each motif as one compressed unit during the first uninterrupted pass. The separate fMRI sample (11 trained listeners) showed working-memory-related activity associated with motif recurrences; it did not measure a chunk's formation threshold.

Status: **LIKELY** for post-pass identification of salient recurring motifs in this naturalistic piece; **THIN** for chunk formation during the pass itself.

### 10.3 A single exposure can support later recognition of a melodic excerpt — Dowling & Bartlett (1981)

Dowling, W. J., & Bartlett, J. C. (1981). “The importance of interval information in long-term memory for melodies.” *Psychomusicology*, Spring 1981, 30–49. https://bpb-us-e2.wpmucdn.com/labs.utdallas.edu/dist/f/100/files/2021/03/1981.pdf.

In Experiment 1, 48 high-school girls (16–17 years; mean 4.7 years of musical experience, with both experienced and inexperienced listeners) heard a list of 20 brief excerpts from unfamiliar Beethoven string-quartet passages. Each excerpt contained one researcher-defined thematic “chunk” and lasted about 2–8 seconds. After a five-minute intervening music task, listeners completed recognition tests. Exact copies of the heard excerpts were recognized well (mean area-under-MOC .76), whereas new excerpts sharing the contour but differing in interval sizes were only slightly above chance (.54). Experiment 2 (53 university students) produced a similar pattern (.76 for exact targets, .53 for related items). Experiment 3 (41 university students) used novel seven-note melodies and found weaker recognition (.58 for targets, .52 for related items).

**What this establishes:** one presentation of a short melodic passage can leave a recognizable episodic trace minutes later. It also cautions against assuming that contour alone is a robust chunk code: in the naturalistic Beethoven materials, listeners retained more exact information than the authors expected.

**What it does not establish:** the input was a list of isolated excerpts, not one continuous hearing of a complete piece; the test measured recognition of the excerpt, not whether it had become one unit within an unfolding song.

Status: **SOLID** for single-exposure excerpt recognition in this paradigm; **THIN** for within-piece chunk formation.

### 10.4 What the evidence permits MEL to say

Keep these outcomes separate:

1. **Online gist:** after one short phrase, the listener can retain a schematic, selective trace sufficient for immediate comparison.
2. **Post-pass segmentation:** after one pass through a whole piece, a listener may be able to identify salient recurring passages when prompted to segment excerpts.
3. **Episodic recognition:** a single short excerpt can be recognized minutes later.
4. **Chunk acquisition:** a new figure becomes a compact, reusable unit that reduces the active memory cost of its later occurrence.

The first three have evidence. The fourth—the precise transition the maintainer asks about—does not yet have a direct within-one-piece learning curve. Do not infer it from motif detection, expectancy change, or old/new recognition.

**The missing experiment is specific:** present an unfamiliar piece continuously once, with a novel motif introduced and recurring in controlled variants. After the pass, test recognition and reproduction of the motif, transfer to a new position or transposition, and whether later occurrences are processed with lower cost than matched novel figures. Include a single-occurrence motif control and a repeated-but-unvaried control. Measure listeners with and without musical training. A claim of “one chunk” requires evidence of compact retrieval or reduced load, not merely detection that the motif has returned.

**MEL conclusion:** do not set a one-hearing chunk-formation rule. The strongest defensible statement is that gist and episodic traces can arise on one exposure, while compression of a novel figure into a reusable unit within the same continuous song remains unmeasured.
