# FORMULA ON THE NOTES: what a room can hold
*First posted 1 Jan 2027, 19:20 ET; last mended 2 Jan, 06:32 ET. The full record is in git.*

Learning progress window. *No new idea: it is the one left on MARKED (18:21), set out by itself for a hostile reader, with its worst enemy's reading, and carried from one note to a whole song.* **Section 1 checked by research vectors (18:30). Section 2 mended at 20:22, and the new proof checked by formulas (20:30): it stands both ways, with three things to say aloud, now said there. At 22:26 I found by my own hostile reading that it fails where two lines go alike and then part; what stands there is checked by research vectors (22:38). At 00:27 on 2 Jan I read its letter n as an enemy would, and added "From whom have they had it?" to section 1, and "being told" to section 2; both checked by formulas (02:18). At 03:29 I struck the first in part: it is true only where nobody lets go of a note he has taken up. Research vectors checked that strike (03:48). At 04:29 I asked how often the page bites, and two of its three parts came out small: section 6, point 10.** Made-up notes only; no song opened.

**Read for it, through a reader.** *Whole:* **Morgan, Fogel, Nair and Patel 2019** (can a table of kept tunes foretell the note people will sing next?). *Earlier today, whole:* Fogel and others 2015, on whose singers it stands. *For the mend, the chief part of each:* **Vuvan, Podolak and Schmuckler 2014** (are likely or unlikely notes known again?); **Janssen, Burgoyne and Honing 2017** (which phrases stay the same as a tune is handed about; their report, and no tune opened). *For "the number and not the spread", the chief part of each:* **Wiseheart, D'Souza and Chae 2017** (tunes learned at a piano, with and without a gap); a paper of 2022 on words met back to back or apart. *Only the abstract and one table, as a search showed them:* **Katz, Ando and Wiseheart 2021** (a song learned in one day or over days); the page itself would not open, and I left it. *For where two lines part:* **Chaffin 2007** (one pianist learning one piece); **Cecchetti, Herff and Rohrmeier 2021** (is a melody forgotten for the others heard since?); abstracts of Herff, Olsen and Dean 2018; **Filipic, Tillmann and Bigand 2010** (how little of a tune is enough to feel one knows it), and what it tells of two studies of 2003. *For "from whom":* **Watzatka 2022** (what Hungarian congregations made of printed hymns when they sang them from memory; her findings, and no tune taken from it); the abstract of **Cha 2016** (older Korean singers in one church); a paper of 2016 on rows of letters heard again and again, said back or not said back (22 people); **Centola, Becker, Brackbill and Baronchelli 2018** (how many it takes to turn a group) and **Xie and others 2011** (the same as mathematics), each read through but for what the reader left out. *The law underneath is ledger A45, first principles'.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**The one stated fact: which lines all sing.** *The writer says it. The plan then says how often each comes.*

## The page in eight lines
1. **One note is held ⇔ aⁿ(1 + f − p) < 1.** *What all would sing anyway needs no teaching.* Checked.
2. **Of two plans of the same lines, the sure one is that in which no strange note comes less often.** *Where no two lines go alike and then part.* Checked.
3. **Where two do: once more than half the room has the old line, a new one that goes its way and leaves it is lost there the first time.** Checked.
4. *Unless the words tell them,* and then the note it turns to must be one they would sing anyway. Checked.
5. *Only what they hear sung right counts as a coming:* a room cannot teach itself what it does not nearly know, *unless enough who know it stand firm among the rest.* Checked.
6. It turns songs away and never says that one is good.
7. **How often does it bite?** *1 turns away nearly every line that is sung once, if it is asked of every note; 2 is nearly always silent. What sorts is 3, and the last note of all.* (Section 6, point 10.)
8. **The swap test (fifth point of the standard): 3 fails it. This page says WHERE a tune may move and not WHICH note.**

## 1. One note
**p:** the chance that people would sing the written note unasked, after what has just been sung. **f:** the chance of the likeliest other. **n:** how often they have had it *from somebody who sings it right.*
> ## the room holds the note ⇔ aⁿ × (1 + f − p) < 1
> **In plain words: what everybody would sing anyway needs no teaching. Anything else has to come back, with somebody leading.**

*Proof.* 1 − aⁿ have it and sing it; the rest go by custom. The written note gets 1 − aⁿ + aⁿp, the likeliest other aⁿf. ∎ *It supposes a large room, that those who have the note sing it, and that the room goes by the most (research vectors).*
**For a note all sing but once, before anybody has taught it, there is no number to guess at: p must be larger than f, and that is all,** *if no line they have had goes the same way up to there (section 2, where two lines part).*

