# Map. What the engine does with the words

*Arrow of time, 1 January 2027, 09:15 ET. By the maintainer's order of 08:20 (III). A map, with no proposals. The engine as it stands on its branch (47759f3d) and the paper, version 56. No song opened, nothing run. **818 read the same way by codes (10:19); the rest unchecked, and research vectors is asked.** Section 8 added 10:13, at the maintainer's question.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

> **In short. The engine reads how the words sound and how many there are. It does not read what they say.**
> 1. Which syllables are strong and which words are small settles a good deal: where a note falls, how long it is, whether the tune steps up or down to it, and which finished tunes are turned away.
> 2. Which word a line hangs on, what the song is about, who is speaking and what rhymes: none of these reaches a note.
> 3. **Inside a verse, which lines share a tune is a throw of the dice, and the dice are the same for every song.** Only where the very same words come back do the words decide.
> 4. And where the very same words do come back, the engine changes one note in each later line that has a long one, on purpose.

## 1. What it uses

| From the words | What it settles in the tune | Where |
|---|---|---|
| how many syllables a line has | how many bars it gets | 230, 760 |
| each syllable's weight: small word, weak, strong. *Three weights and no more* | where in the bar it falls, how long it is, up or down from the word before, how the line's last note ends | 847, 879, 880, 885, 899 |
| the same words again, with the same count | the same tune again (but see 5) | 712, 780 |
| the name of the section | verse 2 sings verse 1's tune, line by line, and the new words bend it | 712, 882 |
| the title | its strong syllables are pulled to the beat twice as hard; fewer than half on the beat, and the tune is thrown out | 840 |
| how long the song is and how much its words repeat | how wide the tune must range, as a floor | 944, 954 |
| the whole fit of words to notes | a tune is passed over if it fits worse than nine old songs in ten, or is in the worse half of its own batch by length or by height | 881, 913 |
| a full stop, colon or semicolon inside a line | a rest there, *only when a song has a written design* | 749.301 |

- **The three weights are read in four-four only.** In three and in six there is no table for them. There the engine reads stress against the beat, and height inside a word.
- **How much the tune should repeat is worked out from the words and then not acted on.** The switch is off: it was tried more than once, and each time some other reading got worse.
- *The sizes of all these were counted in old songs or set by hand. None comes from a fact about listeners.*

## 2. What it asks for, and what it throws for
- **Asked of the writer:** metre, speed, voice, lead instrument, major or minor, style. *So speed and mode, which the paper says carry most of a tune's gladness or sadness, are typed in and not read from the words.*
- **Thrown for:** how far the chorus lifts, where the voice falls silent, whether blue notes are used. The throw starts from the title's letters. *Two songs differ here, but not because they are about different things.*
- **The written design** is where sense comes in today. A reader, and not the engine, reads the lyric and writes down its turn, its one highest word, its silences and the shape of a line. The engine then honours them. *The form also has a place for each line's kind (telling, reflecting, turning). I found no code that reads it.*

## 3. What it ignores
- **Which word the line hangs on.** "Love" and "chair" weigh the same. *It was tried, by taking the rarer word for the weightier: old songs hardly do it (29 in 100 beat their own shuffled words), and it was dropped (Window 179).*
- **What the song is about.** The paper has a whole page on it (10.21). I found no code on the engine's branch that reads it.
- **Rhyme.** Read while the lyric is written, and not when the tune is.
- **Who speaks, and to whom.** Notes beside a draft, and no more.
- **Which verses say a like thing, and which one turns.**
- **The later verses, while the first verse's tune is being made.** It is made for verse 1's words. The others are fitted to it afterwards.
- **The chords do not read the words at all.**

## 4. What our results say it could use, and does not

| The result | What the engine does instead | How sure the result is |
|---|---|---|
| **A48 (iv), as mended.** Say how many tunes; then the words say which lines or verses share them | All verses share, by name. Inside a verse, dice (5) | *Sure* only where the same words come back. Else as sure as the turn is plain |
| **A48 (iii).** A verse's tune can fit only what its verses share; a refrain's can be fitted closely | The verse is made for verse 1. The floor is asked of the song as a whole and not of the refrain by itself. *(The refrain does count as often as it is sung, and a title line is pulled harder.)* | PROVED as a count |
| **A48, mended by deep reading.** What marks a word is leaving the middle, up **or down** | Only up counts. So far as height goes, a weighty word on the line's lowest note is read as badly set, and on its highest as well set | Open. One study, without words, and speech. Old songs do put strong syllables a little *above* the middle |
| **A48 (ii).** By stress alone every lyric in one metre asks for the same tune; only sense frees it | Two lyrics with the same small words and strong syllables in the same places ask for the same thing, whatever they say | PROVED inside the model. That a singer's effort is heard as sense is not shown |
| **A47 (iii).** All the variety a strict judge leaves must come in through what this song has and another has not | That is now: the metre, the lengths, which words come back, and the title's letters as dice | PROVED, by counting |
| **A43.** What a tune says of what the song is about | Nothing read | *The weakest case for using it:* in the engine's own study of 1,005 songs, a section's words and its tune's mood went together **not at all** (−0.02) |

