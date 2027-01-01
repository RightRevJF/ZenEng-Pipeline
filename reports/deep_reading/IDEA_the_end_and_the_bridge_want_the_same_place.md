# IDEA: the end and the bridge want the same place (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 07:03 ET; last changed 28 Dec 2026, 07:03 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It is about the end of a **whole song,** not the end of a line. **Engine checked:** THE_ONE_STATE sections 1, 6, 12 and 13 (closure is read from the load; "closure needs the load" and a store with distance in it; a new unit costs log₂(N + 1) whatever came before); my pages "a song teaches how often to expect news", "what is owed" and "half is not a choice". "What is owed" needs the whole tune, the part to come included. This page uses only what has been heard. Made-up examples only. Names of common forms (a bridge after two verses, and so on) are used to explain, and not as evidence.

## 1. The sources, and how much of each I read
- **Chao, Colwell, Lin and Gotelli (2009), on when to stop looking for new species:** through the fetch tool's account of the paper, not by eye. Their rule: the search is complete when every kind has been met at least twice, so that none has been met only once. Kinds met once are the sign of kinds not met yet. They warn that their figure for the unseen is a lower bound.
- **Schegloff and Sacks (1973), "Opening up closings", on how talk ends:** **I could not read the paper** (the file came through as unreadable). I have only what two later papers say of it, one through excerpts and one through the fetch tool's account. As they tell it: before the goodbye, speakers make a move that offers an end and checks whether anyone still has something unsaid. Then either the talk closes or a new topic comes in.
- **Chander (2025), a Yale dissertation on how repeats within a piece teach a listener what to expect:** the abstract only. Many pieces are reported to keep the rate of surprise from their repeats moderate. It does not say, in what I saw, anything about ends or bridges.
- The step to a song's end, and the claim in the title, are mine.

## 2. The idea in three plain sentences
A song can stop when the listener no longer expects anything new, and that is settled by how many of its lines have been heard only once: while most lines have come once, more is on the way, and when most have come back, the matter is closed. At that same moment a new line would be the greatest surprise it could be. **So one number says both "it could end here" and "a bridge would strike hardest here", and a song that has brought everything back must do one or the other, or else go round again and tell the listener little.**

## 3. The formula
N lines heard so far, n₁ of them heard exactly once. From the news page, with nothing added:

    chance that the next line is new  =  ( n₁ + ½ ) / ( N + 1 )

    F  =  − log₂ of that chance  =  log₂( ( N + 1 ) / ( n₁ + ½ ) )      bits

- **F read backwards** is how settled it is that nothing new is coming.
- **F read forwards** is what a new line would cost if it came, over and above its notes.
- **The line at one half.** The doubt "is something new next?" is settled, by the rule already on the page, when the chance is under ½, which is **F over 1 bit.** That happens exactly when **n₁ < N / 2:** fewer than half of the lines heard have been heard only once. (Checked for every n₁ and N up to 199.)
- **F is highest, for a given N, when n₁ = 0:** everything has come back. That is Chao's rule for when to stop looking.

## 4. A made-up example, by hand
Each letter is a line.

| Heard so far | N | n₁ | Chance the next is new | F, here | Cost of being new, page |
|---|---|---|---|---|---|
| A B C D | 4 | 4 | 0.90 | **0.15** | 2.3 |
| A B C A | 4 | 2 | 0.50 | 1.0 | 2.3 |
| A A B A | 4 | 1 | 0.30 | 1.7 | 2.3 |
| A B A B | 4 | 0 | 0.10 | **3.3** | 2.3 |
| A A | 2 | 0 | 0.17 | 2.6 | 1.6 |
| A B C A B C | 6 | 0 | 0.07 | **3.8** | 2.8 |
| A B A C A B A | 7 | 1 | 0.19 | 2.4 | 3.0 |

*The fourth row.* N = 4, nothing heard only once. (0 + ½) / 5 = 0.10, and −log₂ 0.10 = 3.3 bits.

**The pair that tests it.** Take A B A B and C B A B. **Only the first line differs.** The last three lines are the same notes in the same order.

| | F at the end | A new line next, page | A new line next, here |
|---|---|---|---|
| A B A B | **3.3** | 2.3 | 3.3 |
| C B A B | **1.0** | 2.3 | 1.0 |

The page gives the two the same price for whatever new line follows. Here the first sounds more finished **and** a new line after it strikes harder, both by 2.3 bits.

## 5. What it says that our page cannot
1. **How finished a song is,** at any line, from what has been heard. It needs no load, no law of time and nothing about the part to come.
2. **Why a contrast comes where it does.** After A A, after A B A B, after A B C A B C, all has been heard twice and F is at its height. A new line there is worth the most it can be. One line earlier it is worth much less (A B A: 1.4 bits, against 3.3).
3. **Why a contrast usually has to be followed by a return.** The new line is itself heard only once, so it opens the doubt again. A A B leaves F at 1.4. One more return takes it to 1.7, and if B comes back too it goes higher. A song that ends on its bridge ends with F lower than before the bridge.
4. **What a writer can do with it.** A tune whose lines all come once cannot be made to sound finished by its order alone, however good its last note. It needs a return, or a sign of another kind.
5. **One count does three jobs.** How many things were heard only once sets how long to keep a thing that has not come back (the news page, point 4), which way the doubt about the next line is settled, and whether the song may end. **This is a step toward the prize and not the prize:** it reaches the end of a song, not the end of a line, and the first job still leans on the page's own prices.
6. **Forecast.** Among listeners, for pairs like A B A B and C B A B with the same notes in the last three lines: the first is judged more finished, **and** a new line after it is judged the greater surprise. **It fails if either goes the other way or does not differ.** Our instruments cannot count this. With the lines given it is only arithmetic. It needs a published listening result, and I have not found one.

**Weak points, the largest first:**
- **"The two want the same place" is one formula read in two directions.** That is true on paper by the way F is made. That the ear works so is the claim, and nothing here tests it.
- **It is blind to everything but the order of lines.** A held last note, a fall to the home note, a slowing down: none is in F. It says when a song *may* stop, not that it does.
- **It counts a chant as finished after its second line.** A A gives 2.6 bits. Perhaps that is right, since a chant can stop anywhere. But it hardly tells A A from A A A A A A (2.6 against 3.8 bits), and nobody would call those nearly the same.
- **It does not know which line was missed.** In A B C B, two lines have come once, A and C, and it stands just at the line, 1.0 bits. Many short songs end so. F calls them undecided.
- **It needs the lines found.** At a whole song's length the listener that stands hears few line ends, so it could not count n₁ well. On short tunes, or with lines given, it can.
- **The proof behind the chance supposes a shuffled order,** and songs are not shuffled.
- **Chao's figure for the unseen is a lower bound.** So "none heard only once" means there is no evidence of more. It does not prove there is no more.

## 6. Why it must be so
- To hear an end is to stop waiting. A listener waits for as long as it has reason to think there is more that it does not know.
- The only witness it has to what it has not heard is what it has heard just once. That is as true of birds in a wood as of lines in a song.
- **When that witness falls silent, the listener has let go of the question.** A thing let go is what an end is. And a thing let go is also what can be sprung on it.

**Constants:** none new. The ½ in the chance is the one the learned signs use, and the ½ that settles it is the one already derived for settling.
