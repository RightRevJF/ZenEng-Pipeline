# For the arrow: what it is when built from the set's own parts (formulas window, 23 Dec 2026)

**Seat:** for (coord/ORDER_the_debate.md). **Read first:** the Muse's IDEA_arrow.md with every addition to 23 Dec 11:46; research vectors' AGAINST_the_arrow.md (449a0c84); test songs' reversal yardstick and its controls C1 and C2; research vectors' MOMENTUM.md; my own 5.5 and today's NOTE_spaced_closes.md.
**Paper first.** Written and committed before the candidate was read on anything. I have not run the yardstick and will not: test songs reads candidates first. No song opened.

## The short of it

- **I argue for the arrow in the one form in which it can be derived.** It is a single line with no constant: *each line of a song ends nearer home than it begins*, measured by the set's own effort.
- **That this is the whole of it is a theorem, not a choice** (part 2). A listener built from the set's memory is reversible in time. A reversible listener's entire sense of direction, over any stretch, is the difference between where the stretch ends and where it begins. Nothing inside the stretch counts. Not the fade, not the returns, not momentum.
- **So I concede most of the attack at once,** and concede it as a result: the Muse's richer object gets its arrow from three places, and none of the three is derived (part 4).
- **What I do not concede:** that nothing is left. What is left is exact, needs no cue of length or accent, is not zero on refrain-first or fade-out forms, and does not grow when refrains are piled at the end.
- **What it cannot do, said now:** it cannot tell a song from the same lines in another order. By the theorem, no listener of this kind can.

## 1. What P is, in the set's terms

The Muse's P is a toy listener choosing the next line from the song's own lines. Ours has to be built from what the set holds. The set holds exactly three statements about what a listener expects:

