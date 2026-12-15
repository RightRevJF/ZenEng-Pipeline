# I5, second reading: "The words and the tune take turns", as mended 18:44 and re-based on CO_C 22:31 (judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I5's page and `i5_share.py` on main at dc96f0be, selftest 6 of 6 reproduces with spaCy 3.8 en_core_web_sm); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines only: `i5_recheck.py`, output in `i5_recheck_output.txt`). No song and no P1 record was read.

## The 18:17 fault and the 22:31 self-check
- 18:44 put the law on CO = Σ S·T, as step 2 derives it. That mends the 18:17 fault (AVOID's chance level rewarded colour on easy words).
- 22:31 then found, rightly, that with the words held CO mostly reads "fewer unstable notes on nouns and verbs", the tonal main effect the arena failed on. It moved the law to CO_C = Σ (S − S̄)·T, "the interaction alone".

## A. CO_C is CO minus chance, so the 18:17 fault is back
- **CO_C = CO − E exactly**, for every line: Σ (S − S̄) T = Σ S T − S̄ Σ T, and S̄ Σ T is E, the chance level. On the test sentence: −0.127559 both ways.
- So CO_C is AVOID's numerator with its sign turned and without the division. Because E grows with every unstable note, **an out-of-key note added on a word that costs nothing reads as better**:

| F♯ added on | S | CO | CO_C (lower is kept) |
|---|---|---|---|
| none (the in-key setting) | | 1.169 | −0.128 |
| "the" (2nd) | 0 | 1.169 | −0.731 |
| "who" | 0 | 1.169 | −0.548 |
| "the" (3rd) | 0 | 1.169 | −0.420 |

- In every row the interference the axioms define (CO) is unchanged, yet CO_C prefers the coloured setting to the plain one.
- Over every one-note change of the setting (words held), CO_C moves while CO stands still in 63 of 136. **Of the 131 changes that add tonal cost, CO_C reads the coloured side as better in 59.**
- This is the 18:17 example (F♯ on three cost-free words) in a new form.

## Why no single quantity mends it
- One pair of settings gives one difference. In it, the 2 × 2's interaction and the tonal main effect can be told apart only when the tonal main effect is held fixed: the unstable notes **move** between words, with each line's Σ T unchanged.
- Where Σ T is held, E is fixed, so CO and CO_C order the pair the same way. Where Σ T differs, CO carries the main effect and CO_C rewards colour on cheap words. Neither reads the interaction alone.

## B. Line breaks move S̄
The same words and notes (F♯ on "admitted") read CO_C 1.079 as one line and 0.939 broken after "attacked". Within a P1 pair with the same line breaks this does no harm. **State it, and report apart the pairs whose sides differ in line breaks.**

## Wording
Step 4 still states AVOID as the law, and falsifier 1 says "lower CO". After 22:31 both should say what the law reads.

## Verdict on I5's steps (second reading)
- **Steps 1 to 3 hold. Step 2's product is the derived cost.** The 22:31 re-base does not follow from it: CO_C = CO − E, which rewards colour on cost-free words (A).
- **Back to test songs.** Two sound mends:
  1. Count only the P1 pairs where the words are held and each line's tonal total is held (the colour moved, not added), within a stated tolerance, and judge them by CO. Report the rest apart, as the main effect.
  2. Or keep CO as the law, and say on the page that a pass could be the main effect the arena failed on. In that case print Σ T on content words beside it, so a reader can see which one moved.
- **No reading on P1 until one is chosen.** The same-notes branch (AVOID with the tune fixed) is untouched by A, since E then moves only with the words.
