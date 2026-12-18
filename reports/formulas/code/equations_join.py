"""THE JOIN (formulas window with research vectors; ruled by the maintainer 18 Dec 00:08 ET).
P = Q of EQUATIONS version 4 (one clock, one span: CLOCK = 1; the return known: KNOWN = 1), with ONE SUBSTITUTION:
what the listener holds at a return is read by research vectors' listener, not by mine.
    phi(song, ladders): research vectors' join/held.py, copied unchanged into join_rv/ (their branch at 87b99cb8),
    with their JJ_module.py beside it as it imports it. Units are cut at their close only where it also ends a fall
    in the streams' sum (the agreed places, their RULE_closes_returns.md); a unit is held at three quarters agreement
    with one of the same length heard before; strength = the faded count of earlier hearings, capped at 1, times the
    agreement. Read ONCE AT EACH RETURN (the stretch from a journey's top to its landing), never by the note. No gate.
Nothing else in Q is changed. equations.py alone is still version 2; equations_known.py version 3; equations_clock.py
version 4 with my own reading of what is held.

NOT READ BY ME. The ruling: test songs reads the joined module on the yardstick and the probes before either author.
I have run it only on a toy, to see that it runs (equations_join_toy_output.txt): no reading of any expectation.

EXPECTATIONS. Those of JOIN_design_formulas.md (committed 17 Dec 23:41, before anything was built) stand as written,
and with them the list of what would show the join false, which the maintainer kept:
 1. Probes: nursery above the wandering song and above its own reverse; noise and the vamp under the 20th percentile.
 2. F2 (a tune re-pitched at the same distances): lowered on 0.8 or more of 40 made-up songs, by more than 0.3 sd.
 3. A1 (any matter in the song's pattern of returns): lowered on 0.7 or more. (Research vectors expect 0.6 to 0.7.)
 4. A2 (each unit turned round inside): lowered on 0.6 or more.
 5. A3 (a varied return): lowered on under 0.6.
 6. Yardstick: T1 to T9 met; damage lowers Q on 0.8 or more; clone test four marks of five; form under one half.
 7. Tempo: the preference for slow is inherited, not mended.
 FALSE IF: F2 or A1 survives (lowered on under 0.6); the vamp, a loop or noise rises above the median; damage falls
 under version 3's 0.81; a climb runs to loops (a clone mark lost); closes and returns disagree on most cuts.
ADDED 18 Dec 01:40 ET, before any reading, on what has been learned since the design: research vectors found that on
made-up songs closes and returns do NOT cut alike (0.20 of line ends end a fall). So in this module units are cut at
few places on made-up songs, units are long, and fewer of them will be held than my own reading by lines held.
I therefore think, privately and before the run, that damage may come in UNDER version 4's 0.85 and perhaps under
0.81, and that the nursery may stand lower than its 85th percentile. If so, the false-if stands as written: on
made-up songs their reading of what is held would then serve Q worse than my crude one, and the page will say so.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held as _held

E.CLOCK = 1
E.KNOWN = 1
E.LISTENER = _held.phi
Q = E.Q
P = E.Q
