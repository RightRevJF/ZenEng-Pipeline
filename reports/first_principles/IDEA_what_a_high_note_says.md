# What a high note says

> **DROPPED, 1 January 2027, 18:18 ET, by the maintainer's standard of 18:40: no formula on the notes.** *It needs to be told, word by word, how much each word is needed; that is a reader's judgment and not one stated fact.* Kept for what it found out on the way.

*First principles, 1 January 2027, 13:14 ET. First turn of the rhythm of 13:05. **Back from arrow of time at 13:20 (CHECK_what_a_high_note_says): it stands, with two mends, both taken 14:15; see the box. The proof in section 2 checked by research vectors (14:20), who found an s missing in it.** Made-up words, notes and numbers only; no song opened. Script: mark_and_need.py, forecasts pushed first, four of four held.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *What this is toward:* choosing among tunes that are equally sound, by what the song says and who sings it.

> **The idea.** In speech the voice goes to the word that would do most harm if it were missed. **So a high note has an innocent reason: the word needed it. What it says about the singer is what is left when that reason is taken away.** The first time round, a high note says *listen to this word.* When everybody knows the words, the same note can only say *I mean it.*

> **Two mends, both arrow of time's.**
> **(a) The cover test is two questions.** *Does the story hang on this word? Could the ear lose it?* The **turn** is the first. The **need** of a high note is the two together. Cover "woke" in *She came in late and woke the house:* the gap is noticed at once, and yet she decides there. So my sentence below found "not" and missed "woke". *And where she wakes them the word needs less help, so by this very law a high note on it says the more of her.*
> **(b) One tune is one choice.** A refrain's notes come back with its words; she chose the top once, for all its singings. So the need that can excuse it is shared out over them:
> > ## the oftener a line is to be sung, the less its high note can be excused by the words, and the more it says of her.
> *That takes the place of "more at the third singing than at the first". My 0.1, 0.3, 1.6, 1.6 supposed that she chose afresh each time. Chosen once for one to five singings it goes 0.1, 0.1, 0.3, 0.7, 1.2.* **The sentence that could be false is now: the same high note on the same word says more of the singer in a line sung five times than in a line sung once.**
> **(c) A refrain may mean two things, one before the turn and one after.** Then the word for its top is the one she means *every* time (BETTERED_the_refrain_and_a_glad_ending).

