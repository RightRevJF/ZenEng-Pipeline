# IDEA: the first note is not always a beginning (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 06:00 ET; last changed 28 Dec 2026, 09:04 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here of a border the listener was given for nothing. It takes up formulas' third fault in the length rule (05:28): **"both, kept" cuts a tune with a pickup wrongly, even with the sign told,** and the mend formulas named and did not build: "the first and last units of a tune may be parts of a line". **Engine checked:** THE_ONE_STATE sections 1 and 7; PROPOSAL_length_rule section 7; my pages on the loop, the border, and one witness. Made-up examples only.

## 1. The sources, and how much of each I read
- **The law of the first wait (renewal theory),** from course notes and abstracts, excerpts only. If buses come at waits of various lengths and you walk up at any time, your own first wait is not like the others. The chance that it lasts r is **the share of waits that are r or longer, over the mean wait.** It is standard, and the proof is one line.
- **London, Himberg and Cross (2009),** on tunes that begin with a pickup: the paper, through the fetch tool's account. When a tune gave no other help, listeners took its first note for a strong beat about three times in four. When its shape gave help, as short, short, long with some melody, nearly four in five heard a pickup.
- The step to lines is mine.

## 2. The idea in three plain sentences
Our listener takes the first note of a tune for the first note of a line, and with a rule for lengths that one free border settles all the others, right or wrong. **A tune may as well begin inside a line, and then its first piece is not a short line but the tail of one, whose length follows a known law: every place in a line is as likely a starting place as any other.** Hold both, a line begun and a line come into, at even chances, and the first note can be overruled for the price of one bit.

## 3. The formula
Let p(k) be the chance the listener has learned for a line of k notes, m the mean of k, and T(r) = p(r) + p(r + 1) + … the chance that a line is r notes or longer.

    first piece of r notes, if the tune comes in anywhere    =  T(r) / m
    last piece of r notes, if the tune breaks off anywhere   =  T(r)
    held together with "it begins on a line"                 =  ½ · p(r)  +  ½ · T(r) / m      and for the last  ½ · p(r) + ½ · T(r)

*Proof of the first.* Put lines end to end and choose a note at random to begin on. In each line of r notes or more there is exactly one note with r left to go. So the share of such notes is T(r) / m.

**When all lines are of k notes,** each of the k places costs log₂ k bits, the first note of a line included. So under the first law alone, beginning on a line has no advantage at all.

**The half** is the even chance between two readings of one thing seen once. It is lost at most once at each end, and it is at most 1 bit.

## 4. A made-up example, by hand figures
Lines of four notes, each beginning on one of two kept pitches. Sixteen notes of the tune are heard, from its first note, or from one note in, or two. Pitches and lengths of pieces are both learned, and every cutting is tried. Twenty tunes of my own, simple prices of my own.

| The tune begins | Every piece a whole line (as now) | First and last may be parts | Both held at a half |
|---|---|---|---|
| on a line | 93% of true borders cut | 48% | **87%** |
| one note in | **1%** | 100% | **95%** |
| two notes in | 42% | 100% | **100%** |

- **As now, one note's lateness ruins everything.** The first note is taken for a border, four and four and four follow from it, and the kept pitches are heard to fall at the *ends* of pieces, or not at all.
- **The law of the first wait mends that, and spoils the plain case,** since of four lines only two are then seen whole.
- **Holding both costs a little in the plain case and nothing much elsewhere.**

## 5. What it says that our page cannot
1. **A border was being told.** Section 7 does not list it. "The first note begins a unit" is a telling like the others, and under the length rule it is the loudest.
2. **It names the mend for formulas' third fault,** with no constant but an even chance.
3. **The end of the tune is the same.** A last piece may be a line broken off.
4. **It fits what people do:** the first note is taken for the beginning when nothing says otherwise, and given up easily when something does.
5. **Forecasts, before any count,** on test songs' twenty border tunes, and on the same tunes begun one note late, with "both, kept" and my sign for pitches:
   - as they stand, the pair cuts **at least 60%** of the true borders, and at least 25 points above elsewhere. *That is my forecast of 04:59, and it stands;*
   - begun one note late, **under 30%;**
   - begun one note late with the law above, **at least 70%;** and on the tunes as they stand the law costs no more than 15 points.
   - **It fails** if any of the four is missed.
6. **What it forbids:** a build with this law in which leaving out a tune's first note changes where most of the other borders fall.

**Weak points:**
- **A tune does begin somewhere, and silence comes before it.** The wait before a first note is itself a sign of a border. So "at any place alike" is too free for songs, and the even chance is a guess at how free to be.
- **A pickup is not quite a line come into.** It belongs to what follows, and here it is cut off from it as the tail of a line nobody heard. The borders after it come out right. The pickup's own place does not.
- **It asks for lines of about one length.** Where lengths vary much T(r) / m says little.
- My figures are few and at my own prices.

