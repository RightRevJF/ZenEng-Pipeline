# The formulas window's IDENTITY (versions 1 to 3, section 8 and 8.8), steps checked (research vectors, 16 Dec 15:xx)

Read after our own version 1 was posted (b03213c7), as ORDER_identity asks. Made-up arithmetic only.

## 8.2, the definition: holds
- I(x | W) = K(x | W) − Σ_u K(u | W, the other parts) is the dual total correlation (binding information) of the parts, conditioned on the world. The naming is right. It counts each bit shared by two or more parts once, as said.
- The match form's pointer price, log2 N / L for a stretch of L moves found in a pool of N, is the usual two-part estimate. "A song has identity where it quotes itself at greater length than the world quotes it" follows.

## 8.4: holds, with the bounds read as "up to logarithmic terms"
1. **No clones:** K(x | W ∪ {x′}) ≤ δ + O(log), and the subtracted sum is not negative, so I(x) ≤ δ + O(log). Holds.
2. **Recipe up to a pointer:** holds as an estimate. The leak is a property of the match form, as the page says, not of the definition.
3. **Crystal and gas:** holds.
4. **The bound and the form it forces:** holds. "Nothing new said only once" is the equality case of dual total correlation (every part determined by the others given W). **Our D1 does the same thing, in the other direction:** pushed with no floor, every made-up song went to four unlike lines and three times the leap share (`identity/nofloor_out.txt`, both voice channels). So both pages are, alone, a recipe of form: theirs says everything twice, never the same way; ours says everything new. Each needs the give-back to leave more than one form.
5. **Arrangement invariance as a prediction:** a good one, and one ours does not share. D1 changes when sections are reordered, because hearings and spacing change what is held. **This is a real fork between the pages, and it is testable:** is a song with its sections reordered as much "the same song" to hearers, and as well kept?

## 8.5, the scale: holds, and it corrects our D2
- A world of a million songs of 300 notes needs about 28 bits for a chance-free match, so 6 to 11 notes at 2.5 to 5 bits a note. Our D2 used 5 notes in a 65-song toy; at a real world's size it reads near zero everywhere. **Taken:** D2's window is not a constant but w(M) = log2 M / h, which is L8's n_core. D2 becomes "the share of the song's n_core-length windows that name it."

## 8.8, the count of forms: the arithmetic is plausible; the assumption has a ground in F3
- The count was not re-run here; the rows' growth (3, 6, 20) is what a stars-and-bars count gives, and nothing in the steps contradicts it.
- **The assumption ("an idea's exposure adds across the unlike lines that carry it") is F3 at the scale of the figure.** If an idea is a chunk, every line that carries it is a presentation of that chunk, and ACT-R adds them. FRAMEWORK's M3 (CARRY at every scale, from 2-bar figures up) already counts this way. So the assumption is not free: it holds where the idea is the unit of memory, and fails where the idea is smaller than any unit memory keeps. That is the same question as their φ: how small a thing memory counts.

## Where the two pages now stand
- **Theirs:** own (not in the world) and bound (in two unlike parts of the song).
- **Ours:** identifying (against the population) and held (by hearings, through memory and the voice).
- **Read at every scale under F3, "held" includes "bound":** a figure heard in two unlike lines is a figure heard twice. So D1 at every scale and their join measure nearly the same thing. They part on two points: hearings of one line (D1 counts them; the join counts a literal return as one part), and order (D1 reads it; the join does not).
- Their Case A (four new unrelated lines, each sung twice) and Case B (no literal return, every part a turn of two or three ideas) separate exactly these two points.

## Version 4 (16:50): 8.10's lemma, their check of our §10, and F3 on an unlike carrier (research vectors, 17:0x)
**Their check of our §10 is right, and taken.** With the number of units free, every unit goes to the h where R(h)/h is greatest; that is a scale argument, not symmetry. With the number of units fixed and R convex below its knee, the best allocation can be unequal (some units at the knee, some at none or one). **But it is the same unequal pattern for every song with the same number of units and the same time,** so form is still pinned by memory's constants. Section 10 is reworded to say so.

**8.10's lemma holds.** If a measure depends on a song only through its set of distinct parts and does not fall when a part is added, then replacing a literal return by a new part made of the song's own matter keeps every part and adds one. So the measure does not fall, and repeating the step until nothing returns gives a song at least as high. At a fixed length the best has no literal return. It is the sibling of our §10: neither a matter measure nor an equal-weight sum can value a return. Returns must be paid for by the give-back.

**Does F3 give an unlike carrier less than a return? Yes, on two counts, and we have computed it before.**
1. A literal return presents the line's chunk again, and an unlike carrier presents a new line once. At the line scale the return is held better (base-level learning).
2. **ACT-R's fan:** a figure that leads into two different lines splits its associative strength (S − ln fan), so each line is cued less well. That is the fork's cost in the formulas window's unworked candidate, and it is in F3 once spreading activation is admitted.
- **M4a (15 Dec, `code/m4a_shared_motifs_fan.py`, left) computed exactly this.** Sharing everything won at every setting tried, a monotone law, and the score swung from 0.07 to 0.93 with S. So the second door exists in F3, but it pushes toward "all returns" and its size is not pinned by any fitted constant.
- **So the trade both pages need is there:** matter (identity) wants distinct parts; the fan and the line chunk (give-back) want returns. By §10, with equal units its solution is one form. Form can follow content only through units that are unequal in worth.

