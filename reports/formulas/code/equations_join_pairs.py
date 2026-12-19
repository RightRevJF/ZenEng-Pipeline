"""NOT ADOPTED (19 Dec 2026). Not false by its four lines (test songs: damage 0.86, the nursery above its reverse,
T1 to T9, four clone marks; the maintainer: 4 of 13 higher backwards, 76 and 79 at 0.92 and 1.03). But two of my
expectations failed where it matters: the thirteen are told from their scrambles on only 7 of 13 (I said 10 or more;
the module of record gives 10), and research vectors' 6/8 cell went from 9 to 13 of 24. A change after the head costs
again on 0.90 of the solver's songs. Like TREND, it mends direction on the engine's songs and costs them their sense
of damage. What follows is as written before any reading.

A CANDIDATE change to the OBJECT (its scales), not the joined module (formulas window, 18 Dec 2026, 23:45 ET).
The module of record (equations_join_nobar.py) with ONE change and no new constant:

    RUNGS IN TWOS BETWEEN THE LINE AND THE SECTION.
    Inside each section the lines are taken in pairs, the pairs in pairs, and so on up to the section. Each is a
    scale like the others: its units stand above or under the unit that holds them, store and pay in the same way.

WHY. A fall that wanders is read at its own scale as many small returns, and reads higher backwards (equations_
wiggle_check.py). TREND answered by changing what a fall is; it mended the engine's thirteen (5 to 3) and was false
on made-up songs (damage 0.73), because it paid a scramble's wandering as whole returns. But a wander at one scale is
what the scale above is for: taken in twos, a wandering fall's means come down cleanly, and it is paid once, there.
On bare paths (equations_rung_check.py, expectations first): with a rung of twos the wandering line reads 1.49
forwards over backwards (0.73 without); eight lines wandering down a verse read 1.10 with a rung of pairs (0.66
without). The object's rungs were note, bar, line, section. Between line and section there was none, and the
engine's verse-only songs put six to eight lines in a section; that is where 76 and 79 gained from reversed lines.
The order's own list of large facts has "short phrases in pairs".
ONE EXPECTATION FAILED on those bare paths and is not hidden: a shuffle of the eight lines read ABOVE the original
with the rung of pairs (1.23 of it). One shuffle of eight numbers is no test of damage; the yardstick is.

NOT READ BY ME on any song, cell, yardstick or probe. Research vectors checks; test songs reads first.
The solver does not yet write for the new rung; its songs are not the test here.
MY EXPECTATIONS, before any reading:
  1. Damage 0.85 or more; four clone marks of five; the nursery above its reverse. I do not call T1 to T9: a new
     scale moves every reading a little.
  2. Research vectors' cells: no cell worse than under the module of record by more than 3 of 24.
  3. The maintainer's thirteen: FEWER than 5 higher backwards; 76 and 79 gain less than 1.10 from reversed lines;
     told from scrambles on 10 of 13 or more (TREND gave 9).
FALSE IF damage falls under 0.85, or a clone mark is lost, or the nursery's reverse reads above it, or the thirteen
read higher backwards on more than 5.
NOT DONE: the same reasoning between bar and line (a line of four bars or more has no rung of two bars).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_head as _head

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.PAIRS = 1
E.LISTENER = _head.phi
Q = E.Q
P = E.Q
