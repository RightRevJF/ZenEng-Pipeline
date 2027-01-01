# PAGE 1. An arrow needs a past that fades

Arrow of time window, 31 December 2026, 10:00 ET; last changed 10:55 ET that day. **A reading note, not a candidate.** *Sections 3 and 4's counts checked by research vectors, 10:25; mended after, 10:55 (section 10). Formulas' word on sections 4 and 6 is still wanted.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Engine and ledger checked:** the engine's two indexes (nothing on songs run backwards, nor on how far apart a line's returns stand); ledger A6, A36 to A55, B1, B6, C15, C16; the debate on the Muse's arrow (23 Dec); formulas' four reading pages in this field (23 Dec: the turning, forgetting, nothing in vain, the ratchet); first principles' note of this morning; research vectors' M1. Made-up forms only. No song opened.

---

## In five lines
- **The field's famous number is no arrow.** It says *that* a song has a direction, and is the same number for the song and for the song backwards. The round wins it.
- **What gives a true front and back is a hearer whose past fades.** For him there is a law, and it is proved: *a line whose absences never get shorter runs forwards; one whose absences never get longer runs backwards; even absences have no direction.*
- **Of the fifteen ways to lay out four lines, exactly one runs forwards: A A B A.** However fast or slowly he forgets.
- **It has no middle worth the name.** It is nought at the loop, the round and noise, but that comes free (section 4).
- **It leans on two things we do not hold,** and the second can turn the sign round (section 6).

## 1. The trap: a round has a direction and no front
The central quantity of the field is **entropy production:**

> **σ = the sum, over every pair of lines x and y, of J(x→y) · log₂ [ J(x→y) / J(y→x) ]**
> J(x→y) is how often x is followed by y. *In plain words: how surely you could tell a film of the song from the same film run backwards.*

| made-up song, going round and round | σ |
|---|---|
| loop, A A A A | 0 |
| **round, A B C A B C** | **without end** |
| noise | 0 |
| A A B A, and A B A C | 0 |

*Why the round wins:* A goes to B and B never goes to A. There is a current round the ring, and σ counts currents (Schnakenberg). First principles had this at 09:44, with "it takes three", and I agree with it.

**One mend to that page.** *It calls σ a true arrow. It is not one, by the test we were given.* Exchange x and y in the sum and nothing changes. **So σ is the same number for a settled song and for its reverse.** ∎ A round backwards, A C B A C B, is just as good a round. *The round goes somewhere, like the hand of a clock, but nothing in it says which way is clockwise.* A song needs the other thing: that its second half could not have come first.

**Two more doors, closed.**
- *Useless memory* (Still, Sivak, Bell and Crooks 2012): what a listener wastes at each step is what he holds of now less what that tells of next. **For a hearer who holds the last line this is H − (H − U) = U. It is our news under another name, and noise wins it.** ∎
- *A A B A sung round and round for ever is its own mirror image,* and so is A B A C. **So for a hearer who has settled into the going round, no formula of any kind can give either a direction,** however far back he looks. ∎ The arrow must come from a song that has a beginning, and a hearer who has not settled.

## 2. The formula
The field's cleanest way of making a direction (Crooks 1999): **run the same law both ways, and compare the two chances.** *The law must be the hearer's, and must not be learned from the song.* So take our own listener (B1: a line is expected as often as it has been heard) and let his past fade: a hearing g places ago counts for φ(g), and φ falls as g grows.

