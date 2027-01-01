# IDEA: a line is a breath (deep reading, 28 Dec 2026, evening)

*(First put up 28 Dec 2026, 20:14 ET; last changed 30 Dec 2026, 07:47 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go: when to empty a store that must be filled again. Goal: to know for certain, from the notes and a few stated facts about listeners, that the music works. Many entries in the ledger begin with the words "the lines are found" (A21 says so outright). Who finds them, and how, we have never said. **This page says: if a song is sung by a body (A23, proposed and not added), the singer has to stop, and the stop tells the listener where the line is.** **Engine checked:** LISTENER_FACTS L1; ledger A1, A9, A18, A21, A23, A24; IDEA_the_border_must_be_in_the_notes; the compendium's row 13 (a phrase between breaths lasts at most about 8 seconds, grade C). Made-up examples only.

## 1. The sources, and how much of each I read
- **Toueg and Babaoglu, "On the optimum checkpoint selection problem":** through the fetch tool's account. A long computation must stop now and then to save its work, in case it fails. Saving costs more at some places than at others. The best places to stop are found exactly, by one pass through the work. **They look only at the seams between tasks, because only there is what must be saved small.**
- **Bower and Winzenz (1969), "Group structure, coding, and memory for digit series":** through the fetch tool's account of the whole paper. Strings of digits were heard, some of them four times. If the pauses fell in the *same* places each time, the string was learned (right 44 times in 100). **If the same digits came back with the pauses *moved,* they were recalled no better than strings never heard before (31 against 33).** Twelve people in each test, and digits, not tunes. *Knowing* a string again was another matter: it was worse with the pauses moved, but still better than chance, and a string only seen was known as well either way.
- **Bower and Springston (1970), "Pauses as recoding points":** abstract. Pauses settle what the units of recall are.
- **Grosjean and Collins (1979), and later work on reading aloud:** abstracts and excerpts. Readers breathe mostly where a sentence or a clause ends. Young readers breathe more often and in worse places.
- **Fuchs and others (2013):** abstract. The breath before a long sentence is deeper and longer. A later paper says that this has been disputed.
- Section 3 is mine, but for the theorem marked KNOWN.

## 2. The idea in three plain sentences
A singer must breathe, and while he breathes the tune stops and the listener has to hold whatever is unfinished. So the best place for a breath is where least is owed, and that is the end of a line; and a listener takes any stop as the end of something, so wherever the breath falls, there he will hear a line end, rightly or wrongly. **If the lines are more than half a breath long and no more than a whole one, the only way to sing the song without breaking a line in the middle is to breathe at every line end, and the listener is told where the lines are by the singer's lungs.**

## 3. The formulas
Let T be the longest stretch that can be sung on one breath, and e(t) what is owed at place t: how much of what comes next leans on what has gone before (A9's measure at that gap). A stop fades what is held by the same share wherever it comes, so a breath at t costs in proportion to e(t). The share does not matter for *where* to breathe.

**(i) Where to breathe.** F(j) = e(j) + the least F(i) over the places i no more than T before j. One pass through the tune gives the best places. **No constant in it but T.**

**(ii) What it must cost, whoever sings (KNOWN: a linear program of this shape has whole-number answers and an exact dual).**
> **The least a tune can be made to pay for its breaths = the greatest total that can be laid on one-breath stretches of it, no place being charged more than it owes.**

So a tune costs nothing to breathe in *if and only if* there is no stretch longer than a breath without a place where nothing is owed.

**(iii) When the lungs mark the lines.** Lines of length ℓ, breaths taken only at line ends:

| Length of a line | What the breath does |
|---|---|
| more than T | the line *must* be broken inside. It costs nothing only if something inside it was already finished, that is, if it was two lines |
| **more than T/2, up to T** | **every line end is marked. It is the only way that costs nothing** |
| T/2 or less | two or more lines may go on one breath. Some ends go unmarked, and what the listener is given as a unit is the pair |

*Why:* to leave out the breath between two lines is to sing 2ℓ on one breath, and that is more than T. (For unequal lines: any two neighbours together must be longer than T.)

**(iv) A line that comes back must be breathed in the same places.** The listener's units are what lies between stops. If the stops move, the units are other units, and by L1, if stops are part of what makes a part the same, nothing has come back: the return saves nothing. For digits this was measured, and it was so.

## 4. A made-up example, by hand
A breath of 8 beats. At the end of a line nothing is owed; at the half of a line that has two halves, 1; at any other place, 3.

| Lines | Best breaths | Cost | Line ends marked |
|---|---|---|---|
| four of 6 beats | after 6, 12, 18 | **0** | **3 of 3** |
| three of 8 | after 8, 16 | **0** | **2 of 2** |
| three of 10, in halves of 5 | after 5, 10, 15, 20, 25 | 3 | 2 of 2, and three false ones |
| three of 10, with no half | after 6, 14, 22 (one way of several) | **9** | **0 of 2** |
| six of 4 | after 8, 16 | 0 | 2 of 5 |
| eight of 3 | after 6, 12, 18 | 0 | 3 of 7 |

*The fourth row is the one to look at.* Its lines are too long for the breath and cannot be halved. It costs just as much to breathe in the wrong places as in the right ones, so nothing holds the singer to the line ends, and the listener may never be told where the lines are.
*Forced marks:* of all ways to breathe at the ends of six lines, for lines of 5, 6, 7 or 8 beats there is one way only. For lines of 4 there are 13, and for lines of 3 there are 13.
*The dual* was checked on 400 made-up tunes: no case failed.

## 5. What it says that our page cannot
1. **"The lines are found" need not be assumed for songs that are sung,** where the lines lie between half a breath and a breath. The singer knows the tune. He stops where it is cheap to stop. The listener hears him stop. *An assumption is struck off at no charge, if the body is let in.*
2. **A length for a line, from people and not from custom.** Between T/2 and T. With the compendium's borrowed 8 seconds, that is 4 to 8 seconds. Shorter lines will be heard in pairs.
3. **Two things a gate could ask,** read from the notes and the speed: *is there, in every stretch as long as a breath, a rest or a held note where a breath can be taken and little is owed?* And: *does every line that comes back have its rests in the same places as before?* The second needs no figure at all.
4. **It sharpens L1.** Among the changes that leave a part the same part, *moving the rests* is not one. This is known for digits, and I should like to see it asked of tunes.
5. **The wait now has three offices, and they pull against one another.** It lets the singer breathe, it marks the line for the listener, and it parts the singers from one another (A24).
6. **For a writer:** breathe your song as you write it. If a line cannot be sung on one breath, either it is two lines, and should sound like two, or it is too long. And when a line comes back, let the singer breathe where he breathed before.

**Weak points, the largest first:**
- **It stands on A23,** *which the writer granted on 30 Dec 2026 (L5).*
- **A choir can breathe by turns,** and then nothing is forced. So can a singer with great lungs, or a slow tune with rests in every bar.
- **It bears on singing back more than on knowing again.** With the pauses moved the digits could not be given back any better, but they were still known again better than by chance. So a line that returns with its rests moved is not lost to a listener who only listens.
- **Half the evidence is about digits and about reading aloud.** I found no study of a tune brought back with its rests moved.
- **T differs from one person to another,** by a good deal. What is forced for one is free for another. For a room full of people, the shortest breath in the room is the one that counts.
- e(t) is easy to write and not easy to measure. In the example I made it up.

## 6. Why it must be so
- The machine saves its work where little needs saving. The singer breathes where little needs holding. **It is the same rule, and it is about letting go: empty the store when there is least in it.**
- A song is cut up by the lungs before any mind gets to it. A good tune is one that is already cut where the lungs will cut it.
- And so the listener need not be told where the lines are. He only has to hear somebody breathe.

**Constants:** T only, borrowed (about 8 seconds, grade C). None in (iv).

## 7. Added 29 Dec, 04:20 ET: the breath is an account (for the reading of the engine's own rests)
The question has been put as *how short may a breath be?* Nobody has published an answer. **I think it is the wrong question.** A quick breath does no harm by itself. What harms is spending more than one takes in, line after line.

Count air in seconds of singing. The lungs hold T at most. A line of ℓ seconds spends ℓ. A rest of p seconds brings back **i·p,** where i is how many times faster air goes in than it comes out. What is not brought back is owed.

> ~~A song can be sung on for ever if and only if no line is longer than the air there is, and over any long stretch i × (time resting) ≥ (time singing).~~ *(Corrected 29 Dec 05:21: these are needed, and they are not enough. Two lines run together with no rest can empty the lungs before a long rest comes. Research vectors gave the case and the true condition.)*
>
> **A song can be sung through by a singer who begins full if and only if, for every stretch from the start of a line to the end of a later one, the time sung less i × the rests inside it is never more than T.** To go round for ever, the rests of the whole round must also pay for its singing.
> **If each line falls short by ℓ − i·p, a singer who begins full gets through about (T − ℓ)/(ℓ − i·p) lines more than the first, and then is out.**

**What i is.** A singer who gets to the end of a piece has broken even, or has not run out. So the ratio of singing to breathing in, in people who sing pieces through, is an i that is *known to be enough.* In five opera singers (Foulds-Elliott 2004, Table 8) that ratio is 8 to 9 in an aria and 10 to 12 in a song. **So a rest of about a tenth of the time sung is known to be enough for trained singers.** It is not known to be the least.

*By hand, with T = 10 seconds:*

| Line | Rest | Rest ÷ line | i = 10 | i = 8 |
|---|---|---|---|---|
| 3 s | ⅓ s | 0.11 | goes on for ever | short by 0.36 a line: out at line 21 |
| 3⅔ s | ⅓ s | 0.09 | short by 0.37 a line: out at line 19 | out at line 8 |
| 1⅔ s | ⅓ s | 0.20 | for ever | for ever |
| 5 s | ⅓ s | 0.07 | out at line 4 | out at line 4 |
| 5 s | ½ s | 0.10 | for ever | out at line 7 |

**So a third of a second is plenty after a short line and ruinous after a long one, fifty times running.** What to read is not the rest but the *rest divided by what was sung since the last one.*
**For a writer:** one long rest pays for several short ones. Give the singer one real breath every few lines, and the rest can be quick.

*Weak points:* loud and high singing spends more; most singers are not trained; a very short rest may bring in less than its share, since the breath has to turn round; i is from five people; T is borrowed.

**What T is, from print (29 Dec 05:21, at the maintainer's word that the test needs it).** Two studies measured how much of the lungs a singer uses, and how fast. All the figures are for classical singers, and are means.

| What is meant by T | How it is got | Seconds of singing |
|---|---|---|
| **what is usually spent** on a breath | 29 to 48 parts in 100 of the lungs, at 5.5 to 8.9 a second | **5 to 7** |
| **a full breath, down to where singers usually stop** | from full to about 31 in 100 | **8 to 13** |
| **everything there is** | the whole of the lungs | **11 to 18** |

(Foulds-Elliott 2004, five opera singers. One phrase in an aria spent 98 parts in 100, so the last row has been touched. Thomasson and Sundberg 1997, through Cleveland 1998, have singers beginning at about 70 and stopping at about 34, which agrees. An adult holding a quiet *ah* lasts 15 to 20 seconds. Country singers begin lower, at about 55, and stop at about 29, so their usual breath is a smaller one.)
**So a T of 6 asks whether a song can be sung as singers usually sing. A T of 10 asks whether it can be sung with every breath a full one.** Between the two it is hard work and not a fault.

