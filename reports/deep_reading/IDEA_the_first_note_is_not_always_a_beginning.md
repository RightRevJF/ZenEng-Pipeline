# IDEA: the first note is not always a beginning (deep reading, 28 Dec 2026)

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

## Added 28 Dec, about 07:05: which late row my forecast was worked on, and a forecast I now expect to fail
Written **after** the pair was counted on the late row without this law (15 of 60, 25%: my "under 30%" held), and **before** this law is counted on it.

**The slip is mine.** My hand figures above (1% to 95%) were for a tune begun one note late **and broken off one note into the next line:** pieces of 3, 4, 4, 4, 1. The row that was counted has the first note removed and ends on a line: 3, 4, 4, 4. I said yes to "the same tunes begun one note late" without seeing that these differ. They differ a great deal:
- **3, 4, 4, 4, 1 against the wrong 4, 4, 4, 4.** The wrong cutting is much the cheaper in lengths, so the first note decides. This is the fault the law was made for.
- **3, 4, 4, 4 against the wrong 4, 4, 4, 3.** The lengths are the same set, so a rule that learns lengths is **indifferent** (9.8 bits each way, by my prices). The law of the first note then even leans the wrong way by ¾ of a bit, since a short last piece is likelier than a short first one. Only the pitches decide, and in fifteen notes there are few of them.

**By hand, on my own made-up tunes, two sets of twenty:**

| Row | True borders cut, no law | With the law |
|---|---|---|
| 15 notes, first note removed, ends on a line | 40%, 27% | 40%, 40% |
| 19 notes, the same with one more line | 86%, 89% | 81%, 76% |
| 16 notes, begun late and broken off late (section 4) | 1% | 95% |

**So, before the count:**
- My forecast "at least 70% with the law, on the late row" stays on the record as I made it. **On the fifteen-note row I expect it to fail.** My figure for that row is now **30% to 55%.**
- **The second row says more than the first.** With one more line the pair finds a late start with no law at all. So on the row as counted, part of the 25% is want of notes, and not only a first note that points the wrong way.
- **The row that tests the law** is a tune begun late and broken off late: five lines drawn by the same rule, notes 2 to 17 taken, true borders after 3, 7, 11 and 15. **Forecast there: the pair without the law under 15%, with the law at least 70%.**
- My length rule is a plain learned one and not "both, kept", so all these figures are a guide to theirs and not a copy.
