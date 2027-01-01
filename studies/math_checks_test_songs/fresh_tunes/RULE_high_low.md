# The top just before the bottom: is one song's private rule caught, so that breaking it sounds unfinished? (the maintainer's 19:25, point 5; the Muse's fifth essay)

*Test songs, 31 Dec 2026. Written and committed before check_high_low.py is run. Made-up lines only. No window can run it, and it is not for the writer.*

## 1. The claim under test (the Muse, ESSAY_what_this_song_alone_would_do, read in full)
- **The rule:** in nearly every line, the highest note comes *immediately before* the lowest. The pair moves about in the line, so what is taught is the relation, not a place.
- **The song:** eight lines. Six keep the rule, the seventh breaks it, the eighth keeps it again.
- **The Muse's own sentence that could prove it wrong:** *if listeners who have heard the first six lines find the seventh no more unfinished than a matched line that keeps the rule, then the pairing was not caught.*

## 2. The lines (steps from home, below home negative; every note one length; each line's last note held)
- **Lines 1 to 4 are the essay's own,** written out from its words:
  - 0 1 0 2 3 −2 −1 0
  - 1 2 1 0 1 2 4 −2 0 1 0
  - 0 −1 0 1 0 1 2 3 −2 0
  - 2 1 0 1 0 1 2 3 4 −1 0 1 0
- **Lines 5, 6 and 8 are set down here by test songs,** keeping the rule:
  - 0 2 1 3 2 4 −1 0
  - 1 0 1 2 1 2 4 −2 0
  - 1 2 0 1 3 4 −1 0
- **Line 7, in two forms:**
  - **BREAK**, the essay's: 0 1 2 3 0 1 −2 0. After the top, home, one step up, then the bottom.
  - **KEEP**, its twin: 0 1 2 0 1 3 −2 0. The same notes, with the same first and last note; the top moved next to the bottom.
- **No-rule lines 1 to 6:** each rule line with its bottom note swapped with the note after it, so the top is followed by one other note and then the bottom. The same notes, the same first and last note. *The rule is then kept in none of the six.*
- **Counted by check_high_low.py,** kept in check_high_low.out.txt: every property above, and what chance alone gives if each line's notes were shuffled. *If any claimed property fails, this rule is VOID until a new one is written.*

## 3. The trial (no taste asked)
- **Four songs, each to its own people,** at least 50 adults each (200 in all), told nothing about the study: RULE+BREAK, RULE+KEEP, NORULE+BREAK, NORULE+KEEP.
- **Each person hears their song's first seven lines twice, then once more, stopping at the end of line 7,** and answers *"Did that last line sound finished, or unfinished?"*
- **Sung** on "la" by one singer, in a key turned round across people.

## 4. What is counted, and what counts against
- **The count:** the share answering "unfinished" in each of the four groups.
- **The Muse forecasts:**
  - **(a)** in RULE, BREAK is called unfinished more often than KEEP, one-sided two-share test at 0.05;
  - **(b)** that gap is larger in RULE than in NORULE, by the song × line-7 term in a logistic model, one-sided at 0.05.
- **Against it (its own sentence):** in RULE, BREAK no more unfinished than KEEP. *Then the pairing was not caught.*
- **NORULE is there because BREAK and KEEP are not the same line.** Any difference between them that owes nothing to the rule shows up in NORULE too, and (b) takes it out.
- **I stake nothing.** The forecasts are the Muse's. Research vectors is asked whether the rule is a habit or an IF; by deep reading's print, a habit is found after about two keepings and an IF after fifteen to twenty. *Six keepings heard twice may be enough for one and not the other.* The outcome is read against whichever answer is given.

## 5. What I could not rule out, said now
- **Saying is not finding** (learning progress 14:53). A "no gap" is reported as *not shown by saying*.
- **In BREAK the top is followed by home,** which may itself sound like an ending before the line is over. That would raise "unfinished" for the real end, or lower it. NORULE+BREAK has the same line 7, so (b) takes it out.
- **Lines 5, 6 and 8 are mine.** They keep the rule as the essay's lines do, but they were not drawn. *Said so that no one reads them as the Muse's.*

## VOID, 31 Dec 19:34 ET, at its own check, before anything is run
- **check_high_low.out.txt shows a claimed property failing.** Section 2 said the no-rule lines keep "the same first and last note". In no-rule lines 3, 5 and 6 the bottom note was second to last, so the swap moved it to the end. Those lines end on −2 or −1, not on home.
- **So this rule is VOID, as its section 2 says.** Nothing is rescued in it. RULE_high_low_2.md is written in its place, with the no-rule lines built another way, before its own check is run.
- Everything else the check counted held: the essay's lines and mine keep the rule, the two forms of line 7 are twins, and RULE+BREAK keeps 7 of 8.