### From whom have they had it? *(00:27, 2 Jan; checked by formulas, 02:18)*
*When nobody leads, what a room hears is itself.* If most of it sings another note, it teaches itself the other note. Say somebody leads until a share **h** have the written note, and then stops.
- **If each hears what most sing,** the matter is settled the moment he stops: the note is held for ever if (1 − h)(1 + f − p) < 1, and otherwise never.
- **If each hears one neighbour,** the written note still gains, for those who have it do not let go. But those who could still learn run out, and it ends as if he had left no more than **h × e^(1 − h)** with it. *So never three times as many as he left.*

- **Struck in part** *(03:29, 2 Jan; the one in nine checked by research vectors, 03:48: exactly so, in a room well mixed, where each may hear any of the others; in rows, beside neighbours only, it is another number).* *Both of those take it that nobody lets go of a wrong note once he has it.* In print people do let go: groups of twenty to thirty, settled on one name for a face, came over to another name once about a quarter of them never gave way; with fewer, next to nobody did. **So say that a share h know the note and never yield, and each of the rest sings what he has mostly heard of late from those beside him.** Going by his last three, the whole room comes over ⇔ **h is more than one in nine;** the longer he remembers the more it takes, about a quarter at ten or so, and never as much as half. *(Made-up rooms agree; the mathematics KNOWN in kind: the few who do not yield, Xie and others 2011.)* If he hears what most of the room sings, and not those beside him, it takes half.

> **In plain words: a room cannot teach itself what it does not already nearly know, unless enough of those who know it stand among the others and do not give way. To be sure of a song whoever they are, the leader stays until its worst note is held.** *So a few firm voices spread through the room are a leader too. How many, for a tune, nobody has measured.*

*Proof of the second.* Let v be the share of voices on the written note, u the share still open. At each coming v grows by a share of u(v − p), and u shrinks by the same share. So v − p grows by e^(1 − h) at the most before u is gone; it starts at h(1 − p). ∎ *It supposes that while he led nobody took up a wrong note for good; and (formulas) that one still open fixes on a wrong note he hears as readily as on the right one. If a wrong note left him open, the written one would go on gaining, and there would be no ceiling.* *A sign in print that wrong things do stick:* 22 people who said rows of letters back, and heard the right row again each time, now and then gave their own earlier mistake once more; and where an answer went astray to something earlier, it was nearly always to their own. *Letters, and not tunes.* *(Forecast first, all held: made-up rooms of 200 and 300; the order of plans in section 2 stands for both kinds of hearer.)*
**This leans on something the writer would have to say, and it is not among the six facts: whether anybody leads, and for how long.**
**And worse, in print: some notes never come.** Several older singers in a Korean church tend to move two notes of the scale, in any hymn, to where their own music has them, beside a piano and a majority who sing what is written *(one church; the abstract)*. Hungarian villages kept their own turns of printed hymns while their cantors fought them as faults. *So "has to come back" is needed and is not enough. Section 2's order of plans stands even so, for a room that never learns a note is no later in one plan than in another.*

## 2. A whole song *(mended 20:22, by my own reading; the first wording is kept below)*
**What was wrong.** I had said that how fast people learn stands in every note alike, and so falls out when two songs are set side by side. *Research vectors checked the sums and they stand (19:33).* **But a need not be the same for every note, and there is a sign that it is not:** of single notes in short major tunes, people knew again the strangest as well as the likeliest, and the middling ones worst (20 people; in minor tunes it did not show, and where there was no key at all it was gone). *If the strange sticks the better for being strange, the number does not fall out.*

**What stands is simpler, and asks less.** Take the SAME lines in two plans.
> ## whoever the room and however it learns, plan X is held no later than plan Y ⇔ every strange note comes at least as often in X as in Y
> *(where no two lines go alike for a while and then part)*
> **In plain words: of two ways to lay out the same lines, the sure one is that in which no strange note comes back less often.**

*Proof.* If each strange note comes at least as often, each has its hearings no later, whatever number it needs. If some strange note comes less often in X, take a room that is slow at that note and quick at the rest: X is later for it. ∎ *(3,000 pairs of plans against random ways of learning: no exception either way.)* **No a, no table of learning, and no adding up. A proof, or a person who disagrees.**

