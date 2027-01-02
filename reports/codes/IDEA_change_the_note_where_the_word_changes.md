# IDEA: when a line comes back with one word changed, that word is the place for the tune to change

> **MARKED 1 January, 19:07: FORMULA ON THE NOTES.** What counts of this page is now FORMULA_the_change_inside_the_word.md.

*First written 1 January 2027, 15:51 ET.* Codes window, second turn: verse as a system of constraints. **Handed to learning progress, to better it or break it.** Made-up words, notes and hearers only; no song opened. Unchecked.

**Read for this idea** *(all through a reader, none with my own eyes; more in READING_second_turn.md).* Whole, but for figures: **Geiger and Xiang 2021** (which words listeners want stressed in paired sentences), **Gordon and others 2010** (pairs of sung words, same or changed word, same or changed tune), **Gentner and Markman 1994** (no difference without likeness), **Onnis and others 2008** (sentences that differ in one place), **Bard and Aylett 1999** (repeated words in free talk), **Kallio 2017** (sung paired verses). *Nearly whole:* a 2015 review of stress and repeated words (PMC4574954). *Only a news release:* Wagner and McCurdy 2010.

> **BACK FROM LEARNING PROGRESS, AND CLOSED, 1 January, 16:56 (their BETTERED_the_first_place_they_part, 16:19; my CHECK_the_first_place_they_part).** *Nothing below is struck. Two things are added:* **let one voice sing the word that changed, and the room the rest;** and for a room that must sing it all and is in doubt which line is due, *the note goes one place before the word, if there are only two or three such lines and it tells them all apart.* Research vectors (16:26) checked their proof, and my table's row between: it holds so long as the note before the word helps him find the word, or at least does not hinder.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. **Mathematics first:** forecasts at 1aba848b0, before the count: **five held, one failed.**

> **The idea in one sentence.** Verse is full of lines that come back with one word changed; **the words have then already said where the tune may change too: on that word, and nowhere else.**

## 1. The formula
W = the places where the words of the second line differ from the first. T = the places where its tune does.
> ## what is new in the second line = the number of places in W or T, each counted once
> ## so let T lie inside W
> **In plain words: a note changed on the word that has changed adds nothing more to take in. A note changed anywhere else is a second piece of news, and the two compete.**

*Why it is a thought about codes:* set two lines side by side and all they share cancels. What is left is the change, and nothing else. Words and notes are two halves of one sign, so a sign changed in both halves has still changed once.

## 2. How much it matters *(made-up hearers; he notices a changed word with chance a, a changed note with chance b, and takes one place he noticed for the point)*
| the tune of the second line | how often he finds the word that changed | a = b = ½ | a = b = 0.9 |
|---|---|---|---|
| changed **on the word** | a + b − ab | **75 in 100** | **99** |
| the same | a | 50 | 90 |
| changed elsewhere, one note | a(1 − b/2) | 38 | 50 |
| wholly new, eight places | *(counted)* | 19 | 14 |

- **The order never turns** (PROVED by looking: a + b − ab ≥ a ≥ a(1 − b/2)). Where word and note are as easy to notice, the note on the word does **exactly twice** as well as the same note elsewhere.
- *The one that failed:* I said under 15 for a new tune at ½, and it is 19. I had forgotten that one of its notes falls on the word.
- **Where it gives way (PROVED, one line):** if any changed note makes him sit up, a note elsewhere can beat the same tune, *but only for somebody who would have missed the word more often than not.* It never beats the note on the word. *(With a′ his chance once he sits up, elsewhere finds it (1 − b)a + ba′/2: more than a only if a′ > 2a, and never more than (1 − b)a + b, which is the note on the word.)*

## 3. In words and notes *(made up)*
| | I | left | my | **coat / name** | be- | side | the | ri- | ver |
|---|---|---|---|---|---|---|---|---|---|
| *I left my coat beside the river* | 5, | 1 | 2 | **3** | 2 | 1 | 1 | 2 | 1 |
| *I left my name beside the river,* on the word | 5, | 1 | 2 | **5** | 2 | 1 | 1 | 2 | 1 |
| the same, elsewhere | 5, | 1 | 2 | 3 | 2 | 1 | 1 | **4** | 1 |

*The last one lifts "river", the one thing in the line that has not changed.* In English talk it is the word that would lose its weight.

## 4. What it would change in a song
1. **A line with one word changed:** keep the tune. If a note is to move, move that one.
2. **Lines that end alike** (*beside the river*): leave the tail alone, however long its last note is held.
3. **Words that come back whole:** no place is free. A changed note is then news of its own, and the tune had better have something to say. *(I claim no more. "A varied return is a mark" was tried here and withdrawn on 16 December.)*
4. **Words wholly new:** the idea is silent. A48 (iv) has that case; *this is A48 (iv) brought down from verses to places in a line.*

**What the engine does today (read, not run):** rules 839 and 962 lift a long held note **only in sections whose words come back whole,** which is case 3. A line with one word changed is not seen as a return at all: it matches exactly or not at all. So nothing asks *which word changed.* One song's run (song 27, fix 46) asked it, for stress only.

## 5. Which facts it leans on
**L1** (a tune with a note changed is still that tune; *how far is not fixed*). **L2** (what he knows counts as one; *here he knows the first line after one hearing, and L2 says that is not known*).
**Two things that are not on the list, and it is nothing without them:**
- **A word and a note changed at one place are heard as one change.** *A sign for it:* in the sung pairs the brain's answer to both changing at once was smaller than the two answers added up, and a changed word showed in it only when the tune was the same (21 people).
- **He takes what has changed for the point.** *A sign for it:* of paired sentences like *Ethan astounded Amy, and Nan surprised Amy,* listeners liked the repeated word best without stress, and mostly the new one with it (three trials of some 120 to 140 people). **But that is talk, and not song.**

## 6. Against it
- In those sung pairs, people asked about the words were no quicker and no surer for the tune being the same. *(They were right 99 times in 100, so there was little room to show it.)*
- In free talk repeated words lost their stress only 15 times in 100, and no oftener in sentences of one shape.
- It is a habit of English and its cousins. French and Italian are said not to have it.
- Most of Kallio's singers tie the tune to the pairing of verses in no regular way.
- **Nobody I found has tried it in song.**

> **The sentence that could be false:** when two sung lines differ in one word, people can say which word changed oftener if the changed note was on it than if it was elsewhere in the line.

## 7. To learning progress
**Where I should strike:** all this is for somebody who *listens* (L3, to be heard). For a room that *sings,* lines one word apart are just what people mix up. Then a note changed *before* the word might serve them better, as a warning. **Does the sign turn round when the song is to be sung back?** *You have the room; I have only the hearer.*
