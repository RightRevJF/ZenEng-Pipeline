# Song shapes, test 1: do tunes with a "good shape" spread into more versions? The rule, written before any outcome is joined

28 November 2026, branch `song-shapes`. Written and committed before any tune family's size is joined to any melody's shape. The predicted shapes come from the palette (`reports/neurochemical_palette/1_palette.md`) and the shape model notes (`research_notes/Song shapes/palette_path_model.md`, predictions G2, G3, G4, G10, G11). Melody as motion comes from `research_notes/Song shapes/melody_as_motion.md`. No TheSession data, no figure from the withdrawn studies.

## The question in plain words

A folk tune that people kept singing turns up again and again, in many versions, in different villages and singers' mouths. A tune sung once and forgotten turns up once. If songs that lasted share a shape, the tunes with many versions should show it more than the tunes found only once.

## Data

- **Meertens Tune Collections, MTC-FS-INST-2.0**, as released in MTCFeatures 1.1 (Zenodo 3551003, `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz`). Licence: CC BY-NC-SA 3.0. This is non-commercial research. The raw file stays outside the repository (`/home/claude/dl/mtc`).
- **Melodies used:** `type` vocal, `freemeter` false, a non-empty `tunefamily`, 16 notes or more. 3,254 vocal melodies have no family label; they are left out, since there's no telling whether they are one-offs or unsorted.
- **Outcome:** the family's size, the number of these melodies sharing its `tunefamily`. (Counts made before this file: 5,295 labelled melodies in 1,966 families; 1,166 families of size 1, 800 of size 2 or more, 226 of size 5 or more. No shape was computed then.)
- **One melody per family:** the member with the smallest md5 of its `id`. Every family, large or small, then contributes one melody's shape. Averaging a family's versions would pull large families toward the average and bias every test.
- **Split:** a family's half is `int(md5(tunefamily), 16) % 2`. Half 0 is the test half; half 1 confirms.

## The shape measures (notes only; each computed on the family's one melody)

Expectation comes from a variable-order Markov model of note-to-note steps. The symbol is the chromatic interval, clipped to plus or minus 12, paired with the inter-onset ratio's class: round(log2(IOR)), clipped to plus or minus 2. Orders 0 to 3 back off as the page gate's surprise does: p = (a + 2·p_lower) / (b + 2), with base 1/alphabet size. **The culture model (LTM)** is trained only on the other half's melodies. Families never share a half, so no melody is predicted by its own variants. **The song-so-far model (STM)** is trained note by note on the melody itself. IC = −log2 p; entropy is the model's predictive entropy before the note, over the symbols the LTM has seen.

| # | Measure | Definition | Predicted with a larger family |
|---|---|---|---|
| S1 | **Arrival dip** (G2) | mean LTM IC of phrase-final notes (`phrase_end`) minus mean LTM IC of all other notes | more negative (calmer arrivals) |
| S2 | **The tune teaches itself** (G10) | mean of (LTM IC − STM IC) over the last third of the notes, minus the same over the first third | higher (the song becomes predictable to itself) |
| S3 | **The culture stays moderate** (G11) | mean LTM IC over the melody; tested as an inverted U (the squared term, with the linear term in the model) | negative squared term |
| S4 | **A late peak** (G4, for a single stanza) | 1 if the first occurrence of the melody's highest pitch falls between 0.5 and 0.85 of its beats (`beatinsong` against the last note's), else 0 | 1 more often |
| S5 | **Arched phrases** (melody as motion; transmission converges to arches) | per phrase, MIDI pitch resampled to 50 points over the phrase's notes, DCT-II; archedness = −(second coefficient) / (number of points); averaged over phrases | higher |
| S6 | **Surprise sits in the journey** (G3) | share of notes that are either above the melody's median LTM IC and below its median entropy, or below median IC and above median entropy | higher |

## The test, its controls and its pass mark (never rewritten after a result)

- **Model:** least squares of log(family size) on the standardised measure. The controls: log of the number of notes, metre class (the first time signature; classes with under 20 melodies in a half pooled to "other"), mode (`mode` of the first note; under 20 pooled), the collection decade of the chosen melody (missing years as their own class), and the repetition share. The repetition share is the share of the melody's four-interval figures already sung earlier in it. It is held in every test, because repetition alone makes a tune predictable and memorable. HC3 standard errors. For S3 the model also holds the linear term, and the squared term is tested.
- **K = 6 tests. The pass level is .05 / 6 = .00833, one-sided** in the predicted direction.
- **A test holds** when: (1) its power is one half or more; (2) on the test half, its one-sided p is under .00833; and (3) on the confirm half, it has the same sign with one-sided p under .05. A test with power of one half or more that fails is **missed**. If its test-half p in the other direction is under .00833, it is **missed, the other way**. A test with power under one half is an **estimate**; it passes nothing and kills nothing.
- **Power** is reckoned before the join from the halves' sizes, for a partial correlation of 0.10 (a small effect, chosen without seeing data): the test half at .00833 one-sided, times the confirm half at .05.

## Reported, deciding nothing

- The same six tests on "collected more than once" (family size 2 or more against 1), by logistic regression, both halves.
- **Is shape a continuum or a set of types?** The phrase DCT coefficients 1 to 4 over all chosen melodies are checked for clusters against phase-randomised and AR(1) surrogates (the 15 Nov report's test). This is descriptive only.
- A sensitivity reading with the family's earliest-collected melody instead of the md5 pick.

## Known weaknesses, stated now

- **Family size reflects collecting as well as singing.** Field recordings of the 1950s to 1990s and older songbooks were sampled unevenly. The collection decade is held for this reason, but only in part.
- **Families are formed by experts judging melodic similarity.** A tune whose shape is distinctive may be easier to recognise across versions, which would inflate its family. This can't be ruled out here.
- **A family's fate may follow its words as much as its tune.** This test sees the notes only.
- The measures are computed on one stanza of a mostly strophic repertoire, with no tempo. So time is in beats, not seconds, and the palette's 10 to 15 second clocks can't be tested here.

## Addendum, before the join (28 Nov 2026, after `measures.py` ran and before any family size was read)

- `measures.py` kept 1,962 families (melodies of 16 notes or more): 992 in the test half, 970 in the confirm half. 362 families have an earliest-collected melody that differs from the md5 pick.
- **Decades:** like metre and mode, a collection decade with fewer than 20 melodies in a half is pooled into "other" for that half's model. Missing years (−1) stay their own class.
- **The continuum check:** k-means silhouettes for k = 2 to 6 on the phrase DCT coefficients 1 to 4, standardised, against 200 Gaussian surrogates with the same mean and covariance, each run through the same pipeline. "Types" would need the real best silhouette above the surrogates' 95th percentile. This decides nothing.
- Nothing in the six measures or the pass mark has changed.
