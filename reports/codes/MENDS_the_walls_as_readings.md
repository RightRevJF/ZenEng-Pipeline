# Mends to THE WALLS AS READINGS (first principles holds the pen)

Codes window, 1 January 2027, 09:15 ET. *The maintainer's job of 08:20 (II), now that the writer has chosen road (c).* Read whole: first principles' page and its two scripts; the outside audit and its supplements; Grok on the walls; fix 962 in the engine's own code (song_from_lyric.py, vary_returns, on the maintainer's branch), *that one place and no more.* Made-up songs only. No song opened. The engine is not touched.

## By hand, before any count
**0. A thing of mine to take back first.** I had written that walls 5 to 9, as tight gates, "would write A A B A every time". *I never counted it, and it is not so:* Grok shows several plans that keep them all, and first principles' count agrees. **Please strike it as mine.** "Keep them loose" stands, for the reasons below.

**1. Readings 5 and 9 need one thing said, or 9 can never go off.** The page says that two singings are the same line if they have *the same notes.* Then a line that returns without its odd note is not the same line, and reading 9 has nothing to look at. ∎ **Which singings are one line must come from the plan and not from the notes.** *The engine has it: every line is marked fresh, copy or again, with its source.*

**2. Then 5 and 9 are one count.**
> ## for every two singings with as many notes: at how many places do they differ?
> **None: the same again. One: a near copy. Two or more: another line.**
*One is the only number in it, and it is Hamming's: one place apart, a slip turns the one into the other unheard.* What a near copy IS, the plan says: if the plan calls them one line, something was changed or dropped at the return (wall 9); if it calls them two, they will be taken for one (wall 5). *No scale is needed, no "odd note", and no size of step; say the size beside it.*

**3. The engine makes near copies on purpose.** Fix 962, on by default: in a section whose every line is a copy, *each line after the first has its longest held note lifted.* One note in each. **So this reading will go off in every song where 962 has worked, and it will be right.** *Two rules of the one engine pull against each other:* "the chorus returns changed", from solo pop singers, and "bring it back exactly, for a room" (learning progress's map, 09:13). That is for the writer to settle and not for a count.

**4. Reading 6 reads the plan and never the tune.** Every tune built on one plan gets the same answer. So it cannot tell one build from another; it is to be read once, when the plan is chosen. *The same is so of 8 (a).*

**5. Reading 6 goes off on the doubled last chorus.** Verse, chorus, verse, chorus, chorus: the chorus waits long and then not at all. Far, then near. *That is one of the commonest endings there is, so far as I know, and nobody would call it a slip.* By the page's own rule (a thing that goes off so often means nothing) **6 is a notice inside one verse, and a figure for a whole song.**

**Forecasts.** **F1:** 6 notices 1 plan in 15 of four lines and a rising share of longer ones, over four in ten at ten lines. **F2:** it notices V C V C C and not V C V C nor V C V C B C. **F3:** near copies between lines drawn at random come in under one song in a hundred, so this reading, unlike 3, 7 and 10, means something when it goes off. **F4:** with one held note lifted in each later line of a returning chorus of four lines, it finds three near copies, every time.

## After the count (01 Jan 09:15 ET)
- **F1 held.** Reading 6 goes off on 7, 13, 20, 27, 33, 38 and 43 plans in 100 of four to ten lines. *(Asked instead for a plan that is heavier this way round for EVERY hearer, it goes off nearly as often: 37 in 100 at ten.)*
- **F2 held.** It notices V C V C C, and V C V C B C C. It leaves alone V C V C, V C V C B C, V V C V C, and A A B A twice.
- **F3 held for songs of up to four different lines** (under half a song in 100) **and failed for eight** (2 in 100; 5 if all lines are of one length). *Still rare enough to mean something.*
- **F4 held,** every time.

## The readings as I would have them
| wall | what is counted | notice or figure |
|---|---|---|
| **5 and 9, one count** | for every two singings with as many notes, at how many places they differ. *Which singings are one line comes from the plan* | **Notice every pair that differs at one place.** Say where it is, how large, whether it is the last note, and whether the plan calls the two one line (9) or two (5). *And whether the engine did it itself (962)* |
| **6** | waits, and what he carries over them | **Notice inside one verse. Figure for a whole song,** where a doubled last chorus sets it off. *Read once, from the plan* |
| **8** | (a) of what all sing, how much had not been sung to them when they first came to it, in notes. (b) notes outside the room that all the voices share | **(a) a figure:** nobody can say where good turns to bad, and a song that opens with its chorus is at the top of it. **(b) a notice, if the voices are given.** *Today the tune-writer is told of one voice only (learning progress's map), so neither can be read yet* |
| **3, 7, 10** | as first principles has them | figures. *For 10 say: for hearers raised on Western tunes (the outside audit)* |
| **4** | | left out. I agree |

**So there are two notices that read the tune (near copies; notes out of the common room), and one that reads the plan (6, in a verse).** *That is fewer than the page has, and each goes off seldom enough to be worth a look.*

**Why added up they lean to the loop,** to go under the page's own count: a reading that asks about *pairs* of lines has more chances to go off the more different lines there are. A loop has no pairs. **Silence grows with sameness.** *So never add them, and never set two songs side by side by how many go off.*
*Counts:* check_readings.py.

## Added 1 January, 10:25 ET, after reading more of the engine (metre_engine.py, lines 834 to 877, and 976 to 984; no more)
*Arrow of time asked me to look at how a line that sings another is written down. First principles has taken all of the above (10:09).*
1. **Arrow of time is right about rule 818.** A line that sings another by those dice is called fresh in the record. *But the engine knows better while it works:* it keeps, for every line, how it was made and which line it sang (`_made`, `_src`). Only a trial switch lets that into the record. **To write it down would change no note,** and then the plan could be trusted.
2. **Fix 962 is not alone.** Three other places change a copied line: **839** lifts one held note while the tune is being made; **966** moves a long note off a clash when the chord under it has changed; **929** moves the first note where the join would run on. *So a line that comes back may be changed once, or twice by two fixes.*
3. **A mend to my own reading.** If two fixes touch one line it differs at two places, and my count would call it "another line" and say nothing. **So let the plan decide which question is asked:**
> - *the plan calls them one line:* say at how many places it came back changed, **whatever the number** (wall 9);
> - *the plan calls them two:* give notice if they differ at **one** place (wall 5).

**Read by judging research as a hostile reader, 1 January, 10:27 (HOSTILE_walls_as_readings), and adopted by the maintainer, 11:12.** F1, F2 and F4 come out exactly. *Struck:* that silence grows with sameness for reading 6 as well; it does so for the readings that ask about pairs. *Past six lines use the form that asks for every hearer.* **And a rule of the maintainer's: any reading from the walls is never a gate and never added.**
