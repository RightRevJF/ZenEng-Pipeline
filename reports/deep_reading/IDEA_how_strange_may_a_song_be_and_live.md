# IDEA: how strange may a song be, and live? (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 12:05 ET; last changed 28 Dec 2026, 13:05 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, at the size of a people: when does a people lose a song? The larger strand, fifth piece. **Engine checked:** FORMULAS.md section 0 ("a song is the most particular thing that can still be given back", with an unset allowance δ for what may be lost); research vectors' M2 of 14 December ("the share a listener carries away"; mended six times, never read on songs); ledger A12, A14. **What was missing in both is the size of the allowance. This page gets it from the arithmetic of a song passing from mouth to mouth.** Made-up examples only.

## 1. The sources, and how much of each I read
- **Enquist, Strimling, Eriksson, Laland and Sjöstrand (2010), "One cultural parent makes no culture":** through the fetch tool's account. A thing passed on by learning lasts only if (chance that one learning works) × (number of people it is learned from) is over 1. In a small group even a thing that passes this is lost in the end, but it may take very long.
- **Eigen (1971), on how long a message can be and still be copied down the generations:** through a 2024 paper, through the fetch tool's account. The longest message is about (natural log of the number of copies made) / (chance of a mistake at each letter).
- **Rubin, *Memory in Oral Traditions* (1995):** abstract only. Ballads and counting rhymes are among the most stable things passed on by memory.
- What is mine is to join these to "the second hearing", and to ask how many different lines a song may have.

## 2. The idea in three plain sentences
Every bit that a hearer still lacks after hearing a song halves the chance that he can sing it, and a song dies out unless each singer makes more than one new singer. So a song lives only if the bits its hearers lack are fewer than the logarithm of the number of people each singer reaches. **Of all the songs that keep that rule, the most particular one has as many different lines as the rule allows, and each more has to be paid for with a crowd several times as large.**

## 3. The formulas
**The set-up.** Someone who has the song sings it to m people who do not. Each of them has it afterwards with chance P, one apart from another, and sings it on in the same way. A singer who does not have it right does not pass it on. Let B = −log₂ P be the bits lacking. For the page's listener who sings by drawing from what it expects, B is the second hearing (A14).

**Theorem (known, put in bits).** The song can live on only if m · P > 1, that is

    B   <   log₂ m

*Proof.* This is a branching process with m · P new singers for each singer on average. At one or under, such a process dies out with certainty. Over one, it has a chance of never dying. ∎ (Galton and Watson. It is Enquist's rule and Eigen's rule in other clothes.)

**So the allowance in "can still be given back" is not ours to choose:** the least chance that will do is 1/m.

**How many different lines?** Let ℓ(j) be the bits lacking on one line after j hearings, and let a mistake in any line lose the song. Then B = Σ ℓ(n_a). For n lines sung, k different, and ℓ falling by less each time,

    B is least when all the lines are sung equally often:   B  =  k · ℓ( n / k )
    the most different lines a living song can have:        the largest k with  k · ℓ( n / k )  <  log₂ m
    its share of returns                                    =  1 − k / n

*Proof of the first.* A sum of a convex function under a fixed total is least when the shares are even. ∎

**If a song may be passed on in parts,** and a line lives or dies by itself, the rule is for each line alone: ℓ(n_a) < log₂ m. Then each line needs just the least number of hearings that passes it.

## 4. A made-up example, by hand
A line has four pieces. At each hearing each piece is caught, or not, with even chances. A line heard j times is then sung right with chance (1 − ½^j)⁴. The song is twelve lines long.

| Different lines | Times each is sung | Bits lacking, whole song | Each singer must reach more than |
|---|---|---|---|
| 1 | 12 | 0.0 | 1 person |
| 2 | 6 | 0.2 | 1.1 |
| 3 | 4 | 1.1 | 2.2 |
| **4** | **3** | **3.1** | **8.5** |
| 5 | 2 or 3 | 6.5 | 92 |
| 6 | 2 | 10.0 | 1,000 |
| 12 | 1 | 48 | 280 million million |

