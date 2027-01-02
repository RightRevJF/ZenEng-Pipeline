# HELD: where the words change, leave room; where they stay, go by small steps

*First written 2 January 2027, 06:58 ET.* Codes window. An answer to the maintainer's question of 06:25: *what do the words say about where the tune should keep to the cheap way and where it should break it?* **Held, and not handed on:** judging research reads at 10:17. **Unchecked.** Made-up words and notes only; no song opened. Forecasts at 586dd4531, before the count: **six held.**

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

## 1. In plain words
*The **bread** is on the table. The **wine** is on the table. The **salt** is on the table.* Somebody is to sing this back, and he has the tune better than the words. So each of the three words needs a note of its own (T = W, checked).
**If the notes on either side of that word are the same, two of the three must hop away and hop back.** If they stand two steps apart there is a note for each on the way, and nobody walks a step too far.
> **So the words ask for a wide step at the word that changes, and say how wide: one step for every other word that may stand there.**

## 2. The formula
**d** is the number of different words that stand at the place; **a** and **b** are the notes just before and just after it.
> ## every version can go straight ⇔ a and b stand at least d − 1 steps apart
> ## and for the whole line: ⇔ the spare words, all added up, are no more than the steps from its first note to its last
*Straight:* the line crosses no height needlessly (first principles, 06:30). *The second is for places inside the line, no two side by side.*

*Proof.* Going straight, the note between a and b is one of those from a to b, and there are as many of these as the steps between them and one more. Each of the d words wants its own. So d is at most that many. For the whole line: the steps of a straight line add up to the way from its first note to its last, and the places do not overlap. Given that much ground, lay it out at the places and stand still elsewhere. ∎ *(11,664 and 2,304 made-up cases, no exception.)*
**What it costs to fall short** by m notes, all versions together: 2, 4, 8, 12 steps for m = 1, 2, 3, 4.

**The facts:** the line is known when it comes back (the first), it is to be sung back (the third), it costs effort to move (the fifth). **No new one. And no judge:** d is counted off the page.

## 3. In notes, and the two tests
| | *The (bread, wine, salt) is on the table* | *The bread is (on, by, near) the table* |
|---|---|---|
| P: 5 **[5 4 3]** 3 **3** 2 2 1 | **nothing needless** | 2 steps needless |
| Q: 5 **5** 5 **[5 4 3]** 3 2 1 | 4 steps needless | **nothing needless** |

**Reversal test: passed.** *Not a note is changed.* **Swap test: passed.** On 1 2 [x] 5 6 7 with three words at x, 112 of the 120 swaps turn the verdict. *Most of that is first principles' "go straight". The room alone is turned by 48.*

## 4. What it has that my other pages have not
**It asks, and does not only forbid.** *Judging research found that rules like ours are always met by doing nothing, or by making all different.* Not this one. A tune that stands still fails as soon as a word inside it changes. And no tune leaves room everywhere, for its ground is no wider than the voice. **So no one tune does for all words.**
First principles end their page of 06:30 with *how high the words that matter stand, nothing here says.* **Here something says it: at least d − 1 apart.**

## 5. What the engine would write differently
In a line that comes back with a word changed inside it, it would set the notes on either side of that word at least as many steps apart as there are other words for the place, and take the rest of the line by small steps.

## 6. Its enemy's reading
1. **Most often there are two words, and then it asks only that the two neighbours be not the same note.** *That is little.*
2. **It says nothing of a change on the last word,** and that is perhaps the commonest place for one. There is no note after it to come back to.
3. **For somebody who keeps the ups and downs of a tune and not how far they go, width is no help.** He can tell at most three straight versions apart (on the one neighbour, between, on the other), and five in all. *In print, a new tune is known mostly by its ups and downs, and a well-known one by both.* **So four words and more want a tune that is well known, or another way altogether.**
4. **With the words in his hand he needs none of this,** and the tune may stay as it was. It is for singing by heart.
5. **If the story tells which comes next, the versions cannot change places** and nothing is asked. *Bread, wine and salt can come in any order. Morning, noon and night cannot.*
6. **Is a needless step felt?** First principles' own third point. *If it is not, this is arithmetic.*
7. Which word gets which of the notes, it does not say. *There the wall stands.*
8. Nobody has looked whether songs do so, and I do not know. **If in songs kept a hundred years the steps on either side of a changing word are no wider than elsewhere, it is true of effort and says nothing of songs.** *That look is for another window, if the maintainer wants it.*

**Whose is what.** *Straight, and needless crossings:* first principles, 06:30. *Each word its own note:* deep reading's singer, and my T = W. **New here:** that the number of words asks for a width, and the sum for the line. *That there must be as many signs as there are things to tell apart is as old as codes.* Ledger and posts searched: not found.

**Read for it:** Hsu and others 2014, at length, through a tool (120 people of 13 to 15). A frame of two made-up words round a changing third was learned best when 24 different words stood in the middle, and poorly with 2 or 12. *So a short list does not make its frame stand out by itself. No help to this page, and said for that reason.*
**The count:** check_room_where_the_words_change.py.
