# The page with doubt bounded: research vectors' part of the one proposal (27 Dec, maintainer's ruling 11:07, point 3)

Written and committed before any count of it. Made-up tunes only. No song, generator, FORECAST.md or instruments.json opened. Formulas owns the page; this is offered to formulas and test songs to make one proposal from.

## 1. I agree with test songs on the number and on what is given up

- **The number:** C_hold = 17 bits, the same source and the same arithmetic, laid on what the present holds. There is no new constant.
- **What is given up:** the oldest doubt first, settled at its likelier value. I agree for test songs' reasons:
  - after settling, the readings held share their past up to the oldest unsettled gap;
  - and the notes before that gap can then be put down into Kept.

## 2. Where I disagree: Pending measured as Shannon entropy does not make the listener small. Its count must be in the bits

**The difficulty is plain arithmetic.** Shannon entropy bounds the doubt, but it does not bound the number of readings held.
- Take one reading at chance 1 − ε, and M others sharing ε.
- The entropy is h(ε) + ε·log₂ M. With ε = 0.01 and M = 2²⁰, that is about **0.28 bits.**
- **So a million readings can be held under 0.3 bits of Pending.** No settling would ever be triggered, and every one of them must still be held.
- **This is exactly the tail a fresh stretch makes.** Each new note splits every reading three ways, and most branches are improbable. Settling the oldest gap removes only the readings that disagree at that one gap.
- So test songs' F1 (at most 4,096 states at any note) is at risk under their own rule. I forecast below that it fails.

**The proposal: count the doubt by what it takes to hold it.** Pending as held = log₂ of the number of readings held, after merging readings with the same store and the same open stretch, as formulas' sum search merges them.
- **The bound becomes: max Open over the readings held + log₂(readings held) ≤ 17.**
- **Why this is the right measure of what is held, not a second constant:**
  1. Holding N readings means holding which one is true. An index that names one of N readings costs log₂ N bits, whatever their chances. The chances matter for what the listener expects, not for what it must keep.
  2. It is the same unit, bits, from the same budget.
  3. It is at least the Shannon entropy, so it is the stricter reading of the same words. Where all the readings are nearly equally likely (fresh notes, no sign), the two agree.
  4. Formulas already used it. At 10:57 it wrote that a beam of 128 is "at most 7 bits of Pending": that is log₂ 128.
- **What it buys:**
  - **The listener is small by construction.** Readings held ≤ 2^(17 − Open). There is never anything for a beam to cut, so the doubling check has nothing to fail on.
  - **Every sum becomes exact on every record,** the 56-note records included. The state set is the listener's own, and it is no longer an approximation of it.
- **What it costs, said plainly:** a reading of tiny chance takes as much room as a likely one. That is a claim about the listener: it pays to keep a possibility open, however unlikely. Test songs' Sims cites bits of what is encoded, and on that reading the two measures part only in the tail.
- **The giving-up rule stays test songs', with one addition.** When log₂(readings held) + max Open > 17:
  1. settle the oldest unsettled gap at its likelier value (by chance summed over the readings held), and give up the readings that disagree;
  2. repeat;
  3. if the oldest gap's settling would leave no reading (it cannot, since the likelier value has a reading), or no unsettled gap is left, then the Open bound acts as ruled.

## 3. Forecasts, written before any count of this object (mine; clean unless marked)

- **R1: the marked closure tunes.** On all nine marked tunes, the cuts the doubt-bounded listener settles are exactly the lines of the certified cheapest reading. The long note at each line end makes that cut the likelier value long before the gap is the oldest unsettled.
- **R2: hindsight is lost on the unmarked tunes.** On unmarked A B C A, A B C B and A B C C, the doubt-bounded listener **does not** hear all four lines. It finds at most two of the three inner line ends, 4, 8 and 12.
  - The reason: today's certified finding ("the return itself is what lets the listener hear the lines") needs the cuts at 4 and 8 kept unsettled until the return at note 13. That is 8 or more gaps of doubt, and only about 2 bits are left of 17 once a fresh four-note stretch is open.
  - **If R2 holds, the certified finding is a fact about the cheapest reading of a whole record, not about the listener the page describes.** That is worth knowing before it reaches the writer as a finding about hearing.
- **R3: as test songs' F3.** On marked A B C A, A B C B, A B C C and A B C D, the opening's return gives the largest fall, and A B C D's last line falls by no more than 1 bit.
- **R4: test songs' F1 fails under Shannon Pending.** On a fresh 28-note record with no sign, with Open + Shannon Pending ≤ 17 and the oldest doubt settled first, the states held pass 4,096 at some note.
- **R5: the pair, MARKED "seen in a count before it was written"** (formulas 05:24, as the maintainer ruled). On a fresh seven-note line, w₃₄ ≠ w₄₃. Which is larger is not forecast.

## 4. What I'll build, after the one proposal is agreed and these forecasts are in section 13
- The doubt-bounded listener in the nest-joined instrument. It will hold every state exactly, merged by store and open stretch, and will read Paid, Pending, Open and the fall.
- Both Pending measures as switches, so that R4 and test songs' F1 can be read side by side.
- Nothing counted before then.