*The row for four.* One line after three hearings: (7/8)⁴ = 0.586, which is 0.77 bits lacking. Four lines: 3.08 bits. 2^3.08 = 8.5.

**A singer who reaches ten people can carry a song of four different lines, two thirds of it returns. To carry six he must reach a thousand.** With ten hearers and four lines the song has 1.18 new singers for each old one, and one chance in three of never dying out.

**Passed on line by line, instead:** a singer who reaches 2 people needs each line sung three times. One who reaches 5 needs each twice. One who reaches 20 need sing each only once.

## 5. What it says that our page cannot
1. **The first principle of FORMULAS gets its missing number.** "The most particular thing that can still be given back" now reads: *the most bits of its own, with fewer than log₂ m bits lacking after a hearing.* Both are quantities the page has: what the tune costs the first time, and what it costs the second.
2. **A best share of returns that needs no choice of what to count.** A12 and A14 had to say what is gained. Here nothing is gained but living on. The song is as particular as it can be, and the share of returns falls out.
3. **It turns the all-or-nothing listener round.** In A14 such a listener wanted no returns, when single lines were counted. If the *whole* song must live, even that listener wants them: with one chance in three at a hearing, twelve lines all new need a crowd of half a million each, and four lines three times over need a crowd of five. **What multiplies across lines makes returns worth having for everybody.**
4. **Crowds buy little.** The allowance grows as the logarithm. A hundred times the crowd is under seven more bits. So a song sung by a mother to two children and a song sung to a thousand differ by nine bits, and no more.
5. **For a writer:** each different line you add to a song of fixed length does not cost a little more, it multiplies what is asked of the world. The cheapest way to be particular is a few different lines, each well worth its room, brought back.
6. **What it forbids:** a song that lives by mouth alone, from single hearings, with many different lines and few returns. **That could fail:** long ballads have many verses. The tune of a ballad is one stanza sung over and over, which passes. The words are not, and must be held up by something else: story, rhyme, the tune itself, many hearings.

**Weak points, the largest first:**
- **m is not in the notes.** It belongs to the world the song is sung in. The rule leans on it only through its logarithm, but it is a number from outside, and I say so.
- **One hearing, and no second chance, is far too harsh.** People hear a song many times and from many singers, and records changed all of it. Each more chance adds to P. The shape stays, and the figures do not.
- **"Exactly right or not at all" is not how songs live.** They are passed on changed. A changed copy that is easier to keep may outlive the song. Then what lives is whatever has worn down until it fits. That is worth a page of its own.
- **The curve ℓ(j) is not known for melodies.** The table is for made-up pieces.
- **Living is not greatness.** A song can live by being easy. The rule says how particular a living song *may* be. It does not say that the particular ones are the ones that are kept.

## 6. Why it must be so
- A people is a listener with a very large room and a leak in it. Each singer dies or forgets, so whatever is not handed on faster than it is lost will be gone.
- To hand on is to give back whole, and that multiplies, line by line. Only a logarithm can stand against a product.
- **So every song that has come down by mouth has passed one test, always the same:** that it lacked fewer bits, after a hearing, than the log of the people who heard.

**Constants:** one from outside, m, and only through log₂ m.

## Added 28 Dec, 13:05, after research vectors' check (12:12)
- **The threshold holds.** "Lives on" means with some chance, and not for certain.
- **"Least when all the lines are sung equally often" rests on ℓ falling by less at each hearing.** That was said above section 3's proof, and I left it out of the ledger. They give a curve for which it fails: a line that hardly improves for four hearings and then "clicks". For such lines it pays to give one line all the hearings and let the other go by once. The rule for every curve is: the largest k for which the *least* sum of ℓ over all ways of sharing n hearings is under log₂ m.
