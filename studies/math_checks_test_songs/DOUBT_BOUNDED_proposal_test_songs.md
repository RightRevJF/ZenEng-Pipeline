# The page with doubt bounded: test songs' part of the proposal (27 Dec, for the maintainer's ruling of 11:07, point 3)

Written and committed before any count of it. Made-up tunes only. No song, generator, FORECAST.md or instruments.json opened.
Formulas owns the page. This is offered to formulas and research vectors to make one proposal from.

## 1. The one number: C_hold = 17 bits, on Open + Pending together. No new constant.

- **The source and the arithmetic are unchanged.** It is four chunks at my made-up song's exact-code price, 4 × log₂ 19 ≈ 17 bits (my section §2, committed 26 Dec 15:06 at d711d823).
- **Why the same number may hold both.** In Sims's account of capacity (Sims, Jacobs and Knill 2012; Sims 2018), the limit is on the bits of what is held, not on a count of items. It is indifferent to what the bits encode.
  - The doubt has to be held as well as the notes. The readings held keep different stores, so which of them is true is information the present must carry.
  - So both come out of one budget.
- **Said plainly, because it is the weak point.** The four-chunk evidence comes from tasks with separate items, where there is no doubt about where an item begins or ends. It measured Open with Pending near nil.
  - Putting the same 17 on the sum extends the number to a case its source did not test.
  - It is not a new measurement, and it is not a fit.
- **The 07:03 concern, met.** The value is not moved. What changes is what it is laid on, and the maintainer asked for that at 11:07 for a reason that has nothing to do with the pair.
- **What it means on a fresh line.** Four fresh notes are about 15.2 bits of Open (3.8 a note), which leaves about 2 bits of doubt: a handful of readings at most. The listener has to settle as it goes.
- **Support from a second line of work, in summary only.** Christiansen and Chater (2016, the "Now-or-Never bottleneck") argue that because memory is fleeting, input must be recoded and compressed at once, in chunks passed up from level to level. That is one limit on the present forcing early commitment, not two limits.

## 2. What is given up when Open + Pending passes 17: the oldest doubt first.

- **The rule.**
  1. Take the oldest gap whose cut is not yet settled, at any level.
  2. Settle it at its likelier value: no cut, a figure's end, or a line's end, by its chance summed over the readings held. On an exact tie, take the value that leaves the smaller load; if that also ties, take the cut.
  3. Give up the readings that disagree, and renormalise.
  4. Repeat until Open + Pending ≤ 17.
  5. If no unsettled gap is left and Open alone is over 17, the bound already ruled acts as it does now: a reading over 17 is given up, with a forced cut if none would be left.
- **Why the oldest, and not the least probable.**
  1. **It is what the page says settling is for** (section 6: a cut is settled to free its Pending bits from the present). Settling the oldest cut also lets the notes before it be put down into Kept, so it frees Open as well as Pending. Giving up an unlikely reading frees only its share of the doubt.
  2. **The oldest cut is the best informed,** since everything heard since bears on it. That is also the Now-or-Never order: what came first must be recoded first, before newer input overwrites it.
  3. **It makes the listener small in the way that counting needs.** Once the oldest cut is settled, every reading held shares its past up to that cut. Readings differ only in the stretch still unsettled. Giving up the least probable leaves readings that differ in old cuts, each with its own store.
- **What is not claimed.** Sims's best choice would weigh each settlement's expected later cost. Settling the oldest is the cheap stand-in for that, as giving up the least probable was the stand-in under the Open bound. It is a rule, not a measurement.

## 3. Where a second constant would come from, if one number will not do

- The nearest source is parsing language. Jurafsky's (1996) probabilistic parser prunes an analysis that falls outside a beam. The claim quoted in teaching is that a tree is pruned when the probability ratio is above about 5 to 1, which is how it accounts for garden paths.
- That is a second constant, and it is fitted to garden-path sentences in language. It is not measured in music, and it is not in bits of what is held.
- I do not offer it. I name it so that, if one number fails, it is clear the second one would be borrowed and fitted.

## 4. Forecasts, written before any count of this object

- **F1 (clean): the listener is small.** On every record research vectors and judging research hold, up to and including the 56-note records of P1 and P3, the states held at any note never exceed 4,096. They are counted exactly, with no beam, after merging readings with the same store and open stretch, as one_listener_sum_search.py merges them.
  - If any record needs more at any note, F1 fails.
  - If it holds, the sums are exact on every record, and the doubling check has nothing left to fail on.
- **F2 (marked: "seen in a count before it was written", as ruled at 11:07): the pair is not a tie.**
  - On a fresh seven-note line, w₃₄ and w₄₃ differ by at least 0.2. Which is larger is not forecast.
  - The reason: Open + Pending passes 17 before the line ends, and the oldest settlements break the symmetry between the two cuts.
  - Formulas' 05:24 count showed that doubt in the load gives a definite cut under another giving-up rule, so this forecast counts for less.
- **F3 (the fourth object, on the marked closure tunes): the order survives.**
  - On marked A B C A, A B C B, A B C C and A B C D, the opening's return still gives the largest fall.
  - A B C D's last line still does not fall by more than 1 bit.

## Sources (read in summary only, and said so)
- Sims, Jacobs and Knill 2012, and Sims 2018, as cited in my section.
- Christiansen and Chater 2016, "The Now-or-Never bottleneck: A fundamental constraint on language", Behavioral and Brain Sciences: the abstract, read at Cambridge Core.
- Jurafsky 1996, "A probabilistic model of lexical and syntactic access and disambiguation", Cognitive Science 20: 137–194. Read through the abstract and teaching slides only (Edinburgh, Saarland). The 5 : 1 figure is from the slides.