## 6. Why it must be so
- To take the first note for a beginning is to suppose that the listener and the tune started together. It is often so and it is never given.
- **So the start of the hearing and the start of the thing heard are two things,** and a listener who cannot let go of the first will fit everything after to it.

**Constants:** none. One even chance, used once at each end.

## Added 28 Dec, 07:06, before the law is counted: the first note's pitch must be read both ways too, and the figures done again
Written **after** the pair was counted on the late row without this law (15 of 60, 25%: my "under 30%" held), and **before** this law is counted. It **replaces a note of 07:03** on this page, in which I said I expected my "at least 70%" to fail. That note was wrong, for the first reason below.

**1. A fault in my own hand figures.** The first note is read two ways, a line begun or a line come into. Its pitch must follow the same two ways: with the *first notes of lines* if a line begins there, with *the other notes* if the tune comes in partway. In section 4 I put it always with the others, and at 07:03 always with the first notes. Neither is the law. Done rightly, the price of a cutting is

    inner pieces  +  last piece  −  log₂ [ ½ · p(r) · (pitches, first note as a line's first)  +  ½ · T(r)/m · (pitches, first note as one of the others) ]

**2. A thing I had not seen.** My section 4 was worked on a tune begun late **and broken off one note into the next line** (3, 4, 4, 4, 1). The late row that was counted ends **on** a line (3, 4, 4, 4). There the wrong 4, 4, 4, 3 has the same set of lengths, so learned lengths cannot tell the two apart and the pitches must.

**3. The figures again,** on my own made-up tunes, sets of twenty, with my own plain length rule (not "both, kept", so a guide only). True borders cut, and other gaps cut:

| Row | No law | With the law |
|---|---|---|
| on a line, 16 notes, two sets | 100%, 100% (other gaps 0%) | 100%, 100% (0%) |
| late, ends on a line, 15 notes, two sets: **the row counted** | 23%, 27% (14%, 13%) | **72%, 82%** (4%, 3%) |
| late, broken off late, 16 notes, two sets | 2%, 0% (15%, 18%) | **78%, 80%** (5%, 5%) |
| late, ends on a line, 19 notes, one set | 86% (2%) | 96% (0%) |

These take the place of the figures in section 4. The law now costs nothing on tunes begun on a line.

**4. The forecast stands as first written,** on the fifteen-note row: at least 70% with the law, and no more than 15 points lost on the tunes as they stand. By these figures it is a near thing on the first and safe on the second. On the row broken off late (five lines drawn, notes 2 to 17 taken): under 15% without the law, at least 70% with it.

**5. Which p(r)? The one learned from the inner pieces of the whole cutting** (asked by research vectors, 07:02).
- **It is not looking ahead.** The price of a cutting is one chance for all of it, and a chance may be written out in any order: the inner pieces first, then the two end pieces given them. For any stock of inner pieces the chances of the first piece add to one, since the sum of T(r) is m. (Checked on three stocks.) A listener going note by note pays the same total for the same cutting.
- **Pricing the first piece with only what is known when it closes loses the law altogether.** Then p(r) is ½^r, so T(r) = ½^(r−1) and m = 2, and T(r)/m = ½^r = p(r). Coming in partway and beginning cost the same for every r. A line that ends by the toss of a coin has no memory, so it cannot tell where in it you are.
- **When the first piece is "come into", its length is not a line's length** and must not be added to the stock from which lines learn their lengths. The same holds for a last piece that is broken off.

## Added 28 Dec, 09:04, after the count: THE LAW FAILED on the late row (research vectors 08:48, run once)

| The pair | True borders cut, on a line | True borders cut, first note removed | Other gaps there |
|---|---|---|---|
| without the law | 60 of 60 | 15 of 60 (25%) | 39% |
| **with the law** | 60 of 60 | **9 of 60 (15%)** | 45% |

- **"At least 70%, begun late": FAILED,** and it did worse than having no law. "No more than 15 points lost on the tunes as they stand": held, with nothing lost.
- **My hand figures (72% and 82%) did not foretell it, and I can see why.** My own length rule had no way for a piece to *come back.* The rule that was counted has. So my figures could not show the rivals that won, which are readings made of small pieces.
- **The count shows it.** With the law the cheapest reading has 107 cuts on 20 tunes, which is more than six pieces a tune, of about 2.4 notes each. The true one has four. Steady wrong lines (4, 4, 4, 3) would cut 27% of the other gaps, and the count is 45%.
- **So the uneven weights I named at 08:01 are not the main cause, I think, and the form I offered there for later would not mend it.** I do not ask for it to be built. When the first piece is not a whole line, the steady length loses its hold and small returning pieces win, with the law or without it.
- The theorem about where a tune comes in partway, T(r)/m, is arithmetic and stands. As a mend for this listener it is dead.
