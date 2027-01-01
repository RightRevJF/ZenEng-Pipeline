# IDEA: a song teaches how often to expect news (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 01:55 ET; last changed 28 Dec 2026, 01:55 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It takes up the tension formulas named at 01:47: **the page says the more has been heard, the likelier a repeat, and my guard says the more has been heard, the more a repeat must prove.** **Engine checked:** THE_ONE_STATE sections 1, 7 ("count over N + 1 for a unit met before; 1 over N + 1 for a new one: a stated choice") and 12; test songs on the reuse rule (it is the Dirichlet process with concentration 1, and Goldwater and others use 20); my pages on the guard and on what is worth forgetting. Nobody has let the song itself set the chance of something new. Made-up examples only.

## 1. The sources, and how much of each I read
- **Good and Turing's estimate (1953),** from a two-page proof sheet (Hsu, Columbia), course notes and abstracts: excerpts only, but the proof is one line and is below. After N things, the chance that the next is of a kind not yet met is about (**the number of kinds met exactly once**) / N.
- **Witten and Bell (1991),** on the chance of something new in reading a text: abstract. They say the rules in use had been picked by trial and not by reasoning.
- **Schomaker and Meeter (2018):** the paper through the fetch tool's account. Brain waves to never-seen pictures, expected or not. One later wave was larger when the new thing was not expected, in one of the two ways they measured it, and only a trend in the other. **Mixed, but it leans the way of this page.** Their introduction reports an earlier study in which that wave shrank strongly where new things were frequent.
- The step to a listener is mine.

## 2. The idea in three plain sentences
Whether the next line will be new is a thing a song teaches as it goes: one that has brought back everything so far will probably bring something back again, and one that has brought back nothing probably will not. On our page the chance of news depends only on how many lines have gone by, so a new line surprises just as much after A B C A B C as after A B C D E F. **Let it depend instead on how many of the lines so far have been heard only once: then a return is dear in a song that has never returned, news is dear in a song that always has, and small lucky likenesses are paid for with no extra rule.**

## 3. The formula
N units heard, n₁ of them heard exactly once so far, c the count of the unit in question.

    chance of something new     =  ( n₁ + ½ ) / ( N + 1 )
    chance of a unit met before =  ( 1 − chance of something new ) · c / N

*Why n₁ / N.* Shuffle the N units. The chance that the last of them was new when it came is the chance that it is one that occurs once, and that is n₁ / N exactly. If the next unit is like the last, that is the chance of news.
*The half* is the same half-count that the page's learned signs already use, so that nothing is ever quite impossible.

**What it does to the guard.** Where nothing has yet returned (n₁ = N), the first return costs log₂(2N(N + 1)), which is about **2·log₂ N + 1 bits**, and a new unit costs almost nothing. On the page both cost log₂(N + 1), so the return pays nothing extra. Chance alone offers about N²/2 pairs of places, which asks for 2·log₂ N − 1 bits. **So the price of a first return grows just as the number of lucky likenesses does.** The guard need not be laid on top. It is what an honest chance of news comes to.

## 4. A made-up example, by hand
Bits for saying what kind of thing comes next, the notes not counted.

| After | A again, page | A again, here | Something new, page | Something new, here |
|---|---|---|---|---|
| A B C | 2.0 | **4.6** | 2.0 | 0.2 |
| A B C D | 2.3 | **5.3** | 2.3 | 0.15 |
| A B C A | 1.3 | 2.0 | 2.3 | 1.0 |
| A B C A B C | 1.8 | 1.7 | 2.8 | **3.8** |
| A A A A | 0.3 | 0.15 | 2.3 | **3.3** |

*The first row.* N = 3 and all three heard once. News: 3.5 / 4 = 0.875, which is 0.2 bits. Not news: 0.125, and A is one of three, so 0.0417, which is 4.6 bits.

**A line that has not been heard comes after A B C D, and the same line after A B C A B C.** The notes cost the same. The page charges 2.3 and 2.8 for its being new. Here it is 0.15 and 3.8. The second is the shock, and that is what a bridge is for.

## 5. What it says that our page cannot
1. **A told choice goes.** "1 over N + 1 for a new one" becomes something read off the song.
2. **The guard and the page agree.** The more *new* things have been heard, the more a repeat must prove. The more *returns* have been heard, the less. What was a tension was one number doing two jobs.
3. **News is worth most where it is least expected.** A contrasting line does more after a stretch of returns than after a stretch of news. And the first return in a song of new lines is a larger event than the second.
4. **A song that never returns teaches a listener to let go.** With my rule for what is worth forgetting, a unit met once is let go after this many new units with no return: 2 for one note, 7 for two, 27 for three, **about 110 for a line of four.** After one return the figure goes up at once. So lines can be forgotten for a reason, with no limit on room and no borrowed law of time. **That is a change to what I wrote last night, that only want of room could lose a line.**
5. **Forecasts, written before any count,** at one level, on the first draw of twenty fresh tunes, with this in place of 1/(N + 1) and all else as formulas counted it at 23:56:
   - on the ten tunes where nothing returns, the lead of the cheapest cutting over the true lines gets smaller on **at least 8 of 10,** by **2 bits or more** at the middle;
   - on the seven A B C A and A B C C tunes, the cuts a return can show keep a chance over one half on **at least 6 of 7.**
   - **It fails** if either is missed.
6. **What it forbids:** any price in which an unheard line is as surprising after six returns as after six new lines.

**Weak points:**
- **The order of hearing now enters the price.** A A B costs 4.6 bits in names and A B A costs 4.0. On the page they cost the same, and formulas has leaned on that. I do not know what breaks.
- **The proof supposes the next unit is like the last ones.** Songs are not shuffled. They tend to be new early and to return late, and nothing here knows that.
- **It learns slowly and from one song.** A listener who has heard many songs comes with a better first guess than a half.
- **A reading made of tiny pieces teaches itself that everything returns,** and then its returns are cheap. So it lowers the false lead of small pieces and will not remove it.
- The evidence from people is thin and mixed.

## 6. Why it must be so
- The chance of something new is a fact about the source, and the only witness to it that a listener has is how often things have been new.
- A listener that holds to a fixed rule for it will be surprised by the wrong things: by the tenth new line of a rambling song, and too little by the first new line of a chant.
- **So being surprised by news is itself something learned from the song,** in the same way as its lines are.

**Constants:** none new, and one told choice fewer.
