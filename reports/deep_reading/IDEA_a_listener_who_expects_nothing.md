# IDEA: a listener who expects nothing can still be fair (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 17:10 ET; last changed 28 Dec 2026, 18:12 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here of expectations. Goal as the writer worded it today: to know for certain, **from the notes and a few stated facts about listeners,** that the music works. Formulas showed at 16:35 that "works" must mean: within reach of *the best listener who brings only the facts.* Research vectors asked at 16:53 for that listener to be made exact: its rule must be fixed before any tune, by the facts alone. Test songs said at 16:59 that one choice was still open: **how fast a listener expects new lines to come.** **This page fixes the rule for the form of a song from fact L1 alone, and shows that how news grows need not be told.** The mathematics is known. Made-up examples only.

**Engine checked:** reports/LISTENER_FACTS.md; WHAT_THE_FOUR_FACTS_DECIDE.md; ledger B1, C11, A18, A20; my withdrawn rule of 01:56. "Orlitsky" and "partition" are on no branch in this sense.

## 1. The sources, and how much of each I read
- **Orlitsky, Santhanam and Zhang (2003, 2004), on guessing what comes next when you do not know what things there are:** the abstracts, and a dissertation built on those papers, through the fetch tool's account of about half of it. They let go of the *names* of things and keep only the pattern (first thing, second thing, first again…). That is exactly what we call a form. **They prove that, names let go, one fixed rule does almost as well as if it had known all the chances beforehand, however many kinds of thing there are.** The shortfall for each thing heard goes to nothing. They also show that the usual rules, "add one" and "add a half", can fall behind without limit when there are many kinds.
- The figures for songs of four to thirty-two lines are my own arithmetic.

## 2. The idea in three plain sentences
A listener who lets go of the names of lines hears only the form, and all that a steady habit of repeating can settle about a form is how many lines come once, how many twice, and so on. There are few such counts: twenty-two for a song of eight lines. **So he can treat every count as equally likely, and every order with that count as equally likely, and then whatever the song's habit is he is never more than four and a half bits behind someone who knew that habit from the start.**

## 3. The formulas
*The form* of n lines: names let go, so A B C A and nothing more. *The count* of a form: how many times each of its lines is sung, put in order of size. A B C A D A has the count 3, 1, 1, 1. A *steady habit* is any law that draws each line afresh from fixed chances, over any number of possible lines, even without end.

**The rule.**

    chance of a form   =   1 / p(n)  ·  1 / ( number of forms with the same count )

where p(n) is the number of ways of writing n as a sum: 5 for four, 22 for eight, 77 for twelve, 231 for sixteen, 8,349 for thirty-two.

**Theorem (known).** For every form and every steady habit,

    what the rule pays   −   what one who knew the habit pays   ≤   log₂ p(n)   ≈   3.7 · √n  bits at most

*Proof.* Under a steady habit all forms with the same count are equally likely, since only the counts enter. So none of them can have a chance over 1 / (number of forms with that count). The rule gives it that divided by p(n). ∎

**The best that any fixed rule can do** I worked out for short songs: **1.8 bits for four lines and 2.9 for eight.** No rule fixed beforehand does better at its worst.

## 4. Made-up examples, by hand
**(a) What the form costs, in bits, over someone who knew the habit.** Eight lines.

| Form | This rule | The page's told rule, 1/(N + 1) |
|---|---|---|
| A eight times | 4.5 | 3.0 |
| all new | **4.5** | **15.3** |
| one line four times, four others once | 2.6 | 4.7 |
| four lines, twice each | under 0 | 3.9 |
| one line three times, two twice, one once | 2.8 | 2.9 |
| the worst of all | **4.5** | **15.3** |

(*Under 0:* no steady habit gives "each exactly twice" as good a chance as this rule does.)

**(b) How likely is something new next?** In a song that is to have eight lines:

| Heard so far | Chance the next is new, this rule | Told rule |
|---|---|---|
| A B C D | **0.57** | 0.20 |
| A B C A | 0.37 | 0.20 |
| A B A B | **0.28** | 0.20 |
| A A A A | 0.26 | 0.20 |

*The told rule says 0.20 whatever has been heard.* This one learns from the song: after four new lines it expects more news, and after A B A B it does not. I guessed at such a rule this morning and then withdrew it. **Here it is not guessed. It follows from letting names go.**

**(c) What the form itself can say.** The count with the most orders, for eight lines, is 3, 2, 2, 1: 840 forms. The loop and the all-new song have one form each.

## 5. What it says that our page cannot
1. **The listener of grade two is now exact, as far as form goes.** One rule, fixed before any song, out of L1 and nothing else. It brings no songs with it, and nobody can say that we tuned it.
2. **There need be no fifth fact.** Test songs named the last open choice: does a listener expect the number of different lines to grow like a logarithm, in proportion, or as a power? Steady habits include all three. The rule is within log₂ p(n) of the best of any of them. **How news grows need not be told. It costs at most 4.5 bits a song of eight lines and 21 a song of sixty-four not to know.**
3. **The told rule on our page (B1) has no such ceiling.** On a song all new it falls behind by log₂ of n factorial. That is the "add one" fault, known since 2003.
4. **F7 has a better footing.** "Where a song may stop is where a bridge would strike hardest" used a formula of mine for the chance of news. By this rule the order is the same: news is least expected after A B A B, and most after A B C D.
5. **For a writer:** a listener who has never heard a song before still leans, by your fourth line, toward more of whatever you have been doing. You teach him how often to expect something new, and it takes only a few lines.

**Weak points, the largest first:**
- **Steady habits know nothing of order.** Real songs bring their news early. A listener who knew that would do better, and the ceiling is not measured against him. Order can be let in by comparing with a wider family of habits, and it will cost more bits. **That is the next thing to work out.**
- **The rule must know how long the song will be.** That leans on L4. Rules that do not need it are known, and cost somewhat more.
- **It is about the form, not about what is in the lines.** For that, L1's moves and a finite number of steps give a like rule, at about half of log₂ n for each number learned (formulas, C11).
- **It assumes the lines have been found.**
- **Fair is not human.** This is what a listener *could* do with nothing but L1. People bring songs with them.

## 6. Why it must be so
- When names are let go, what is left of a habit is only how unevenly it shares things out. There are not many ways to be uneven with eight things.
- **To know nothing is not to know what to expect, but it is to know what not to prefer.** Spread your belief evenly over the few cases that differ, and no habit can surprise you by much.
- That is why the listener who lets go of names can afford to come with empty hands.

**Constants:** none. The rule has no number in it to set.

## Added 28 Dec, 18:12: the length need not be known, and an open figure closed
Research vectors (17:28) saw that the rule needs the exact length, and at 18:02 gave a rule that does not: B1's rule with its one number averaged over a spread of values. They could bound its worst shortfall for eight lines only between 4.76 and 9.37 bits, because the true chance of a form like "every line exactly twice" under the best steady habit was not known.
- I had those figures from this page's table. For "four lines twice each" the best steady habit gives the form 11.4 bits, and not the 6.7 that the simple bound allows.
- **With every count's best habit worked out, the length-free rule's worst shortfall is 4.76 bits for eight lines** (at one line three times, another three times, a third twice), and 5.63 for ten. That is the lower end of their range. **So not knowing the length costs about a third of a bit at eight lines, and L4 need not be made any stronger for A21.**
- The best habits were found by a numerical search from several starts. A better one missed by the search would raise the figure a little.
- They are also right that the rule is *a* fair listener and not the best for long songs. The best grows more slowly, about as the cube root of the length.
