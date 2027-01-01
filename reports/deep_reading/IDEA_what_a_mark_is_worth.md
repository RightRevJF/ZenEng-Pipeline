# IDEA: what a mark is worth, and which side of it the end falls (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 20:51 ET; last changed 27 Dec 2026, 20:51 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It follows "a loop has no end", which said an end needs a difference and did not say how much. A **mark** is any note that stands out: here, one held longer than the rest. **Engine checked:** THE_ONE_STATE sections 1, 7 and 9; research vectors' 01:01 to 02:36 on learned signs; formulas' 20:12. Section 7 still lists as told: "long notes and silences are what line ends look like". It also says that whether a unit ends on the long note or begins with it "is one more thing told, not a derivation". **This page offers the derivation.** Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **De la Mora, Nespor and Toro (2013),** whole. Tones going long, short, long, short. Spanish-speaking adults paired them short–long (67%). Rats were at chance (49.99%).
- **Yoshida and others (2010),** whole. The same with infants. At five to six months, no preference. At seven to eight months, English-learning infants had one and Japanese-learning infants did not. The authors credit the language heard.
- **Toro and Nespor (2015),** whole. Rats first given long–short pairs then grouped long–short. Those given short–long grouped short–long.
- So a long note does not say by nature that it ends something. **The side is learned, and either side can be.**
- That a rare thing is worth more bits is Shannon's. The step to marks and ends is mine.

## 2. The idea in three plain sentences
A mark that comes once in a long while is dear, because each time the listener is surprised; but if it always comes where a cut is, it costs nothing. **So the rarer the mark, the more is saved by hearing an end there, and an end is as large as its mark is rare.** Whether the end falls before the mark or after it is told by the first line that comes back in new company: cut on the wrong side, the line carries off its neighbour's last note and is a stranger.

## 3. The formulas
**The size.** Let the mark come once in every k places. Keep the page's table of signs: how often a mark falls at a cut, and how often away from one. Cut anywhere but at the mark, and among the k − 1 places away from the cut one is marked. Each time round that costs

    w(k) = (k − 1) · H( 1 / (k − 1) )  bits        H(q) = −q log₂ q − (1 − q) log₂(1 − q)

and cut at the mark it costs nothing, once learned. For large k this is about log₂ k + 1.44. **Twice as rare, one bit more.**

| Once in | 2 | 3 | 4 | 5 | 8 | 16 |
|---|---|---|---|---|---|---|
| w(k), bits each time | **0** | 2.0 | 2.75 | 3.25 | 4.14 | 5.30 |

**The side.** Every time a known line comes after a line it has not come after before, the wrong side pays for a new line where the right side pays for a name:

    lost by the wrong side  ≈  ( returns in new company ) × ( price of a new line − price of a name )

## 4. A made-up example, by hand
Lines of four notes, the last held. A new note 4 bits, a new unit log₂(N + 1) more, a known one log₂((N + 1) / its count).

**A B C A.** Cut after the held note: 16, 17, 17.6, then A again for **2.** In all 52.6.
Cut before the held note: a₁a₂a₃ | a₄b₁b₂b₃ | b₄c₁c₂c₃ | **c₄a₁a₂a₃** | a₄. The fourth unit holds all of A but its last note, and has never been met: **18 bits** where a name would do. In all 70.9.
Cut on both sides, so that the held note is a unit of its own: about 63.

**A B A C A:** two returns in new company, and the wrong side is 35.6 bits dearer.
**A B C D:** nothing returns, and the sides differ by 2.3 bits. The side is open.
**Long, short, long, short:** k = 2, so the mark is worth nothing, and every return is in old company, so the side is never told. **That is the pattern on which rats and young infants show no side.**

**The loop A B C A B C with only C held longer than the other lines' ends:** at the level of lines, k = 3, and the mark is worth 2.0 bits a round. The beginning is worth 0.58 in the first round and less after. So from then on the mark decides, and the group ends after C. Hold A longer and it ends after A.

## 5. What it says that our page cannot
1. **How large a difference must be to make an end: not how long the note is held, but how seldom.** Once it can be told apart at all, only its rarity counts.
2. **A mark used at every line cannot end a verse.** At the level of lines it comes every time and is worth nothing. The lines of tonight's rows were all held alike.
3. **The told line in section 7 may be able to go.** Its size is w(k). Its side follows from returns in new company. No appeal to when a unit "is taken to close" is needed.
4. **It agrees with something research vectors found and did not look for.** With nothing told, their cuts fell on the long notes where lines came back early, and not where the first thing to come back was a half-song. A half-song that comes back whole brings its lines in their old company, and tells no side.
5. **A forecast for made-up rows, written before any count:** with nothing told, in A B C A and A B A C with held last notes, the cut goes after the held note. With every line's *first* note held instead, it goes before it. In a loop of two notes, long and short, neither side wins by more than the first round's difference.
6. **What it forbids:** in a loop of like lines, a group end that stays where it was when the one longer note is moved to another line.

**Weak points:**
- **"Long" and "longer" must be two kinds the ear can part.** How far apart they must be is a number this page does not have.
- **The page's table looks at the note before a cut.** That is a telling of the side too, hidden in how the table is kept. For a fair check the table must be kept for both neighbours of a cut.
- **A listener who has heard other songs already knows the side.** Then the first return adds little.
- **Until the first return in new company, the side is open.** A small listener who must cut before that may cut wrongly and be led down that path.
- Rarity is not enough. A rare mark that never falls twice at a cut is only a surprise.

## 6. Why it must be so
- Anything rare has to be paid for, unless something already held says where it will come. A cut is such a thing. So cuts are drawn to rare marks, whatever the mark is made of.
- What belongs to a line goes with it when it moves. Only when a line moves can a listener see which notes go with it. **So the side of an end cannot be known from one hearing in one company, by anyone, and is known at once from two.**

**Constants:** none new.
