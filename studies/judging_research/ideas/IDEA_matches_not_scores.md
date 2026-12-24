# IDEA: matches, not scores (judging research, second field, page 1 of 3)

Written 24 Dec 2026 under ORDER_the_reading, rules 13 to 16. Field: how a science of perception proves a law without copying examples.

## Source, and how much was read
- Brainard and Stockman, "Colorimetry" (OSA Handbook of Optics, vol. III, ch. 10), color2.psych.upenn.edu. Read through the fetch tool's summary from the start to Eq. 28 (about half the chapter: trichromacy, Grassmann's laws, colour-matching functions, metamers, the loss hypothesis for dichromats, the limits of linearity). The second half was not read.
- Grassmann's laws, Wikipedia entry (the page's formulas were stripped; read in full in summary). Grassmann 1853 itself was not read.
- Two results of automata theory were not read this pass but are standard: the Myhill-Nerode theorem (the states of the smallest one-way machine that computes a verdict are the classes of beginnings that no ending can tell apart) and Fliess's theorem (the rank of the Hankel matrix of a weighted machine is its smallest number of states).

## The idea in three sentences
Colour science did not prove trichromacy by scoring lights. It proved it by predicting which physically different lights would look identical (metamers), and by predicting that a match survives any light added to both sides. A theory of how music works should be proved the same way: it must name which different beginnings of songs leave the listener in the same state, and that claim must hold whatever ending is added to both.

## One mathematical object
Let a theory claim the listener's state after hearing a beginning p is a vector Phi(p) of k quantities. Its claim is a congruence:

  Phi(p) = Phi(r)  implies  V(p.c) = V(r.c) for every continuation c,

where V is any whole-song verdict the theory makes and p.c is p followed by c. Build the Hankel matrix H with one row per beginning and one column per ending, H[p, c] = V(p.c). Then the number of quantities the listener must carry is at least rank(H), and the theory's k is right only if rows with equal Phi are equal rows. The colour-matching matrix of trichromacy is this object with rank 3.

## A made-up example, worked by hand
Toy theory. It claims the state is Phi = (d, u): d is the distance in semitones of the last note from C, folded to 0 to 6; u is the number of phrases begun and not ended (a phrase ends at a rest). Its verdict: V = 1 if the song ends on C with no phrase open and its last phrase has at least as many notes as its first; otherwise V = 0. The thing under test is the claim that Phi is the whole state.
- Beginning a: C D E (rest) G A. [C D E] closed, [G A] open: u = 1; A is 9 semitones up, folded to d = 3. Phi(a) = (3, 1).
- Beginning b: E D C B A (rest) C E-flat. [E D C B A] closed, [C E-flat] open: u = 1; E-flat gives d = 3. Phi(b) = (3, 1). Different notes, same claimed state: the theory calls a and b metamers.
- Endings: c1 = "C (rest)", c2 = "(rest)", c3 = "G A C (rest)".

| | c1 | c2 | c3 |
|---|---|---|---|
| a | 1 (last phrase G A C, 3 notes, first 3) | 0 (ends on A) | 1 (G A G A C, 5 against 3) |
| b | 0 (C E-flat C, 3 notes, first 5) | 0 (ends on E-flat) | 1 (C E-flat G A C, 5 against 5) |

The rows differ at c1. The theory's own verdict separates two beginnings that its claimed state calls the same, so Phi is not the state: a third quantity (the length of the first phrase, in notes) must be carried. On these two rows H has rank 2 where Phi allows 1. No listener and no existing song was needed for this check; the outward check is the same matrix filled by listeners' matches.

## What it says that our present equations cannot say
Our equations give each song a number. None of them says which two different songs must be equal, so none of them can be shown right by a match; they can only be correlated with marks. This page asks every quantity in the framework for its metamers: name two different openings it treats as the same, and the claim must survive every ending. It also gives the framework a way to count its own dimension (the rank of H), the way three was counted for colour.

## Why it must be so
A listener hears once, in order, and keeps a finite memory. Such a listener is a one-way machine with finitely many states, and by Myhill-Nerode its states are exactly the classes of beginnings that no ending can separate. So a true account of listening is an account of those classes, whatever the music; and an account of classes can be checked by matches on beginnings built for the purpose, none of which need exist as songs. That holds for music not yet written because it is a fact about the listener and about mathematics, not about any song.
