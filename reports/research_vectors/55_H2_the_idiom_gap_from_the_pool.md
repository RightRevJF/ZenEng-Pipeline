# Research vector 55 (maintainer's H2): the idiom gap from the song and its pool alone

29 November 2026. Directed by the maintainer's posts headed 15:20 and 15:23 ET, verbatim: "H2. The idiom gap without an outside corpus: an exact recipe for IC_short (a model of the song so far) and for an engine-relative IC_long (the pool as the idiom), cheap enough to run on 1,000 builds, with what would count as 'a few figures with a large gap'". And: "the recipe has to be buildable here from the song and its pool alone, and it should say what evidence a melody-only reading can and cannot carry."

This vector gives the recipe and a working implementation, and runs it on two of song 32's pools as a cost and sanity check, not as a mark. The code is research code on the research-vectors branch (`reports/research_vectors/code/idiom_gap.py`), not engine code; nothing in `lib/` or `tables/` was touched. Items are numbered RV55.k.

## The recipe

**Events.** One event per sung note after a line's first note. Each event has two viewpoints, modelled separately and summed:
- **Pitch:** the interval in semitones from the previous note, capped at ±12, giving 25 symbols.
- **Rhythm:** the ratio of this note's duration to the previous one, in 5 classes (under 0.6; 0.6 to 0.9; 0.9 to 1.12; 1.12 to 1.7; over 1.7).

Contexts do not cross line boundaries.

**Model.** A variable-order Markov model, orders 0 to 3, interpolated with Witten-Bell escape, in the same family as Window 46's (orders 0 to 3, Witten-Bell). At each order with counts:

p = λ · c(sym | ctx) / n + (1 − λ) · p_lower, with λ = n / (n + t)

where n is the context's total count and t its number of distinct symbols. The order-0 floor is uniform over the alphabet. IC = −log₂ p. A note's IC is the sum of its two viewpoints.

**IC_short (the song so far).** For each build, counts start empty. Each event is predicted from the build's own earlier events, then added. This is the short-term model of IDyOM's kind: what the song itself has taught by that note.

**IC_long (the pool as the idiom).** Counts over all 1,000 builds, minus this build's own counts (leave-one-out, done by subtraction at lookup, so it costs one pass). This is what the engine's own habit for this design predicts. No outside corpus enters.

**Figures.** Every n-gram of 3, 4 or 5 events (both viewpoints matching) that occurs at least 3 times in the build. For each figure:
- **gap** = mean over its 2nd and later statements of (IC_long − IC_short), per event;
- **novelty at first statement** = mean IC_long over its first statement.

**Thresholds from the pool itself.**
- **T:** the 90th percentile of all figure gaps across the pool.
- **A large-gap figure:** one with gap ≥ T.
- **The song's level:** mean IC_long per build, read against the pool's quartiles.

**"A few figures with a large gap"** means 2 or 3 large-gap figures in the build, with the build's mean IC_long between the pool's 25th and 75th percentiles.
- The figure count is vector 49's C1 (two or three signature figures).
- The middle band is the inverted U (vector 43, M3), read relative to the pool because the curve's peak is only known relative to a set of melodies.
- A build with 0 is anonymous or unlearned. A build with many is likely repeating stock figures that the song teaches but the pool does not share, which should be read by eye before it is trusted.

**Cost.** One pass to count the pool, one pass per build. Pure Python on the 1,000-build pools: 5.0 s (fifth reading) and 7.4 s (third reading).

## A first run (information only, not a mark)

| Pool | T (bits) | IC_long quartiles | Builds with 0 / 1 / 2 / 3 / 4+ large-gap figures | The pick |
|---|---|---|---|---|
| `fifth_reading.pool.json.gz` | 0.72 | 2.70, 2.85 | 664 / 219 / 62 / 28 / 27 | 88fb10615064: 0 large-gap figures; mean IC_long 2.79 (inside the band); its best figure's gap 0.68 |
| `third_reading.pool.json.gz` | 1.70 | 3.62, 3.80 | 896 / 69 / 9 / 14 / 12 | 706cfc4e622b: 0; mean IC_long 3.65 (inside the band) |

Both picks sit inside the coherent middle band and have no figure the song has taught beyond the pool's habit. This fits the maintainer's reading of "sound and anonymous", but it is one reading of two pools. The threshold moves a lot between pools (0.72 against 1.70), which is why it is set per pool.

## What a melody-only reading can and cannot carry

| It can carry | Evidence | Strength |
|---|---|---|
| **Liking,** as an inverted U over mean melodic surprise and uncertainty | Gold et al. 2019: single-line melodies, 26.3% and 41.6% of variance (vector 43, M3) | Measured |
| **Memory,** as distinctiveness of short motifs, and memory rising with predictability over exposure | Müllensiefen and Halpern 2014 (weak); Agres et al. 2018 (vector 43, M7; vector 49) | Measured, modest |
| **Within-song learning** | Pearce 2018's report of short-term-model surprise explaining 85% of recognition by session 3 (vector 49, M5) | Reported |

| It cannot carry | Evidence | Strength |
|---|---|---|
| **Arousal** | Window 46's own finding (as the maintainer reports it): melodic surprise predicted nothing in listeners' arousal; chord surprise in a clear context did. Felt tension tracks harmony and loudness far more than melody height (vector 50, M6) | Measured |
| **The emotional effect of a departure** | Chills and peak moments come with harmony, texture and loudness changes (vector 43, M10) | Measured |
| **Character as judged** | No study rates melodic character against these numbers (vector 49) | — |

So the idiom gap should stay information beside the departure count, as precision is in 19.9 Part 3. A harmony viewpoint (chord symbols as events, the same model) would be the first addition if the design wants the reading to bear on arousal.

## Caveats in the recipe

- **The pool shares the design.** Every build honours the same pins, cell and shapes, so whatever the design fixes becomes the pool's idiom, and a designed figure cannot show a large gap against its own pool. The reading measures the free lines' distinctness from the engine's habit for this design. To let a designed cell register as uncommon, take IC_long from pools of other lyrics' designs instead of this one. That needs more than one pool on hand.
- **IC_short is high early.** IC_short is high at a song's start because its counts are empty. That is why the gap is read only over a figure's later statements.
- **Exact matching.** Figures must match exactly in interval and duration class. A same-contour variant (vector 49, M6) does not count. A contour-and-rhythm viewpoint would catch varied returns, at the cost of more false matches.

## Suggestions to the maintainer

- **RV55.1 Copy the recipe, not the file,** under your own number and rule file. The script shows it runs in seconds on 1,000 builds.
- **RV55.2 Print, per pick, its large-gap figures and the band position,** as information beside the departure count and judging research's coherent and distinct functions. All three are pool-relative.
- **RV55.3 When more than one design's pool exists, compute IC_long from the other designs' pools,** so the designed cell's own novelty can be read.
- **RV55.4 Add a chord viewpoint before reading the gap as bearing on feeling,** since melodic surprise alone does not track arousal.

## Gaps

- **Untested choices.** The duration classes and the n-gram lengths of 3 to 5 are ours.
- **Missing comparison.** No outside corpus model was run for comparison, by design.
- **Unvalidated.** The reading has not been checked against any judgement of character. RV49.3's pre-registered check (blind, never by the writer's ears) still applies.
