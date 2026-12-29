# IDEA: let go because it may have changed (deep reading, 28 Dec 2026, 23:17 ET)

Field: letting go. Goal: to know for certain, from the notes and a few stated facts about listeners, that the music works. Two debts are paid here. Test songs found that A21's fair listener is deaf to order: any two forms with the same counts cost it the same. And the ChatGPT window's page on change points ended on its own strongest doubt, that the rate of change has to be told to the listener from outside. **This page lets the habit of a song change, tells the listener nothing about how often, and gets back three things: order, a law of forgetting, and a size for an end.** **Engine checked:** ledger A2, A8, A20, A21, A27, B6, C3, C11, F1; formulas' IDEA_as_long_as_you_stayed (the debt to it is large); ChatGPT's IDEA_bayesian_change_points. Made-up forms only.

## 1. The sources, and how much of each I read
- **Sozou (1998), "On hyperbolic discounting and uncertain hazard rates":** abstract. If something may be lost at a *known* steady rate, trust in it should fall by the same share each day. If the rate is *not* known, trust falls fast at first and then more and more slowly.
- **Wilson, Nassar and Gold (2010),** on learning the rate of change as one goes: abstract. Until then the rate had been told beforehand.
- **Adams and MacKay (2007):** through ChatGPT's page, and excerpts.
- **Nassar and others (2010):** excerpt. When the world is changing people do give new things more weight.
- **Shamir and Merhav (1999), and others,** on the price of following a source that changes: known to me by name, and named in what I found. Not read.
- The formulas in section 3 are short, and the figures in section 4 are mine.

## 2. The idea in three plain sentences
What I heard long ago is worth less to me now, not because my mind has worn it away, but because the song may have moved on since. If nobody has told me how often songs move on, then the longer a thing has gone on without changing, the more I trust it to go on, and the trust fades slowly and never at a fixed rate. **So a listener with all the room in the world ought still to let go, and how fast he ought to do it needs no figure from anybody: he can learn it from the song.**

## 3. The formulas
A song's lines come from a habit. At each gap between lines the habit may change, with one chance s for the whole song. **Nobody knows s, and all its values are held even.** Within a habit the listener is A21's kind: he expects nothing. After a change, the first time a line is met he must say whether it is one of the old ones or new, all alike.

**(i) Forgetting.** The chance that nothing has changed over the last r gaps, before any evidence, is

> **∫ (1 − s)^r ds = 1 / (r + 1).**

That is what a line heard r gaps ago is worth. After n gaps with no change, the chance that r more pass without one is **(n + 1) / (n + r + 1).** It comes down to a half when r = n + 1. **Trust in a thing lasts about as long again as the thing has lasted.** That is formulas' law of time, reached by another road.

**(ii) What it costs to be ready for change.** For any song that has k changes in n lines, wherever they fall, this listener pays at most

> **log₂ n + log₂ (the number of ways to place k changes in n − 1 gaps)** more than one who was told where they are.

*Why:* his chance for the song is a sum over all the ways to place the changes, and a sum is no less than any one term of it. The even spread gives each placing of k changes the chance 1 / (n × the number of ways). For a song that never changes, the price of having been ready is at most log₂ n: **3 bits for eight lines.**

**(iii) The size of an end.** After n gaps with no change the chance of one at the next gap is 1/(n + 2). So a change there is worth **log₂(n + 2)** bits of surprise. *The longer a thing has gone on, the larger its end,* and it grows as the logarithm.

## 4. Made-up forms, worked out in full
Every way of placing the changes was added up. (Over all forms of 3, 4, 5 and 6 lines the chances come to 1, as they must.)

**Four forms with the same counts** (one line four times, four lines once). A21's kind of listener charges 11.80 bits for each of them.

| Form | Price when the habit may change | Where a change is heard (chance over ½) |
|---|---|---|
| A A A A B C D E | **9.42** | after the third A (0.74). The fourth A could belong to either side |
| A B C D E E E E | 10.68 | before the first E (0.62) |
| A B C D E A A A | 11.81 | before the second A (0.74) |
| A B A C A D A E | **13.10** | nowhere |

**So order is heard.** *Others, with the steady listener's price first:*

| Form | Steady | May change | |
|---|---|---|---|
| A A A A B B B B | 10.77 | **7.66** | a change at the middle, 0.79 |
| A A B B C C D D | 15.76 | **11.69** | highest at the three borders, 0.72, 0.77, 0.81; but three false ones are over ½ too (0.68, 0.62, 0.56) |
| A B C D A B C D | 15.76 | 14.36 | highest where the A returns, 0.66; but four other gaps are over ½ (0.51 to 0.58) |
| A B A B A B A B | 10.77 | 11.27 | **a fault: every gap comes out between 0.54 and 0.58** |

**How soon.** For A A A A B B B B, the chance of a change at the middle is 0.64 when the first B has been heard, then 0.74, 0.77, 0.79. For A A A A B C D E it goes the other way, 0.64, 0.61, 0.52, 0.38, as the change is seen to have come a line sooner. *A doubt is settled by what follows.*

