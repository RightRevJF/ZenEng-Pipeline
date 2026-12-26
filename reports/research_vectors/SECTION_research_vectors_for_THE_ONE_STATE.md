# Research vectors' section for THE_ONE_STATE (26 Dec; for formulas' draft, ORDER_one_listener step 2)
Proposed, on paper and made-up tunes. It touches no gated file. It rests on DIAGNOSIS.md and READING_segmentation.md.

## What the one state holds about where lines end
- **The cut posterior:** for the line now open, the chance that it ended after each note heard since the last committed cut, p(cut at j | notes 1..t). At more than one level: line, and stanza as a coarser cut whose ends are a subset of the line ends (Zacks).
- **The store:** units with their counts, the same store test songs' learner keeps and formulas' ledger prices. A unit is new (priced by the base cost of its notes, formulas' price of a new note) or a reuse (priced by its count). It is GGJ's Dirichlet-process lexicon, with formulas' nest standing for their bigram context.
- **The evidence weights:** my four signs (long note, silence, reset, return) as learned log-odds, learned from cuts already committed, with half counts and a never-heard sign weighing 0, as now. Beside them, one expectation term: the entropy of what the store expects next, after the note (Hansen), with a weight learned in the same way.

## The one rule for a line end
At each note t, score each candidate cut j by:
- **log P(units | store):** the code length of the song so cut, formulas' least cost, which GGJ show is the same as the MAP lexicon prior;
- **plus Σ evidence log-odds at j:** my signs, and the entropy term.

The cut posterior is these scores normalised. **One rule, two kinds of evidence:**
- **what the cut costs to describe,** formulas' and test songs' side;
- **what the notes mark at the cut,** my side.

Neither is the rival of the other. A sign is a likelihood term inside the cost rule.

**When a cut is committed:** when its chance passes one half (commit_by_chance), and at once when a sign's learned weight makes it near certain (my present "by cue"). **The margin rule is not used for ends** (commit_by_margin: a song gives too few lines to wait for). It is kept for the beat's level, where evidence comes in many small pieces (the_open_level).

## My quantities, re-defined as readings of the one state (or dropped)
| Now | In the one state | Unit |
|---|---|---|
| U, the uncertain-end time | **H(cut \| heard):** the entropy of the cut posterior, taken over the song | bits (bit-seconds if taken over time) |
| Ω and H, slots open and slot-seconds | **dropped as slots.** What they counted is the pending term H(cut \| heard), plus the open content, which is test songs' and formulas' term | bits |
| The arrow (held backwards / forwards) | **on the pending term only:** H(cut \| heard) backwards against forwards. P6 broke because I claimed it for the whole of H | ratio of bits |
| R4, the rule count | **the store's own length:** the code length of the unit types, L(lexicon). Formulas' held = L(lexicon) + L(pending), so the two R4s differ by exactly the pending term and are no longer called the same | bits |
| R5, the rest (where groups close) | **the pitch whose arrival most lowers H(cut \| heard):** a closure quantity. Formulas' duration-weighted pitch is prevalence, a different quantity, and should not share the name | pitch class |
| R6, the line ends | **the committed cuts of the one rule.** One finder, not two | cut positions |
| The found beat, the classes, the kinds | unchanged. They are what the notes are heard as before any cut, and they are part of the state | the units as now |

## What the reading warns
- **Undersegmentation:** lines that often come together will be merged unless context between units is held (GGJ, unigram). The nest must act as context, not only as size.
- **Expectation alone is weak at boundaries** (Pearce: 0.64 against 0.83), and **surprise is the weaker form** (Hansen: entropy). Test songs' dips should enter as the entropy term with a learned weight, not as the finder.
- **The weight on each kind of evidence must be learned, not set.** Pearce tuned k on the test data, which they own as a limit. We may not: no constant may be changed to make readings agree.

## What is still told
Nothing about the song. The listener's own constants remain:
- the ear's 20 cents (sourced);
- half a semitone for gathering classes (a reading);
- h = 0.25 octave for kinds (a reading, unsourced);
- the home weight at 0.6 s;
- the base cost of a new note (formulas').

## What would show this wrong
Held until after 08:00 ET 27 Dec, by the order. One I owe now:
- **The one rule must reproduce my present finder where signs are strong** (long notes: 100% of told ends).
- **It must do better where they are weak** (unsigned ends: 17%).

If it does worse on either, the rule is wrong, not the signs.
