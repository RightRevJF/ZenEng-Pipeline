# IDEA_records: a song sounds only where it breaks its own record

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone.

## 1. The source, and how much of it I read

- **Keim, Paulsen, Zeravcic, Sastry and Nagel, "Memory formation in matter", *Reviews of Modern Physics* 91, 035002 (2019); arXiv:1810.08587.** Read through the fetch tool's account of the first half of the paper (sections I to VI): memory of the largest load (the Kaiser and Mullins effects), return-point memory and the Preisach picture, memories written by cyclic driving, and the part noise plays in keeping more than one memory. Not read: the sections on echoes, associative memory and initial conditions. Not read line by line.
- **Wergen, "Records in stochastic processes: theory and applications" (2013); arXiv:1211.6005.** Abstract only. The one fact used below (a value among k exchangeable values is the largest with chance 1/k) is elementary and proved in a line.

**What the physics says.** Strain a piece of metal and it crackles: tiny bursts of sound as it gives. Unload it and strain it again, and it is silent, right up to the largest load it has borne before. Pass that load and the crackling starts again. This is the Kaiser effect. Rubber does the same in its own way (the Mullins effect): stretched a second time it follows a new, softer path, with no surprises, until the old maximum, where the curve kinks. **The material carries one number, the most it has ever been asked to bear, and it answers only to what exceeds that number.** The memory is written by exceeding it and cannot be unwritten by anything the load does afterwards. The review adds one more thing: in systems with a little noise the memory slowly heals, like grass growing back over a path across a lawn, and then an old load can be felt again.

## 2. The idea, in three plain sentences

A listener is such a material: in each thing a song can do more or less of (how high the tune stands, how far the harmony has strayed, how crowded the notes are, how loud the band is) the listener keeps a ceiling, the most the song has done so far, and is moved only when the song goes through it. Every such moment raises the ceiling, so the same height a second time is silent, and a song is at bottom a short list of moments at which it broke its own record, with everything else as the ground they stand on. The ceiling heals slowly when it is left alone, which is why a chorus can move us a third time if we have been away from it long enough, and why it moves us more if it comes back a step higher.

## 3. The mathematical object