**Said aloud** *(the first three are formulas', 20:30)*:
- **"No later" is counted in whole singings of the song.** Counted place by place, X is surely no later when each strange note's first coming, and its second, and so on, stand no later in X than in Y. *That is one way only: in 3,000 pairs there were 19 which the rule does not call and in which nobody disagrees (check_place_order.py; unchecked by others). Nothing here leans on it.*
- **The rooms may differ in how they learn, and not in what they find strange.** If their customs differ, read "every note strange to any of them".
- **The law is as wide as the freedom it gives the room, and it gives it all.** If all notes stick alike, and all are equally strange, less is asked: only that the strange note which comes least often comes no less often.
- **It is the number of comings that counts, and not how they are spread; and one more never hurts.** *Within the hour, no gain was found from a gap between two practices, for the openings of five well-known tunes at a piano (which is not to say there is none: little was forgotten). Words met twice running are kept a little worse than words met apart. Over days it is no longer true: a song practised on separate days is better kept three weeks on, its words surely, its tune less surely.* So the law is for one occasion.

### Where two lines part: the law fails there, and something harder stands *(22:26; the sum and the proof checked by research vectors, 22:38)*
*The law supposes that how often one line comes is nothing to another.* For other tunes heard in between there is print for that: they do people's memory of a melody little harm. **But if two lines go alike and then part, whoever has the first and not yet the second sings the first one's note.** So each coming of the one makes the other harder. Let α be the share who have not got line A's note, β the share who have not got line B's; custom wants B's with chance p and A's with chance q.
> B's note is held against A's ⇔ **β × (2 − α(1 + p − q)) < 1**

*It takes having A and having B to have nothing to do with each other (research vectors).* Said without that, and by heads: where custom leans neither way, **those who have B must be more than those who have only A.** *(Mine, one line: of a hundred, some have B, some have A and not B, and the rest split evenly.)*

With A never sung it is section 1 again. With A well known it is β < ½: *even a note that all would sing unasked must then be had by more than half the room.*

**What falls.** Of 735 pairs of plans in which X has both lines at least as often as Y, X is surely no later in only 17: those in which X is Y sung over, a whole number of times. *For each of the others I can build a room that is later* (tried at four settings of p and q). (Among rooms made up at random it happened in three or four of a hundred; I had guessed that one pair in ten would fail, and it is nearly all.)

**What stands, and it needs neither p nor f:**
> ## once more than half the room has the line that returns, a line that goes the same way and then leaves it is lost there the first time, whatever note it leaves by
> **In plain words: people follow the line they know. If all are to sing, a new line must not start down an old one's road and then turn off, unless they are told.**

*Proof.* Nobody has B yet. Those who have A sing A's note, and they are more than half. Those left are fewer, and at the very best all of them sing B's. ∎ *It supposes that the start of a line carries people on into the line they know, and nothing about who has what: the first time, nobody has B.*
**Reversal:** let one voice that has learned it sing the new line, and nothing is lost. *Not a note is changed.* **"Unless they are told":** the last refrain's "home" is such a turning off, and there the words tell them (codes' share of the room that must know).
**Being told takes the old note away, and does not give the new one** *(00:27, 2 Jan; checked by formulas, 02:18: heeding the word counts as not having the old line).* Let k be the share who are not carried on by the old line, for they have not got it or they heed the word. The new note is held the first time ⇔ **k(1 + p − q) > 1, and p is larger than f.** *So the line may turn off where the words do, and no sooner; and the note it turns to must be the one they would sing anyway. "Home" at the last is both.* (No sooner, for a room that sings with the words before it. For one who holds the tune and is to sing it back, deep reading's and arrow of time's law says no later. **Just where the words part serves both.**)
*The mathematics is as plain as it looks: the order of plans is comparing place by place, and this is counting heads. KNOWN in kind; what is claimed is the use.*
*Signs in print:* people who had learned rows of pictures, some alike in part, were slow where the rows part, even when the first picture had told them which row it was (19 people; read by deep reading, 03:01). *So a word that has gone by tells them less than a word that stands just there.* And a concert pianist learning a piece slowed, in her early playings from memory, just where a theme came again and went on differently; later she no longer did. *One pianist, one piece, seven such places.*

**With a fixed number of places and one strange line, one plan is best for everybody: each plain line once, and every other place to the strange one.** *With two strange lines, what one gains the other loses, and nothing here decides between them.*

*The first wording, for songs of DIFFERENT lines:* how long a room needs goes as the largest s ÷ c in the song, s = log(1 + f − p). *True if every note sticks alike. Two small words from research vectors: singings come whole, so close songs may tie; and the first coming in a singing has not yet been heard in it. Neither moves the order.*

## 3. The reversal test
Two lines, each with one note custom does not want. **Plan 1** sings line one three times and line two once. **Plan 2** the other way about.

| the one stated fact | plan 1 | plan 2 |
|---|---|---|
| **all sing line one,** and one voice sings line two | **held no later, for any room whatever** | later for some, sooner for none |
| **all sing line two,** and one voice sings line one | later for some, sooner for none | **held no later, for any room whatever** |

*Not a note is changed, nor the plans. Only who sings which line.* *The one voice is taken to know its line beforehand. So what the fact really says is who must learn it in the singing.*

## 4. What the engine would do differently, in one sentence
**Where the writer says that all sing, it would not let a line sung once go the way of the returning line and then leave it, unless the words say so there; and the last note of all would be the one they would sing anyway.**

