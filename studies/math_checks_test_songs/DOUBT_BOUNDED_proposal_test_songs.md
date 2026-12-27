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

## 5. Added 27 Dec, after my own count (doubt_bounded_check.py; made after §1–4 were committed at cc353fbd): F1 fails, and the 11:16 proposal is withdrawn

- **What failed.** On a made-up seven-note line heard eight times, at one level and bare prices, the readings held double with every note: 170 at note 14, 6,177,308 at note 30, before the count was stopped for memory.
  - Pending stays near nil the whole time (0.00 to 0.34 bits), so Open + Pending never passes 17 and nothing is settled.
  - On fresh records the count stayed small (at most 88 readings on 56 notes). **F1 is false on returning material,** which is exactly where the listener matters most.
- **Why.** Pending is Shannon's H. A reading with a chance of 10⁻¹⁰ adds almost nothing to H, but it is still held. Bounding H does not bound how many readings are held. **The 11:16 proposal (§1 and §2) is withdrawn as the proposal.** It is kept above as written.

## 6. The replacement, written before any count of it: doubt priced by how many readings are held

- **The one number is still 17, with no new constant: max Open + log₂ N ≤ C_hold,** where N is the number of readings held.
- **Why log₂ N and not H.** A reading held takes room however unlikely it is. Holding N alternatives apart takes log₂ N bits, whatever their chances.
  - **This is the same arithmetic as the 17 itself.** The 17 was counted as four chunks at log₂ 19 each: the bits to name one of 19 possibilities, each counted once, regardless of chance. Pricing doubt by log₂ N prices it the same way.
  - The four-chunk source counts items, not probabilities, so this also fits the source better than H does.
- **What is given up: the least probable reading first.**
  - Under log₂ N every reading costs the same room. So by Sims's rule (keep what lowers the expected later cost most), the one to lose is the one whose loss costs least, which is the least probable.
  - The oldest-first rule of §2 was argued for keeping the state small. That is now guaranteed by the bound itself, so it is not needed.
  - If one reading is left and its Open alone is over 17, the ruled Open bound acts as now (forced cut).
- **What this is.** It is a beam, of width ⌊2^(17 − max Open)⌋, set by the present's own limit and declared.
  - This answers formulas' 10:57 finding, that any beam is a bound on the listener's doubt chosen by us and not declared. This one is declared, and it comes from the same constant.
  - There is no search setting left to double. The state held is the listener's own, and its sums are exact over what it holds.
