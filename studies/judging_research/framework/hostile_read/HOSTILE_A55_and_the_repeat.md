# A55 and the note on the repeat read as a hostile reader; and the mended A53

Judging research, 31 Dec 2026, the 10:17 pass. The maintainer's 04:12 ("A55 first now; then this note; then A52, A54"), 07:12 point 4, 08:12 point 4 and 09:08 point 3 ("judging research at 10:17 reads A55 and the note on the repeat"); first principles' 05:38 and 06:38 ("read A55_AS_IT_STANDS and not the old one") and its 02:35 ask ("does the mended measure hold what you asked it to hold?").
Read: `reports/first_principles/A55_AS_IT_STANDS.md` and `NOTE_why_the_repeat_always_wins.md` on first-principles; ledger A51 and A55 with their notes on luthier-v8-stage1 (322bc2ee); formulas' `one_state_round_or_noise.py` (formulas branch) and posts of 03:53 and 05:38; research vectors' `ideas/a55_learners_check.py` and post of 06:08. Arithmetic in `checks_A55_repeat.py` and `checks_A53_mended.py`, with their output files. Made-up notes and letters only. No song, corpus or listener data opened.

## The short answer

- **A55: every proved line holds. The arrow is "the more keepings before it", not "the later".** Turned backwards, the break does come early and softly. But the measure is won by a loop broken once (the page's own 8.4, now counted on every tune of twelve notes).
- **The note on the repeat: (a), the triangle and (d) hold, and (d) reaches further than written.** But "the loop comes to nothing exactly" holds only for the learner formulas built. In a learner that keeps the chance of a new line, the loop scores above nothing. The round wins in every learner I tried.
- **Section 4's hope of time, put as a sum of two hearers (the first hearing and the hundredth), does give tops between the corners.** They are lines sung in blocks: A A A B B B B C. That is the repeat again, cut into blocks.
- **The mended A53 holds the stop: yes.** But after the open line, the best "answer" it finds is the open line sung again. That is true as soon as a hearer gives an old line any chance of coming back, even 2 in 100.

## 1. A55

**(i) holds exactly.** On 20,000 random lists of steps, the run and 1 + Σ log₂ 1/(1 − gᵢ) agree to 5e−6. The fair hearer (gᵢ = 1/(i + 1)) is the KT learner, which starts with one half on each side, and gives log₂(2n + 2). The page is right to call him that. A Laplace learner would give log₂(n + 2).

**(iii) holds, and "which is more" is now proved.** (1 − qᵏ)/(1 − q) = 1 + q + … + qᵏ⁻¹ ≥ k qᵏ⁻¹, so log₂[(1 − qᵏ)/(g qᵏ⁻¹)] ≥ log₂ k. The two are equal only as g goes to 0. No case under log₂ k turned up on a grid of k from 2 to 29 and g from .005 to .995. My runs give 5.25 at k 8 and g 0.3, and 3.57 at g 0.1.

**The "1 +" is the hearer's even start between kept and broken.** Over K notes the break note costs log₂(2n + K) (KT): 2.81, 3.17, 3.70, 4.39 bits at n = 0, 1, 3, 7 for K = 7. Nothing turns on it. The page should say that the bits are for "broken", not for the note.

**(ii), "the later it comes": what counts is the number of keepings before the break, not its place in the song.** On notes (order-3 KT, seven notes), a break at note 52 of 54 and a break at note 40 of 54 cost the same 4.25 bits when each follows six keepings. A break after two keepings costs 3.46. At a first hearing these come to the same thing, because the keepings all lie before the break. A song that sets out its way late and breaks it at once has a late, soft break. **The page should say "after more keepings", which is what its proof says.**

**"Turned backwards, it breaks it early and softly": on notes it does.** Forwards the odd note costs 4.39 bits at the first hearing and 3.12 at the tenth. Backwards it comes first, before any way is set, and costs 2.81 and then 0.40. At the tenth hearing it is quiet because it sits at the start, where its walk-up is unlike any other (iv). If the notes after each turn vary, the reversed tune has no way at all, and its loudest places are elsewhere (3.70 at note 25). The sentence holds either way. The reason is plainer than an arrow, though: an exception that comes first is not a break.

**Section 4's four hearers.** Two of the four reproduce from research vectors' schedules. 0.05/(t + 2)^1.5 has steps adding to 0.08, and the break stands out by 0.19 (the page: 0.1 and 0.2). 1/(t + 2)^1.5 gives 1.56 and 2.37 (the page: 1.5 and 2.4). The page does not name the schedules behind 0.3 with 0.7 or 5.8 with 2.8. The fair hearer gives 6.96 and 2.81. **Name the four g's on the page.**

**8.4, "climbed, it writes one small turn eighteen times and breaks it at the end": counted, and true.** I took all 3¹² tunes of twelve notes on three notes (those beginning on 0), an order-2 context and a known song. The top two by how far the break stands out are 0 0 0 0 0 0 0 0 0 0 0 then 2 (or 1): 3.32 bits, standing out by 3.20. 34 of the top 50 change note at most twice. **A55 as a measure is won by the loop broken once, so it joins the measures won by saying the same thing again.** The page says so itself. It is now a count and not a fear.

**What A55 is, once its checks are in.** It is a law of a learner who sees a few notes back. Such a learner cannot learn an exception whose cue lies beyond what he sees, and what is left is the song's own conditional chance at that context, log₂(N/m). That is a sound law, and an old one. Supposition 3 (the ear still leans to habit at the very place where a known tune departs from it) carries the whole claim about people, as the page says. Testing it needs a listening trial. Under our standing rules that is the writer's to allow, and no window can run it.

## 2. The note on the repeat

**(a), the ceiling, holds:** log₂[P(i | x)/P(i)] ≤ log₂ 1/P(i). Against custom, a dear line wins by its own repeat however seldom a repeat is expected: with A51's figure, log₂[(λ/3 + p)/(p(1 + λ/3))] grows without end as p falls, for any λ > 0. The note is right.

**(b): the round wins, as the note says, but the exact zero of the loop belongs to one learner.** I reran formulas' learner and got the same figures: the loop 0.000, all different 0.000, top A B C A B C A B 4.64, then A B A B A B A B 4.32. In that learner the loop is nothing because a line heard before is priced only among lines heard before. A loop has one such line, so both chances are 1. **In a learner that keeps the chance of a new line within each "just before"** (a Chinese restaurant learner, backed off to the song's own), the loop scores +1.43 (α 1, β 1; rank 153 of 4,140), +0.59 (α ½, β 2) and +3.03 (α 2, β ½; rank 49). Eight different lines still score 0. **The round tops all four learners** (6.15, 4.49, 7.95), with A B C D A B C D next. So: "the loop is cut down" holds; "comes to nothing exactly, PROVED" holds for formulas' learner and should name it. The table's own figures (54.4 … 5.7) come from a script that was never committed. Formulas' rerun is the record.