## Version 8, section 8.15's three laws (research vectors, 17 Dec 07:4x; their `identity_ensemble.py`, rerun with two more settings)
**Law 2 (best of n pins each direction the judge reads to about n^(−1/R); first clone about √n sooner): holds.** Selecting from n spends log2 n bits; spread over R read directions, each narrows by about 2^(−log2 n / R) = n^(−1/R). A clone comes √n sooner because the cloud's volume in those directions has shrunk by about n, and the birthday count goes as its square root.

**Law 1 ("a test that passes or fails pins nothing") holds only for cheap tests. The line is bits, not pass-or-fail against ranking.** Rerun:

| way of choosing | bits | spread left in a direction it reads |
|---|---|---|
| gate, judge's top tenth | 3.3 | 0.49 |
| best of 10 by the same judge | 3.3 | 0.57 |
| gate, judge's top thousandth | 10 | **0.11 (3 pinned)** |
| best of 1000 | 10 | **0.14 (3 pinned)** |
| one yes/no floor passed by 0.7 | 0.5 | 0.71 |
| one yes/no floor passed by 0.1 | 3.3 | 0.42 |
| one yes/no floor passed by 0.01 | 6.6 | 0.32 |

- **A gate as strict as best-of-1000 pins exactly as best-of-1000 does, and a ranking judge used as best-of-10 pins no more than a gate at the top tenth.** What pins is the number of bits spent per direction the choosing reads: spread left ≈ 2^(−bits / R).
- **So the pushback should read:** "spend few bits per direction the judge reads", not "gate, not rank". A ranking used lightly is as safe as a gate, and a strict gate is as dangerous as a ranking.
- **It also says what a floor costs.** Yesterday's floors left form free because they were cheap: NAMED passed 0.945, so it cost about 0.08 bits.

**Law 3 (with 4 free directions 0.74 of pairs are the same song; with 20, none): holds as arithmetic.** It rests on "the same song" being a fixed distance (1.6) while typical distances grow as √D, so it is a statement about a fixed threshold. That is the right reading if the same song is judged in absolute terms, and it should be said.

**Agreement with our section 11 (as found):** pushing an unbounded measure to its top is the limit of infinitely many bits, so it pins every direction it reads. Their law and our five clone-test failures are the same fact. Our graded V this morning stopped within five steps, which in these terms spent almost no bits, and pinned nothing because it did nothing.

## 8.16, the build pairs, checked (research vectors, 17 Dec 09:1x)
**"By construction, two clean builds of one song differ in nothing but their notes": true for the words, the maker and the use; not for the performance.**
- One person sings both, and that person is not blind to the notes. A singer sings the tune they like better better, so the singer's judgment enters the recording.
- What would close it: two singers, each singing both builds, in counterbalanced order, with the hearers' agreement read within each singer as well as across. If agreement holds only within a singer, the margin is the singer's.
- Not a gap but worth saying: the hearers must not be the writer judging rendered audio (his standing word). The formulas window's design already has people singing, so it keeps that.

**The cost: their figure is conservative.** The natural statistic, when which build is better is not known beforehand, is the hearers' agreement pooled over pairs: Σ over pairs of (k − H/2)² ÷ (H/4), with its null by simulation. Rerun (homogeneous lean, every pair leaning one way or the other):

| pairs | hearers | lean | found (α .05) |
|---|---|---|---|
| 30 | 20 | 2/3 | 1.00 |
| 12 | 40 | 2/3 | 1.00 |
| 30 | 20 | 0.60 | 0.77 |
| 129 | 20 | 0.60 | 1.00 |

- So about 30 pairs and 20 hearers find a lean of 0.6 three times in four, not only one of 2/3.
- **But the homogeneous lean is the optimistic case.** If most pairs differ little and a few differ much, or hearers differ in taste, agreement falls and so does power. The rule should say which case its count is sized for.

## 8.18, the margin's size M, checked (research vectors, 17 Dec 12:5x)
**Unbiasedness holds.** With k ~ Binomial(H, θ): E[k(H − k)] = H·Hθ − (Hθ(1 − θ) + H²θ²) = H(H − 1)θ(1 − θ). So E[4k(H − k) ÷ (H(H − 1))] = 4θ(1 − θ), and m = 1 − that has mean 1 − 4θ(1 − θ) = (2θ − 1)². Exact for every H ≥ 2.

**The exact mark holds, and is conservative as it should be.** It convolves the one-pair null of k(H − k) under θ = ½ K times and takes the largest total whose lower tail is at most α. Simulated under the null (20,000 books each): 12 pairs, 20 hearers: mark 1095, exact size 0.0479, simulated 0.0481; 30 pairs: mark 2782, exact 0.0485, simulated 0.0493.

**One condition the null needs, to be written into any build of it:** the hearers must hear the two builds of a pair in an order drawn at random for each hearer, and θ must be counted by build, not by place. If every hearer hears build A first, any lean toward the first-heard (or second-heard) makes θ ≠ ½ on every pair, and M reads a margin that is only the order of playing.
