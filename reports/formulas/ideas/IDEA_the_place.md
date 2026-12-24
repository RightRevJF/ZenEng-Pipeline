# IDEA: the place (formulas window, 24 Dec 2026)

Third field, named under rule 16: **pitch itself.** MAP_of_causes says no account has it: "almost every quantity would apply to a drum pattern." This is the first page.

## 1. The source, and how much of it I read

- **Seltenreich, "Uniqueness on a Continuum: Quantifying Tonal Ambiguity Using Information Theory"** (arXiv:2605.08224, 2026). Read whole, through the fetch tool's account of it, not line by line. The measure log₂(c / t) below is his.
- **Pelofi and Farbood, "Asymmetry in scales enhances learning of new musical structures"** (PNAS 2021, open at PubMed Central). The main body, through the fetch tool's account; the last sixth of the page is its reference list. In three experiments (12, 21 and 20 listeners) people learned the grammar of new melodies better in made-up uneven scales than in even ones. I take that only as a sign that the counting below touches real listeners. It is an observation, not the cause.
- **Clough and Douthett on maximally even sets; Rothenberg on propriety; Balzano; Browne on rare intervals.** Not read. I have only the search results' summaries of the encyclopedia pages. The two statements I take from them (section 3, the last two lines) are theirs; I checked them by arithmetic for six cases (3, 4 and 5 notes from 8 places; 5, 6 and 7 from 12), and have not read the proofs.
- The made-up alphabets and the sums in section 4 are mine, done by hand and checked by a few lines of arithmetic.

## 2. The idea in three plain sentences

Before a pitch can tell a listener anything about what comes next, the listener has to know where that pitch stands among the others, and it has to find that out from the notes themselves. It can do so only if the set of pitches does not look the same from each of its members: every symmetry of the set is a place the listener cannot tell from another, so a perfectly even alphabet leaves it lost for good and an uneven one lets two or three notes settle it. But the listener also needs "one step" to mean nearly the same everywhere, so the best alphabet is as even as it can be without being even, and that is possible only when the number of notes in the scale shares no factor with the number of places they are chosen from.

## 3. The mathematical object

c places in the octave, numbered round a circle. A scale S is d of them. The listener does not know which shift k of S the song is in.

    t(X)   =  the number of shifts k for which the notes X heard so far all lie in S + k
    place found from X        I(X)  =  log₂( c / t(X) )                 bits
    the most that can ever be found     log₂( c / s )                   bits,   s = the number of shifts that leave S unchanged
    spared at every later note, once the place is known     log₂( c / d )      bits a note

- **s is the symmetry of the scale, and it is exactly what can never be learned.** This is counting, not custom: shifts that leave the set unchanged cannot be told apart by any notes drawn from it.
- **A rare step tells more than a common one.** If a distance between two scale notes occurs only once in S, hearing it leaves one shift: the place is found at a stroke.
- **The ruler.** Count distance in steps of the scale. The ruler is sound if a longer count of steps is never a smaller distance than a shorter count.
- **As even as can be** means: every count of steps comes in at most two sizes, one place apart. The most even choice of d from c has symmetry s = the largest number dividing both c and d. So **it has no symmetry at all exactly when c and d share no factor.**

## 4. A made-up example, worked by hand

Eight places in the octave, 0 to 7. Three alphabets.

**Even: {0, 2, 4, 6}** (steps 2, 2, 2, 2).
- Shifts by 2, 4 and 6 leave it unchanged, so s = 4.
- The first note tells odd places from even: log₂(8/4) = **1 bit. Nothing heard after that tells any more.** Of the 3 bits of place, 2 can never be found.
- Every note has the same neighbours at the same distances. A figure and the same figure moved up a step are, to the listener, one thing, with no mark to say which it is hearing.

**Bunched: {0, 1, 2}** (steps 1, 1, 6).
- No symmetry: all 3 bits can be found.
- One note: three shifts of eight contain it, 1.42 bits. The two notes two apart: one shift, 3 bits. Two notes one apart: two shifts, 2 bits.
- **But the ruler is broken.** One step is 1 place or 6. Two steps are 2 places or 7. So one step (6) can be farther than two (2).

**As even as can be without being even: {0, 2, 5}** (steps 2, 3, 3; three shares no factor with eight).
- No symmetry: all 3 bits can be found.
- One note: 1.42 bits. **The rare step, 0 to 2: only the shift k = 0 holds both, so the place is found at once, 3 bits.** The common step, 2 to 5 or 5 to 0: two shifts hold both, 2 bits, and the next new note settles it.
- **The ruler is sound.** One step is 2 or 3 places; two steps are 5 or 6.
- **A moved figure carries a mark.** The figure "up a step, up a step" is 2 then 3 places from the note 0, and 3 then 3 from the note 2. Same shape in steps, different in exact size: the listener knows it is the same figure and knows where it now stands.

**On the ledger** (BUILD_the_ledger), for a tune of sixteen notes that begins 0, 2:
- before the place is known, each note is one of eight: 3 bits;
- the place is learned in the first two notes: 3 bits learned;
- each of the fourteen notes after is one of three: log₂ 3 = 1.58 bits, so 1.42 bits spared a note, **19.8 bits spared for 3 learned.** Nothing else a song teaches is geared so high, and nothing else is taught so early.

## 5. Why it must be so

- **A listener that holds pitches at all must hold them against a frame.** It cannot hold each note as one of all the pitches there are: that is the dearest price, paid at every note for ever. A frame of d places from c is the first saving there is to make.
- **Nobody tells the listener the frame.** It has only the notes, in the order they come.
- **What notes can tell about a frame is fixed by counting.** The frame's own symmetries are invisible from inside it. So a frame that is to be found must lack them. This would hold for any creature and any set of sounds chosen from a circle of places.
- **A ruler in steps is the only one a small listener has,** since holding a pitch as "the third note of the frame" costs log₂ d bits and holding its exact size costs more. A ruler must not contradict itself.
- The two needs pull against each other: evenness makes the ruler, unevenness makes the place. They are both met only by the most even choice of d from c with no common factor. Nothing in this uses any song.

## 6. What it says that our present equations cannot say

- **Our present equations are told the key and the mode.** They are passed in as readings. So the equations have no moment at which the listener comes to know where it is, no cost for not yet knowing, and no account of a passage that keeps the listener unsure on purpose.
- **It gives pitch a row on the ledger.** The place is a thing learned (up to log₂(c/s) bits), held (the frame), and cashed at every later note (log₂(c/d) bits). A change of key is the same entry made again: the old frame is held in vain from that note on, and a rare step is what announces the new one soonest.
- **It says which change the plain listener lacks.** BUILD_the_ledger gave the listener four changes it can see through. A figure moved along the scale is a fifth, and in an uneven scale it is the only one that leaves a mark saying where the listener is. Q reads a figure's return the same wherever in the scale it returns.
- **It joins the nest.** A frame is the outermost bracket of a song: opened by the first rare step, and closed only if the song ends where the frame says it rests.
