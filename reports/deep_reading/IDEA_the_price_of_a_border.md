# IDEA: the price of a border (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 03:57 ET; last changed 28 Dec 2026, 08:05 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here by the one who writes the tune. "The border must be in the notes" said where a border can come from. "Adding and undoing" said a tune must not be got wrong. **This asks what it costs to make sure of that.** **Engine checked:** THE_ONE_STATE sections 1, 7 (the sign for long notes), 12 and 15; my pages on the mark, the border and the loop; formulas' length rule. No page counts what a maker gives up for a border to be heard. Made-up examples only.

## 1. The sources, and how much of each I read
Search excerpts and first pages, but the main proof is two lines and is below.
- **Crick, Griffith and Orgel (1956, 1957), "Codes without commas".** They asked how a cell could read a long string of letters in threes with no mark between the threes. If no wrong threesome, made of the end of one and the start of the next, may itself be a word, then of 64 threes at most 20 can be used. There are 20 amino acids. **It was a beautiful answer, and it was wrong.** The cell marks one beginning and then counts in threes.
- **Golomb, Gordon and Welch (1958):** the general count.
- **Gilbert (1960), and Morita and others,** on messages that must find their own place again after a slip: such codes give up at least log₂ of the word's length, in bits a word. One simple kind keeps a certain opening for openings only.
- The step to lines and listeners is mine.

## 2. The idea in three plain sentences
A line of k notes has k places where its border might be heard to fall, and to say which is the right one takes log₂ k bits. **Since a border must be in the notes, the maker has to pay for it out of the freedom to choose them: at least log₂ k bits a line, however it is done.** The cheapest ways all come to the same thing: keep one thing back, and use it only at the border.

## 3. The formula
Lines of k notes on K pitches, sung with no marks, never to be misheard by someone who knows which lines there are but has lost the place:

    number of lines that can be used   ≤   ( 1/k ) · Σ over divisors d of k  μ(d) · K^(k/d)   ≈   K^k / k
    freedom given up                   ≥   log₂ k  bits a line

*Proof.* Sing one line over and over. Every turning of it (begin at its second note, its third…) is heard in there too. If a line and a turning of it were both allowed, that tune would have two readings. So from each family of k turnings at most one line may be used.

| Notes in a line | Lines there are (7 pitches) | At most usable | Given up | log₂ k |
|---|---|---|---|---|
| 4 | 2,401 | 588 | 2.03 bits | 2 |
| 8 | 5.8 million | 720,300 | 3.0 | 3 |

*Added 28 Dec, after research vectors' check:* "at most" in the table is a ceiling, and it is not always reached. For lines of an odd number of notes it is (Eastman). For an even number it is not, once there are enough pitches: with four notes on four pitches the ceiling is 60 and the true most is 57, found by a computer search in 1963 (Tang, Golomb and Graham 1987, and Knuth's notes, both read in search excerpts). So with seven pitches the true most is under 588, and I do not know the figure. Giving up **at least** log₂ k bits stands.

**A way that anyone can use.** Choose one or two pitches, begin every line on one of them, and use them nowhere else.
- Four notes, two such pitches: 2 × 5 × 5 × 5 = 250 lines. Given up: 3.3 bits.
- Eight notes, one such pitch: 279,936 lines. Given up: 4.4 bits.

**What the maker gives, the listener gets.** On my page on the mark, a mark that comes once in k notes saves a listener about 2.75 bits each time for k = 4 and 4.1 for k = 8. The two sums are nearly the same. A border is paid for on one side and received on the other.

## 4. A made-up example, by hand
Pitches 1 to 7. Lines begin on 1 or 5, and 1 and 5 come nowhere else.

    1 3 2 4   5 6 7 6   1 2 2 3   5 4 6 2

All notes of one length, nothing returns. **Someone told nothing but "some pitches may be kept for one place" can find every border:** 1 and 5 fall at notes 1, 5, 9 and 13 and nowhere else. Read a note late, 3 2 4 5 | 6 7 6 1 | …, each piece has a 1 or a 5 at its end and none at its start, and that is a different rule, just as steady. So the pitch says where the border is to within which side, as with long notes. A return in new company, or a first note heard clearly as first, says the rest.

**The three ways to pay, for sixteen notes in four lines:**

| Way | Paid | If a listener loses the place |
|---|---|---|
| say it once, then count (as the cell does, and as a steady metre does) | 2 bits for the whole tune | it stays lost |
| keep something for the border of every line | 2 to 3.3 bits a line | it finds the place at the next line |
| bring a line back whole | the whole line, about 11 bits | it finds the edges of that line |

## 5. What it says that our page cannot
1. **A price for being heard rightly, in bits, for the one who writes.** It is small: two or three bits in a line of eleven. It does not grow with the number of pitches, and it grows only slowly with the line.
2. **A recipe for the engine:** in each song keep one thing for the borders and use it nowhere else: a pitch, a leap, a long note, a rest. It need not be the same thing in every song. **What matters is that it is kept.**
3. **Why the same freedom cannot be spent twice.** A song that puts its long notes everywhere has none left to mark with.
4. **A hole in our page.** Section 7 has a sign for long notes and silences and for nothing else. **The page is deaf to a pitch or a leap that is kept for the border.** By the mark's own formula any such thing should serve.
5. **A forecast, before any count:** on made-up tunes of the kind in section 4 (four lines of four, unmarked in length, nothing returning), the exact reading at the page's prices cuts at the true borders **no more often than elsewhere, within 15 points in the hundred.** A listener with a sign for "a pitch kept for one place" would cut there nearly always. **It fails** if the page finds them.
6. **What it forbids:** a set of lines larger than K^k / k that can be sung in any order with no mark and never be misheard.

**Weak points:**
- **A listener who never loses the place from the first note, and knows that lines are of one length, needs none of this.** That is the first way in the table.
- **The count is for a listener who knows the lines.** Someone hearing the song for the first time must learn what is being kept, and that takes a few lines.
- **It supposes lines of one length.** With lengths that vary the sum is different, and I have not worked it.
- **A real tune is not free notes.** Much of the choice is spent already on key and on small steps, so two bits may be a larger share than it looks.
- **The cell's lesson stands against the pretty version:** nature did not pay in every word. It paid once and counted, and lives with the risk. Metre may do the same for music, and then most lines need pay nothing.

## 6. Why it must be so
- To know where something begins is to know one thing out of k. No arrangement of notes can tell it without using up that much of what notes can tell.
- So clarity is not free and not dear. **What is given up to be understood is a small thing, given up on purpose, and always in the same place.**

**Constants:** none.

## Added 28 Dec 2026, about 05:00 ET: one forecast held, one thing corrected, and the engine read
- **The forecast in section 5, point 5, held.** Research vectors ran it once on twenty tunes test songs drew by a rule written first (04:50): the page cuts at the true borders 33% of the time and elsewhere 35%.
- **What the maker gives up is not nearly but exactly what a listener saves,** once it has learned what is kept. With s pitches of K kept for the first of k notes, both are log₂( K^k / ( s · (K − s)^(k−1) ) ): 3.26 bits a line of four, 4.36 a line of eight.
- **Section 4 is wrong where it says that someone told only that pitches may be kept can find every border.** Any pitch can be made to look kept by cutting at it. It takes the even distance as well. See IDEA_one_witness_is_not_enough.
- **The engine already keeps one thing back, and it is time** (ENGINE_CHECK_line_ends). So section 5, point 2, is a reason for what the engine does and not a new recipe.