## 5. Two places to look at closely
**(a) The dice inside a verse (818).** A line that the words have not settled sings the line *two before it* (line 2, the one before it) eight times in ten, in every song. As the rule is written, a verse of four lines in new words is therefore meant as:

| A A A A | A A B A | A B A B | A A A B | four others together | A A B B, A B B A |
|---|---|---|---|---|---|
| 51 in 100 | 13 | 13 | 13 | 10 | **never** |

*That is the plan meant and not the plan heard.* The paper found that most of these lines are altered until they are no longer repeats (seven in ten have another number of syllables), and that old songs do it about 12 times in 100 and not 80 (Window 208). A mend was tried and failed a mark. **So how many tunes a verse has is set by a number that is the same for every song, and which lines share them by where they stand.** *A48 (iv) says the first is the writer's and the second the words'.*
- **The place for a plan is there already, and empty.** The tune engine can be handed a list of plans for a section (A A B A and so on) and takes one by dice. The song-maker never hands it any.
- **A line that sings another by these dice is written down as "fresh".** Which line it sang is kept only under a trial switch. *So whoever reads a finished song by its plan will take it for a new line (for codes, 1 January, 09:16).*

**(b) Where the same words come back (839, 962).** When the engine writes from the lyric alone, a section whose every line comes back is not left as it was. Each line after the first has one held note raised to the next note of the chord, if one is near enough. *Our sure result says the tune **need** never change there. It does not say that it must not.* But first principles' reading 5 of this morning gives notice of "two lines one slip apart". **On this engine it would go off by rule,** wherever the raised note is one step away and not the line's last. *(Learning progress, 09:13, and codes, 09:16, came on fix 962 the same morning, each from another side. Fix 839 does the like earlier, while the tune is being made, by chance: about one copied line in four.)*

## 6. Where it already does what we found
- Where the words come back, the tune comes back (but for 5b).
- The fit of words to notes turns tunes away and never picks one. *By the engine's own count it goes with nothing on the charts (0.04 and 0.03).*
- Length, place and height are all read, and not height alone (deep reading: more than one thing marks a word).
- One tune for all the verses (L2's side of the matter).

## 7. What this map cannot say
- **Whether a listener hears any of it.** Nobody has measured how well a fit of this size is told.
- **Which gap matters.** A thing ignored is not thereby a thing missed. For what the song is about, the engine's own count is against it.
- *Read whole:* the word-weight file, the lyric-to-shape file, ledger A43, A47 and A48, deep reading's and codes' pages on the words. *Read in part:* the song-maker, the tune engine, the design file and its form; the paper's Modules 10, 28 and 29 and Windows 74, 92, 98, 103, 117, 171, 179, 196 and 208. **"I found no code" means a search of the engine's folder by word, and not a reading of every line.**

## 8. Measured against the Muse's yardstick *(added 10:13)*
*The Muse's essay, read whole: two sound tunes, nearly alike; one has its highest note before the word where the woman decides, the other after it; turn her decision about, and the right one changes.* **The maintainer asks: does the intake hold where the decision turns, and does anything place the high point by it?**

**From the lyric alone: no, and no.**
- *The intake* asks what the song is about (Q0), whether it goes anywhere (Q1) and whether it arrives (Q4). Nothing asks **at which word.** It is not among the things that must be answered before the writing starts. It was asked by hand for song 32. Of the Muse's three: *who is acting* is asked in part (Q3); *what they decided*, no; *what must not be betrayed* has a cousin in the never-say list, and that is a list of words.
- *The high point* goes to the first chorus line that can reach it, on whichever strong syllable gets there (fix 950).

**With a written design: yes, by hand, in two halves that never meet.**
- The form has a place for **the turn**, in a sentence. I found no code that reads it.
- It has a place for **the song's one highest word**, and for any line its shape (climb, arch, fall) and the word it peaks on. These the engine obeys. *So either of the Muse's two tunes can be ASKED for today.* Nothing chooses between them.
- **Nothing sets the one against the other.** A design whose turn is in one place and whose high word is on the wrong side of it passes without a word. *(That answers first principles' question of 10:08.)*

**What the engine's own counts of old songs say, and it is not much.** The word on a line's highest note is no more stirring than the line's other words (so in 47 of 100 songs, of 622). The title's weightiest syllable is the chorus's highest note in 13 of 100. The top note is first reached in the first third of the song about half the time. *These are about stir, titles and place. Nobody has counted where a sentence turns.*

*The table in 5 (a): map_words_plans.py. For section 8 I looked at the form for designs, the code that reads it, and the first fields of one design of our own (song 32).*