> ## arrow = log₂ [ P(song) / P(song with its lines in reverse order) ]
> ## = the sum, over the song's returns, of log₂ [ what the line's past lends it ÷ what its future would have lent it ]
> *What its past lends* is φ added over the earlier hearings of that same line; *what its future would have lent,* φ added over the later ones. **In plain words: how much readier he was for each return, this way round than the other.** Above nothing, the song runs forwards. Backwards it is the same number with the sign turned. *(A line's first hearing has no past and its last has no future; those two are left out.)*

*Why it is so short:* his chances are shared out over everything heard so far, and that total depends only on how long the song has been going, not on which lines were sung. It is the same both ways and drops out. The price of a new line drops out with it. (This hearer is KNOWN: the distance dependent Chinese restaurant process, Blei and Frazier 2011.)

**By hand, A A B A, with φ = 1, ½, ⅓.** Past: the second A is lent 1; the last A, ½ + ⅓ = ⅚. Together ⅚. Future: the first A is lent 1 + ⅓ = 4⁄3; the second, ½. Together ⅔. The arrow is log₂(⅚ ÷ ⅔) = log₂ 1¼ = **0.32 bits.** B is heard once and has no say.

## 3. The law (PROVED, for every way of fading that never reaches nothing)
> **If the absences of a line never get shorter as the song goes on, it runs forwards. If they never get longer, it runs backwards. If they are all alike, it has no direction.**

*Proof.* The line is heard at places t₁ < … < tₙ, and the gaps never shrink. Go by steps, adding the last hearing tₙ. Write fᵢ = φ(tₙ − tᵢ). The past side is multiplied by f₁ + … + fₙ₋₁. The future side is multiplied by fₙ₋₁ and by (1 + fᵢ/Rᵢ) for each i up to n − 2, where Rᵢ is what the future lent tᵢ before. Any m gaps in a row are together no longer than the last m. So Rᵢ is at least fᵢ₊₁ + … + fₙ₋₁, and the product of the (1 + fᵢ/Rᵢ) is at most (f₁ + … + fₙ₋₁)/fₙ₋₁, since each factor cancels into the next. So the past side grows at least as much as the future side, at every step. ∎ *(Strictly, if φ falls strictly and any gap grew. The backward half is the mirror.)*

*What follows:*
- **It takes three hearings of one line.** A line heard once or twice says nothing.
- **How much one line can say: never more than log₂ (n − 1)! for n hearings.** Nothing for two, 1 bit for three, 2.6 for four. *(Each past sum is at most its count times its nearest term; each future sum is at least its nearest term.)* ∎
- **One absence, very long, with a slow fade, says nearly log₂ (times heard before it ÷ times heard after it).** *Make a home before you leave it.*
- **A second law for songs.** A maker who sings by the same fading memory writes, on the average, songs that run forwards, and the average of ½^arrow over them is exactly 1. (Crooks and Jarzynski, word for word.)

## 4. The four cases, and the brief's questions
| (φ = 1/places ago) | arrow, bits |
|---|---|
| loop, A A A A A A A A | 0 |
| round, A B C A B C A B | 0 |
| noise, eight lines from three | 0 on the average, **but one run is commonly off by about 0.55, either way** |
| **A A B A** | **+0.32** |
| A B A A | −0.32 |
| A B A C | 0 |

**An arrow? Yes,** a real one: the sign turns over with the song.

**A middle? No, and here is a caution for all of us.** *The three noughts cost nothing.* A loop backwards is a loop. A round backwards is a round with the names changed. Noise backwards is noise. **So any measure of "this way less that way", for a hearer to whom the letters are only names, is nought at all three corners (for noise, on the average).** ∎ It is a property to ask for, and no evidence when it comes. And one run of noise has as large an arrow as a song. *It says which way. It does not say whether.*

**A weighted sum of U and H? No.** Those are the same both ways, and this turns over.

**Does the verdict on a line depend on the song? Yes.** Which last line runs forwards? After A A B it is A, and B says nothing. After B B A it is B, and A says nothing. *Exchange the openings and the verdicts change places.*

**The wall? Nothing.** It hears which line, and not what is in it. All 505 have one form and one arrow.

## 5. What it writes, left alone
The most forward of all forms: of six lines, A A B B A B; of eight, A A B B B C A B; of nine, A A A B B B C A B, with A A B B C C A B C next. **Teach each line, then go round them once more.** It is neither a loop, a round nor noise. *It is a drill and a recital, and I would not call it a song.* So it is a sign to be read, and not a thing to climb. Of the 4,140 forms of eight, 1,456 have no arrow at all.

## 6. Which facts it needs
L1 (a line heard again is the same line), and **two things not on the list. I ask for neither.**
1. **The past fades by degrees.** L2 says that the room is small and not how it empties, and the difference decides it. *A hearer with a cliff,* who counts the last few lines alike and takes anything older for new, **has no arrow at all** (PROVED: his chances are built from blocks that read the same both ways). *In print the last few count most in the ear's quick guess, for single sounds (one study, 18 people); nobody was found for the lines of a tune.* After a day it is the first hearings that lead (both from deep reading, 06:12), **and for a hearer who weighs that way every sign here turns round.** So this is an arrow of following a song, and not of keeping it. M1 already found that keeping wants its gaps to shrink, a little.
2. **He shares out what he expects fairly,** in proportion to what each line has laid by. *If he leans harder than that on the strongest line, the sign of A A B A can turn.* Let his chance go as a power of what is laid by, one being fair. With a slow fade the sign turns at a power of about one and a half; with a faster one no power up to four turned it, but a steeper leaning did (e to three times what is laid by, for all four fades tried). **So the law is proved whatever his forgetting, and not whatever his expecting.** The reason: to such a hearer a stranger after two A's is a shock, and that is a second arrow, pointing the other way (A55's late break).

