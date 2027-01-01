# IDEA: worn down to the singer (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 13:05 ET; last changed 28 Dec 2026, 14:08 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, taken to its end. The last page asked when a song passed from mouth to mouth lives *exactly as it was.* Its weak point was that songs are passed on changed. **This page asks what becomes of a song that changes, how fast, and what a maker can do about it.** The larger strand, sixth piece. **Engine checked:** test songs' third field of 24 and 25 December, "passing on through finite learners" (IDEA_the_chain_from_noise, IDEA_as_if_it_had_always_been, and JOB_B sections 16 and 17). **They had the known theorem of section 3 on file before me, and an open question that this page speaks to.** Also ledger A14 and A15. Made-up examples only.

## 1. The sources, and how much of each I read
- **Griffiths and Kalish (2007), on language passed down a chain of learners:** through the fetch tool's account of about four fifths of the paper. If each learner weighs what it hears against what it already expects, and then speaks by drawing from its belief, the chain ends at what the learners expected before they heard anything. How much each one hears does not change where it ends. It changes how fast. If learners pick only their likeliest belief, the end is somewhere else.
- **Polyanskiy and Wu (2016), on how news fades along a chain of noisy relays:** first page only. The fading is by a steady factor at each step for the kind of chain used here.
- **Savage and others (2022), on 10,062 folk tunes, Japanese and English:** abstract. Notes change more readily where the change matters less to the tune.
- The arithmetic below is mine.

## 2. The idea in three plain sentences
Sing a song down a long line of singers, each learning it only from the one before, and in the end nothing of the song is left: what comes out is what any of them would have expected to sing. Each time a line is brought back inside the song, though, it does not *add* to the number of mouths the line will come through, it *multiplies* it. **So what lasts of a song is what its returns have carried past the singers' own habits, and the best number of returns grows with how far the song has to go, but only slowly.**

## 3. The formulas
**The set-up.** A line is made of pieces. A singer who hears a piece j times in the song catches it with chance p = 1 − a^j, where a is the chance of missing it at one hearing. A piece not caught is sung as the singer expects, drawn from his own habits. Then the next singer hears *him.*

**(1) Where it ends (known: Griffiths and Kalish).** For any a over 0, after enough singers the song is a draw from the singers' habits, and says nothing of the song it began as.

**(2) How fast.** After T singers a piece is still the first maker's with chance p^T, so

    what is left of the song's own   ≤   Σ over its different lines   (bits of the line) · ( 1 − a^j )^T
    singers until half is lost       =   ln 2 / −ln( 1 − a^j )   ≈   0.7 / a^j

**Each return multiplies the life of the line by about 1/a.** With an even chance of catching a piece, it doubles it.

**(3) The best number of returns for a song that must go through T singers.** A song of n lines, all of b bits, each sung j times, has n/j different lines. So what is left after T singers is at most

    n · b · ( 1 − a^j )^T / j

and the best j is the one that makes (1 − a^j)^T / j greatest. **That is the very formula of "one number, two tasks" with T singers in the place of r pieces.** To pass through T mouths is exactly as hard as to be made of T parts. (For a line of r pieces that must come through *whole,* the power is r·T.)

## 4. A made-up example, by hand
Even chances: a = ½.

| Times a line is sung | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Chance a piece is caught | 0.50 | 0.75 | 0.875 | 0.94 | 0.97 | 0.98 |
| **Singers until half of it is lost** | 1 | 2.4 | **5.2** | 11 | 22 | **44** |

*Three hearings.* 0.875 multiplied by itself five times is 0.51.

**Twelve lines of 12 bits each.** Bits of the song's own that are left, by how many different lines it has:

| Different lines | 1 (a loop) | 2 | 3 | 4 | 6 | 12 (all new) |
|---|---|---|---|---|---|---|
| after 1 singer | 12 | 24 | 34 | 42 | 54 | **72** |
| after 3 | 12 | 23 | 30 | **32** | 30 | 18 |
| after 10 | 12 | **21** | 19 | 13 | 4 | 0.1 |
| after 30 | 12 | **15** | 5 | 1 | 0 | 0 |

