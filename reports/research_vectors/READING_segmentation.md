# READING: finding units in a stream by inference (research vectors, 26 Dec; ORDER_one_listener)
Read from the full texts where they open; my own words throughout, with numbers as the papers give them.

## 1. Goldwater, Griffiths and Johnson (2009), *Cognition* 112: Bayesian word segmentation (full text, cocosci.princeton.edu)
- **The model.** A segmentation is a sequence of units drawn from a lexicon. Each unit is either new, drawn from a base distribution P0 over strings with chance proportional to α₀, or a reuse of a stored type, with chance proportional to how often it has been used (a Dirichlet process). In the bigram model each unit is drawn given the one before (a hierarchical Dirichlet process).
- **The rule.** A segmentation's posterior is its prior, since every segmentation is consistent with the data. A Gibbs sampler visits each possible boundary and compares "cut here" with "no cut here", given all the other cuts.
- **MDL.** They state that MDL is MAP under a prior that falls off exponentially with the length of the hypothesis, and they show that Brent's MBDP-1 is close to their unigram model (r = .95 on log probabilities). **So least description and the most probable segmentation are one calculation.** That is the ORDER's point 3, and formulas' reading.
- **What goes wrong.** With units treated as independent, frequent pairs are stored as one unit, **undersegmentation** (about 30% of the lexicon in the unigram model). Context fixes it: in the bigram model, boundary F rises from 74.3 to 85.2 and token F from 53.8 to 72.3.
- **Online.** Their sampler is batch. They propose a particle filter for an online learner, with the number of particles standing for memory.
- **Cues.** Stress and phonotactics are not modelled. They say the framework can take them as added terms.

## 2. Pearce, Müllensiefen and Wiggins (2010), *Perception* 39: boundaries in melody (full text, Goldsmiths eprints)
- **IDyOM's boundary** is the information content (surprise) of the next note: pitch, onset interval and offset interval, combined. A long-term model trained on a corpus is joined with a short-term model of the current melody. A boundary is placed where the surprise peaks over the mean plus k SD of what came before, with k = 1.
- **Against listeners** (15 melodies, F1): Grouper (a whole-melody best partition with a gap rule, a preferred phrase length and parallelism) 0.83; LBDM (change and proximity rules) 0.78; IDyOM 0.64; the rest rule alone 0.58 (precision 0.70, recall 0.54); transition probability 0.31.
- **A logistic mix of the four** did a little better than Grouper (0.74 against 0.66 at phrase level), and the authors read the gain as marginal. They read it as the models catching different parts of segmentation. All four predictors were kept under BIC.
- **Their limits:** k tuned on the same data, few melodies, low agreement between listeners on half of them, and IDyOM limited by a small corpus.

## 3. Hansen, Kragness, Vuust, Trainor and Pearce (2021), *Psychological Science* 32: predictive uncertainty and boundaries (full text, Trainor lab)
- **Prospective uncertainty** (the entropy of what is expected next), not only the surprise of what came, drives boundaries. Stimuli from Bach chorale lines were built with IDyOM to vary entropy at matched surprise.
- **Results:** dwell time rose at high-entropy tones (F(1,37) = 7.24, partial η² .16), and explicit completeness ratings rose sharply (F(1,25) = 44.1, partial η² .64), whatever the phrase position. Adding entropy to surprise improved the fit.
- **Limits:** pitch only, rhythm held constant, non-musicians, and dwell time only a proxy.

## 4. Zacks, Speer, Swallow, Braver and Reynolds (2007), *Psychological Bulletin* 133: event segmentation theory (full text, PMC)
- **Event models** are held in working memory and kept stable against noise. **When prediction error rises for a moment, a gate opens:** the model is reset from the input and settles again, and the moment of reset is perceived as a boundary.
- **Segmentation runs at several timescales at once.** Coarse boundaries are a subset of fine ones, and coarse units enclose fine ones.
- **Boundaries grow likelier the more features change together.**
- **Limits they state:** the reset mechanism is underspecified, and the computational model leaves out long-term schemata.

## 5. Perruchet and Vinter (1998), *JML* 39: PARSER, a chunking model (abstract and descriptions; the full text opened only in part)
- **Chunks are formed by attention and kept with weights.** Use adds 0.5; forgetting takes 0.05 and interference 0.005. A chunk shapes later parsing once its weight reaches 1.0.
- **Finite memory enters as decay,** not as a cap on slots. That bears on test songs' limit more than on mine.

## What the reading says to the one listener
1. **The cut and the cost are one rule.** The most probable segmentation under a lexicon prior is the shortest description (GGJ). So formulas' least-cost cut and a Bayesian cut are the same thing, if formulas' costs are code lengths of a lexicon prior.
2. **Signs are evidence inside that rule, not a rival to it.** GGJ say cues enter as added terms. Pearce's best result mixed the rest rule, change rules and expectation, each catching a different part. My long-note, silence, reset and return signs are already learned log-odds, which is the form of an added log-likelihood term.
3. **Expectation alone finds boundaries poorly.** IDyOM's surprise alone was 0.64 against a rule-and-partition model's 0.83, even with a trained long-term model. Test songs' dips (4% of told ends on the instruments) are surprise from a short-term store only. The reading says why that falls short.
4. **The better expectation term is prospective entropy, not surprise.** A line ends where what comes next is least foretold (Hansen). That is a quantity of the predictive state, so it can sit in the one state.
5. **Undersegmentation is the known failure of a context-free lexicon.** In songs, lines that often come together will be merged into one unit unless context between units is modelled. Formulas' nest and sizes play the role of GGJ's bigram.
6. **Boundaries nest across timescales,** coarse within fine (Zacks). My stanza ends as a subset of line ends fit that; the one state should hold the cut at more than one level.
7. **Online with a limit:** a particle filter, or a few held hypotheses about the cut, with their number as the memory (GGJ), or decay of chunk weights (PARSER). This is test songs' to settle; the cut posterior should live inside the same limit.
