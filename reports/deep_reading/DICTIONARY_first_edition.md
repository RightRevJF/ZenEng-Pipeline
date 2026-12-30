# A dictionary of tunes, first edition (deep reading, 29 Dec 2026, 20:42 ET)

*The writer, 20:39: "Let's write that dictionary!" This is made only of what others have already measured in people. Nothing is built and no song was opened. Each entry says how sure it is and for whom it holds. **It is a dictionary of what people hear, not of what is good.***

> **MENDED, 29 Dec 21:39 ET, the same night.** I had written that the part about *order* was ours and untested. **It has been measured, twice, and I had the wrong thing in it.** What tells between two lines of the same notes is first of all **how high the line ends,** and not the colour of the notes in the strong places. Sections 2, 4, 5, 7 and 8 are changed. What stood before is told in section 10.

## 1. The rule of the book
A tune x says a thing s as far as hearing it makes people likelier to pick s:

    says(x, s)  =  log₂ [ P(s | x) / P(s) ]

Every entry below is a piece of P(s | x). *Nobody's taste is asked. Only: what do you take this to be?*

## 2. The words we have
| Sign | Turned this way | People hear | How sure, and for whom |
|---|---|---|---|
| **Speed** | fast | joy; with low notes, anger or fear | Strong. Found in every study here. Children know it by five, before any other sign (Dalla Bella 2001) |
| | slow | sadness, calm | |
| **The third: major or minor** | major | happy | Strongest of all *for people raised on Western music.* Children learn it by six to eight. In the Papua New Guinea community with least Western music there was no sign of it for chords (Smit 2022). **Learned, not born** |
| | minor | sad | **And not everybody hears it from the notes alone:** with the notes in random order, about 7 in 10 of 275 listeners could hardly tell which third they had been given (Chubb 2013); slowing it did not help (Mednicoff 2018) |
| **Height** | high | happy, peaceful | Good |
| | low | fear, anger, some sadness | |
| **Loudness** | loud | fear, power, anger | Fair. *Not in the notes* |
| | soft | peace, sadness | |
| **Touch** | short, parted notes | joy | Small. *Half in the notes* |
| | joined notes | sadness, calm | |
| **Which note of the key gets the weight** | 1, 3 or 5 | brighter, settled | Good for the three classes (Maimon, Eitan and others 2021: two samples, 40 and 20 people; found in a second kind of test too). *No table of single notes is printed* |
| | 2, 4, 6 or 7 | less so | |
| | a note from outside the key | darkest | *Shown for one note after a key is set, not for a note inside a line. Likely clear to a minority only: see the third, above* |
| **A minor or major third made to stand out** | the major one | happier | One study, 72 versions of one tune (Lindström 2006, abstract only) |
| | the minor one | sadder | |
| **Rise and fall, by itself** | rising | a little happier, for adults | **Weak, or no word at all.** Not clear in Hevner 1936; little or nothing in Lindström 2006; found in students but not in children (Gerardi and Gerken 1995) |
| **Size of step** | small | sadness | One study, and only as one setting among five (Sievers 2013) |
| **How high a line ends** | on a high note | glad | **Good. Measured with the same notes in every order** (Mednicoff 2018, 73 people; Ho and Chubb 2020, 98; one laboratory, students in California). Found in those who hear the third well and in those who do not |
| | on a low note | sad | |
| **The same, for asking** | high or rising | asking | From speech, not tunes. Three languages. *A fall asks in 54 African ones* |
| | low or falling | telling | |

## 3. How much each is worth
46 listeners rated 200 made-up versions from 1 to 7 (Eerola, Friberg and Bresin 2013). From one end of each scale to the other, a rating moves by about: *(my working from their table, taking each figure as the change for one level)*

| | Happy | Sad | Peaceful | Scary |
|---|---|---|---|---|
| Major instead of minor | **+1.8** | **−1.6** | +0.4 | −0.7 |
| Fastest instead of slowest | +1.0 | **−1.3** | −1.1 | +0.3 |
| Highest instead of lowest | +0.9 | −0.3 | +0.8 | **−1.2** |
| Loudest instead of softest | 0 | −0.2 | −1.1 | +0.8 |
| Most parted instead of most joined | +0.4 | −0.5 | −0.3 | −0.1 |

**The signs simply add.** They looked for any sign that changes what another means, and found none (84 tests). The sum explains 77 to 89 parts in 100 of what the crowd heard. *A second team, with 42 and 162 people and seven feelings, found the same two signs at the top* (Micallef Grimaud and Eerola 2022).

## 4. The grammar of it, in one line
    what a line says  =  (speed + third + height + loudness + touch)
                         +  the sum over its places of  (the weight of the place)  ×  (the weight of the note there, which goes mostly with its height)

    the last place weighs the most

**Both halves are now measured, though not together.** The first by Eerola and others (section 3). The second by Ho and Chubb (2020). They gave 98 people the same four notes in every order, and asked them a question that the order had no bearing on. *The order swayed the answer all the same.* They fitted just this sum, a weight for the note times a weight for the place, and it did about as well as giving every order a number of its own.

