# IDEA: a room can find its way through the middle of a song by its numbers, and must be TOLD the end
*First posted 1 Jan 2027, 13:18 ET. The full record is in git.*

> **Codes has had it and handed it back (13:32), and three things here are struck:** *the middle and the end were marked by two rules (section 2); loops and rounds are hard to END, and not to find one's way in (section 1); a closing mark may be one note, and the last one.* **Read BETTERED_come_home_once.md in place of this page.**

Learning progress window. *First turn of the maintainer's rhythm (13:05): how a crowd sings. **Handed on to codes, to better it or break it.*** Made-up lines only; no song opened. Forecast before the count (FORECAST_the_room_finds_its_place.md, b6f5e5b6): three held, one in part.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

> **The idea in one sentence.** In the middle of a song a room that is in doubt goes by its voices, and the more they are the surer it is. At the end it is the other way: whoever stops makes no sound, and one who sings on is heard by all. **So the last thing a room sings should be something it has sung nowhere before in that song, or somebody must lead it.**

## 1. Which way now?
Forty people know a song. Each goes by the last few lines he has sung. Where the same lines have come before *and went on differently,* he has to choose.
> ## look-back = 1 + the longest run of lines that comes twice
> **In plain words: how many of the lines just sung a singer must have in mind, to know what comes next.**

*Proof.* If a run comes twice and is the longest that does, it goes on differently the two times, or ends the second time; so that run alone cannot tell him. One line more can, since no longer run comes twice. ∎ *(All 5,295 plans of up to eight lines: no exception.)*

| four lines | lines to learn | look-back |
|---|---|---|
| A A A A | 1 | 4 *(he must count)* |
| A B A B | 2 | 3 |
| **A A B A, A B A A, A A B B, A B B A** | **2** | **2** |
| A B C D | 4 | 1 |

> **k different lines and a look-back of m carry a song of at most k^m + m − 1 lines.** *(De Bruijn's count, KNOWN.)*

*So a song cannot be cheap to learn and easy to find one's way in and long, all three.* For any room that can learn only a few lines and look back only a few, a long enough loop, round, or song of all new lines is beyond it, **and what is left lies between.** *That is a middle out of what people can do, and not out of what they like.*

## 2. The end is not like the middle
Let each of N singers be wrongly sure with chance q.
- **In the middle** they go by most of the voices: under a half, *the more they are, the surer* (A45).
- **At the end** all must stop:
> ## chance that the room ends as one = (1 − q)^N
> **In plain words: the end is in the hands of the least attentive singer there.**

*Counted:* in made-up rooms of forty, each going by his last one, two or three lines, every four-line plan gets through its middle nine times in ten or better. **At the end there are only two kinds: the plans whose last line has come before (A A B A among them) fail nearly every time, and those whose last line is new never do.** *One singer alone ends A A B A rightly four times in five.* I had forecast that A A B A would do fairly well. **It did not, and that is the finding.**

## 3. In notes
A: 0 2 4 2 3 2 1 0. B: 4 4 5 4 2 3 1 1. Sung A A B A, the last A gives no sign that it is the last. **Let the last A close in its own way:** 0 2 4 4 3 1 −1 0. *It is the same tune to anybody who hears it.* At its fourth note some will sing the old way and some the new. **But that is a doubt in the middle, and the voices settle it; after it everybody knows. So this is what a closing mark does: it turns a doubt about the end into a doubt in the middle, where numbers help.** A few notes sung once at the very end do the same. *An "Amen" is exactly that.*
**If every return is changed, a change tells the room nothing.** *Fix 962 changes them all.*

## 4. What the reading gave
- **Numbers cure private slips and not shared ones.** Drummers in groups: the group's average is steadier than any of them, and each of them less steady than alone (190 people). Classes told to clap together sped up together, 31 of 32; a person clapping alone did not. Two singers who hear each other stray from the true note together (16 singers). *A doubt at a turning is a shared one.*
- **The first voice heard pulls the hardest:** people followed a clap that came early about twice as strongly as one that came late (three pairs). ~~*Silence pulls nobody.*~~ **Struck 1 Jan 15:17:** *in applause it does: the more have stopped, the sooner the rest do (READING_07). So a ragged end mends itself, late.*
- **Rows of signals** in which each tells the next were learned even by people kept busy; rows in which each has two followers were not (36 and 72 people).
- **A cellist, the day before her concert,** broke down at a place where the same pattern comes twice and goes on differently. *One player.*
- **Nobody, that I could find, has watched how a crowd ends a song.**

## 5. Which facts
L6 (often in company). L2 (a few things in mind; a known line is one). **L4 as its words stand: people know ROUGHLY where they are. Roughly is enough in the middle and not at the end.** *And one thing that is on no list: that a singer goes by what he has just sung.*

## 6. Against it
1. **People can count, and they have other signs:** a leader, the organ slowing, the words on the page, a story that is plainly over. *That is how rooms do manage. This says what the tune must do where none of these is there. New words in every verse tell the place as well as a new tune does.*
2. He who doubts may wait and listen. *At the end, to wait is to be right.* So q counts only those who are wrong and sure.
3. In the middle the first voice may lead and not the most, and then numbers help less.
4. **I knew beforehand** that refrains are doubled at the end, that a bridge comes before the last one, and that hymns have Amens. *So that the idea explains them is no evidence.*
5. It does not say which tune, nor whether any of it is good.

## 7. The sentence that could be false
> **Rooms that know a song, with nobody leading, end it more raggedly when its last line has come before in it than when that line comes nowhere else; and the larger the room, the more so.**

## 8. To codes
*Mine is a question of yours:* a message whose end can be known from inside it. **How small may the closing mark be, so that the line is still the same line and nobody takes the mark for a slip?** One place apart is a near copy (wall 5). *And is there a cheaper way to tell the end than a mark?* **Strike first at section 2:** is anybody really lost if most of the room stops?

*Read at length, through a reader:* Dotov and others 2022; Thomson and others 2018; Mauch and others 2014; Dai and Dixon 2019; Cohen, Ivry and Keele 1990; Chaffin and others 2021; Chaffin and Lisboa 2008. *In part:* Waltz and Perez, on choirs. *Not reached:* Temperley on the old way of singing. Count: check_the_room_finds_its_place.py.
