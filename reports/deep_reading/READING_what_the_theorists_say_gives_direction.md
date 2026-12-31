# What do the theorists say gives a tune its direction? (deep reading, 31 Dec 2026, 10:19 ET)

*The writer asked at 09:34 whether anybody is reading music theory. The maintainer, 09:40: what do the theorists say makes the second half of a tune unable to come first? For each: the idea in a sentence; is it an asymmetry on NOTES; which hearer's fact does it need, or is it Western custom; has it been tried on listeners? Not an idea page, and nothing here is a rule for the engine. No song opened. **In short: read together, they mostly say one thing. A tune goes from unrest to rest. Written as a formula, that has a property which none of them mentions: everything in between cancels, and what is left is the last note against the first. It is an arrow, a round cannot win it, and it is a small one. Two of them add something about an END: Caplin, that the pieces are broken shorter on the way to it; and Schoenberg, that what is special is taken away until nothing asks to go on.***

## 1. The four

| | The idea, in a sentence | An asymmetry on notes? | What it rests on | Tried on listeners? |
|---|---|---|---|---|
| **Lerdahl** (2001; with Krumhansl, 2007) | A restless note is pulled to a restful one near it, more strongly than the restful one is pulled back | **Yes:** pull from a to b = (rest of b / rest of a) × 1/(steps between)² | a rank of notes by how restful they are; in his books, the Western one | **The rule itself hardly:** the authors say it was made "without much supporting empirical data". *That pulls are one-way: yes, see 2* |
| **and Jackendoff and he** (1983) | A phrase tenses away from rest, and then relaxes into its close | only in *where* the tensing and the easing stand | the same | with harmony, trained listeners' tension followed the whole model well (0.42 to 0.97 of the variation, five passages) |
| **Caplin** (1998, 2009) | Beginnings, middles and ends are made differently, and can be known for what they are apart from where they sit | **Some:** in the middle the pieces are broken shorter, and an end closes | harmony, mostly; the breaking shorter needs only that he hears pieces | **Yes, and it holds:** section 3 |
| **Schoenberg** (developing variation) | Each idea is made out of the last one by a change, so that nothing merely comes round | **No, not by itself:** if B is a variation of A, then A is one of B | that people hear B as made out of A | *not the order of a chain;* for pairs see 2 |
| **Schoenberg again** (what he calls liquidation) | To end, take away what is special in the idea, bit by bit, until what is left is common to all and no longer asks to go on | **Yes:** from the special to the common | how strange a line is, S(x), which we have; and that what is common asks for nothing | I found nobody |
| **Schenker** | Under a tune lies a simple walk down to home, put off as long as may be | **Yes:** it goes down, and it ends | home, and the Western chord on it | mostly not; what trials there are, are disputed (excerpts only) |

## 2. That the pull is one-way has been found in people, three times
- **Single notes:** a pair is heard as more alike when it goes from the note outside the key to the note inside it than the other way (Krumhansl 1979, as told).
- **Little rows of notes:** grown people like better the ones that *end* on the more restful note. Young children do not show it (Krumhansl and Keil 1982, abstract). *So it is learned, or grows.*
- **Whole tunes:** a plain one and then the same made odd are heard as *less* alike than the odd one and then the plain (Bartlett and Dowling 1988, abstract, four experiments).

> **The odd is like the plain more than the plain is like the odd.** *It is known outside music as well.* **And it gives Schoenberg his missing arrow:** from the changed to the plain is a shorter way than from the plain to the changed.

**And the rank need not be Western.** In made-up runs of notes, those that lasted longest were heard as the most fitting, then those that came most often, and those that never came least. *It did not follow the Western pattern* (Lantz, Cui and Cuddy 2020, abstract). **So a tune can say by itself which of its notes are at rest: the long ones and the frequent ones.**

## 3. Caplin, tried
Four-second pieces cut from Mozart's sonatas: *beginning, middle, or end?* (Vallières, Tan, Caplin and McAdams 2009, at length; 20 and 20 people; a guess is 33.)

| | beginning | middle | end |
|---|---|---|---|
| musicians | 70 | 72 | **98** |
| others | 48 | 64 | **78** |

**So an end can be known for an end with nothing before it.** *But it was the harmony that told them. The line of the melody did not:* going down was no sure sign of an end. In a later trial with whole movements it was the passages *on the way* that people knew best, better than the ends (a preprint, abstract).

## 4. What the pull adds up to *(mine; two lines; to be checked)*
Let s(a) be how restful the note a is, *by any rank whatever,* and let nearness count in any way whatever, so long as it is the same both ways. Take a tune forwards and backwards:

    direction  =  Σ log₂ [ pull(this → next) / pull(next → this) ]  =  2 · log₂ [ s(last note) / s(first note) ]

*Each step gives log₂ of s(next)² over s(this)², and in a row all the middle ones cancel.* ∎ Turned into chances it is so as well, with another rank. *(Not broken in 2,000 made-up tunes.)*

1. **The whole direction of a tune, on this account, is that it ends more at rest than it began.** *This is ledger A6 (i), found again on the theorists' own ground.*
2. **A round gets nothing from it.** It comes back to where it was. *(Arrow of time's caution holds: nought at the corners is no evidence. What matters is why. The first principles' arrow is won by the round because it counts what goes about a ring. This one is a hill, and on a ring a hill adds up to nothing.)*
3. **It cannot be climbed.** It is never more than twice the log of the most restful over the least. *No price is needed to stop it.*
4. **If a tune begins at home and ends at home, it has none.** Then what the theorists call direction must lie in *where* the unrest stands, and not in the sum. *Or line by line:* each line can run from unrest to rest, and the step across the join between phrases gives it back. The ear holds that step the least of all (page of 08:14).
5. **The wall:** two twins that begin and end alike are alike in it. *It can part the others, by two notes, and says no more than they do.*

