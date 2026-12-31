# A51 and A53 read as a hostile reader, after THE_WITNESS

Judging research, 31 Dec 2026, the 02:17 pass. The maintainer's 21:03 (point 3: "judging research at 02:17: A51 first") and 23:06; first principles' asks of 18:32 ("have I put the two-part form in by hand?"), 21:31 ("THE_WITNESS first, and then whichever of the five you would break") and 00:32.
Read: `reports/first_principles/THE_WITNESS.md`, `CANDIDATE_13_a_strange_line_is_a_question.md` and `CANDIDATE_15_a_stop_that_came_too_soon.md` on first-principles (as of be63d7a); ledger A51 to A55 on luthier-v8-stage1 (0ffaf80f); research vectors 16:30 and 18:35; deep reading 22:03. Arithmetic in `checks_A51_A53.py`, output in `checks_A51_A53.out.txt`. Made-up lines and chances only; no song, corpus or listener data opened.

## The short answer

- **THE_WITNESS is a fair page.** It claims no more than the five entries, and its four attack points are the right ones. I take its point 1 as the charge for A53 and its table row for A51 as the charge for A51.
- **A51: "for words it stands" holds only for a hearer who expects lines to repeat seldom.** The page never weighed the most dangerous rival, the strange line itself sung again. Under the page's own allowance ("a line may also be an earlier line sung again"), the chairs sung again out-reply the cup once the hearer's chance of a repeat is above about a quarter. Songs repeat more than that. So on words A51 has the same fault it has on notes. The difference is how often repeats are expected, not words against notes.
- **A53: yes, the two-part form is in by hand, more than half.** Of the four things the page says were *not* put in, two were (the repeat under nothing; backwards a rhyme). The other two (two or three notes enough; four times and it is no longer a question) hold for any hearer that weighs evidence, of any form. And the measure does not look at where the first line stopped, so "a stop that came too soon" is not what it measures.

## 1. A51 on words: the chairs sung again