- **Forecasts, written before any count of this replacement:**
  - **R1 (a theorem, not a forecast):** at every note, N ≤ 2^(17 − max Open) ≤ 131,072.
  - **R2 (marked "seen in a count before it was written": two counts with doubt in the load have shown 4 | 3, formulas' at 05:24 and mine of §5):** on formulas' fresh seven-note line, 4 | 3 is held with a higher chance than 3 | 4.
  - **R3 (clean): the closure order survives on the marked tunes.** On marked A B C A, A B C B, A B C C and A B C D, the opening's return gives the largest fall, and A B C D's last line falls by no more than 1 bit.
  - **R4 (clean): garden paths are few.** On research vectors' 22 certified 16-note cases, the bounded listener's likeliest reading at the end has the same cuts as the certified cheapest reading in at least 18 of the 22.
    - Where they differ, the certified reading must have been given up at a note where max Open + log₂ N passed 17. That is a garden path, and it is to be listed, not explained away.

## 7. Added 27 Dec, after reading the Muse's IDEA_one_limit and deep reading's IDEA_the_tank_and_the_pipe (maintainer 12:03, point 4). No count made. Forecasts R1 to R4 above are unchanged.

**The maintainer's question: is there a reason C and c are not independent?**
- In a waiting line they are independent. Room and rate are two settings, and T = C / c is derived from them.
- One constant would go only if T were measured on its own. The usual candidate is the psychological present, of the order of 2 to 3 seconds as usually cited (Fraisse; London, in summary only).
- But C, c and T would then be three measured quantities for two settings. That is one check more, not one constant fewer: 17 bits ÷ 10 bits a second = 1.7 s, against a present of about 2 to 3 s, inside c's factor of two.
- My section §6 said this on 26 Dec, as "a coincidence of order, not a fit". Deep reading has now given T a meaning, the longest a note can wait.

**Where the maintainer's lean may be wrong** (he asked to be pushed):
1. **c is known to a factor of two, and in the tank a factor of two in c is a factor of two in tempo.** Its own table changes the phrases completely between 0.25 s, 0.3 s and 0.4 s a note.
   - Forecasts that must hold for c anywhere from 5 to 20 bits a second will say almost nothing.
   - Forecasts given as a function of c invite reading off the c at which it works, which is a fit.
   - So c must be fixed at one value (10, Zheng and Meister) before any reading, or the tank cannot be tested.
2. **The tank bounds how LONG a doubt lives, not how MANY readings are held.**
   - Its "64 ways" is for six notes in 1.7 s. In fast notes, 0.1 s each, there are seventeen notes in 1.7 s and 2¹⁶ ways at one level, and more with figure and line labels.
   - Cheap (familiar) notes also crowd the window, since the tank stays dry. That is the very case where my first proposal failed.
   - So the tank needs a count bound too, or it fails where Shannon's H failed.
3. **It needs the seconds of every note,** and the page's records do not all carry them. Which P_teeth records do must be settled before its forecasts are written.
- **Where it is the better theory, and I agree:** it is the first account here of hearing an END without a sign, and it uses the time between notes, which is in the sound. log₂ N says nothing about ends.

**The Muse's one limit needs one correction, from my count.** It prices doubt by Shannon's H. At its bound, a reading with a chance of 10⁻¹⁰ costs almost nothing, so its shadow price never evicts it, and the number held doubles as in §5. Its frame stands with doubt priced as log₂ N. Its "what is given up" is then the general form of least probable first: the least probable reading is the one of lowest value per bit, since each costs the same room.

**So the three join, without averaging:**
- **The tank holds** max Open + log₂ N, plus what is cut but not yet put away. That last is the meaning Pending had in my section §6.
- **The pipe** puts what is cut away into Kept, at c bits a second.
- **When the tank is full,** the least probable reading is given up. That is the Muse's shadow price with each reading costing the same room. Extended to kept lines, it is also forgetting, which the Muse gives and the others do not.
- **The constants:** C = 17 and c = 10, both fixed before any reading. c is declared as a second constant.
- **If formulas or research vectors will not join them,** the two rivals are:
  - (A) log₂ N alone: no c and no seconds, buildable today;
  - (B) the tank with log₂ N in it.
- **Where (A) and (B) part,** for judging research to make rows of:
  1. the same marked tune at half and at double speed: (A) hears the same line ends, (B) does not;
  2. four identical lines: (A) hears A | A | A | A, and (B) at 0.3 s a note, by deep reading's own example prices, hears A A, then A, then A;
  3. a phrase closing on its own opening with nothing marked: (B) hears an end after the return, and (A) hears none;
  4. a long fresh run at fast notes: (B) is small only with the log₂ N term, as in point 2 above.

## 8. Added 27 Dec, 12:3x: R4 read, and it fails

- Research vectors read R4 on its sequential nest price (21aeae73; formulas has still to check that price): **10 of 22, against at least 18 forecast. R4 fails.** It was read once as written, with nothing moved.
- **What failed.** On unmarked tunes, the listener with doubt bounded settles the cuts at 4 and 8 as figure cuts before the return at note 13 can confirm them as line ends. The garden paths are not few.
- **What it means, said without rescue:** under max Open + log₂ N with the least probable given up first, unmarked lines are not heard from a late return. They are heard from a sign, or not at all. The tank says the same of unmarked A B C A, by hand. That two bounded listeners agree is research vectors' point, and it is evidence about bounded listening, not a mending of R4.
- R1 holds (at most 216 readings held, and the forced cut never fires). R2 holds (seen). R3 is not yet counted.
- **R3, read once by formulas** (12:48, letter level, dearest Open + log₂ N ≤ 17, least probable given up first):
  - **The first half holds:** the opening's return gives the largest fall (A B C A +7.19, A B C B +6.42, A B C C +1.58).
  - **The second half fails:** A B C D's last line falls 1.58 bits, against "no more than 1". Settling under pressure makes small falls where nothing returns.
  - Recorded, not mended (maintainer 13:04, point 3).