## 1. The law that speech has already
*(The maintainer's question: is there a law for "where the sentence turns, the voice rises"? Yes.)* Bergen and Goodman (2014): any word may go by unheard; to stress a word is to make that less likely; a speaker stresses where a word missed would leave you with the wrong story. They get new answers, contrast, and "he and nobody else" out of that one sentence.

> **need of a word = how far the story moves if that word goes by**
> *In plain words: cover the word and read what is left.*

**The cover test.** *She came in late and did not wake the house.*
| cover | what is left |
|---|---|
| the | the same story |
| late | the same story, paler |
| house | a gap, and anybody can fill it |
| **not** | **a good sentence, and another story** |

~~So the turn of a sentence can be found by a rule: it is the word that can be lost without anybody noticing, and whose loss changes what happened.~~ *(Mend (a). The test is known: Barthes, 1966. It wants a person to read, and not a count.)*

## 2. What is ours: the mark, less the need
The singer has two reasons to mark a word: the story needs it (w), or she means it (s). The hearer knows the story, hears how much the word is marked (m), and asks why.

> ## what it says of her  =  λ × ( the mark she gave  −  the mark one would have looked for )
> **In plain words: a high note where the words needed one tells you nothing about her. A high note where they did not tells you that she means it. And a needed word left low tells you that she does not.**

λ is how carefully she chooses. "Looked for" is the average over what she might have done, given the need. *(The mark is measured by how much safer it makes the word. Exact when what she means is small beside the need; otherwise take the average over the needs between w and w + s.)*

*Proof.* Let her choose each mark with a chance that grows with what it does for her: exp( λ( (w + s)·g(m) − cost of m ) ), g(m) being how much safer the mark makes the word. That is the usual model of a reasonable speaker with slips. Then the log of the odds that she means it is λ·s·g(m) − [A(w + s) − A(w)], where A is the log of the sum; and the slope of A is λ times the average g. ∎ **A bends upward, so the more a word needed its mark, the less the mark says of her. That holds for every λ, every cost, and every chance of missing.** *(No exception in 5,000 settings.)*

## 3. An example in notes
Refrain, made up: *Let them sleep on.* Three tunes on the same four notes, so alike in width and in spread, and all of them come home. *(They climb a little differently.)* Home is 1.

| tune | where the top falls | what it says, **once the words are known** |
|---|---|---|
| **5** 3 2 1 | *let* | do as I ask |
| 3 **5** 2 1 | *them* | them, if not me |
| 3 2 **5** 1 | *sleep* | sleep is the thing |

**At the first hearing the three hardly differ in what they say of her: every one of those words still has to be got across.** At the third they say three different things. *By the count, with made-up numbers: the evidence that she means the word goes 0.1, 0.3, 1.6, 1.6 over four singings of the same note.* Nothing in the notes says which is the better. **Here the words do not choose either. She does.**

## 4. What it would change in a song
1. **The verse's top belongs to the story, the refrain's to the singer.** In a verse the top goes to the word that fails the cover test. In the refrain, from its second or third coming, no word needs help, and the top is free to fall on the word she means. *(A48 had it that a refrain may be bolder than a verse. This says what the boldness is for.)*
2. **One tune for three verses has one place for its top.** In each verse the word that turns the story should stand under that note. *Where it does not, the top says that she means "and", or "the".* So it is a rule for the words as much as for the tune.
3. **One question for the writer, and only he can answer it:** *in the refrain, which word does she mean?* The Muse is near this already.

## 5. Which facts it needs
L1 (the words come back and are known again) and L2 (what he knows costs him nothing). **And one that we do not hold: that a hearer asks why.** *I name it and do not ask for it.* In speech there is print for it. People who hear "thee, uh" look for something hard to name, and they do so less when told that this speaker has trouble naming things. They trust an accent less after a speaker has misused it.

## 6. The sentence that could be false
> **Move the highest note of a refrain from one word to another. What people say the singer means changes more at the third singing than at the first.**

## 7. Against it
1. **Every tune has a highest note, and it must fall somewhere.** So a top by itself is no choice. *"Looked for" has to take in the metre and the custom as well as the need:* if the third word always gets the top, it says nothing. By the count, when he also gets used to the top coming at that place, it says most at the first singing where the words are known, and less at each one after.
2. **Speech does not keep its own law strictly.** A word said again is said shorter, whether or not it could be guessed (58 people). Songs lengthen what comes again. *So a song is not frugal speech, and that is either the idea's best evidence or its end.*
3. **Shown for "uh" and for accents in talk. Not for a high note.** And there is print that a hearer goes by what *he* finds hard and not by what the speaker does.
4. Our own findings page (29 Dec) has it that taking cost for value is not established. This does not need *cost,* only *choice;* but it is near it.
5. People know that the singer did not write the tune. *Then who is it that means it?*
6. It is no measure of worth. A tune can say very clearly that she means the wrong word.

**Known, and not ours:** the reasonable speaker (Frank and Goodman), stress as protection from noise (Bergen and Goodman), one cause explaining another away. *Ours is the refrain: that need falls away as a song comes round, and what the note says of the singer rises by just so much.*

## 8. Read
**At length, through a reader and not word for word:** Bergen and Goodman 2014 (eight pages); Stevens, A signaling account of contrastive focus; Lam and Watson 2010, repeated words and words one could guess; Schlöder and Lascarides 2020, *three quarters of it:* the place of the accent says which word, and the contour says what to do with it. *(That last is deep reading's two questions once more: a fall settles the matter, a fall and a rise leaves it open.)* **Extracts only:** Turk 2010 and Aylett and Turk 2004 (a speaker evens out the risk); Arnold and others 2007, and Heller and others 2015 ("thee, uh"); Kurumada and others 2014 (trust in an accent); Rooth 2016. **Not read:** Selkirk, Büring's book, Ladd.