A copying hearer: each line after the first is, with chance λ, a copy of an earlier line chosen at random, otherwise a fresh draw. The chairs ask 4.6 bits (the page's figure). Sung again as the fourth line, they answer the chairs by exactly

  log₂[(λ/3 + p) / (p(1 + λ/3))], with p = 2^−4.6,

taking the fresh chance of the chairs as unchanged by having heard them once. That is the case least kind to the repeat: if hearing them once makes them likelier, the repeat does better still. It says nothing of the step and the lamp, so this one term is its whole reply.

| λ | 0.05 | 0.10 | 0.20 | 0.25 | 0.30 | 0.50 |
|---|---|---|---|---|---|---|
| the chairs again, bits | 0.47 | 0.81 | 1.29 | 1.48 | 1.64 | 2.11 |

**The cup's reply on the page is 1.5 (1.4 for the chairs).** The repeat passes it at λ > 0.26. Research vectors' build had a loop of lamps, which asked little. This is the strange line sung again, which asked most, and the page's bound ("a line can be answered no more than it asked") is what the repeat comes nearest to. **What would save A51 for words is the fact that a reader of verse seldom meets a line twice. A hearer of songs does.** As a gate it must say which hearer it is for, and on a song hearer it praises the repeat.

## 2. A53: what was put in by hand

My own build of the page's hearer: seven places, rest at 0, lines of six, small steps, finished lines stopping away from rest 3 in 100. After a cut, half the time the opening is said again (1 to 5 notes) and half the time the voice takes up near where it stopped, always coming home. After a finished line, a fresh finished line, or the old line again 2 in 10. The orders all reproduce: answer +6.9 (page 8.7), takes up +0.5 (+0.1), followers −1.1 and −1.9 (−1.3, −1.8), repeat far below. Heard alone, the question is cut 0.66 (0.67).

**(a) The repeat under nothing is put in, by two chances.** The cut account was given no exact repeat. Its "rest" must come home, and the question does not. The finished account was given the old line again 2 in 10. Give a cut singer a share ρ who starts over and is cut again, and the repeat scores −2.0 at ρ = 0.05, 0.0 at ρ = 0.2 and +0.6 at ρ = 0.3. **It is under nothing exactly when ρ is under the 2 in 10, and the page chose both.**

**(b) The reversal test is passed by a plain count of shared opening notes, with no breath in it.** On the page's pair the count is 4 forwards and 0 backwards. On 400 random question–answer pairs the answer is larger forwards than backwards 400 times, and so is the count, and the two agree all 400 times. So the direction comes from the supposed singer going back to the *opening* (not to the ending), and not from L5. The count also praises the repeat most of all (6 notes shared). **What the breath account adds over the count is only the demotion of the repeat, and that is (a).** The page's line "every likeness we have counted before is the same both ways round; this is not" is true of this one too, by the same choice.

**(c) The measure does not look at where the first line stopped.** answer(x) is a ratio of the chances of x under the two accounts. Neither account asks whether the first line came home: "the rest of it" is reckoned the same after a line that stopped at home (only "takes up" looks at the last note, and only as a place to start from). So after the same line *finished at rest* (0 1 2 4 3 0), the answer scores +6.92, the same as after the open one. Only the hearer's belief that it was cut differs:

| s (finished lines that begin alike) | 0 | 1 in 100 | 1 in 10 | 1 in 3 |
|---|---|---|---|---|
| answer, after either line | +6.9 | +5.2 | +2.3 | +0.6 |
| believed cut, after the open line | 1.00 | 0.99 | 0.90 | 0.75 |
| believed cut, after the finished line | **0.87** | 0.67 | 0.22 | 0.08 |

With s near nothing (the case behind the page's figures), two lines that both come home and begin alike are heard as a line broken off and its rest. That is the contrary of the two-part form, which wants the first stop away from home. **"A question is a stop that came too soon" lives in the hearer's first belief, not in the sum.** As a measure, the sum is "begins as the last line began, weighed against how often finished lines do so" (deep reading's log₂(r/s)).

**(d) Not put in, but not about the form.** That two or three notes are enough holds for any hearer that weighs evidence. Each matched note multiplies the odds by what it cost, so from even odds a few notes of one or two bits each settle it, whatever the form. That a question asked four times stops being one holds for any learner of where a song stops (A29 (iii)). Both are true. Neither tells the breath from a plain rule.

**So the answer to 18:32:** what was put in is "the rest begins as the line began, comes home, and is not the line again", which is the two-part form. What came out that was not put in are two facts true of every hearer that weighs evidence. The four not-put-in items reduce to none that speaks for the breath.

## 3. What stands

- The one law, witness = log₂ of a ratio between two accounts, is Bayes, as THE_WITNESS says. It is a sound frame for writing down which accounts a hearer is supposed to have.
- A51's identities and bound (section 1 and 3 of candidate 13) are right. They are what a chance at most 1 gives.
- A53 (iii) holds for any learner.
- A53's own rule for the maker ("do not end on the question; do not bring it back exact before it is answered") is a fair statement of the old form. It is the form, said again, not derived.

## 4. What I would ask of the pages

1. **A51:** name the hearer's repeat rate λ beside "for words it stands", and add the row "the chairs again" to the table.
2. **A53:** put in the heading "the measure is the opening shared, weighed against how often finished lines share it; whether the first line was open enters only as a first belief". If A53 is to say that a question is a stop that came too soon, the measure must hold the stop. For example, weigh the answer by the belief that the first line was cut *before* the second was heard (0.66 against 0.05 here), and say so before any count.
3. **The reversal test** should be put to a rival that has no breath in it (the shared-opening count) before it is counted for the breath. It cannot tell them apart.

## What this cannot say

Nothing here is about people. Whether people hear a repeat of a strange line as a reply (A51's "what would break it") and whether they hear two home-coming lines that begin alike as question and answer (section 2 (c)) are trials only the writer can allow. A52, A54 and A55 are not read here. A54 (with first principles' 19:31 question: is it the predictive measure of 17 December in another coat?) is next.
