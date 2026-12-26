# DIAGNOSIS: why test songs' quantities parted from the others' (26 Dec 2026, under ORDER_one_listener, step 1)

This is written from the reading's own files on judging-research at 5abdf3ca:
- framework/P_reading/RESULT.md;
- framework/P5_parting/READ_join_formulas_joined_research_vectors_test_songs.json (the P5 routes, their contrasts and the finder report).

The contrast figures below are the medians in SD units that the JSON gives. Nothing was run again, and nothing is mended here. It is not a defence: each route is traced to the state each quantity is read from.

## The state my quantities are read from
My wrapper's learner holds four things after each line:
- **E:** the events it knows. An event is an (interval, length class) pair, and a line's first note is taken from the song's first note. Pitch is in semitones, with no scale.
- **C:** the chunks it knows. The whole of every line heard is stored at once, along with any stretch that recurs. The chunks are flat: none is built of others.
- **The lines held,** in order.
- **The slots of the last line:** its events not yet taken in as a chunk, at most four.

It has no idea of a line's end, no silence (the wrapper drops the gaps between onsets), and no limit on what it keeps.

Every parting below follows from one of four features of that state:
- **(a)** the store keeps every line whole, after one hearing;
- **(b)** the alphabet is semitone intervals by length class;
- **(c)** chunks are flat, with no nesting;
- **(d)** there is nothing in it about ends: no signs, no silence, cuts from transition chances alone.

## R1, open load: my Ω against research vectors' s (τ_b −0.11; parting forbidden)
- **Where they part.** Mine moves with returns, and theirs does not:
  - end/return against end/fresh: −2.01 for mine, 0.00 for theirs;
  - RETURN whole against none: −2.74 against 0.00;
  - a line changed early or late against whole: +1.88 and +1.71 against 0.00.

  Theirs moves with end signs, where mine does not or runs the other way:
  - a long note against none: 0.00 for mine, −1.06 for theirs;
  - a mixed sign: 0.00 against −0.44;
  - a returning figure as the sign: −1.00 against +1.74.
- **Traced to the state.** My Ω counts the events in a line not yet taken in as a chunk, so it measures what is **new** in the line. By (a), a returned line is one stored chunk, and Ω falls to zero. Research vectors' s counts groups held open until their end is certain, so it measures what is **unfinished**, whether new or not. By (d), my state holds nothing that an end sign could close.
- **What this means for the one state.** "New" and "unfinished" are two different readings. R1 was never one quantity. The one state could carry both, but they should not be claimed the same.

## R2, cost: my L against formulas' Paid (τ_b 0.60; parting forbidden)
- **Where they agree:** exact moves (−2.62 for mine, −2.16 for theirs), octave moves, whole returns (−2.68 against −2.64), and changed returns.
- **Where they part:**
  - **A chromatic move:** mine falls by 1.62 and theirs stays flat (−0.07).
  - **A diatonic move:** mine hardly moves (−0.22) and theirs falls (−2.12). That contrast is counted as agreeing, but only on sign.
  - **Rotated and nested order:** theirs falls (−1.34, −0.83) and mine does not (+0.29, +0.11).
- **Traced to the state.**
  - By (b), a chromatic move keeps every interval in semitones, so my events repeat and the line is cheap. Formulas counts places in a scale, so a chromatic move leaves the scale and saves nothing.
  - A diatonic move is the other way round: it keeps the scale places and changes some semitone intervals.
  - By (c), my flat store sees no saving in a nest or a rotation, and formulas' ledger, which builds figures of figures, does.
- **What this means.** Two alphabets, each blind where the other sees. In one state the alphabet should be chosen by the one rule (the description that costs least), not by either window. The nesting I lack, formulas has.

## R3, learned: my S₁ against formulas' Learned (τ_b −0.27; parting forbidden)
- **Where they part:**
  - the same chromatic and order contrasts as R2: −1.69 against +0.28, and +0.29 / +0.11 against −1.18 / −0.75;
  - **a line changed late:** mine rises (+0.93) and theirs does not (−0.05).
- **Traced to the state.** S₁ is what the song costs as heard, less what it costs once all is known. By (a), every new thing stored counts as taught, including a changed line heard once, and including the price of a new event's name. That is my third lack, named before the reading (ONE_PAGE; JOB_B §16 to §18). Formulas' Learned does not rise for a late change. The negative τ is the direction my own pages predicted.
- **What this means.** S₁ as defined rewards what is merely new. JOB_B §18 limits the store (a thing is kept only if met again while held), and there noise teaches nothing. Whether that brings S₁ to formulas' Learned is to be read, not assumed.

## R6, line ends: my dip cuts against research vectors' found ends (1.5% of marks shared; 4.0% on the parting songs)
- **The finder report.** My cuts find 0% of ends signed by a long note, 0% of mixed signs, 6% of silences, 12.5% of returns, 8% of unsigned ends, and 2% to 11% on the RETURN family. Research vectors finds 100% of long notes, 94% of returns and 77% of mixed signs.
- **Traced to the state.** By (d), the cuts are local minima of an online transition chance over events. In songs of a few dozen notes, most transitions have been heard once or never, so the chances are mostly zero, and the minima fall almost anywhere. The wrapper builds its stream from lengths and pitches only and drops the gaps between onsets, so a silence is invisible to it. A long note is only another length class, and nothing in the rule treats it as an end.
- **What this means.** My cuts are not a finder of ends on songs this short, and should be dropped as a reading of the one state. If the one rule is least cost, an end is where cutting makes the song cheapest to follow, and research vectors' signs are evidence inside that rule (ORDER_one_listener, point 3). My transition chances could enter only as one more piece of that evidence, once enough has been heard.

## R4 and R5
Test songs stands outside both, as ruled (R4: H is worked by hand only; R5: the rest is not a quantity of this listener).

## In one line
My learner's quantities part from the others' because its state is a store of whole lines, in an alphabet of semitone intervals, with flat chunks and nothing about ends. Of the four routes that named me:
- R1 was two different things from the start;
- R2 and R3 turn on the alphabet and on nesting, which the one rule should settle;
- R3's sign is my third lack;
- R6 should be dropped.
