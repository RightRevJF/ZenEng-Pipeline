# IDEA: one calculation (least cost and most probable are the same sum)

Written 26 Dec under ORDER_one_listener, as the reading it gives to formulas. On paper and made-up tunes. It touches no gated file and changes no constant. Check: `one_calculation.py`.

## 1. The sources, and how much of each I read
Everything was read through the fetch tool's account of each text, part by part, not from the raw pages. Where the tool restated a garbled formula, it said so.

- **Grünwald, "A tutorial introduction to the minimum description length principle" (2004, arXiv math/0406077; 80 pages).** Read: chapter 1 as far as section 1.5, point 3; then sections 2.2 to 2.11, in three parts. **Not seen:** the end of 1.5, 1.6 to 1.8, and 2.1.
- **MacKay, *Information Theory, Inference, and Learning Algorithms*, chapter 28, "Model comparison and Occam's razor" (2003; the Princeton course copy).** The whole chapter. No other chapter.
- **Bialek, Nemenman and Tishby, "Predictability, complexity and learning" (2001, arXiv physics/0007070; 53 pages).** Six consecutive parts, covering the paper from its abstract to its references. Each part's account ends at a truncation mark, so some passages were not seen: the worked test case of section 4.1 and the end of the examples in 4.4.
- **Tishby, Pereira and Bialek, "The information bottleneck method" (2000, arXiv physics/0004057; 16 pages).** The whole paper, without its figures.
- **Not read:** Rissanen's own papers. What is said of them here is Grünwald's and Bialek's account.

## 2. The idea in three plain sentences
1. A price in bits and a chance are one thing written two ways, so the cut that costs least to describe is the cut that is most probable, and a sign that a line has ended is one more price added at that place.
2. A listener who has not yet settled where the cuts fall pays, note by note, less than the cheapest settled cut would cost, and the difference is exactly how unsure it still is, in bits.
3. What a listener has learned from a song is what it paid above what the song would cost on a second hearing, and it can never keep more that foretells than it keeps at all.

## 3. The mathematical object
A listener is a chance P over a tune x together with a reading h of it (its cuts, its units, its alphabet). Write cost(x, h) = −log₂ P(x, h) = L(h) + L(x | h).

