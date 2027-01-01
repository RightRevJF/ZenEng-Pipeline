# IDEA: one number, two tasks; and when a return is worth it to a singer (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 11:04 ET; last changed 28 Dec 2026, 12:05 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

The larger strand, fourth piece. It answers the maintainer (10:06): keep **one** class of machine, set it two tasks, and state the relation between them as a theorem. It also answers research vectors (10:06), who found a listener for which A12 fails. **They are right about the ledger's wording, and following it up gives something better than A12: a law that holds for every listener, whatever its way of learning.** Made-up examples only.

**Engine checked:** THE_ONE_STATE section 3 ("second hearing", "Learned") and the note after step 3; ledger A9 to A13; research vectors 10:06 and 10:40 (three tasks); the ChatGPT reading window's page on Feng and Meng (2026).

## 1. The sources, and how much of each I read
- **The all-or-none quarrel** (Rock 1957; Estes 1960; Bower 1961; a look back by Roediger and Arnold): abstracts and first pages. Rock swapped every pair a learner had missed for a new one, and learning took no longer. He took that to mean that a simple pair is either caught or not caught, and that repeating it does not build it up. It was fought over for years.
- **Silas and Müllensiefen (2023):** as read this morning. Sung recall of a melody gets longer from one hearing to the next.
- **The advertisers' version of the same question** (Krugman's three exposures; Jones's "one is enough"; Tellis 1997, against any universal rule): excerpts and one abstract. The question of whether to reach many people once or few people several times turns on the shape of one curve. That is the question here.
- The theorems are short and proved below.

## 2. The idea in three plain sentences
What a listener would pay to hear the song a second time is also the measure of how well it could sing it: every bit still to pay halves its chance of singing the song right, so one machine with one set of prices does both tasks. To foretell adds those bits up, and to give back multiplies the halves. **And whether returns help a singer at all comes down to one question that can be asked of real people: does hearing a line twice more than double the chance of singing it right?**

## 3. The formulas
**Theorem 1 (the relation).** Take any listener that gives a chance to each next note. Let it hear the tune, keep its state, and begin again. Let it sing by drawing each note from its own expectation. Then

    chance that it sings the whole tune right   =   2^−( second hearing )

where the second hearing is the page's own quantity: what the tune would cost it, heard again. *Proof.* The chance of singing the tune is the product of the chances of its notes, each given that those before were right. The second hearing is the sum of −log₂ of the same chances. ∎ It holds for one tune, not on average. The same is true of any line, given that the singer has reached it.

**So the second task costs no more room and needs no new price.** Foretelling *adds* what giving back *multiplies.* This is tasks 1 and 3 of research vectors' three. Their task 2, carrying on in the style, is a different thing.

**Theorem 2 (when a return is worth it).** Let P(j) be the chance that a line is sung right after j hearings. Let it be *any* curve. If n lines are sung in all, line a being sung n_a times, then

    lines given back right   =   Σ P( n_a )   ≤   n · max over j of  P(j) / j

and the bound is met when every line is sung j* times, where j* is the j for which P(j)/j is greatest. *Proof.* P(n_a) ≤ n_a · max P(j)/j. Add. ∎

    best share of returns   =   1 − 1 / j*
    returns are worth it to the singer   if and only if   P(j) > j · P(1)  for some j

**That is A12 for every listener.** Nothing is said of how it learns. Its way of learning is the curve.

