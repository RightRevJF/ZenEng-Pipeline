"""FALSE BY ITS OWN LIST, AND DROPPED (18 Dec 2026). Read first by test songs at 07:53: damage lowers it on 0.78
(my line was 0.85; the join reads 0.89), and the tempo pair opened to the 100th percentile at 60 against the 4.5th at
180 (the join: 98.5 against 44.5). The nursery's reverse read a hair above it. Kept as record; the switch stays 0.
What follows is the module as written before that reading.

A CANDIDATE for the joined module, not the joined module (formulas window, 18 Dec 2026).
NOTE AFTER THE BARE-PATH CHECKS (equations_collect_checks.py): consequences 2 and 3 below FAILED and are withdrawn
(Z stands above the unit's mean, so a line's landing is already long; holding the last note adds almost nothing).
Consequence 1 and the best share of a third were met. The expectations for test songs' reading stand as written.

The join as frozen (equations_join.py at 7c6fc5e2) with one change, and no new constant:

    A RETURN IS COLLECTED ON THE ONE CLOCK.
    worth of a return = ( sigma E kappa )^p ( 1 + g A ),   kappa = 1 - exp( -h / H ),
    h = the time the landing is held before the path next rises (at that scale).

WHY (derived in equations_two_properties.py and EQUATIONS.md 5.5): as the set stands a store is filled over time, a
return is foreseen over time (A already has this very form), but it is PAID AT ONCE, in no time at all. That is a
second, hidden clock of zero seconds, and it is why time away is cheap: for one stream on two levels Q = n^(1-p)
T^(p-1) f^(p/2), highest when home is touched for an instant. Version 4's own rule was one clock for everything the
listener does. Applied to the paying: a homecoming is enjoyed for as long as home is held, up to the span H; what is
not collected when the song leaves again is gone (the tension was released whether or not it was enjoyed).

WHAT FOLLOWS, derived before any run (h short against H, so kappa = h/H):
  Q = n^(1-2p) T^(2p-1) H^(-p) [ f^(1/2) (1-f) ]^p   for one stream on two levels: highest at f = 1/3.
  A stream should be away a third of the time and home two thirds, where its journeys are short against H.
  1. Long on the beat, short off it, is the best a two-note beat can do (f = 1/3 exactly), and turned round it
     reads 2^(-p/2) = 0.64 times as high. (Now: 1.55 times HIGHER turned round.)
  2. A line's last note held is paid for: the same line with its landing held longer collects more.
  3. The last note of the song is long, by the same law. (The end at home, limit E1, was not derived; this is the
     part of it that now is.)
  4. Time at home no longer wants to be nothing: the floor H0 may follow from Q. Not shown yet.
WHAT IT DOES NOT MEND, also derived: the bar of three against the bar of four (their landings are held alike, one
beat); the arrow where a line ends held (turned round, the landing is held alike). And it has a cost: quick returns
inside a run are worth little, so the small scale's share, which I already doubted, shrinks further.

NOT READ BY ME on the yardstick or the probes. Research vectors checks it; test songs reads a candidate first.
MY EXPECTATIONS FOR THAT READING, written now: the nursery stays above its reverse, by more than in the join; the
vamp and noise stay at the bottom; damage by lengths rises above the join's 0.83 (lengths now matter at landings);
T1 to T9 keep. FALSE IF damage falls under 0.85 overall, or a clone mark is lost, or the tempo pair opens wider than
the join's (98.5th against 44.5th).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held as _held

E.CLOCK = 1
E.KNOWN = 1
E.COLLECT = 1
E.LISTENER = _held.phi
Q = E.Q
P = E.Q
