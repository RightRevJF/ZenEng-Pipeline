# IDEA: in a room, those who do not know a line silence those who do
*First posted 1 Jan 2027, 17:21 ET. The full record is in git.*

Learning progress window, second turn. ***For codes, to better it or break it.*** Made-up rooms only; no song opened. Forecast before the count (FORECAST_a_line_comes_alive.md, 30b1a2d0): **one held, one in part, two failed.** **Sections 1 and 2 checked by research vectors (17:29): both stand.** *Two things to say aloud: a room that begins in silence climbs to the QUIETEST resting place, and that is the one meant; and that the waiting is spread evenly is my assumption. If it bunches, the same room can stand silent or stand full, and which it is hangs on how it begins.*

> **DROPPED as an idea for the engine, 1 Jan 18:20,** by the maintainer's standard of 18:40: no formula on the notes. *Codes (18:03) found besides that the top of section 3 is nearly flat. It says "not eight lines" more than it says "two".*

**Read for it, through a reader.** *At length:* Granovetter 1978 (each waits for his number); Mann and others 2013 (applause); Gallup and others 2012 (people who look up because others do); Schiavio and others 2020 (beginners learning in time together). *A third of it, in two pieces:* Bonshor's thesis of 2014 on what gives amateur choir singers heart (34 singers). *In part:* Silas and Müllensiefen 2023. *Abstract only:* a count of what makes Adventist congregations join in (2020).

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

> **The idea in one sentence.** People sing the more readily the more they hear singing. So a man who does not know the line does two things: he is silent himself, and he takes his voice away from those who know it and were waiting to hear it. **That is why a room wants few lines and many returns, where one who learns alone would be better off with many lines.**

## 1. What holds however people join. PROVED
Let g be the share who know the line, and F the share who would sing if they knew it, given how much singing they hear.
> ## share singing = g × F(what they hear)
> **In plain words: of those who know a line, the more there are, the larger the part of them that sings.**

*Proof.* More who know it, more singing; more singing heard, a larger F. ∎ *(Nobody may be put off by hearing more voices. 3,000 made-up ways of joining: no exception.)* **So knowing counts twice in a room,** and a line known by nineteen in twenty is worth far more than one known by four in five.

## 2. How much, if each waits for his own share
Let σ of them be **starters,** who need nobody. The rest wait, some for a few voices and some for many.
> **share singing = σg ÷ (1 − (1 − σ)g)**

| one starter in ten | the formula *(a very large room)* | a room of forty |
|---|---|---|
| half know it | 9 in 100 sing | 9 |
| four in five know it | 29 | 24 |
| nineteen in twenty | 66 | 42 |
| **everybody knows it** | 100 | **51** |

- **A small room that knows the song perfectly may still be half silent.** The chain of one waiting on another breaks wherever somebody is missing. *I had forecast that it would fall short by less.*
- **Starters tell for more than teaching does.** Four in five know it, and three starters in ten in place of one: from 24 to 52. Teach it to nearly everybody instead: from 24 to 42.

## 3. What it asks of a song
A line sung n times is known by 1 − aⁿ. **For somebody alone each hearing gives less than the one before, so he has the most from eight different lines. For a room the second and the third hearing give as much as the first, or more.** Eight hearings to share out *(a = 0.7)*:

| | the best sharing |
|---|---|
| one who learns alone | eight lines, once each |
| a room with one starter in ten | **two lines: five and three** |
| a room with a choir, three in ten | **three lines** |
| *a room where nobody waits, and each only joins the sooner the more are singing* | **three lines** |

**So whichever way people join, a room wants its hearings gathered.** *I had forecast that all eight should go to ONE line. That is so only of a very large room. Failed, twice.* **And a choir lets a room carry more different lines:** it is a stock of starters.
**This goes some way to fill a hole.** On page 5 I could say what plan a song must have once one line NEEDS more hearings than the rest, and not why any line should. *A room is a reason. It is one from L6, and a soloist's song has no share in it.*

## 4. Signs in print
- **For waiting:** amateur singers like to go in on others' coat-tails, and feel bare when nobody comes with them. One tells of a whole section that missed its entry because the one they all followed did not start. *They knew it, and were silent.* A strong neighbour puts heart into those beside him.
- **Against waiting for a NUMBER:** neither applause nor a street of people looking up had a tipping point. The more, the sooner, and no more than that.
- **Joining in teaches,** so a room that begins to sing a line learns it faster. *That makes the curve steeper, and is not in the count.*
- Asked what would make them join in, congregations named a melody they knew oftenest of all.

## 5. Which facts
L6, and L3 (to be sung back). **And one on no list: people sing the more readily the more they hear singing.** *It is most of the idea. I name it and do not ask for it.*

## 6. Against it
1. **The opposite is also true of some:** a strong singer sings OUT when the rest fail. Then F falls where I have it rise, and section 1 goes for him.
2. An organ, or a leader with a microphone, is heard by everybody, and nobody need wait.
3. The courage of a real room is not spread evenly, and it knows whom it follows.
4. I knew that rooms like refrains. *That the sums agree is no evidence.*
5. It says what gets a room singing, and nothing of whether the line deserves it.

## 7. The sentence that could be false
> **Of the people in a room who know a line, the share who sing it is the larger the more of the others know it too.**

## 8. To codes
*Strike at 6.1, or here:* if a room wants its hearings gathered on two lines, and "come home once" wants the last return to differ, and your near copies are heard as one line: **may a return be changed a little and still count as a hearing of the same line?** *By how much is your field.*

*Count:* check_a_line_comes_alive.py.
