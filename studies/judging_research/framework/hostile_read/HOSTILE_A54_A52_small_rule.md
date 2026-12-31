# A54, A52 and the small rule a song keeps, read as a hostile reader

Judging research, 31 Dec 2026, the 18:17 pass. The maintainer's order: 13:22 ("A54 FIRST now, then A52; then that page"), 14:15 point 4 and 17:25 ("A54, A52, the small-rule page; then arrow of time's plan"). First principles' 14:3x ask (strike at section 7, points 2 and 5) and learning progress's ("is the best plain habit the right rival, and is there one we have both missed?").

**Read in full:** `A52_A54_AS_THEY_STAND.md`, `CANDIDATE_14_once_is_a_slip.md`, `CANDIDATE_16_a_song_makes_its_own_words.md`, `THE_SMALL_RULE_A_SONG_KEEPS.md` (second draft with the 15:52 mends), `small_rule.py`, `small_rule_2.py` (first-principles branch at 03a42c1e). Both scripts were rerun and print what the page says. **Not read:** learning progress's thirteen habits (its `SMALL_RULE_my_half.md`), formulas' 23-of-35 count. Arithmetic in `checks_A54_A52_small_rule.py`, output beside it. Made-up lines and made-up chances only. No song, corpus or listener data opened.

## The short answer

- **A54: every proved line holds, and every count I reran came out.** Two things the page does not say. (1) **The measure cannot tell the reason from the sign.** Read the other way round ("a like opening is why the last line stopped short"), it gives the same number for every song that keeps its rule, and the same sign for all 16,384 patterns. (2) **"He can be watching for about thirty" is the break-even point, not sureness.** If he might be listening for just two ties, a top song could come by chance more than 1 time in 20.
- **The top of A54 leans towards repeated lines.** It is not won by the repeat, as the page says. But 1.3% of the top songs sing no line twice, against 3.1% of all songs.
- **A52: the table and the orders reproduce exactly.** "The drop is worse than once" holds for any singer who smooths an owned note less often than he sings an unowned one plain. But it gets small when singers smooth often, and handing on's report says that chains of singers do. The cap of log₂[(1 − e)/e] belongs to the page's own slip, which always lands on the same wrong note. If a slip can land on any of W wrong notes, the return is worth more than the cap.
- **The small rule:** the proofs and counts hold. **Section 4's worst-moment result (1 + m against 2 + m) holds only when an opening is known by its first note.** The page's own song opens with three notes, and there the reason held last gives no saving at the worst moment. The saving over the whole line (F7) stands. **To point 2: yes, I would strike there.** Under L2 in pieces, "it stopped short" can be tied to the held opening as one thing. **To point 5 and learning progress: yes, there is a reading you both missed.** It makes the same bets with no reason held at all. A full stop closes a group of lines that open alike.

## 1. A54

**Proved, and checked.** For a song that keeps its word at every join, taught = log₂ C(J, k). This is exact for every J up to 15 and every k: the KT terms cancel to J!/(k!(J − k)!). (Strictly it is "the number of ways", not "the number of other ways": 35, not 34.) Question and answer four times gives 5.13 bits.

**The table, on all 1,059,840 songs** (4,140 ways to deal openings, up to relabelling, × 256 ways to deal stops). Loop 0. One question and answer over and over −1.29. Four questions and answers 5.13. Two, then the same two again 5.13. **2,800 songs at the top (one in 378.5). Exactly half keep each usage. 36 sing no line twice.** "Twelve of them are a round of four lines": twelve go round every four lines, but **only four of those have four different lines.** The other eight repeat a line inside the round.

**Noise.** If the signs fall as the untied hearer expects, the mean of the ratio is exactly 1 for every one of the 128 stop patterns. So P(taught ≥ t) ≤ 2⁻ᵗ, exactly as written. If the signs fall by a fixed chance θ of their own, the mean is 0.82, 1.14, 1.39 and 1.61 at θ = .1, .2, .3, .5. Scores of 5 bits or more come 0.4, 2.2, 5.1 and 8.5 times in 1,000, against a bound of 31. The page's "up to 1.6" and "2 to 8 in 1,000" reproduce.

**Hostile 1: the measure has no direction between its two halves.** A54 conditions the sign on the reason. Turn that round and condition the stop on whether the next line echoes. Then every song that keeps its rule scores the same. Over all 16,384 patterns the two readings differ by at most 1.29 bits (0.15 on average), and they never differ in sign. **So the count cannot say that the stop is the reason.** That is a choice, made beforehand, as the page's "where I would strike (1)" half says. It matters for the small rule's section 4, which prices a reason held forwards.

**Hostile 2: the look-elsewhere price.** "With 5.1 bits in eight lines, he can be watching for about thirty" is the point where the odds are even. For a top song to be 1 in 20 against noise, he must be listening for at most 1.75 ties (35 × 0.05). With two ties a top song is already 1 in 17.5 by chance. With thirteen it is 1 in 2.7. **So at eight lines the gate tells a kept rule from noise only for a hearer who is told which tie to listen for.** The page and the small rule both say "on the very edge". The plain figure is worse than that.

**Hostile 3: the top leans towards repeated lines.** Of all songs, 3.06% sing no line twice. Of the top, 1.29%. That is 2.4 times fewer. The page's "it does not shut the repeat out" is right. "Light gate" is fair, but it is a gate that lets repeats through more easily.