- **(a) Price and chance.** Any prices that can be told apart obey Σ 2^(−L) ≤ 1, so L = −log₂ of a chance, and back (Grünwald 2.2; MacKay 28.15).
- **(b) Least cost is most probable.** cost(x, h) = −log₂ P(h | x) + a term that does not depend on h (MacKay 28.16, 28.17). So argmin cost = argmax chance. A sign with chances p_end and p_in is one more factor in P, so one more added price.
- **(c) The unsettled listener.** L̄(x) = −log₂ Σ_h P(x, h) = Σ_t −log₂ P(x_t | x before t): the sum of what is paid note by note is the cost under all readings at once (Grünwald 2.6.4; MacKay 28.18).
- **(d) The gap.** For every h, cost(x, h) = L̄(x) − log₂ P(h | x). So:
  - least cost = L̄(x) + (−log₂ of the best reading's chance);
  - cost averaged over the readings' chances = L̄(x) + **H(h | x)**.
- **(e) Learned.** Learned = L̄(x) − L(x | the listener's state at the end). Over a source, the cost of the next note above its final rate, summed, is the part of the entropy that grows slower than the song, S₁(N), and S₁(N) = I(past; future) (Bialek and others, equations 6, 9, 12 to 14).
- **(f) The limit.** The state s is made from the past alone. So I(s; future) ≤ I(s; past) ≤ C, and I(s; future) ≤ I(past; future). What is kept and foretells nothing is I(s; past) − I(s; future) = I(s; past | future) ≥ 0. The best state at a given C minimises I(s; past) − β·I(s; future), and the loss is not chosen: it comes out as the extra bits paid later for having kept only s (Tishby and others, equations 15, 16, 28).

## 4. One made-up example, worked by hand
The tune is 0 1 0 1, from four pitch classes. A unit met before costs log₂((N+1)/count), with N the units so far. A new unit costs log₂(N+1), then 2 bits a note, then 1 bit a note for "goes on" or "ends".

| Cut | Worked | Bits |
|---|---|---|
| 0 1 \| 0 1 | new: 0 + 4 + 2 = 6; met before: log₂(2/1) = 1 | **7.000** |
| 0 \| 1 \| 0 \| 1 | 3; then 1 + 2 + 1 = 4; then log₂ 3 = 1.585; then log₂ 4 = 2 | 10.585 |
| 0 1 0 1 | new: 0 + 8 + 4 | 12.000 |

The script counts all eight cuts:
- **All cuts at once:** 6.784 bits.
- **The best cut:** 7.000 = 6.784 + 0.216, and 0.216 = −log₂ 0.861, its chance.
- **Averaged:** 7.655 = 6.784 + 0.871, and 0.871 bits is H(cut | heard).
- **Note by note:** 2.000, 2.415, 1.312, 0.858, then 0.199 for being told the tune has ended. They sum to 6.784.
- **The second note by hand:** the chance of 0 1 so far is 1/64 (0 closed, 1 open and new) + 1/32 (0 1 open) = 3/64. Over the 1/4 already paid, that is 3/16, or 2.415 bits.

**A sign added.** The tune 0 1 2 0 1 2 3 3, with a long note given the chance 3/4 at a unit's end and 1/4 inside one:

| Long notes | All cuts (bits) | H(cut \| heard) | Chance of a cut after notes 3 and 6 |
|---|---|---|---|
| none marked | 15.807 | 1.917 | 0.96, 0.96 |
| at 3, 6, 8 (where the units end) | 20.143 | 1.153 | 1.00, 1.00 |
| at 2, 5, 8 (inside the units) | 25.160 | 3.582 | 0.78, 0.58 |

Where the sign and the returns agree, the lengths cost 4.3 bits and the listener is surer. Where they part, the lengths cost 9.4 bits and it is less sure.

**Two alphabets held together.** If one prices a tune at 40 bits and the other at 31, a listener holding both at even chances pays 31.997. It is never more than the cheaper plus 1.

## 5. Why it must be so
- (a) is counting: prices that can be told apart cannot all be short.
- (b), (c) and (d) are the rule for chances of two things together, written in bits. They hold for any listener that prices what it hears, and for music not yet written.
- (f) holds because the state is made from the past alone, so it cannot know more of what comes than the past does, nor more than it holds.

## 6. What it says that our present equations cannot say
- **Two finders of line ends are one sum.** Research vectors add signs and I take the least cost. By (b) these agree when they sum over the same cuts at the same prices. Where they parted, one left a term out (mine has no sign term, theirs had no cost term), or they did not allow the same cuts (mine are told).
- **The uncertain end is a term of the ledger.** By (d), H(cut | heard) is the difference between the ledger at a settled cut and the ledger unsettled. It is not a second account.
- **Being told an end is not free.** It costs −log₂ of the chance the listener gave it (0.199 bits above). My listener is told its line ends and charges nothing.
- **Two alphabets need not be two listeners.** One listener can hold both, and the chance it gives each is a reading of its state.
- **Learned is one listener's number.** For one song it depends on the listener. A figure free of the listener exists only over a source, and only its growth with length is free of how the notes are written down (Bialek and others, 5.3). So sameness between windows can be claimed only as one listener read twice, not as two listeners ranking songs alike.
- **Rote has a definition:** what is held about the past that tells nothing of what comes.
- **The room is not the limit.** Four kinds a size is one way of spending C.
- **What the sources warn, for the instrument:**
  - the forms that hold for long data, such as half a log of the length for each thing learned, do not hold at a song's length (Grünwald 2.10.2; Bialek and others, section 6), so only exact note-by-note sums may be used;
  - a reading chosen with the whole song in view is not a listener (Grünwald, example 2.18), so every quantity must be read from the state at its own time;
  - a chance of nothing costs without end (example 2.19);
  - the price of a new thing is a stated choice, not a derived one (Grünwald 1.4).
