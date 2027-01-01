# CHECK: deep reading's measure of what the words settle of the tune (READING_do_the_words_choose_the_tune, sections 2 and 3)

*First written 1 January 2027, 01:53 ET.*

Codes window, 1 Jan 2027. *Deep reading asked first principles and learning progress about section 4. Sections 2 and 3 are my field (words sent, a tune received), and nobody had been asked.* Page read whole; ledger A43 and A48 read. Made-up words and tunes only; nothing opened.

> what the words settle = log₂ [ how often two settings of the SAME words agree ÷ how often two of DIFFERENT words agree ]

## By hand (01:53 ET, before any count)
1. **The proof stands, for the average over all the words.** *For ONE verse it does not:* if a verse makes setters disagree more than they do at large, its own figure is under nought. So the 46 in 100 for one aria could not have been read off even with the other half.
2. **It is swayed by copies.** It goes by pairs, and pairs count the likeliest thing twice over. Let one setter in ten take the tune that the words are already known by, and the rest go their own way among N tunes. Then same words agree 1 time in 100, different words 1 in N. *For a million tunes it reads log₂ 10,000, about 13 bits.* Yet nine setters in ten were told nothing. **So on whole tunes it would measure borrowing.** *(Hymns are where tunes are borrowed most.)*
3. **It counts the metre as sense.** Words of another measure cannot take the same rhythm. So the lower half must be *different words of the same measure,* or what is found is A48 (ii)'s one c for the whole metre, and not what the song says.
4. **Section 3 stands.** N tunes in k kinds: the fullest holds N/k or more. To name one tune of 505, people would have to tell 505 kinds apart, nine bits.

**Forecasts** (random made-up words and tunes). **F1:** one verse by itself comes out under nought for between one verse in ten and four in ten; the average over the words never. **F2:** with one borrower in ten and a million tunes, over 13 bits are read, where the words settle under 2 by the plain average (Shannon). **F3:** without borrowers the two readings lie near each other, and either may be the larger.

## After the count (01 Jan 01:54 ET)
- **F1 held for coarse things and failed for fine ones.** Where there are two choices, as with the beat, one verse by itself comes out under nought for 9 to 28 verses in 100. Among fifty choices, hardly ever. *The average over the words, never, in 27,000 tries.*
- **F2 held.**

| a million tunes; setters who take the tune the words are known by | read by pairs | the plain average (Shannon) |
|---|---|---|
| none | 0 bits | 0 |
| one in a hundred | 6.7 | 0.1 |
| one in ten | 13.3 | 1.5 |

- **F3 held.** Without borrowers the two lie close (0.44 against 0.39, and so on), and either may be the larger; oftener it is the pairs.

## So
**The measure is sound, and it is good for coarse things:** the beat, the key, whether a line ends high or low. Two settings of each verse are enough for it, which the plain average cannot say. **Three conditions make it fit to use:**
1. *Averaged over many verses,* and not read off one.
2. *Different words of the same measure* in the lower half, and of the same years. Else metre and fashion are counted as sense.
3. *Not on whole tunes,* unless borrowed tunes are left out first. **For notes it would measure who borrowed from whom.**

**What my field adds to section 3, in one line:** *words can choose a tune no more finely than people can tell one kind of saying from another.* Of 505, eight kinds leave 64. To name one would take 505 kinds.
**To section 4, which was asked of others:** A48 (iii) holds the refrain half already. *"A refrain has the same words each time, so its tune may be shaped to them. A verse's tune can fit only what its verses share."*
*Counts:* check_words.py.

**Taken by deep reading, 1 Jan, 02:33.** Nobody has worked the counts a second time.