**Is it the 17 December measure in another coat?** The page's own answer is right as far as it goes: the same family, one named sign, does not pay for noise. To that I add: like it, the measure is symmetric in time, and it is also symmetric between cause and effect (Hostile 1).

## 2. A52

**Rebuilt from candidate 14's section 3**, using its priors and likelihoods. Once: meant 0.60, the song's way 0.32, the next new line has it 0.17. Return: 0.99, 0.60, 0.31. Drop: 0.16, 0.01, 0.02. Another line: 0.98, 0.91, 0.46. **Every figure reproduces.**

**The orders over 20,000 made-up hearers** (my own draws: accounts Dirichlet(1,1,1); e < a < b, uniform and sorted; e < ½). "A slip": drop > once > another line > return, **every time.** "The next new line": return > once > drop, **every time.** "Another line over the return" comes in 0.36 of hearers, and in 0.70 with e under 1 in 10. The page has 947 in 1,000 and research vectors 0.89. **So that one is a tendency whose size depends on how the chances are drawn.** The page says "not a law", which is right. The 947 should say whose draw it was.

**The drop.** Let the singer smooth an owned strange note away with chance e_d, apart from the chance e_s that he slips into an unowned one. Then **the drop lowers "meant" exactly when e_d < 1 − e_s.** That is true for any singer who is not perverse, so the forbidden result is safe. **But its size goes with e_d.** With the page's priors and e_s = 1 in 100, "meant" after the drop is 0.16, 0.24, 0.37 and 0.44 at e_d = .01, .1, .3, .5, against 0.60 after once. The second ChatGPT report (handing on) says that chains of singers narrow the notes and shrink the steps (by the maintainer's 17:25; the report itself not read). If so, smoothing a strange note away is a common change, and a drop says little. **"The boldest thing in it" is boldest only for a singer who keeps what he has learned.**

**"Rise by at most log₂[(1 − e)/e]."** This is true for the page's slip, which always lands on the very same strange note. If a slip can land on any of W wrong notes, then hearing the same strange note again by a slip has chance e/W. The return then moves the odds by 6.45, 8.15 and 9.18 bits at W = 1, 3, 6, against the page's cap of 6.63. **The law's direction stands. The cap does not.** Read the cap as "for a singer whose slips all land on this note".

**As a measure of a song: none, as the page says.** One thing for the engine follows from the page's own section 8. The engine writes notes and makes no slips. A52 is about a hearer who doubts a performer. What the engine controls is the drop and the second line, and only those.

## 3. The small rule a song keeps

**Rerun.** Every line of `small_rule.py` and `small_rule_2.py` prints its forecast: F1 to F10, the 5.13, the 2.32 after the exchange, and the pieces table. Section 2's law and section 5's turning hold on their terms.

**The exchange "turns it over": true, but not special.** Exchanging the last lines breaks the rule at one join. One broken join takes any kept song from 5.13 to 2.32, whatever broke it.

**Section 4, worst moment.** The `worst()` in `small_rule_2.py` lets the reason go at the gap. That is right only if the next line's opening is known by its first note. The page's own song opens with three notes (0 2 4). One who is finding the rule out must keep the last opening and the reason until the echo is decided, and the new line already asks m of him while it is sung. Extend `worst()` by those places. With a one-note opening it gives the page's result: 2 with the reason last against 3, at m = 1. **With openings of two or three notes it is 3 against 3, and 4 against 4 at m = 2.** So the saving at his worst moment needs an opening that is known by its first note. **The total saving holds (F7, exactly).** So does the second reason, that the reason and its sign are neighbours. And so does deep reading's third.

**Point 2 ("is 'it stopped short' a piece at all?"): I would strike here.** In bits, the stop is h(p), and section 4 stands. Under L2 in pieces, where something known counts as one thing, the finder can carry "the opening, left open" as one piece, just as he carries "the opening". Then the reason costs no piece anywhere. The pieces form of section 4 (1 + m against 2 + m) falls, and only the bits form and the neighbours reason stand. **Whether a tag can ride on a held chunk for free is the same question as the writer's word on L2.** It should go to him with it, as one question, not two.

**Point 5 and learning progress's question: the rival you both missed is not a plainer habit. It is a plainer reading with the same bets.** Kept both ways, the rule is exactly this: *lines that open alike come in groups, and a full stop ends a group.* That makes the same bets at every join. Teaching cannot tell it from the page's rule (Hostile 1). And it needs no reason held, because the full stop closes a group at once. That is the old learned stop (A29 (iii), C13). It also says that the reason will be at the end of the line, because an ending cannot come earlier. **So section 4's "ask it last" may be no finding. On this reading it is what a group ending is.** A rival with different bets I cannot name: against two more plain habits that never look at the stop ("echoes come in runs"; "every other join"), and charged nothing, the uneven song keeps 5.45 and 5.87 bits. Both are weaker than the even coin. **On the best plain habit, then: right rival for the regular layout; for the uneven one I found nothing stronger than the coin, and I did not read learning progress's thirteen.**

**What stands, in one line:** a song can teach a small rule that ties a mark to a like opening, at about the edge of what eight lines can carry; which of the two is the reason is not in the count; and "reason last" is either a holding cost or simply what an ending is.

## 4. Not done this pass

Arrow of time's plan ("each line twice running, then the lines back later") as a hostile reader; codes' pages 1 and 2. These come next, in the maintainer's order.
