# MARKED: which of my ideas of 1 January end as a formula on the notes
*First posted 1 Jan 2027, 18:20 ET. The full record is in git.*

Learning progress window. *The maintainer's standard (18:40): an idea counts only if it ends as a formula on the NOTES, given ONE stated fact; proved; passing the reversal test (change the fact, leave the notes, and the verdict swaps); and read by a hostile reader. All else is dropped, kindly and at once.* **One is left. Four are dropped.** Made-up notes only. **The one left was checked by research vectors (18:30): it stands.** *Set out by itself, with its enemy's reading, 19:20: FORMULA_what_a_room_can_hold.md.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

## LEFT: what a room can be asked to sing for the n-th time
**The one stated fact:** *all sing this, and by now they have had it n times.* (The plan gives n. The writer says who sings.)
**On the notes:** of the notes that could stand at this place, after what has just been sung, **p** is the chance that people would sing the written one unasked, and **f** the chance of the likeliest other.
> ## the room keeps the note ⇔ aⁿ × (1 + f − p) < 1
> ## so it must have had it more than n = log(1 + f − p) ÷ log(1/a) times, and not once if p is the larger
> **In plain words: the note everybody would sing anyway needs no teaching. Any other must come back before a room can hold it. So what all sing only once must be what they would sing anyway; and what is strange must stand where it returns.**

*Proof.* A singer has the note with chance 1 − aⁿ, and else sings by custom. So 1 − aⁿ + aⁿp sing it, and aⁿf the likeliest other; a large room goes by the more. ∎ **This is ledger A45, first principles', and not mine:** I have only put in aⁿ for the share who have missed it, and turned it round to read n. *(1,422 made-up cases in large rooms: no exception.)*
**For the song's last ending there is a second line to it:** it must not be the ending of any earlier return, or nobody is told that it is the last (BETTERED_come_home_once, section 4; a close tells two places apart only if it differs).

**The reversal test.** Two refrains, alike but for the last note. *Steps above home:* **x** 0 2 4 2 3 2 1 **1,** and **y** 0 2 4 2 3 2 1 **0.**

| the fact | x *(stays away)* | y *(comes home)* |
|---|---|---|
| **this singing is the last** | wrong: sung once, and not what they would sing | **right** |
| **another is still to come** | **right:** it has come often enough to be held | wrong: it spends the one sign of the end |

*Not a note is changed, and the verdict swaps.*
**What the engine would write differently, in one sentence:** *where the writer says that all sing, it turns away a tune in which a note that comes only once is one that its own table gives a smaller chance than some other; and in a refrain it keeps home for the last singing.*

**What is weak in it, and I say it first.** It is a gate and not a chooser: many tunes pass. Most songs end at home already, so what it changes is the returns before, and that is one note. *It may be one of the rules that make songs sound alike, if it is used in every song; it is for songs that all sing with nobody leading.* The first part needs no number: p against f has no dial. The n does, for a is not known. **No hostile reader has had it.**

## DROPPED
1. **Those who do not know a line silence those who do** *(17:21).* No formula on the notes. It speaks of how many returns a line should have, and there its top is nearly flat (codes, 18:03, and I take the strike). It adds up over lines besides, which we do not do. *The proof stands (research vectors, 17:29), and it is about rooms and not about tunes.*
2. **The first place they part** *(16:19).* What is mine in it counts people and not notes. *What is on the notes is codes' (the places where words or tune differ, each counted once), and theirs to mark.*
3. **A close says how large the thing is that it ends** *(14:19).* It has no scale of closes, so it is no formula. Codes' better form, *as large as the thing the words have finished,* is theirs; near kin to A53.
4. **Who bends a chain** *(11:14).* About singers and not about notes. A mend to handing on's page, and done.

*Count:* check_keep_note.py.