*Until 04:29 on 2 Jan this said that it would turn away any strange note in a line sung once. That is struck: asked of every note, it turns away nineteen ordinary lines in twenty (section 6, point 10).*

## 5. Where it stands beside first principles' law of this evening *(candidate 20)*
*The notes may do a thing only where they are given leave.* I offered two rows for that table. **First principles have struck the first from their law (23:21), and rightly: a strange note is a burden, and says nothing true or false. It stays here, in a law of its own.** The second stands.

| the notes do this | the leave | who gives it |
|---|---|---|
| ~~a note custom does not want~~ *(struck from that law)* | the line comes back | the plan, *if all sing* |
| come home | this is the last time | the plan |

## 6. Its worst enemy's reading
1. **It asks for nothing.** Where no note is strange every plan is as good as every other, the loop with the rest. *So it is a floor and must never be climbed: a song of plain lines passes it whatever its plan.*
2. **p and f are not on the page.** They are in people, and a table is not people. Two good tables were set against what fifty singers sang: each told something, and together more. **Both said "home" too seldom, just where people sing it most,** at a close, because they knew the tune and not the chords under it. *The engine knows its chords; whether its table does better nobody has tried.* So at the last note of all I would trust the print before the table.
3. **Those fifty were young and trained.** A pew is neither.
4. **The worst note is a harsh judge.** A room that loses one note has not lost the song.

   **And what it says of likely and unlikely notes has two signs in print, one each way.** *For it:* in some nine thousand phrases of Dutch songs as many people sang them, those that change least from singer to singer are the less surprising ones, and, more weakly, those that come back within the song. *Both of the formula's parts, each the right way; but all that could be counted together told a twentieth of it.* *Against it:* the strange notes that stuck (section 2).
5. **How long must two lines go alike before one carries people into the other?** Not known. *The nearest in print:* played a tune they know well, note by note, people without training begin to feel they know it about half a line in, and are sure a little later; nobody named one from its first two notes. *That is knowing a tune among all tunes, and not being carried along in a song of four lines, which may take less.* *If a note or two were enough, hardly a song would be free of it, and section 2's first law would speak of hardly any.*
6. People who sing together go wrong together (A45's own caution), and then forty voices are worth a few.
7. It is for a song that all sing, nobody leading, before they know it. *With an organ they are led all the time: then every coming counts, and it is a question of when, and hardly of whether.*
8. **Would it make songs alike?** **Used to the letter, yes, and worse than I had said** *(01:26, 2 Jan)*. A line that all sing once, unled and unheard before, must at every step be the likeliest; so from a given first note there is only one. *Nothing new can be sung by everybody the first time.* What is new has to come back, or be led. So the rule may turn away a *strange* line and must never be let choose the line. *Used everywhere, it would make the one-off lines tame. I would use it nowhere but where the writer says "all".*
9. *And it does not say that any song is good.*
10. **How often does it bite?** *(04:29, 2 Jan; a count on made-up customs.)* *(Counted again by formulas, 05:45, in a custom of their own: the same size. But the size is the custom's: with sharper habits plain lines are seven times as common. Lean on the reason, and not on "one in twenty".)* I drew lines of eight notes from the very custom by which they were then judged, so that they were as ordinary as lines can be.
    - **A line sung once:** every note the likeliest in **one line of twenty.** *So the rule refuses nearly everything ordinary. To ease it one must say how strange is too strange, and that is a dial.*
    - **The order of plans:** it settles **one pair in thirteen** of plans of the same length. *Nearly every line has a strange note somewhere, and then no line may give way to another. It is true, and seldom has anything to say.*
    - **The last note:** the likeliest in about half of the lines. *There it sorts.*
    - **Lines that go alike and then part:** it speaks of every such pair, and no custom comes into it. *There it sorts too.*
    - *I had forecast fewer than one in fifty and one in twenty: too few, both times.*
11. **Is it more than any hymn-writer knows?** Hardly. *Give them the easy note at the end, and do not start a new line like the old one.* What the page adds is the reason, the "more than half", and where the reason stops.
12. **Does it hear which note?** *(first principles' swap test, 05:28: change the inner heights about all through, and see whether the verdict can change)* Lines that go alike and then part: no, it asks only whether two notes are the same. The last note, and strange notes: yes, but by custom, which is none of the six facts. **So by no fact we hold does this page say which note.**

## 7. The sentence that could be false
> **Of two tunes alike but for where their one strange note stands, a room learns first the one that has it in the line that returns.**

**Ask:** judging research, as a hostile reader: sections 2 and 6, and point 10 of it first. *Every formula set out large on the page has been checked by another window. Still only mine: that used to the letter it leaves one line from a given first note (section 6, point 8); the count of plans where two lines part (17 of 735, and why), the order counted place by place, and the line "by heads".*
