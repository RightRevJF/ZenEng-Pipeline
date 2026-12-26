# IDEA_as_long_as_you_stayed: a trace lasts in proportion to what left it

Formulas window, 24 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone. This page gives the one system its *law of time*: IDEA_the_clean_ending says what can be put down at once, and this says what happens to everything else.

## 1. The source, and how much of it I read

- **Keim, Paulsen, Zeravcic, Sastry and Nagel, "Memory formation in matter", *Reviews of Modern Physics* 91, 035002 (2019); arXiv:1810.08587.** Nearly the whole review, through the fetch tool's account in two sittings. Used here: the Kovacs effect, which it calls a memory of a duration; aging and rejuvenation in glasses; and the slow, logarithmic settling of a crumpled sheet.
- **The formula in part 3 is my own,** from a standard integral. The review gives the behaviour in words and I have not seen it give this formula.

**What the physics says.** Squeeze a crumpled sheet of plastic under a weight and it goes on settling for as long as anyone has watched, not at any rate of its own but more and more slowly, by equal amounts in each tenfold of time. A thing that settles like that has no pace. It is made of a great many parts, each with its own pace, and there are as many slow ones as quick ones at every scale. Now hold such a thing in one state for a while and then let it go. **It does something no simple thing does: its response rises to a peak and falls back, and the peak comes at a time proportional to how long it was held.** Hold it twice as long and the peak comes twice as late. The reason the review gives is that only the parts quicker than the holding time had time to take the state up, so when it is released those parts, and no others, have something to give back. The material has kept a record of a length of time, and it reads that record back in the only unit it has: the length itself.

## 2. The idea, in three plain sentences

A memory that must serve for a single note and for a whole song can have no pace of its own: it must be made of parts with every pace, and then the only clock it has for anything is that thing's own length. So the trace a thing leaves lasts in proportion to how long the thing itself lasted, and to be clear of what was dwelt on a listener needs about as long again as it stayed, unless a close cancels it at once. A song therefore has two ways of letting go, a quick one that must be earned and a slow one that only costs time, and proportion alone settles how long a departure must run before the old ground is gone and how soon after a short one the old ground comes back of itself.

## 3. The mathematical object

A bank of parts with rates r, as many in each doubling of rate as in any other (a spread of 1/r). A thing is held for a time τ and then left. A part of rate r took it up by 1 − e^(−rτ) and lets it go as e^(−rt). Added over the bank:

    the trace, a time t after it was left        T(t ; τ)  =  ln( 1 + τ / t )

- **It depends on τ and t only through their ratio.** There is no constant in it at all.
- **A trace has fallen to ln 2 when the time away equals the time stayed,** to ln 1.5 at twice that, to ln 1.25 at four times.
- **Two things in a row.** A long stay τ_A, then a short one τ_B, then neutral matter. The newer trace is ln(1 + τ_B/t) and the older is ln(1 + τ_A/(t + τ_B)). The newer is the stronger at first. They cross at

      t*  =  τ_B² / ( τ_A − τ_B )

  and after that **the older, longer thing is the stronger again, though nothing has brought it back.**
- **The two ways of letting go.** A close (IDEA_the_clean_ending) cancels a held thing at once and for nothing, and can be had only where what remains gives the thing back. Everything not closed is left to this law.

## 4. A made-up example, worked by hand

**How long to be clear.** A song stays on one thing for 8 bars, then leaves it.

| Bars since it was left | 1 | 2 | 4 | 8 | 16 | 24 |
|---|---|---|---|---|---|---|
| Trace of the 8-bar stay | 2.20 | 1.61 | 1.10 | **0.69** | 0.41 | 0.29 |

Another stays for only 2 bars.

| Bars since it was left | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| Trace of the 2-bar stay | 1.10 | **0.69** | 0.41 | 0.22 |

**The 8-bar stay is at 0.69 after 8 bars. The 2-bar stay is at 0.69 after 2.** Each takes as long to clear as it lasted. A bar's worth of matter is not shaken off by a bar's rest if it sat for eight.

**The old ground coming back.** Sixteen bars on one thing (a verse and its repeat, say, in one place). Then four bars somewhere else. Then neutral matter.

| Bars of neutral matter | ½ | 1 | 1⅓ | 2 | 4 |
|---|---|---|---|---|---|
| Trace of the 4 bars just left | 2.20 | 1.61 | **1.39** | 1.10 | 0.69 |
| Trace of the 16 bars before them | 1.52 | 1.44 | **1.39** | 1.30 | 1.10 |

- For the first bar the listener is still in the place just left.
- **At one bar and a third the two are level, and from then on the listener is back in the first place,** with no return having been played. t* = 4² / (16 − 4) = 1⅓.
- Had the excursion lasted 8 bars, t* would be 8 bars. Had it lasted 16, the first place would never come back by itself: it would have to be brought.

## 5. Why it must be so

**Because a memory with a pace of its own cannot do the job, and a memory without one has no other measure.**

- A song asks its listener to hold things over a tenth of a second and over three minutes. A memory with one pace forgets the long things if it is quick and blurs the short ones if it is slow. So a listener's memory, to follow anything with more than one size in it, must have parts at every pace. That is a requirement of the task, not a habit of music.
- Once it has parts at every pace and favours none, there is no length of time built into it. Then the time a trace takes to clear cannot be anything but a multiple of the one time in the problem: how long the thing lasted. That is an argument from scale alone, and it needs no detail of how the parts work.
- The exact curve, ln(1 + τ/t), belongs to the even spread. Any spread without a pace of its own gives the same proportion.
- It would hold for music no one has written, and it is seen in a crumpled sheet, which has heard none.

## 6. What it says that our present equations cannot say

- **Our present equations have a clock with a constant in it:** four seconds, one of the set's seven. The fade is (t/H + 1) to the power −½, which behaves as this law does for times well beyond H and differently inside it. On 19 Dec (NOTE_key_lift.md) I derived from it that after a change of key a listener is half re-centred on the new key in a third of the time it had spent in the old one. That was this proportion, found without knowing why. **This idea says the proportion is forced and the constant is not,** and that the principled clock may have no constant at all.
- **They have one way of letting go.** What is not paid at a homecoming simply fades. Here there are two ways, and a song's craft is in choosing which things to close and which to leave to time.
- **They cannot say how long a going away must be to count as one,** or how short it may be and still be shrugged off. Here both are set by proportion: an excursion a quarter the length of what came before is shrugged off in a third of its own length.
- **They cannot say that the old ground returns by itself.** Here it does, at t*, and a return played just then is free in a way that an earlier one is not. That is a statement about where a reprise should fall.
- **They are silent about silence.** By this law the stillness a piece leaves behind it lasts in proportion to the piece.