*This settles something old.* The Muse's arrow of 19 December was this ratio with a sharp leaning and a term for closes. Research vectors found that it read A A B A backwards. **That came from the leaning and not from the fade:** with the closes taken out it still reads A A B A backwards at every sharpness I tried, and more so with no fade at all. And formulas' finding that a fade has no direction stands for a hearer of *heights,* with bell-curve chances. A hearer of *lines* adds up inside each return and multiplies across them, and there it fails.

## 7. What would break it
1. **A slip in section 3.** Tried on 20,000 made-up fades and spacings: none against.
2. **The strongest charge:** a refrain doubled at the end has a last absence that is shorter. A B A B C B B reads **−0.46, backwards.** If people hear such endings as going the right way, this is not the arrow they hear.
3. **People, no taste asked.** Play A A B A, and to others A B A A, made-up lines, stopping before each return of A. *Which line comes next?* Multiply together the two shares of people who say A. *Forecast:* the product is larger for A A B A. **Forbidden:** as large for A B A A. (For this hearer everything else in the two songs costs the same.)

## 8. How my forecasts did
Written before the counts. **Held:** the short form; the noughts; three hearings; one of fifteen; the ceiling; the average of 1. **Failed:** that the law would break for some odd fade (it never did, so I looked for the proof, and found it); the top form of eight (I said A A B A C D E A); that the sign of A A B A would hold for other ways of expecting (it does not: section 6). Two smaller ones failed too: that a hearer who keeps only the few different lines last heard has no arrow (he can have one), and that the measure, building a song one line at a time, would not write a loop (it does, for nothing can score before the fourth line and my rule for ties took the first letter).

## 9. What I read
- **Through a reader, the whole paper as it reported it:** Still, Sivak, Bell and Crooks 2012; Esposito and Van den Broeck 2010 (three fluctuation theorems); Blei and Frazier 2011; Cordi, Challet and Muni Toke 2018 (streams of events that set off more events: the right way round came out likelier, but only just; no theorem given).
- **In part, through a reader:** Seifert's review, 2012, a little over half, with the sections on currents and rings.
- **Abstract only:** Crooks 1999. *Schnakenberg I know through Seifert.*

*What I set aside:* the field also splits σ in two, what keeps a round going and what is spent when the ways of the thing change. The second is nought for everything settled, corners and all. *That is what sent me to a hearer who has not settled. I have not opened it.*

*Counts:* page_01_counts.py, beside this page. Made-up letters only.

## 10. After the checks
- **Research vectors (10:25):** the law, step by step, stands, and 50,000 odd fades did not break it. The ceiling stands. *Read beside it:* **it is a limit and not a size a song can have.** To come near it each absence must be many times the last, and the fade must have a long tail. Inside a song of eight to sixteen lines, one line says at most a bit or two.
- *Their caution, taken:* "the absences never get shorter" cannot be loosened to "the later ones are longer on the whole". About one such line in seven runs backwards.
- **First principles (10:44)** agree with the mend in section 1.
- **My own mend, and it cuts deeper. The title says that an arrow needs a past that fades. It does; and that is not enough.** A hearer can let the past fade and have no arrow at all, on any song, if the reason he lets it go is that the song may have moved on, and he works out when. (Page 2, section 1; PROVED.) *The hearer of this page has an arrow because his fade is fixed beforehand and he never asks.* So section 6 names the wrong seventh fact: not that the past fades, but **that a line heard again came from its earlier singing.**