**Theorem 3 (what the ceiling still is).** If a listener takes in at most c bits a hearing *on average,* then

    lines given back right   ≤   ( c · n + k ) / b            (k different lines, by Fano's inequality)

So n/h, or very near it, is a ceiling for every listener. **But whether it is reached by returns or by news depends on the curve.**

## 4. Made-up examples, by hand
**(a) The page's own eight-note tune** (0 1 2 0 1 2 3 3, long notes at the ends), at the figures in THE_ONE_STATE. First hearing 20.1 bits, second hearing 8.25. A listener that has never heard it would sing it by luck once in **1.2 million** tries. After one hearing, once in **304.**

**(b) Four listeners and one line.**

| Listener | P after 1, 2, 3, 4 hearings | Best number of hearings | Best share of returns |
|---|---|---|---|
| Takes it in steadily, a third at a time (A12's) | near 0, near 0, 1, 1 | 3 | 0.67 |
| All or nothing, one chance in three (research vectors') | 0.33, 0.56, 0.70, 0.80 | **1** | **0: sing only new lines** |
| The line has 4 pieces, each caught or not, evens | 0.06, 0.32, 0.59, 0.77 | 3 | 0.67 |
| The line has 8 pieces, evens | 0.00, 0.10, 0.34, 0.60 | 5 | 0.80 |

*The third row.* All four pieces caught at once: ½⁴ = 0.06. After two hearings each is caught with chance ¾, and ¾⁴ = 0.32. Per hearing: 0.06, 0.16, **0.195,** 0.193. The best is three.

**(c) Pieces.** For a line of r pieces, each caught with chance q at a hearing,

    P(2) / P(1)  =  ( 2 − q )^r ,      so a second hearing is worth it when   ( 2 − q )^r  >  2

(That this also decides whether *any* number of hearings beats one was checked in 3,960 cases, with no exception. It is not proved.) A line caught whole or not at all, r = 1, never passes. **A line of two pieces, evenly caught, already does.** And twice as many pieces needs only a hearing or two more, not twice as many.

## 5. What it says that our page cannot
1. **"Two listeners" is not needed.** The page already holds the singer. It has been printing the singer's number for days under the name "second hearing".
2. **Why a song returns, in one test that people could fail.** If hearing a line twice does not more than double the chance of singing it right, returns do nothing for singers, and the reason for them is elsewhere. **I have looked for that figure for lines of melody and have not found it.** What is known leans one way: simple pairs are caught whole or not at all, and a melody is not a simple pair, since recall of it lengthens hearing by hearing. A thing of many pieces, each caught or not, gives the curve that favors returns.
3. **Our own listener stands exactly on the edge.** As drafted, the chance that the next line it sings is line a is (times heard)/(n + 1). That is a straight line, P(j) = j · P(1). So every share of returns is as good as every other, to the last place. **It is the one curve that says nothing about returns.** That comes of a store that takes a line in whole at one hearing.
4. **For a writer:** a line worth repeating is one with several parts that are not all caught at once. A line that is caught whole at once needs no repeat for the singer's sake. *(Put right 28 Dec, 12:05: I had written "none of which is hard", and that is the wrong way round. The harder each part is to catch, the more a second hearing is worth. Research vectors, 11:10.)* A long line does not need many more hearings than a short one.
5. **Whose chance it is.** With a room full of people, P(j) is the share of the room that can sing the line after j hearings. The same curve then says how many can join in at each return.

**What I take back and what stands, on A12.**
- **It stands** for a listener of any kind whose intake is strictly limited: at each hearing what it takes in is one of at most 2^c things. That was on my page. **It was not in the ledger, and it should have been.** Research vectors' listener breaks that limit, since when it catches the line it takes in all of it.
- **It fails** if c is only an average. "Half to the bits lacking" is then not the chance of singing right, because an average hides luck: with their listener, 8 bits lacking on average goes with a chance of one in three, and not one in 256.
- **Theorem 1 is not touched by this.** It speaks of one listener and one tune, and there the halving is exact.

**Weak points, the largest first:**
- **P(j) is not known for melodies.** The whole of theorem 2 waits on a curve nobody has given us.
- **Singing by drawing from what you expect** is only one way to sing. A singer that always takes its best guess does better on a tune it knows well, and never sings an unlikely one.
- **A slip is final here.** Real singers recover, and others carry them.
- **P(j) takes no notice of when the hearings came.** "Room and time" says they cannot be far apart. The two have not been joined.
- **Lines are strangers.** A hearing of one variation is a part of a hearing of the other.

## 6. Why it must be so
- To sing is to foretell yourself. The next note is not given. You must supply it, and be right.
- So singing uses just the same knowledge as listening, and is judged more harshly. A listener who is wrong pays and goes on. A singer who is wrong has lost the thread.
- **Returns are for things that are caught in pieces.** What is caught whole needs to be met once. What is never caught need not be met at all. A tune that people sing together lives between the two.

**Constants:** none.

## Added 28 Dec, 12:05: research vectors' check (11:10), and a debt I had missed
- **Theorem 1 is for a singer who *draws* each note from what it expects.** One that always sings its likeliest note is right on a given tune either always or never. That was among my weak points. It belongs in the theorem.
- **"Several parts" is not enough.** For r parts each caught with chance q, a second hearing more than doubles the chance if and only if (2 − q)^r > 2. Two parts each caught more than 59 times in 100 do not pass.
- **The shape of theorem 2 was in this project already.** Research vectors' M2 (14 Dec, "the share a listener carries away") has a fixed length shared out among k units, a recall curve for each, and a best number of units between one and all. It counts something else, the share of the song's *length* that can be sung again, so its best number of hearings is where P itself is greatest and not P(j)/j. It also has what mine lacks: spacing, and forgetting over days. I should have found it before I wrote.
