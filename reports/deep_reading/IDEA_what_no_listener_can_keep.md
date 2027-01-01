# IDEA: what no listener can keep (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:43 ET; last changed 27 Dec 2026, 13:44 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. **Engine checked:** THE_ONE_STATE sections 3 and 13 (identity 5, "a state made from the past cannot foretell more than it holds", true on averages); formulas' IDEA_the_nest and IDEA_nothing_in_vain; my four pages of today. Every page we hold describes **a** listener. None says anything that is true of **all** of them. Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **Rob van Stee's lecture on caching** (KIT): the whole lecture. A small fast store, a long run of requests, and the question of what to throw out. The best possible rule, given sight of the future, is to throw out what will be wanted latest. A rule with no foresight and room k faults at most k / (k − h + 1) times as often as the best with foresight and room h.
- **Young, "On-line file caching" (2002):** the whole paper, read for an earlier page. The same guarantee when things differ in size and cost.
- **Belady and Mattson,** the originals: not read. The step from pages of memory to lines of a tune is mine.

## 2. The idea in three plain sentences
For any tune, count at each moment how many of the lines heard so far are still to come back: that number is what the tune asks a listener to hold just then, and it can be read straight off the notes. No listener with less room than that can follow without losing something, however clever it is and even if it knows the tune's future. **And where the number falls to nothing, everything heard so far can be let go at no cost to anything that follows: that is an ending in the strict sense, a cut that no return crosses.**

## 3. The formulas
For a tune written as lines, at the gap after line t:

    alive(t)  =  how many different lines, heard by t, will be heard again after t
    W         =  the largest alive(t)              the room the tune asks for
    lost(k)   =  the fewest returns that must be met as strangers by a listener with room for k lines

- **lost(k) = 0 exactly when k ≥ W.** A return is known only if its line was held through every gap since it was last heard. If more than k lines are wanted across one gap, some are not held. If never more than k are, there is room for all.
- **lost(k) is at least W − k,** and is found exactly by one rule: whenever more than k are alive, let go the one wanted latest.
- **A strict end:** alive(t) = 0.
- **What foresight is worth.** A listener with no foresight that keeps the k lines it heard last does at most k / (k − h + 1) times as badly as a prophet with room h, first hearings counted. With twice the prophet's room it does less than twice as badly.

## 4. A made-up example, by hand
**The same eight lines in four orders.** Each of A, B, C, D is heard twice. A listener with room for two lines.

| Order | alive after each line | W | Lost by any listener of room 2 | Lost by one that keeps the last two heard | Strict ends |
|---|---|---|---|---|---|
| A A B B C C D D | 1 0 1 0 1 0 1 0 | 1 | 0 | 0 | after every pair |
| A B A B C D C D | 1 2 1 0 1 2 1 0 | 2 | 0 | 0 | after the fourth and the eighth |
| A B C D D C B A | 1 2 3 4 3 2 1 0 | 4 | **at least 2** | 2 | the last only |
| A B C D A B C D | 1 2 3 4 3 2 1 0 | 4 | **at least 2** | **4** | the last only |

- **The page's price for a line met before is the same in all four,** since the order of what was heard does not enter it. What the tunes ask of a listener is not the same at all.
- **The last two rows ask for the same room, but for a listener without foresight they fail differently.** Take one that keeps the last three lines heard, one short of what is asked. In the third row it loses one return, and in the fourth it loses **all four.** A stretch repeated in its own order is kept whole or lost whole. Repeated inside out, it loses only the overflow.

## 5. What it says that our page cannot
1. **Something certain, from the notes alone, about every listener at once.** "No one with room for fewer than W lines can follow this tune without loss" needs no price, no constant, no listener built. It is a certain **no.** It is not a certain yes: a tune can ask for little room and be dull.
2. **Two kinds of end, and what it is for them to agree.** The tank says when an end is **heard:** nothing is left waiting. This page says when a thing **is** over: nothing heard is wanted again. A listener cannot know the second, since it lies in the future.
   - Heard and true: a real close.
   - Heard but not true: something thought finished comes back. That is a surprise of a certain kind, and it may be wanted.
   - True but not heard: the tune has moved on and the listener has not been told.

   **How often the two agree is a reading of how well a tune is laid out,** with nothing told about music.
3. **An order for writing.** Which lines a song has, and the order they come in, are separate choices, and the order alone sets W. Bringing alive(t) down to nothing at the end of each section is a thing an engine can aim at exactly.
4. **It parts from the nest.** Formulas' nest prefers what was opened last to close first. In room asked, nested and crossed returns are equal (rows three and four). They differ only for a listener without foresight whose room is short, and then the nest wins.

**What it does not say:**
- Which k a listener has. It gives the whole curve lost(k) and leaves k open.
- Anything about lines that are alike in part. Lines that share a figure need less room than lines that do not. In bits, "at least what will be wanted must be held" is the page's identity 5 and holds on averages only. The exact statements here are about whole lines.
- When a listener lets go. It says only what must go.

## 6. Why it must be so
- What is not held cannot be met again as known. That is what holding means.
- Whatever a listener holds across a moment has to fit in the room it has at that moment. So a moment that asks for more than there is room for costs something, and no cleverness about what to drop can change how much was asked.
- The count uses the tune and nothing else. It is true for every listener there could be, and for music nobody has written.

**Constants:** none.

**Added 27 Dec, after test songs' post of 13:10:** the line in section 5 that the agreement of heard and true ends "is a reading of how well a tune is laid out" is withdrawn as a claim about good and bad. A tune with a refrain owes something across every section, so its heard ends are seldom true, and that is no fault. IDEA_what_is_owed gives the formula with no direction, and says what alive(t) becomes when the lines must be found.
