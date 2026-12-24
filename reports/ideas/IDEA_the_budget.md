# IDEA_the_budget: a song has a fixed sum of not-knowing to spend, and a great one spends it evenly

Maintainer, 23 Dec 2026, for ORDER_the_reading. Field: story and suspense.

## 1. The source, and how much I read
Ely, Frankel and Kamenica, "Suspense and Surprise", Journal of Political Economy 123(1), 2015, pp. 215 to 260. Read through a summarising fetch of an open copy of the whole paper (the first 100,000 of its 113,000 characters), not by eye; the abstract by eye. One formula in the mystery-novel section the fetch itself flagged as possibly misprinted; I do not use it.

## 2. The idea in three plain sentences
A song raises questions about itself (where is its centre, is it in two or in three, how long are its lines, what comes back), and a listener holds a belief about each. The total amount those beliefs can ever move is fixed the moment the song begins; nothing the writer does can add to it. What the writer chooses is when it moves, and the best choice is to let it move by the same amount at every step, right down to the last note, where nothing is left unsettled.

## 3. The object
A belief m_t over the answers to one question, after t steps. What is still unsettled: W(m) = Σ_q m^q (1 − m^q). Two quantities per step:
- **what is about to move** (the grip): s_t = √( E_t Σ_q (m_{t+1}^q − m_t^q)² ), the spread of where the belief may be after the next step;
- **what just moved** (the jolt): j_t = √( Σ_q (m_t^q − m_{t−1}^q)² ).

The fact that makes it a budget: for any song that settles its question by the end, the expected squares add to exactly W(m_0), whatever the order. Because the grip is the square root, a fixed sum of squares is worth most when the squares are equal. So:

**Grip of a song = Σ_t s_t, and its evenness E = (Σ_t s_t)² / (T · Σ_t s_t²), between 0 and 1.** E = 1 means what is unsettled falls in a straight line to nothing at the last step: W(m_t) = W(m_0)·(T − t)/T.

From the notes: m_t is the posterior of a plain Bayesian reader of the notes so far over a small set of rival answers (twelve centres; two metres; three line lengths), each with the simplest likelihood one can write. A song has several questions; each has its own straight line; the song's grip is their sum.

It cannot be undone: beliefs that settle are a martingale forwards and are not one backwards (played backwards, the song begins settled and comes apart).

## 4. A made-up example by hand
One yes-or-no question, four steps, the belief starting at one half, so the budget is W = 0.25.

| how the song spends it | squares at each step | grip Σ√ | evenness |
|---|---|---|---|
| evenly | .0625 .0625 .0625 .0625 | 1.00 | 1.00 |
| two swells | .10 .025 .10 .025 | 0.95 | 0.90 |
| all at the end (a twist) | .01 .01 .01 .22 | 0.77 | 0.59 |
| all at the start | .22 .01 .01 .01 | 0.77 | 0.59 |

Even spending means the belief goes 0.50, 0.75, 0.85, 0.93, 1: each step tells you something, and the last step still has something to tell.

## 5. What it says that our present equations cannot
- It says **how much** a song has to give before a note of it is weighed: a song whose questions are settled at once (one chord, one bar, and you know everything) has no budget, however well it is made; a song that raises a new question in its bridge has refilled it.
- It gives a **target shape with no free constant**: a straight line down to zero at the last note. It names the two classic faults as the same fault: the song that tells all in its first line and the song that saves all for a twist both score 0.59.
- It explains a loop without a rule against loops: once the pattern is known, the belief no longer moves, and the grip is zero from then on.
- It says a song must **finish settling exactly at its end**: a song still unsettled at its last note has left budget unspent, and one settled early has a dead tail.

## 6. Why it must be so (added 23 Dec, rule 10)
Not a custom of storytellers: a theorem about any mind that learns from a stream. Beliefs updated honestly from evidence form a martingale, and for a martingale the squared movements add up to the starting uncertainty whatever the order of the evidence. That holds for any listener and any music, written or not. The preference for even spending follows from one assumption only: that being gripped grows less than in proportion to how much is at stake at a moment (a concave response), which is true of nearly every sense we have.
