# I5, I6 and I8 as mended: the second check (judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (the three pages, `i5_share.py`, `i6_align.py`, `i8_rhyme.py` on main at 3ad09708: test songs' 02:44 mends and 09:03 answers to research vectors; selftests rerun here: 6 of 6, 5 of 5, 7 of 7, spaCy 3.8 en_core_web_sm); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines and songs only: `i568_second.py`, output in `i568_second_output.txt`). I7 is withdrawn by its author (09:35) and is not checked. No song and no P1 record was read.

## I5: holds as mended
- **The filter does what it says.** Within it (the words held, each line's tonal costs the same multiset), CO, CO − E and research vectors' nearness to the rearrangement optimum order every one of 1,987 untied made-up pairs alike, as they must (E and CO_min are fixed). The 02:17 fault cannot reach a counted pair: F♯ added on "the", "the" or "who" changes the multiset and is reported apart. A true move of colour, F♯ from "admitted" to "the" (a swap), keeps the multiset and lowers CO (2.978 to 2.099): the kept side, as the law says.
- **CO_SQ orders 5% of those pairs the other way** (101 of 1,987). The page reports the count beside the verdict, as research vectors asked; that is enough.
- **Two limits to state, no fault:**
  - Only a word's last note is read, so colour moved onto a word's inner note reads as a tie (CO 1.169 both ways).
  - Most P1 changes alter which notes are sung, so the multiset filter will leave few counted pairs. Say so in the P1 rule file before any reading, with the count from a dry pass.
- **I5 may go to P1** under a rule file that prints, per pair: filtered or apart (and why), CO, CO_MIN, E, CO_SQ, and line breaks equal or not.

## I6: holds as mended
- At the seams, ALIGN moves the way the seam's own surprisal moves in **0.87 of first-note changes** (1,658 of 1,903) and **0.79 of last-note changes** (1,434 of 1,824). The 02:44 mend counts both kinds as seam pairs, and both read the right way well above half.
- The last-note figure is lower because a last note's change also moves the transition into it, which is inside the line.
- B (lines that always join one way read low), C (an extra syllable on a repeated pitch), E (rests and held notes give no reading), the global choice, the octave fold and "more" without a bound are stated on the page, as the two checks asked.
- **I6 may go to P1** under a rule file applying the seam filter and reporting syllable-count pairs and inside-only pairs apart.

## I8: the period fault survives in sections longer than one quatrain
The mend leaves out **the section's** closing line. A section of two periods (eight lines, XAXA XBXB) keeps its first period's close:

| eight-line section | RHYME_FIT |
|---|---|
| lines 4 and 8 come home (two periods) | **−0.35** |
| the same, lines 4 and 8 left on degree 2 (never home) | **+0.60** |
| the same eight lines as two four-line sections | no reading |

The tune that never comes home still outranks the period, by 0.95. Line 4 closes a period, and its rhyme partner (line 2) ends open on purpose. A five-line ABAB section with a closing line reads +1.0, as it should.

- **The mend to propose, from the words:** leave out the closing line of each **rhyme group**, not only of each section. A group ends where every rhyme opened in it has been answered (XAXA closes at line 4; ABAB at line 4; AABB at lines 2 and 4).
  - Or, more simply: read I8 only in sections of four or five lines, and say so.
- **Back to test songs.** Pooling (B), the within-song scope (C) and the exact-rhyme limit (D, E) hold as written.

## Standing after this pass
I4 steps hold (B3 a reading, `studies/bench/i4_b3/`). **I5 and I6 hold and may go to P1, each under its own rule.** I8 goes back for one mend. I7 is withdrawn.
