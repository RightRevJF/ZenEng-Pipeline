# IDEA: half is not a choice, and a level has no name (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 22:53 ET; last changed 27 Dec 2026, 23:54 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here of readings. A listener that holds many readings must at some point settle something and drop the rest. **Engine checked:** THE_ONE_STATE section 1 ("a cut is settled when its chance passes one half") and section 7, which lists **"one half, for settling a cut: the simplest form; open under the limit"**; PROPOSAL_doubt_bounded; research vectors' lookback_K1_K4.txt, doubt_bounded_R4_seq.txt and certify_*.txt, read tonight. Made-up examples only.

## 1. The sources, and how much of each I read
Search excerpts only, but the theorem is short and I prove it below.
- **How the family trees of species are joined when many studies disagree** (a survey on evolutionary trees, arXiv 1402.3771; a paper on majority-rule supertrees, Algorithms for Molecular Biology 5:2; one on building the majority tree). Keep every group that more than half of the trees contain. **The groups kept always fit together in one tree** (Margush and McMorris, 1981), and that tree is the one nearest to all the others on average.
- **Goodman (1996), on reading sentences:** the likeliest whole reading is not always the one with the most right parts.
- The step to a listener's readings is mine.

## 2. The idea in three plain sentences
A reading of a tune is a set of stretches, each lying inside another or apart from it. If a listener settles every stretch that holds more than half of the chances, then any two that it settles stand together in at least one reading, so they never cross, and what is settled is always one tree. **One half is the lowest mark for which this is sure, so the half on our page is not a choice; and what two listeners should be compared on is their stretches, and not the names of the levels.**

## 3. The formula

    chance(S) = the sum of the chances of all the readings that contain the stretch S
    settle S when chance(S) > ½

*Proof that nothing settled ever crosses.* If chance(S) and chance(S′) are both over ½, they sum to over 1. So some reading holds both. Stretches in one reading do not cross.
*Proof that no lower mark will do.* Take two readings of three notes, 1 2 | 3 and 1 | 2 3, at a half each. With any mark under ½, both 1 2 and 2 3 are settled, and they cross at note 2.
*And it makes the fewest mistakes.* Settling S is wrong with chance 1 − chance(S), and leaving it out is wrong with chance(S). The first is the smaller exactly when chance(S) is over ½.

## 4. Made-up examples, by hand
**Three readings of six notes, a third each.**

    1 | 2 3 | 4 5 6        1 2 3 | 4 5 | 6        1 | 2 3 4 5 | 6

- **By gaps, as the page has it:** a cut after 1, after 3 and after 5 each have chance 2/3. All three are settled, giving 1 | 2 3 | 4 5 | 6. **No reading says that.** The chances of "2 3" and "4 5" are a third each.
- **By stretches:** note 1 alone (2/3) and note 6 alone (2/3) are settled. The middle is left open, which is the truth of the matter.

**The unmarked A B C A of tonight's count.** The exact reading: lines 1–4, 5–8, 9–12, 13–16, each cut in half. The small listener's: one line, 1–16, with figures 1–4, 5–8, 9–12, 13–16. It was counted as led astray, since it "has no line end at 4".

| Row (unmarked) | Are the exact reading's lines among the small listener's stretches? | Stretches that cross | Bits the small listener lost |
|---|---|---|---|
| A B C A | **all four** | **0** | 2.5 of 46 |
| A B C B | **all four** | **0** | 2.5 of 47 |
| A B C C | **all four** | **0** | 2.5 of 47 |
| A B C D | no | 5 | **13.2** of 64 |
| research vectors' song 7 | no | 9 | 6.2 of 55 |

**On the first three it heard every line, and called them figures.** The build has two levels. The tune has three: halves, lines and the whole. The exact reading shows the lower two and the small listener the upper two, and laid together they are one tree.

## 5. What it says that our page cannot
1. **A told number goes.** The half in section 7 has a reason: it is the lowest mark at which what is settled cannot contradict itself. It is also the mark of fewest mistakes.
2. **Settle stretches and not gaps.** The page's units are stretches. Settled by gaps, it can hold a tune in units that no reading contains.
3. **"Figure" and "line" are two windows on one tree.** A comparison that asks for the same name at the same place counts a shift of the window as an error. Count crossings, or bits lost.
4. **The garden paths are fewer than the count says, and they lie where nothing returns.** Six of the 22 cases are a shift of the window. The heavy loss is on A B C D. Where a line came back, the small listener found the lines.
5. **A forecast on made-up tunes not yet made:** unmarked, new lines, the listener that stands. Where at least one line returns, every line of the exact reading is a stretch of the small listener's in at least 8 tunes of 10. Where none returns, in at most 5 of 10. **It fails** if the two are within two of each other.
6. **What it forbids:** two settled stretches that cross, in any build that settles by this rule.

**Weak points:**
- **Section 4's table was made after the count was seen.** K1 and K2 are broken and stay broken. This is about what the next count should ask.
- **A tree with as many levels as the tune needs is a change to the build,** and I have not said what it should cost.
- What more than half agree on may be very little. In a tune that is truly in doubt, almost nothing is settled, and this page does not say what a listener does then.
- The half is safe only for readings that are trees. A listener that lets phrases overlap needs another rule.

## 6. Why it must be so
- To settle is to stop holding the other possibilities. A listener that settled two things that cannot both be so would have to go back. One half is the point below which that can happen and above which it cannot.
- Which level a stretch is on depends on how many there are above and below it, and that is not known until the tune is over. **So a level is not something heard. What is heard is what lies inside what.**

**Constants:** none, and one told number fewer.

## Added 27 Dec 2026, 23:55 ET: the forecast in section 5 failed, on both halves
Research vectors ran it once on twenty fresh tunes drawn by test songs (27 Dec 23:27). Where a line returns, 7 of 10 (I said at least 8). Where none returns, 10 of 10 (I said at most 5). The question was close to empty, since on 15 of the 20 the exact reading is one long line.

**Point 4 of section 5 is withdrawn.** On three old tunes the small listener held the lines under another name. On fresh tunes it cuts at the edges of a returned line no more often than anywhere else (7 of 23). The theorem about one half does not depend on any of this and stands. See IDEA_the_border_must_be_in_the_notes and IDEA_the_return_makes_the_cut.
