# IDEA: cancellation before sums (judging research, second field, page 2 of 3)

Written 24 Dec 2026 under ORDER_the_reading, rules 13 to 16. Field: how a science of perception proves a law without copying examples.

## Source, and how much was read
- Tal, "Measurement in Science", Stanford Encyclopedia of Philosophy: sections 1 to 8.3 read through the fetch tool's summary (Helmholtz 1887, Hoelder 1901, Fechner, Campbell's objection, Stevens, the representational theory, additive conjoint measurement, the model-based and coherentist accounts). The bibliography and the last quarter were not read.
- "Theory of conjoint measurement", Wikipedia: read in full in summary (Luce and Tukey 1964, Debreu 1960; single, double and triple cancellation; solvability; the Archimedean axiom; Michell 1988 and 1990; the binaural loudness tests of Levelt, Riemersma and Bunt 1972, Gigerenzer and Strube 1983, Steingrimsson and Luce 2005).
- Heene 2013, "Additive conjoint measurement and the resistance toward falsifiability in psychology", Frontiers in Psychology 4:246: read in full in summary.
- Luce and Tukey 1964 itself was not read.

## The idea in three sentences
Campbell's committee said in 1940 that sensations could never be measured because they cannot be laid end to end; Luce and Tukey answered in 1964 that two causes acting jointly can be measured from the order of their effects alone, if and only if that order passes cancellation conditions that use no numbers. A song is built from causes acting jointly (what the pitches do, what the time does), so any account that adds a pitch part to a time part claims a law that the order of songs must obey before any number is written. Take three pitch lines and three rhythms, make all nine songs (six of which never existed), order them, and check cancellation: if it fails, no sum of a pitch part and a time part can ever be the law, whatever the weights.

## One mathematical object
The 3 x 3 conjoint array: rows a1, a2, a3 (pitch lines), columns x1, x2, x3 (rhythms), cell (ai, xj) is the song with line ai sung to rhythm xj, and a weak order >= over the nine cells.
- Single cancellation: the order of rows is the same in every column, and the order of columns the same in every row.
- Double cancellation (Luce and Tukey): if (a1, x2) >= (a2, x1) and (a2, x3) >= (a3, x2), then (a1, x3) >= (a3, x1), for every relabelling of rows and columns.
If both hold (with solvability), there are functions f and g, unique up to a common linear change, with (ai, xj) >= (ak, xl) exactly when f(ai) + g(xj) >= f(ak) + g(xl). The scales f and g come out of the order; nobody chooses them.

## A made-up example, worked by hand
Nine cells, ranked 1 (worst) to 9 (best) by some judge:

| | x1 | x2 | x3 |
|---|---|---|---|
| a1 | 1 | 3 | 4 |
| a2 | 2 | 6 | 8 |
| a3 | 5 | 7 | 9 |

Single cancellation holds: every row rises left to right (1 3 4; 2 6 8; 5 7 9), every column rises top to bottom (1 2 5; 3 6 7; 4 8 9). Double cancellation: (a1, x2) = 3 >= (a2, x1) = 2, and (a2, x3) = 8 >= (a3, x2) = 7, so the law requires (a1, x3) >= (a3, x1); but 4 < 5. It fails. So for this judge there are no numbers f and g at all, of any size, that add to give the order: rhythm x3 helps line a1 by less than the other rows say it should, and that is an interaction, not a weight to be tuned. Six of the nine songs (every cell off the diagonal, if a1 x1, a2 x2 and a3 x3 were the three source tunes) were made for the test.

## What it says that our present equations cannot say
Our composite is a weighted sum of terms. A sum is a claim that its terms do not interact, and that claim has never been tested; weights were chosen or fitted, and fitting can always find weights. Cancellation is a test that fitting cannot pass by trying harder: it is about order, so it needs no scale, no marks and no weights; and it is run on recombined songs that no corpus contains. It also gives, when it passes, the scales of the parts for free, measured, not set.

## Why it must be so
It is a theorem (Hoelder; Luce and Tukey; Krantz, Luce, Suppes and Tversky 1971): an order has an additive representation in two factors if and only if it satisfies the cancellation conditions (with solvability and the Archimedean condition). So any account of music that adds parts is bound by them, for every song, including songs not yet written; and an account whose order fails them cannot be repaired by better numbers. Whether the listener's order of songs is additive in pitch and time is a fact about the listener, and this is the one test that asks it without assuming the answer.
