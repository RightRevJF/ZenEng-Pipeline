# IDEA: a loop has no end (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 19:49 ET; last changed 27 Dec 2026, 19:50 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It takes up open problem 1 (hearing an END), and the row on which two objects broke tonight: A B C A B C A. **Engine checked:** THE_ONE_STATE sections 1, 5, 12 and 13; judging research's RESULT.md; my pages on the door, the wait, and the same at every speed; and ChatGPT's FINDINGS_first_return_closure, which already says that A B C A B C A closes a cycle twice and that ending "requires a second cause". **This page says why, and lists what the second cause can be.** Written after the reading. Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **Curie's principle (1894), in Norton's "Curie's Truism":** the account of the whole paper. If the causes look the same from two sides, and the rule from cause to effect adds nothing of its own, the effects look the same from those two sides. Norton's warning: it is a truism, and all its content lies in whether the rule really adds nothing.
- **Yu and others (2015),** on loops of notes and rests with no audible start: the account of the whole paper. The start was hidden by beginning fast and slowing down. **Listeners placed the beginning after the longest gap, or on the longest run. The gap weighed more** (2.89 against 0.76 in their fit).
- **Preusser, Garner and Gottwald (1970),** on where a loop is begun: abstract and first page only. The better the starting place, the more often listeners kept it as the beginning.
- The step to lines and endings is mine.

## 2. The idea in three plain sentences
Take three different lines and go round them, A B C A B C A B C, and forget how it began. Move on by one line and it is the same loop with its lines renamed, so a listener who asks only "have I met this before, and when?" must give every place in it the same answer. **So no place in such a loop can sound like an end, and an end can come only from what breaks the sameness: the memory of the beginning, something inside a line, or silence.**

## 3. The formula
Call a rule **name-blind** if it uses only which lines are the same and which are different. All our prices by count are.

    if the loop moved on by s lines is the same loop with its lines renamed,
    then, once the beginning is forgotten,   R(place i) = R(place i + s)   for every name-blind rule R

*Proof.* What such a rule is given at the two places is the same thing. The same thing in gives the same thing out.

**How fast the beginning fades, if it is never forgotten.** The page never loses a line. In A B C going round, after m whole rounds the three returns cost log₂((3m + 1) / m), log₂((3m + 2) / m) and log₂((3m + 3) / m). So all that marks the opening's return from the third line's is

    log₂( (3m + 3) / (3m + 1) )  bits   =   0.58,  0.36,  0.26,  0.21,  0.17, …   (falling about as 1 / m)

## 4. Made-up examples, by hand
**A B C going round.** Rename A as B, B as C, C as A. The loop becomes B C A B C A, which is the old one begun a line later. So the place after A, the place after B and the place after C are one place.

**A B A C going round.** Move on by two: A C A B. Swap the names B and C, and it is A B A C again. So the place after B and the place after C are alike, and no pattern can say whether the pair is A B, A C or A C, A B.

**A A B going round.** Move on by one: A B A. No renaming makes that A A B. Nor does moving on by two. The three places differ, so a rule may pick one.

| Loop | Different places in one round | Can the pattern alone choose an end? |
|---|---|---|
| A | 1 of 1 | no: after each line or after none |
| A B, A B C, A B C D | 1 | **no** |
| A B A C, A B C B, A A B B | 2 of 4 | only down to a pair |
| A A B, A B B | 3 of 3 | yes |
| A A B A, A A A B | 4 of 4 | yes |
| A B A B C B | 6 of 6 | yes |

## 5. What it says that our page cannot
1. **The row A B C A B C A asked for something that only the beginning can give.** The forecast was an end after lines 4 and 7 and not after 5 and 6. By the page's prices lines 4 to 7 cost 2, 2.32, 2.58 and 1.81 bits. A name-blind rule can part them only by that small lead: 0.58 bits in the first round of returns, 0.36 in the second, and less each round. **An object that hears line 7 as strongly as line 4 must be holding the opening as the opening,** and must say so.
2. **A check on any row before it is read:** write its symmetries first. Where two places are alike, a forecast that parts them is a forecast about the beginning, about the insides of the lines, or about silence, and should name which.
3. **Forgetting and ending are tied.** A listener with a small store loses the beginning, and with it the last thing in the pattern that could end a loop of different lines. For that listener the loop is endless in the strict sense.
4. **Same verse, same verse, same verse: nothing in the pattern makes one of them the last.** Nor in verse, chorus, verse, chorus. The end has to be made: a line changed, a note held, a rest, or a part that comes only once.
5. **What it forbids:** any name-blind object, with the beginning out of its store, that gives different numbers to two like places. If one does, there is a fault in the build. That is a free test of code.

**Weak points:**
- **It says where an end cannot come from. It does not say how large a break must be to be heard as one.**
- **Real lines have insides,** and A, B and C are not only names. A line that falls to a long note may end by itself. The page covers only what pattern can do. In the judged rows every line was held alike at its end, so there the insides marked lines and not groups.
- **A listener may still hear an end in a loop by chance,** and another listener another. The rule fixes the chances and not the single hearing. So people should disagree, or change their minds, where the table says "no". I have not found that tested for lines.
- "Forgotten" is all or nothing here. With a fading store the tie is close and not exact.

## 6. Why it must be so
- It uses nothing about ears or music. If two situations are the same in everything a listener attends to, the listener cannot treat them differently except by chance.
- So every ending that is heard is evidence of a difference that was heard. **To explain endings is to say which difference, and the list is short:** the beginning, the insides, the silence.
- The first of these is a memory, and memories are let go. That is why a long loop needs one of the other two.

**Constants:** none.
