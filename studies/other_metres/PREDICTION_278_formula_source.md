# A formula source beside the stock (the hybrid generator; to be numbered): the rule, before any code for it or any run on a song

28 November 2026, 20:10 ET. The writer, 20:02 ET: "The idea is to use successful songs as a springboard to your own formulas ... Your going to have an engine that mimics waltzes and folk songs!"; 20:05: "Would some sort of hybrid of the two models be better? We've come too far to abandon all our work."; 20:06, to the hybrid I set out: "Do it". Today every line's rhythm is drawn from windows counted in songs (the stock). This adds a second source, made by formula, beside it. Nothing that works is replaced.

## The formula (no song is read to make it; its two settings are named and are mine)
A line of n syllables is offered every way of setting its syllables on the eighths of its slot (from the earliest place the line before allows to the last place that leaves its breath), one syllable to a place, in order. Each way is scored:

**F = A x (strong syllables on strong places) + B x (long on strong)**

- **A place's strength W** is the count of pulses through it, as in the derived judge's J3: the bar's first place 3, another beat 2, any other eighth 1 (6/8: beats on the first and fourth eighths; 3/4: on each quarter).
- **Strong syllables on strong places:** a stressed syllable scores W of its place; an unstressed one scores minus (W less one). So a stress on the bar's first place is worth most, and a light syllable costs most there and nothing on a weak eighth.
- **Long on strong:** in eighths, the time each stressed syllable has before the next syllable, less the time each unstressed one has (the last syllable's time runs to the end of the line's room, counted to three eighths at most). Stressed syllables are the long ones in speech; a setting that hurries the stresses and dwells on the light syllables scores low.
- **A = 1, B = 0.25** (named settings: a place's strength is the main thing, length a quarter as much). A way is drawn with chance in proportion to e to the power F. Not fitted to any song, and not to be moved after the check.
A title line keeps its own tests on top (840's test; on time, under LUTHIER_TITLE_OWN), applied to the formula's ways as to the stock's.

## The dial
**LUTHIER_FORMULA_SHARE=x (unset by default; outside 4/4): each line drawn fresh takes its rhythm from the formula with chance x and from the stock otherwise.** x = 0.5 to begin; 1 is formula alone; unset is the stock alone, byte for byte. Lines sung again or copied follow their sources as now, so a formula-made line is carried through the song like any other.

## The check on real songs, fixed before any build (songs as the springboard: do the formulas hold in them?)
PDMX's worded English scores, public domain or CC0, in 6/8 and in 3/4 (the first sung part, as RESULT_pdmx_sung read them). Each syllable's stress from the engine's own reader of words (a word rebuilt from the score's syllables; words whose count of syllables does not match the score's are left out). For each tune with 40 read syllables or more, each of the formula's two terms is worked on the tune as it stands, and again with the stresses dealt out at random among the same syllables (200 times).
- **A term holds if, in 75 in 100 or more of the tunes of each metre, the tune as written scores above the middle of its own shuffles.** A term that does not hold is recorded as wrong and taken out of the formula (not re-weighted).
- If neither holds, the formula source is recorded as failed and nothing is built.

## Then the builds (seen lyrics; nothing fitted). The 6/8 package of RESULT_277 with LUTHIER_FORMULA_SHARE at 0.5 and at 1
0. Unset: songs 54, 55, 52 and song 53's Essen arm byte for byte; room files; the eight seen 6/8 lyrics without the switch equal RESULT_277's records.
1. **At 0.5 (the hybrid): all eight seen 6/8 lyrics keep a pool of 10 or more, and miss no mark they do not miss in RESULT_277** (the marks as they stand when this is run; the Essen marks are printed either way).
2. **At 1 (formula alone), a description deciding nothing:** the same figures, so it can be seen what the formula writes by itself: the pools, the derived judge's shares, notes a bar, onsets on the beat.
3. Printed for each: how many lines in the pick came from the formula and how many from the stock.

## What I expect
The check: "strong syllables on strong places" holds in both metres (it is what setting words to music means). "Long on strong" I think holds in 3/4 and am less sure of in 6/8. Builds at 0.5: pools hold; onsets on the beat rise (the formula pulls stresses to beats harder than the stock). At 1: living builds fall, since formula lines will repeat one another less than stock lines and the engine's other gates were tuned on stock lines; I do not know by how much.

## Addendum, 20:17 ET, before any code for the formula or any build: the songwriting session's terms (20:10 ET) and how each is met
- **"The dial and every setting named before any run and never tuned after":** A = 1, B = 0.25, the draw in proportion to e to the power F, the dial at 0.5 and at 1. As above; unchanged by the check.
- **"The formula's offer checked on real songs before any build":** done (CHECK_278_real.md): both terms hold in 94 to 97 in 100 of real tunes in each metre.
- **"Three arms on the seen lyrics (stock, formula, mixed) with marks fixed first":** the stock arm is RESULT_277's records (the same package, no dial); the mixed arm is the dial at 0.5; the formula arm the dial at 1. Marks as above: at 0.5 every seen lyric keeps a pool of 10 or more and misses nothing it does not miss in the stock arm; the formula arm is a description. **The three Essen marks (notes a bar, onsets on the beat, on the first beat) are watched figures in all three arms**, as ruled at 20:10: printed, deciding nothing; and the two on-beat floors come out of the gate, so the arms are run with LUTHIER_JUDGE_DERIVED=1 (the judge alone) beside 2, the first being the package from now on and the second printed for comparison with RESULT_277.
- **"A derived ceiling on notes a second in place of the count ceiling":** not met tonight as a gate, and I say why (a decision of mine in the writer's absence, logged). The formula cannot write faster than an eighth to a syllable, so at a given tempo its fastest run is fixed by the grid; a ceiling in notes a second needs a figure for how fast words can be sung, and I will not put one in from memory without reading its source. So **notes a second in the busiest line is printed as a watched figure** in every arm, and the derivation is owed (749.273's companion).