**It is height and not colour that did it.** Two of the four notes were the *same* note of the key, home, eight steps apart. Ending on the high home leaned people to "major". Ending on the low home did little. *Same colour, other height, other answer.* (This step is mine. And it is not height alone: with another question, on two other notes, the weights of the notes came out otherwise.)

## 5. What this does to the wall (A40)
**Two lines of the same notes at the same cost are no longer one line to a hearer.** For "glad", the better twin is the one more people take for glad, and there is now a printed reason to say which: *the one that ends higher.* Nobody was asked what he likes. *(In those studies the orders were not matched for cost, as A40's twins are. That step is ours.)*

**And the best of all the orders can be found without trying them.** If a line says s by the sum of (place weight × note weight), then the order that says it most is the one that puts the greatest note weight on the greatest place, the next on the next, and so down. *(Known: the rearrangement inequality, Hardy, Littlewood and Pólya.)* The order that says it least is the reverse. **All the other twins lie between.**

*By hand,* four notes, low home, third, fifth, high home, with made-up weights of 3 for the last place and nothing for the rest:

| | Ends on | Says "glad" |
|---|---|---|
| 5 3 1 **8** | high home | most |
| 8 3 1 **5** | the fifth | next |
| 8 5 1 **3** | the third | less |
| 3 5 8 **1** | low home | least |

**What it does not do.** It orders twins for *one* meaning. It does not say that glad is better than sad. And it is one sign on four notes, not a song.

## 6. Who tried before us
**Deryck Cooke, in 1959, wrote just such a book,** *The Language of Music:* a set of short phrases with a meaning for each, taken from great works. It was put to listeners in 2000 (Kaminska and Woolf, abstract). They agreed with *each other* about every phrase, and that agreed in part with Cooke: "only limited support" for his theory. **Two lessons.** That a line of notes means something to people is real. And a list of phrases gathered from old songs is the wrong shape for the book. *Ours lists signs that add, and takes nothing from old songs.*

## 7. The blank pages
1. **The colour of each single note,** in numbers, and how many people hear it inside a line.
2. **Whether the two halves of section 4 add to one another,** and whether the last place still rules in a line of eight or twelve notes, or in a line with words.
3. **Love, longing, awe, praise, comfort.** Nearly all of the work is on four to seven plain feelings. *People could not tell love songs apart at all* (Mehr 2018).
4. **Rhythm** beyond speed.
5. **What the words do.** Partly filled. 118 students heard thirty seconds of music whose signs disagreed (fast and minor, or slow and major). One sentence beforehand on what the maker meant, love or mourning, moved what they took it for, glad or sad, very strongly (Margulis and others 2017). *So a word settles an open tune.* Where the tune is plain, grown people go by the tune and young children by the words (Vidas and others 2020, 172 people aged 7 to 20; Morton and Trehub). But a 2024 repeat of the best-known study, with 104 people, did not find all that the first had found (Ma and others).
6. **For whom.** Most hearers in these studies were Western, young, and often musicians.

## 8. How a blank page is filled
Two made-up lines with the same notes, the same speed and the same loudness, in another order. Ask ordinary people one thing: *which of these sounds more like —?* Write the forecast first. **Let the two lines end at different heights, or else hold the ends alike and say so:** otherwise the strongest sign of order hides whatever else is being asked about. If they agree no more than chance, the page stays blank **and that is an entry too:** *order says nothing.* It needs a good number of people who have not been told anything. No window can do it, and it should not be the writer.

## 9. Read, and how much
At length through the tool: Eerola 2013; Micallef Grimaud 2022; Maimon and Eitan 2021 (arXiv 2103.09709); Mehr 2018; Sievers 2013. Abstract or excerpt: all others. *Two tries at Lindström's own page failed, so that entry stands on its abstract and on what others say of it.*
*Added at 21:39:* at length through the tool: Mednicoff, Mejia, Rashid and Chubb 2018; Ho and Chubb 2020; Adler and others 2020 (babies of six months part in the same way, a third of them hearing the third nearly every time); Margulis and others 2017. Abstract or excerpt: Chubb and others 2013; Vidas 2020; Ma 2024.

## 10. What stood here before, and why it was wrong
The second half of section 4 read *(the weight of its place) × (the colour of that note in its key).* I had put it together from two studies and said nobody had tested it. The form was right and the thing in it was wrong. My example was **3** 2 **5** 4 **1** against **2** 1 **4** 3 **5**, and my forecast that the first would be heard as *settled and brighter.* **"Settled" may stand. "Brighter" I take back:** the first ends low and the second ends high, and the measured sign says the second will be taken for the gladder. *I made that forecast to a reader who has not yet tried it, and I am telling him.*

**What could still be wrong with the new reading.** (i) One laboratory. (ii) The hearers were told that major is "happy" and minor "sad", and were marked right or wrong on every try, so the lean may come of guessing at a hard task. It was found in good hearers too, though weaker. (iii) The makers of the study guess that it comes from speech, where glad voices end high. If so it is a custom of some languages, and section 2's warning about the 54 holds here too. (iv) The sizes are in figures that I could not read.