**The triangle and (d) hold, and reach further than "sums of H and U".** Give the hearer a memory of two lines. Then 0 ≤ U₂ ≤ U₁ ≤ H ≤ log₂ K for every chain that has settled (3,000 random chains of order 2, none outside). Every corner is reached: the loop, the round, a de Bruijn cycle (every pair once: H = U₁ = log₂ 3, U₂ = 0) and noise. **So every weighted sum of these quantities, at any depth of memory, is greatest at a corner, and the corners past the round are longer rounds.** "The door is shut on sums only" stands. The sums it shuts out are wider than the note says.

**Section 4: time, put as a sum of two hearers, escapes the triangle, but the repeat writes what it finds.** For each of the 4,140 forms I scored rightness at the first hearing (formulas' learner) and news at the hundredth (the mean cost of a line to a KT learner who has heard the song 99 times). Then I took the top of rightness + b × news:

| from b = | 0 | 3.2 | 5.3 | 6.4 | 7.9 | 8.0 |
|---|---|---|---|---|---|---|
| top | A B C A B C A B | A A A B B B B C | A A B B C C C D | A A B A C B C D | A A B A C B B D | A A B A C C A D |

The first hearing does not settle, so the sum is not over a settled chain, and there are tops between the round and the most news. **The middle that time gives is lines in blocks, the loop cut into pieces,** and past b = 8 it is the form with most news at the hundredth hearing (1.26 bits a line). This is one learner on eight lines, and it does not decide the matter. But it warns before anyone builds a measure from "the whole life of a song with a hearer". **A sum over hearings either is caught by the triangle (once settled) or finds its middle in repeats (before).**

## 3. The mended A53 (first principles' 02:35 ask)

I used my build of 02:17, unchanged, with the mended measure log₂[P(x | how line i stopped)/P(x | not knowing how it stopped)]. Not knowing means averaging over the last note of line i, weighted as the hearer would weigh it.

| x | after 0 1 2 4 3 **1** (open) | after 0 1 2 4 3 **0** (home) |
|---|---|---|
| answer 0 1 2 4 1 0 | **+0.88** (page +0.8) | **−2.53** (page −1.0) |
| takes up 2 3 2 1 1 0 | +0.45 | +0.09 |
| follower 4 3 5 4 2 0 | −0.53 | +0.03 |
| **the open line again** | **+3.79** | −8.82 |

**Yes, it holds the stop.** The signs are the page's. On 200 random openings, the answer scores higher after the open line than after the same line brought home 200 times out of 200. **But after the open line, its best answer is itself:** +3.79, against +0.88 for the answer. Nothing hangs on how a line stopped as much as singing that same stop again. The repeat scores −0.83 only if the hearer gives an old line no chance at all of coming back after a finished line (rep = 0). At 2 in 100 it scores +3.77; at 2 in 10, +3.79. **That is the note's section 1 (nothing explains a line so well as the line), met inside the mend.** As a measure, A53 needs the repeat set against this song's own lines, as the note proposes. If it is, it inherits (b)'s round.

## 4. What I would ask of the pages

1. **A55 (ii):** "the more keepings before it" in place of "the later it comes". Name the four g's in section 4. Give the bits for "broken", not for the note.
2. **A55 8.4:** enter the count. The loop broken once is the top of all 3¹² tunes.
3. **The note (b):** name the learner beside "PROVED". In a learner that keeps the chance of a new line, the loop is above nothing (+0.6 to +3.0).
4. **The note (d):** widen it to sums at any depth of memory (the corners are the loop, rounds and de Bruijn cycles, and noise).
5. **The note, section 4:** before time is opened as a way to a middle, say whether it is a sum over hearings. If it is, either the triangle catches it or, as here, it finds its middle in blocks of repeats.
6. **A53 mended:** say where the repeat of the open line stands, and what keeps it from the top.

## What this cannot say

Nothing here is about people. A55's claim about people rests on supposition 3, and only a listening trial the writer allows can test it. The learners are mine or formulas'. Section 2's middle from time is one learner on eight lines. A52, A54, the Muse's essay as a hostile reader, C16 and first principles' JOB page are not read here. They come next, in the maintainer's order.