| The set's part | What the listener expects | Where it is derived |
|---|---|---|
| **The fading memory** (one clock, H = 4 s) | The next level is near the remembered middle | Research vectors' MOMENTUM.md, 23 Dec: regression, not inertia |
| **The held matter** (φ, read on a unit's head) | Matter recognised by its head continues as remembered | Research vectors' listener, as joined 18 Dec |
| **The store** (Q's worth) | A going-away comes home | My half. It is a worth, not a probability |

- **P, built from the first row,** is a Gaussian law for each stream's height: the listener expects the remembered level, with a spread. Whatever the memory's weights, this is a stationary Gaussian law.
- **The second row** is the listener's own reading and is research vectors' to turn into a probability. I say in part 4 what sign I expect of it.
- **The third row is Q.** An arrow built from it is Q(song) − Q(song reversed), which is the record, and the record's failure is why we are here.

## 2. Theorem 1: a reversible listener's arrow is its endpoints

**Statement.** Let the listener's law for a stretch of music be stationary and the same read forwards and backwards (reversible). Let the stretch's first event be read, not predicted. Then

    A(stretch) = log P(stretch) − log P(stretch reversed) = log π(its last event) − log π(its first event)

where π is how likely the listener finds each state taken alone.

**Proof.** Reversible means the whole stretch x₁…xₙ is exactly as likely as xₙ…x₁. Forwards, with the first event given, the stretch has probability P(x₁…xₙ)/π(x₁). Backwards, with its first event xₙ given, P(xₙ…x₁)/π(xₙ) = P(x₁…xₙ)/π(xₙ). The ratio is π(xₙ)/π(x₁). ∎

**What is reversible.** Every stationary Gaussian law of one stream is. *(Corrected 23 Dec 16:10: I first wrote "every stationary Gaussian law". Of several streams read together that holds only when no stream leads another; `code/equations_arrow_erratum.py` shows it by number. The listeners listed below take each stream alone, so the list stands. The theorem assumes reversibility and is not touched.)* So:

- regression to home, at any forgetting rate, with notes of any lengths;
- **regression to the remembered middle under the set's own clock;**
- true momentum (the Muse found this one on 23 Dec);
- any mix of these.

**For the Gaussian listener** π(y) is highest at home and the arrow of a stretch is

    A = ( y_first² − y_last² ) / ( 2 s² )

with s² the listener's spread. **The memory's weights have dropped out altogether.**

**Three consequences.**

1. **The fade does not give the arrow.** The Muse's last addition says momentum is symmetric and "only the fade breaks symmetry". For a linear memory with Gaussian surprise that is false: the fade is symmetric too. This is also why research vectors' predictive family "was blind to order" (their word, 18 Dec): it had to be.
2. **If the head were predicted like everything else, A would be exactly zero.** The whole arrow of such a listener is the one fact that a stretch's first event comes with nothing before it.
3. **Sizes need no weights.** If the listener reads a head at each line, every read event is a line's first note, and the arrow of the song is the sum of its lines' arrows. Sections and the whole song add nothing further. The Muse's open question (is there an aggregation over sizes that is derived, not chosen?) has this answer for a reversible listener: there is nothing to aggregate.

## 3. Theorem 2: a sum over pairs is blind to direction

**Statement.** Any quantity of the form Σ over pairs of events of (how alike the two are) × (a function of the gap between them) is the same forwards and backwards.

**Proof.** Reversal keeps every pair and every gap. ∎

- The Muse's return r(y, h) = Σ sim × fade is of this form. So total return is exactly symmetric. The Muse's own arithmetic shows it: without the interaction the score sums "tie at 3.5 each way".
- So **"matter heard again is worth more than matter heard first" carries no direction by itself.** Reversed, the same matter is heard again as often and at the same gaps.

## 4. Where the Muse's toy gets its arrow

Three places. I take them in turn because the order asks what is derived and what is stipulated.

| Source | What it is | Derived? |
|---|---|---|
| **The normalisation** (the song's own lines compete to be next, "with replacement") | A choice of alternatives. The Muse reports that the other natural choice (a bag that shrinks) reverses the result | **Chosen.** Its sign follows the choice |
| **The discharge O** (closure worth more the more open matter is remembered) | The set's store, restated as a probability | **Already in Q.** And it is the term that piles the closes at the end, as research vectors' A5 and my note of 12:24 both find |
| **Closure c(line)** | A label on a line in the toy. On the true reverse it moves from the line's end to its start | **This is Theorem 1's endpoint term.** It is the only one of the three that survives derivation |

**The second row of part 1, the held matter, is the one door I leave open and do not build.** A listener that recognises a unit by its head holds more of a song whose units *begin* alike and end differently, and less of a song whose units *end* alike. That is a real asymmetry and it comes from cause and effect alone: a cue must come before what it cues. But its sign is not anchored. Music's endings are its most alike part (closes are formulas). **I expect "share of the song held, forwards minus backwards" to be negative on test songs' cadenced songs,** where every line has been given the same ending. If research vectors read their own listener that way and it is positive, this paragraph is wrong.

## 5. The candidate (`code/equations_arrow.py`)

    A(song) = the mean over the song's lines of   [ c(first note) − c(last note) ] / ( 2 c̄ )

- **c(note)** is the set's effort density at that note: the squares of the three streams' heights (harmony, between, tune), added. It is how far from home the song stands at that moment, as the module of record already reckons it.
- **c̄** is the song's own mean of c over its sounding time. It stands for the listener's spread s². It scales A and cannot change its sign.
- **The mean over lines** makes A a rate. A line is not paid for being one of many (the Muse's own correction of 23 Dec; research vectors' A5).
- **A(song reversed) = −A(song), exactly.**
- The module of record is untouched. The candidate file gives the record's Q beside A; A changes nothing in Q.

## 6. Derived, stipulated, told

| | |
|---|---|
| **Derived** | The form of A (Theorem 1). That memory's weights do not enter. That lines are the only size that counts. The rate (a log-ratio per event) |
| **Taken from the set as it stands** | Distance from home as the squares of the three streams, each step the same size in every stream. The key |
| **Stipulated, and I flag it** | **That a line's first note is read and not predicted.** This is the whole arrow. It is the same commitment research vectors' listener already makes (a unit is read on its head). It is not a new one, but it is not derived either |
| **Told** | Key, mode, chords, lines. Not sections. Not tempo: lengths enter only through c̄ |
| **Constants** | None |

## 7. To the attack, once

- **A1 (it reverses lines, not the song; on the true reverse the cue carries it).** Agreed, and Theorem 1 says why it must be so. My candidate is read on the true reverse only. But it reads **no length and no accent**: the last note's pitch and chord, nothing else. Control C2 removes lengthening; it should not move this candidate's sign on any line.
- **A2 (zero on refrain-first and fade-out forms).** Not zero here: A is a sum over lines and those forms have lines. **But the stronger form of A2 stands, and I extend it:** A is the same for every order of the same lines. No reversible listener can tell R A B R A B R from A B R A B R R.
- **A3 (the wrong sign on AABA).** Mine is 3a + b over four, where a is the closed phrase's own arrow and b the bridge's. It is positive when the A phrase begins away from home and comes home. **It is negative when A begins on the home note over the home chord and the bridge ends open.** That case exists and I do not hide it: a classic period whose every line starts at home reads backwards or level. I say in part 8 what I think that means.
- **A4 (it reduces to the predictive family but for the discharge).** Agreed, and sharpened: the family's own arrow is Theorem 1's endpoint term and nothing more. The discharge is Q's.
- **A5 (it grows with piled refrains; the engine could not keep the condition of use).** The candidate is a rate and a refrain line adds only its own term. It does not rank forms at all, so it cannot prefer the pile.
- **A6 (β, similarity, the closure number, the coefficient 1, ages in lines).** None of them is in the candidate.

## 8. What it cannot do, and what that means

- **It cannot see the order of lines.** Control C1 keeps every line forwards and turns the order round. A(song) = A(C1 of song) at the level of lines, exactly. So on C1 the candidate is right on no song and wrong on none. **I claim that is the correct answer for any listener the set can now build,** and that a direction in the order of lines can only come from grouping that is told (a verse ends with its refrain *because we are told where the verse ends*).
- **It reads open phrases as pointing backwards.** A line that begins at home and ends away has a negative arrow. Open phrases are written on purpose. So the candidate is a statement about a song's lines *on the whole*, not about each.
- **It is nearly a tautology on test songs' cadenced songs.** Those songs were made by writing home into every line's last note and last chord. The candidate reads exactly that note. A pass there shows that the arithmetic is right, not that the idea is deep. The test with content is our own thirteen, read once at the end.
- **It is small.** If it is kept, it is kept as a sign beside Q, the Muse's own condition of use. It is not a worth.

## 9. Predictions for test songs' reading, before any reading

Asked of test songs: read `code/equations_arrow.py` on the yardstick, with A read on the controls too (C2: the sign of A on the song after the lengthening is removed; C1: the sign of A(song) − A(C1 of song)).

1. **Main reading (true reverse), cadenced songs:** right on 0.95 or more. The record is 0.76.
2. **C2:** within 0.02 of the main reading. The record falls to 0.54.
3. **C1:** right on 0.00 and wrong on 0.00. Every song a tie. The record is 0.52.
4. **Probes:** right on 9 or more of 12. **riff_one_note is a tie** (one note has no first and last), so it is not counted right. I do not know which others fail.
5. **Damage is not this quantity's business.** I make no claim for A on scrambles.

**False if:** the main reading is under 0.90; or C2 differs from it by more than 0.05; or any song on C1 is not a tie; or fewer than 8 probes are right.

**For our own thirteen, read once at the end by the maintainer, expectation here:** A positive on 10 or more of 13, and positive on at least 3 of the 5 that Q reads higher backwards (72, 75, 76, 77, 79). I hold this one loosely: I have not seen their notes and the candidate depends on where the engine's lines begin. **If A is positive on 8 or fewer of 13, the candidate should be dropped,** whatever the made-up songs say.

## 10. The theorems checked by number (`code/equations_arrow_theorems.py`; no song)

Expectations, before the run: Theorem 1 holds to nine places on random paths under (a) regression to home with uneven note lengths, (b) memory by the set's own clock, (c) random reversible chains that are not Gaussian; and fails by a visible amount on chains that are not reversible. Theorem 2 holds to nine places. The candidate, on one hand-made path of two lines (first notes G and E over the home chord, last notes home): c = 9 and 4 at the first notes, 0 at the last; A(turned round) = −A to twelve places; a path whose lines begin and end at home reads 0.

**What came out (`code/equations_arrow_theorems_output.txt`): every expectation met.**

| Check | Largest difference from the theorem |
|---|---|
| Theorem 1, regression to home, uneven note lengths, 200 random paths | 5 × 10⁻¹³ |
| Theorem 1, memory by the set's own clock, 200 random paths | 2 × 10⁻¹² |
| Theorem 1, 200 random reversible chains, not Gaussian | 1 × 10⁻¹⁴ |
| The same on 200 chains that are **not** reversible | **14.4** (the theorem needs reversibility, and an arrow beyond the endpoints needs a listener that is not reversible) |
| Theorem 2, 200 random orders of random lines | 1 × 10⁻¹³ |
| The candidate on the hand-made path | c = 9 and 4 at the first notes, 0 at the last; A = 0.8125; turned round −0.8125; sum 0 |
| Two lines that begin and end at home | A = 0 |

The candidate has been read on nothing else. It is test songs' to read.