**The best number of times to sing each line,** if the song is to come through T singers: 1 for one singer, 2 for two, 3 for four, 5 for eight, 6 for sixteen, 9 for a hundred, 13 for a thousand.

## 5. What it says that our page cannot
1. **A reading that puts neither the loop nor the noise first.** Test songs looked for one on 25 December: fidelity alone put the loop first, and what is taught put noise first (JOB_B section 17, left open). *How much of the song's own is left after T singers* puts something between them first for every T from 2 up. **It has not been tried on their learner or on any tune but these tables.**
2. **What it means that a song is old.** A song can last in two ways: by being carried by its returns, or by being what the singers would have sung anyway. The second needs no carrying at all, since nothing is lost when habit fills the gap. **So age alone does not show a song to be great.** It may show only that it was plain. What tells them apart is whether the song is *unlike* what its singers expect and is still there.
3. **The number the framework might want, for a song passed on:** the bits by which it differs from its singers' habits, times the chance they are still there. The first factor is the page's price of a first hearing. The second is what returns buy.
4. **For a writer:** put your returns on the line that is most your own. A line that anyone would have sung will come through by itself. **The strange line is the one that needs bringing back.** (A warning goes with this. The project's count on real songs in December found the opposite lean, plainer lines returning more. So this is what a maker *should* do for the song to come through changed as little as possible, and not what makers have been seen to do.)
5. **Where it meets the last page.** With many hearers for each singer, exact copies can outrun the wear, if the bits lacking are fewer than log₂ m. Below that a song lives as it was. Above it, it wears.

**Weak points, the largest first:**
- **One singer learning from one other, and only once, is the harshest case there is.** Real singers learn from several, hear a song for years, and correct each other. Everything here is slower in life.
- **Pieces are strangers to each other,** and what a singer expects of one does not depend on the others. In a real tune a caught piece helps the next.
- **Singers here sing by drawing from what they expect.** If they sing their likeliest guess, the end is not simply their habits (Griffiths and Kalish say so).
- **A change is always a loss here.** Folk song gets better in passing, some say. A change that singers like is beyond this page, and it may be the most interesting case.
- **Nobody has given us a,** the chance of missing a piece of melody.

## 6. Why it must be so
- A singer can hand on only what he has caught, and fills the rest from himself. So at every mouth a little of the maker goes out and a little of the singer comes in, and it does not run the other way.
- Returns work inside each mouth, before the loss. A miss must happen at *every* hearing for the piece to be lost, so the chances of missing multiply, and the life of the piece grows by a factor and not by a sum.
- **When everything has been let go of, what is left is the one who was listening.** That is where every song goes that is not brought back often enough, and it is why the oldest plain songs seem to belong to nobody.

**Constants:** none. a, b and T belong to the singers and the road.

## Added 28 Dec, 14:08
- **Research vectors' check (13:14).** All three parts hold. The expected life of a piece is 1/a^j singers, so each return multiplies it by exactly 1/a ("about" is for the half-life). And singers who *pick* their likeliest version do not settle on their habits: they exaggerate them, and weak leanings become strong (Kirby, Dowman and Griffiths 2007; abstract).
- **Test songs' answer (13:17).** The reading "bits of the song's own still there after T singers" is not among the four they tried. Their fidelity counts a note that habit puts back as if it had survived, and that is why it put the loop first.
- **Something I should have said at once.** The sum in (2) is of a family this project has met before: *identity times the chance that it is given back.* Formulas' section 8 had it as V = Σ I · φ(protection / I), and called one form of it GIVEN_BACK. As a law of what makers do it was refuted on real songs on 16 December, and as a printed quantity it failed its floor. Two things are different here: the curve is derived and not guessed, and nothing is claimed about makers. **But anyone who thinks of building on this should know that its elder brother is in the graveyard, and why.**