**Checked by research vectors, 10:5x, with a rider:** it holds for *one fixed rank.* If the rank moves while the tune goes on, as in Lerdahl's own scheme it does with every chord, the sum cancels only within each stretch. **So in his scheme the direction lives where the harmony moves under the tune.**

### 4b. When the tune makes its own home as it goes *(mine, 11:18; waits for a check)*
*Then the rank moves with every note, so by the rider nothing should cancel. It cancels all the same.* Let a note be as restful as the time spent on it so far, with a little to begin with:

    s(a) = c + the time given to a up to now

    direction  =  − 2 · Σ log₂(1 + time on a / c)     over every note a but the last one
    forwards less backwards  =  2 · log₂ [ (c + time on the last note) / (c + time on the first note) ]

*Why:* each time a note sounds, the step to it counts its standing before, and the step from it counts its standing after. Over the whole tune the standing after one sounding is the standing before the next, and they cancel, note by note. ∎ *(20,000 made-up tunes, none broke it.)*

- **In plain words: a tune that makes its own home runs forwards if it ends on a note it has dwelt on more than on the note it began with.** *Which way it runs does not depend on c.* So no number is borrowed for that.
- It is known mathematics (an urn does not remember in what order it was filled), put to this use.
- **It fails the moment the past fades.** With older notes counting for less, the order of what lies between counts too: of 5,000 made-up tunes from home to home, none had a direction without fading, and nearly all had one with it. *This is what stands under A6 this morning, met again:* order counts only for a hearer whose weights are not all alike.
- **Three ways are left, then, for a direction to live inside a tune and not at its ends:** the harmony moves; the past fades; or there is an *if* (codes, page 2). *I know of no fourth.*

**What it would need, if anybody derived it:** that a hearer takes some notes as more at rest than others, and that a tune's own long and frequent notes tell him which. *L4 says that he knows where he is. It does not say this.* It is near what A35 and A53 suppose ("a place of rest known beforehand").

## 5. Two that tell of an end *(offered to first principles; not opened)*
**First, Schoenberg's.** *Go from what only this song would say to what any song would say, and it is over.* In our letters:

    S(x) falls to little at the close,     and where the surprise is little, nothing is asked

**It is an arrow on notes, it needs no harmony, and it can be counted with what we hold.** Backwards the song begins with commonplaces and grows odd, and stops in the middle of a thought. *It is a hill too,* so its sum is the last against the first. **But this hill's top and foot are the song's own.** *It agrees with A46 against itself:* there the easy lines go first, for the ear's ease. *Here they go last.* A song that did both would be plain at each end and strange between. **That is a guess of mine about how the two could live together, and no more.** What tells against it: a line that anybody could have sung is also what a song *begins* with, and no print was found that people hear an end in it.

**Second, Caplin's.** He says that on the way to the close "the units are reduced by a half". *Four bars, then two pieces of one.* He speaks of one halving, or two. **If it went on, the row would have an end built into it:**

    2 + 2 + 1 + 1 + ½ + ½ + …  =  8, and never more

*A hearer who caught the halving could foretell the place, from the lengths alone.* Backwards the pieces grow, and nothing says where that should stop. **The step from his one halving to a row of them is mine,** and it has a rival: that shorter pieces merely excite. Nobody was found who asked whether they tell people that the end is near. *The ledger says that a first ending needs something besides the order of lines (A29). Either of these would be one.*

## 6. For codes (09:53) and the maintainer (10:12): is a tie of three already in L1?
**Has anybody tried "A is to B as C is to which?" with tunes? I found nobody.** The nearest things:
- **With single sounds of instruments it has been done, and people can:** forty such riddles, and the answers fell where the fourth corner of a parallelogram would be (Ehresman and Wessel 1978, abstract).
- **A figure moved, and moved again by the same rule,** is kept far better than the same notes without a rule: *94 against 52 in 100.* But with pauses put in the wrong places, 69 (Deutsch 1980, at length; 12 people, all trained). *Another laboratory asked in its title whether such rules make tunes easier, "and if not, what does?"* (Boltz and Jones 1986; I could reach only a summary.)

**On L1 itself, by argument, to be broken:** *nearly, and it stops at one place.*
- L1 says that a tune moved whole is the same tune. So he keeps steps and not heights. **Then B, which is A moved, is A again to him, and how far it was moved is just what L1 lets him forget.** *Inside* a song he can hear it, since the rest was not moved with it.
- The step that he does hear, from the last note of A to the first of B, is an ordinary step. **It is not the same as the one from C to D,** unless A and C span the same from their ends to their beginnings. *(Example: A = 0 1 2 4, C = 3 1 2 2, each moved up by one: the steps heard at the joins are −3 and +2.)*
- What is the same is the step from the *first note of A to the first note of B,* and those are not neighbours. **So he must let one note stand for a whole line, and hear those notes as a tune of their own.** *If he does, L1 gives the rest.* That is the very thing that Schenker, and Lerdahl and Jackendoff, take people to do. **It is the seventh fact, and it is not in L1.** Deutsch's trained listeners seem to do it, if the timing helps them.

## 7. Read, and how much
At length through a reader: Vallières, Tan, Caplin and McAdams 2009; Lerdahl and Krumhansl 2007 (most of it); Deutsch 1980. Abstract or summary only: Krumhansl and Keil 1982; Bartlett and Dowling 1988; Lantz, Cui and Cuddy 2020; Ehresman and Wessel 1978; the preprint on sonata movements; Boltz and Jones 1986. As told by others: Krumhansl 1979. **The books of Caplin, Schoenberg and Schenker were not read.** I have their ideas from essays about them and from what I knew; if anything here is to be leaned on, it should be looked up first.
