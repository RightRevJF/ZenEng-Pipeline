"""WITHDRAWN, NEVER READ (18 Dec 2026). Research vectors' own check of the reason for it (their join/RULE_R1.md, rule
first) came out false: known units turned round are lowered as often as new ones, so the greater-of hides nothing.
Kept as record; the switch EITHER stays 0. What follows is the page as written before that reading.

A CANDIDATE for the joined module, not the joined module (formulas window, 18 Dec 2026).
The join as frozen (equations_join.py at 7c6fc5e2) with one change, derived by research vectors (their join/DIRECTION.md,
04:42): the two cues by which a return is seen coming join as "one or the other",
      A = 1 - (1 - A by pace)(1 - A by matter),
in place of the greater of the two. Never above 1; equal to the greater when either cue is 0 or 1; and at a return of
known matter the pace of the approach still counts, so the order of the notes inside a known unit is read.
Why I say yes to trying it: with the greater-of, once a stretch is known its notes' order no longer touches Q (A2 a
coin). Two independent ways of seeing the same thing coming should add as chances do, not replace one another.

NOT READ BY ME. Test songs reads a candidate first, as it read the join.
EXPECTATIONS: research vectors' R2 and R3 (to be frozen in their rule before any run): a unit turned round inside
(their C1) lowered on 0.8 or more; F2, A1, the probes and damage keep their readings.
MINE, added before any reading: damage does not fall under 0.85; form does not fall under 0.10; the nursery stays above
its reverse by MORE than in the frozen join (92nd against 76.5th), since direction is now read at known returns too;
the vamp stays at the bottom. FALSE IF damage falls under 0.81 or a clone mark is lost.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held as _held

E.CLOCK = 1
E.KNOWN = 1
E.EITHER = 1
E.LISTENER = _held.phi
Q = E.Q
P = E.Q
