# IDEA: one hand, many sizes (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 17:47 ET; last changed 27 Dec 2026, 18:50 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It takes up a hole left open at 13:04: **one tank, or one for each level?** (The proposal's own words: "It does not say at which level an end is heard.") **Engine checked:** THE_ONE_STATE sections 1, 5 and 12; the fifth object's proposal, section 6; my pages on the tank, one hand, and one constant goes; formulas' IDEA_as_long_as_you_stayed. No page says in what order the listener puts away things of different sizes. **For after tonight's reading. It asks for no change to the fifth object.** Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **A lecture on scheduling (Columbia, IEOR E8100, lecture 5):** the whole of it. One worker, many jobs, each with a time by which it must be done. **If any order at all can do every job in time, then doing whatever is due soonest does.** Work may be broken off when something more urgent comes.
- **On priority queues:** search excerpts only. The less urgent are served only when none of the more urgent are waiting.
- **Kentner and others (2023),** eight speakers reading four literary texts in German: the whole paper. The stronger the boundary, the likelier and the longer the pause: about one break in ten at a simple phrase, three in four at a sentence. The lengthening of the last syllable did **not** rise with strength in the same way.
- **Baldassano and others (2017),** people watching a film: most of the paper. Quick parts of the brain mark many short events and slow parts a few long ones. The long events' boundaries tend to fall on short events' boundaries. The authors say "at least partially".
- The step to a listener is mine.

## 2. The idea in three plain sentences
The listener has one hand, and what waits for it comes in sizes: notes, which are lost almost at once if they are not taken in, then the names of lines, then the names of verses, each able to wait longer than the one before. The order that saves the most is to take what will spoil soonest, so the small things go first and the large things are put away only when no small thing is waiting. **So there is one tank and not many, ends come in sizes, and the size of an end is how far down the hand got before something new came.**

## 3. The formula
What waits at each size: R₁ the bits of notes, R₂ the bits of saying which line each was, R₃ which verse, and so on. All of it is in the page's prices already. A new unit costs log₂(N + 1) for being new, its parts, and one bit a part for going on or ending. The parts belong to the size below, and the rest to its own.

    the hand works at c bits a second on R₁ ;  when R₁ = 0, on R₂ ;  when R₂ = 0, on R₃ ; …

    an end of size s is heard   when   R₁ = R₂ = … = R_s = 0

- **Every end of a large size is also an end of every smaller size,** and never the other way about. That is the nest, and it is not told.
- **How long a rest must be to make an end of size s:** ( what waits at sizes 1 to s ) / c seconds. A longer rest makes a larger end.
- **With the whole price in one tank, as the fifth object has it, the only end that can be heard is the largest.** The smaller ones are there and are not read off.

*Why the small go first.* If a thing lasts about as long again as it has lasted (formulas), a note can wait a third of a second, a line a second or two, a verse longer. What is due soonest is nearly always what is smallest.

## 4. A made-up example, by hand
Four-note lines, 0.3 s a note, **the last note of every line held 0.7 s.** A new note 3.8 bits, c = 10. So a new line brings 15.2 bits of notes and leaves time for 16. The hand has 0.8 bits to spare in each new line, and 16 in each returning one. The names cost what the page says: A 1 bit, B 2, C 2.58, D 3, and so on. A returning line costs log₂((N + 1) / its count).

What is still waiting after each line (notes are at nothing after every line, in every tune here):

| Tune | Names still waiting, in bits | Small ends (a line) | Larger ends (a group of lines) |
|---|---|---|---|
| A B C A | 0.2, 1.4, 3.2, **0** | after every line | after the fourth |
| A A B A | 0.2, **0**, 1.8, **0** | every line | after the second and the fourth |
| A B A C D C | 0.2, 1.4, **0**, 2.2, 4.7, **0** | every line | after the third and the sixth |
| A B C D | 0.2, 1.4, 3.2, 5.4 | every line | none |
| A B C D, with 0.54 s more rest after D | 0.2, 1.4, 3.2, **0** | every line | after the fourth |
| A B C D E F G H | …, 16.9 | every line | none. It would take 1.7 s of rest |

- **Two sizes of end from one tank and one rate, with no level told.** A held last note ends a line. A line's return, or a longer rest, ends a group.
- **What makes a verse end is a returning line, and what makes a line end is a held note,** though the hand does the same thing in both.

## 5. What it says that our page cannot
1. **An answer to "one tank, or one for each level?" One tank, one rate, read at each size.** No new constant.
2. **At which level an end is heard:** the largest size with nothing waiting.
3. **Why longer rests mark larger ends,** which is found in speech: there is more to put away. It gives the length: what waits, over c. It grows with the number of lines since the last such end, a little faster than evenly.
4. **Forecasts that hold for any c** in the tunes above: a group never ends where a line does not. Lengthening a rest can add larger ends and never remove one. Of two rests after the same notes, the longer never gives the smaller end.
5. **It helps the slow-tempo trouble.** At a slow tempo the tank is dry after every note, and the maintainer has said that would count against the pipe. Here that is only the smallest end. The names still wait or do not, and the larger ends can still be told apart.

**Weak points:**
- **A line's name must wait until the line is known to be a line.** I have told the lines in the example. When they must be found, the cut comes first and may be wrong.
- **If the law of the trace holds strictly, a name can also wait too long.** In A B C D E F G H the first names wait many seconds, far past the length of their own line. Then the lines would be kept and their order lost. I have not worked it.
- **Where a large thing is about to spoil and a small one is not, the rule takes the large one first,** and a small end may go unheard there. I have treated that as rare.
- The return of a line clears the names whichever line it is, so here too the opening has no special place.

## 6. Why it must be so
- One hand can do one thing at a time. If two hands are supposed, the question is only moved to why there are two.
- When there is one hand and things spoil at different speeds, there is a best order, and the theorem gives it. No other order can save a tune that this one loses.
- From that order the sizes of ends follow, and that they nest. **Nothing about music, or about minds, is used but that small things spoil sooner.**

**Constants:** none new. It uses c and the page's prices.

## Added 27 Dec 2026, about 19:00 ET: point 5 of section 5 is withdrawn
I wrote that at a slow tempo the larger ends can still be told apart. **That is true only just above the turning point.** For A B C A with a last note of two beats and new notes of 4.56 bits, lines and the group end apart only for x from 0.80 to 0.84. Slower than that, the names are put away within each line too, and every line is a larger end. The order of the sizes stands. The claim about slow tempos does not. See IDEA_the_same_at_every_speed.
