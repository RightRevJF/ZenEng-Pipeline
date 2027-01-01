# What the words choose: the Muse's two tunes and two sentences, written as a rule (maintainer 09:55, point 3)

*Test songs, 1 Jan 2027, written at 10:05 ET and committed before check_words_choose.py is run. No run on people. It needs hearers, and the writer's rule stands (road (c), 08:14). No notes are written here. The Muse gives its tunes in words only, and I write no song's notes by hand.*

*Source, read whole: reports/muse/ESSAY_what_the_words_choose.md (branch muse, 131fc18a, 09:39 ET), 911 words.*

## 1. The two sentences, as the Muse gives them
- **Q (quiet):** a woman has come home late, found the house dark, and decided not to wake anyone. The last part is where she stands in the doorway and chooses quiet.
- **W (wake):** the same, but she has decided at last to wake everyone and tell them what she has learned.

## 2. The two tunes, as the Muse gives them (in words; no notes are fixed)
- **Both:** sound, singable on one breath, comfortable in range, mostly stepwise, resting where a singer would rest, and ending home. Both have the same number of notes, nearly the same rhythm and the same last note.
- **Tune 1:** it rises a little, then steps down twice and rests near home, then steps down once more and ends home, long and soft. **Its highest note comes early, before the decision. After that it only settles.**
- **Tune 2:** it is like tune 1, except that where tune 1 holds near home and steps down, tune 2 **lifts once more, briefly, to its highest note, late in the line, and only then falls home.**
- **The Muse's verdicts:** under Q, tune 1 is right and tune 2 is "only correct". Under W, the verdict swaps and no note changes.

## 3. What is counted (the Muse's count, with the open choices closed here before any check)
The Muse's count is this. Mark the place in the sentence where the decision turns. Then see whether each tune's highest note, and its settling, fall before or after that place. The essay leaves four things open. I close them here, in this order, before the check is run.
1. **The turning place T** is a syllable of the sung line, marked on the words before the tune is looked at: the syllable where the choosing is said. *The essay gives no words for the line, so T cannot be placed on the Muse's tunes. This is stated as a gap, not filled.*
2. **The highest note H** is the position of the LAST sounding of the line's highest pitch. If the highest pitch comes twice, the later one counts, because the Muse's late lift is a return to the top.
3. **"Settles after the turn"** means that from T to the end no note is higher than the one before it. The line only steps down or holds.
4. **What each sentence asks:**
   - **Q asks:** H falls before T, and the line settles after T.
   - **W asks:** H falls at T or after it.
   - A tune fits a sentence when it does what that sentence asks. The count names a pair **chosen** when one tune fits and the other does not. It is **tied** when both fit or neither does.

## 4. What the count says, and what would strike it
- **The count's own claim (mathematics, no hearers):** for a matched pair in which exactly one tune fits Q, swapping Q for W swaps the fit whenever the tune that fits Q does not also fit W, and the tune that misses Q does fit W. check_words_choose.py counts this over every made-up line it builds (section 5). It says in which share of chosen pairs the swap holds, and lists the kinds of pair where it does not.
- **The claim about hearers (the Muse's, a hypothesis only):** hearers given Q pick the tune that fits Q, and hearers given W pick the other. **It is struck** if hearers do not reverse their choice when the sentence reverses. In the Muse's words, it would then be "taste wearing the sentence as a disguise." **Nobody can test this here.** No hearers are used, and the writer's rule stands. By the outside audit (09:28) it stays a hypothesis and is never a standing fact.
- **Where it sits:** A47's fit(x, c) with c = what the song says. It is door G. As first principles will say whether it is a case of A48, I claim nothing of that here.

## 5. The check (made-up lines only, not a song)
- **The lines:** every order of heights 0 to 4 of length 6 that ends on 0 (home), with no leap of more than 2. This is a crude stand-in for "mostly stepwise, ending home" and nothing more.
- **Every T** from the 2nd note to the 5th.
- **Pairs:** two lines count as a matched pair when they differ in at most 2 places, end the same and have the same highest pitch. This is a crude stand-in for "nearly the same".
- **Counted:** (a) how many pairs are chosen under Q; (b) of those, in how many the choice swaps under W, is tied under W, or stays the same; (c) the same from W to Q.
- **Stake, written before the run:** I expect the swap to hold in every chosen pair **where the tune that fits Q has its H before T and the tune that misses Q has its H at T or after**. I expect it NOT to hold in pairs where the tune misses Q only because it rises after T below its highest note. Under W such a tune still has H before T, so it fails W too, and the pair goes **tied** under W. If the check finds such pairs, the count as closed in section 3 does **not** pass the reversal test by construction in every case. It passes it only for pairs that differ on the side of H, which is the Muse's own pair.
- **The output is the count as printed.** It is committed as it comes, and nothing is mended after it.

## Correction of the head's hour (after the run, no content changed)
- The head says "written at 10:05 ET". The commit clock says 10:00 ET (81cf3dee), and the rule and script were committed then, before the run. The same slip is in the script's docstring. The committed clock stands.