For one feature x(t) of the song (say the tune's height in steps of the scale):

    ceiling        M(t) = the largest of  x(s) − h·(t − s)  over all earlier moments s      (never below the lowest thing heard)
    cry            e(t) = [ x(t) − M(t) ]₊        the excess over the ceiling; zero below it
    after a cry    the ceiling stands at x(t)

- **h is the healing rate:** how fast an unvisited ceiling sinks. With h = 0 the material never heals and this is the pure Kaiser effect.
- **A song's record list** is the set of its cries, each with its time, its size and its feature: R = { (tₖ, eₖ, feature) }.
- **A listener answers to a cry less than in proportion to its size.** So the song's *voice* is

      V = Σₖ log( 1 + eₖ )        summed over the record list, all features together

- **A fact that shapes everything.** With no healing, the plain sum of the cries in one feature is always (the highest point) minus (the first note): the song cannot enlarge it by any ordering. What ordering changes is **how many cries that fixed sum is cut into, and when they come.** Many small records, climbing, are worth more than one great leap at the start. That is the whole of the idea's sense of direction.
- **Against chance.** If the same notes came in random order, the k-th note would be a record with chance 1/k, about ln n + 0.58 records in n notes, almost all of them early. A song that climbs by design has its records late and evenly spaced. The record list of a song, set beside the list of its own notes shuffled, measures how much of its moving was planned.

**Two sides, and nesting (the return-point picture).** The listener also keeps a floor. More exactly, the listener keeps a short stack of turning points not yet overtaken: the highest peak, then the lowest dip since it, then the highest peak since that, and so on inwards. A swing that passes an old turning point wipes that turning point and everything nested inside it, exactly as in the Preisach picture of a magnet. The depth of the stack is how many unfinished swings the listener is holding at once.

## 4. A made-up example, worked by hand

Nine notes, heights in steps of the scale: **1 3 2 5 3 4 2 6 1.** Healing h = ¼ step a note.

Forwards:

| Note | 1 | 3 | 2 | 5 | 3 | 4 | 2 | 6 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Ceiling just before | – | 1 | 2.75 | 2.5 | 4.75 | 4.5 | 4.25 | 4 | 5.75 |
| Cry | – | **2** | 0 | **2.5** | 0 | 0 | 0 | **2** | 0 |

Three cries, at the second, fourth and eighth notes. V = log 3 + log 3.5 + log 3 = **3.45.**

The same nine notes backwards, **1 6 2 4 3 5 2 3 1:**

| Note | 1 | 6 | 2 | 4 | 3 | 5 | 2 | 3 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Ceiling just before | – | 1 | 5.75 | 5.5 | 5.25 | 5 | 4.75 | 4.5 | 4.25 |
| Cry | – | **5** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

One cry, at the second note, and then silence to the end: the 5 arrives exactly at a ceiling that has sunk to 5 and does not pass it. V = log 6 = **1.79.**

- **The same notes, the same intervals, the same repeats. Forwards the song speaks three times and its last word comes near the end. Backwards it shouts once and has nothing left.**
- With no healing at all the count is the same (three cries of 2, 2 and 1 against one of 5): V = 2.89 against 1.79.
- **The lifted last chorus, by the same arithmetic.** Suppose a chorus tops out at 6 and returns sixteen notes later. With h = ¼ the ceiling has sunk to 2. Sung at the same height it cries by 4: it moves us again because we have been away. Sung eight notes later instead, the ceiling is at 4 and the cry is 2. Sung straight after itself, nothing. **Lifted one step each time it returns, it cries even with no healing at all.** The idea gives the size of lift needed for any gap: enough to pass h × (the time away) below the old top.

## 5. Why it must be so

**Because a listener learns, and what is learned in a hearing cannot be unlearned within it.**

- Take any listener at all that forms its sense of how far a thing can go from what it has heard so far, and has no reason to rank one earlier moment above another. After n moments, the chance it must give to "the next one goes beyond them all" is exactly 1/(n+1). That is a fact of counting. It holds for every such listener and for every sound, whatever the sound is made of.
- So a new extreme after n moments carries log₂(n+1) bits, **more the later it comes,** and a value inside the range already heard carries nothing of that kind. The ceiling is not a habit of songwriters. It is what the range of experience is, in anything that learns.
- **The healing is the same fact for a learner whose memory is finite:** old moments drop out of the count, n stops growing, and a height once reached can be news again.
- It would hold for music no one has written, and for any sound in time, because it uses nothing about music.

## 6. What it says that our present equations cannot say

Our present equations measure every moment against a fixed home and against the averages of the bar, the line and the section. Nothing in them moves only one way. So:

- **They read the third time at a height exactly as the first.** Here the first is a cry and the third is ground, unless the ceiling has healed.
- **They have no reason for a peak to be late.** Here everything after the highest point is silent until the ceiling heals, so a song that peaks early has spent itself. The songwriter's rule of thumb (the high point about three quarters through, a short release after it, each return above the one before) is this idea's plainest consequence and is derived by it, not assumed.
- **They have no reason for a verse to sit low,** except that low is near home. Here the verse sits low to leave the ceiling low, so that the chorus has something to break.
- **They cannot say how big a key lift must be, or when it is needed.** Here it is h × the time away.
- **They treat each stream alike.** Here each feature has its own ceiling, so a repeat can be silent in the tune and cry in the harmony, or in the crowding of the notes. That is a first exact meaning for "the same again, but more".
- **They cannot tell a song from its reverse by anything inside a stretch.** A ceiling is not a sum over pairs of moments and not an endpoint. It is a thing that cannot be undone, and the worked example turns on nothing else.
- **They say nothing about hearing a song again next week.** Here the ceilings have healed by then, and the song cries again in the same places.