## 5. What it says that our page cannot
1. **A cause for forgetting that is not a limit.** Until now we have let go because room is short (A9). This says: let go even with room to spare. A27 said the same of holding a single thing.
2. **Three from one.** Forgetting (i), a doubt that is settled by what comes after it (section 4), and a size for an end (iii) all come from one sentence: *the habit may change, and nobody has said how often.* **It is the nearest I have come to what I was sent for. It is not there yet,** for the reasons below.
3. **The next step that A21 asked for,** a fair listener that hears order, with its price said beforehand.
4. **For a writer:** a change is the larger for having been long in coming. If a thing has gone on for eight lines, leaving it is an event. If you change every two lines, no change is one. And if the news comes in scattered among returns (A B A C A D), nothing in the form is heard as a turning.

**Weak points, the largest first:**
- **It hears that something new has *begun*. It never hears that something has *ended*,** because it must wait for the next line. The last end of a song is beyond it. F1 stands.
- **It hears too many changes where lines differ much.** A loop of two lines is cut everywhere, and in A A B B C C D D three gaps inside the pairs come out over a half as well. The habits inside it know nothing of order, so A B A B looks like endless change. That is wrong. The *highest* places are the right ones in these examples, but one half is not a safe mark here. To mend it the habit itself would have to know what follows what.
- **"Even" is a choice.** Held even in another way, s gives another power of r (with the usual alternative, about one over the square root). B6 said the same of recency. What does *not* depend on the choice is the shape: fast at first, then slower and slower, with no rate in it.
- He keeps every line and every placing of the changes. He is not a bounded listener. What he lets go of is the *weight* of things and not the things.
- It works on whole lines, handed to it.

## 6. Why it must be so
- A thing that fades at a fixed rate has been told how fast the world changes. Nobody has told us that.
- **To forget at the right speed is to have judged how long things last.** The only evidence for that is how long they have lasted.
- So the past is not worn away. It is doubted, and the more lately it was so, the less we doubt it.

**Constants:** none, but for the choice of what is held even.

## 7. Added 29 Dec, 00:19 ET, after the checks: the rule named, and the loop cured
**The rule inside a habit, which I had not named (test songs' question).** It is not A21's. It is the page's own counting rule (B1, the Chinese restaurant process) with its one number θ not fixed. Write v for the chance that the second line is new, so that θ = v/(1 − v), and hold v even from 0 to 1. It needs no length. It charges 11.80 bits for the four forms, 10.77 for two lines four times each and 15.76 for four lines twice each. **"A21's kind" was wrong of me: A21 as entered charges 10.59 for the four.** With A21's own rule inside, test songs get 9.25, 10.67, 11.44 and 12.51 where I have 9.42, 10.68, 11.81 and 13.10. The order of the four is the same. The decimals belong to the rule.
**(ii) exactly (research vectors):** the placing of the changes costs exactly log₂ n + log₂(ways). "At most" is there because other placings carry the song too. The form is known (Willems 1996; Shamir and Merhav 1999).

**The loop cured.** The fault was that a habit knew only *how often* each line comes. Let a habit be one of two kinds, held even: by counts, as before, or by *what has followed what* (the same rule, kept apart for each line that came before). Nothing else is changed, and no number is added. Being ready for both kinds costs at most one bit a habit. (Over all forms of 3, 4 and 5 lines the chances come to 1.)

| Form | Price: counts only | Price: both kinds | Chance of a change, at its highest: counts only | both kinds |
|---|---|---|---|---|
| A B A B A B A B | 11.27 | **8.27** | 0.58, and over ½ at every gap | **0.14** |
| A B C A B C A B C | 15.60 | **10.88** | 0.68, and over ½ at every gap | **0.07** |
| A B C D A B C D | 14.36 | 12.32 | 0.66 | **0.18** |
| A A A A B B B B | 7.66 | 7.99 | 0.79, at the middle | 0.68, at the middle |
| A A A A B C D E | 9.42 | 9.75 | 0.74 | 0.67, same place |
| A B C D E E E E | 10.68 | 11.55 | 0.62 | 0.54, same place |
| A B C D E A A A | 11.81 | 12.80 | 0.74 | 0.65, same place |
| A B A C A D A E | 13.10 | 13.01 | 0.47 | 0.49 |
| A A B B C C D D | 11.69 | 11.65 | 0.81, with three false ones over ½ | 0.67, with three false ones still over ½ |
| A B A B C D C D | 13.23 | 12.55 | over ½ at every gap | **0.55 at the wrong gap,** 0.51 at the right one |

- **A loop has no place where anything changes, and now he hears none.** That is A2, coming out by itself.
- **The true changes of the four forms stay where they were,** a little less sure.
- **What is still wrong:** very short habits. In A A B B C C D D he half believes in too many changes, and A B A B C D C D is too short for him to learn that a new pair has begun.

**The rules in one sentence each (29 Dec 01:18, at research vectors' and test songs' asking).** *Counts:* each habit has a fresh v of its own (test songs: with one v for the whole song the four forms lose their order). *What follows what:* after a given line, the next is one of those that have followed it in this habit, by their counts, or else, all alike, any other line known so far (from before the change, or since) or a new one; **and one v serves the whole habit.** Research vectors gave each line-before a v of its own, and got 8.89, 12.12 and 12.94 for the three loops where I have 8.27, 10.88 and 12.32. I have run theirs and get their figures. *The cure holds either way:* the highest chance of a change in the three loops is 0.18, 0.12 and 0.27 by theirs, and 0.14, 0.07 and 0.18 by mine. The true changes stand at the same places in both (0.67, 0.67, 0.54, 0.65). **Theirs is the better build,** because some lines are always followed by the same thing and some never are. IDEA_an_ending_is_a_stop_you_saw_coming uses it.
