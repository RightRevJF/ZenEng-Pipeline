"""A CANDIDATE change to the OBJECT, not the joined module (formulas window, 18 Dec 2026). Test songs' ask of 13:21.
equations_join_mode.py (the module of record with research vectors' minor-triad listener) with ONE more change:
THE MODE IS READ FROM THE NOTES, NOT GIVEN. A song is minor if it dwells longer on the minor third, sixth and seventh
above home together than on the major three together. Whatever label the song carries is ignored.
(Rule 2. Rule 1, the third alone, failed its coding check on one made-up song in 200 that touches both thirds in
passing, and was dropped before anyone read it.)

WHY. Test songs found that the same minor notes read HIGHER with no mode named than with it (Q 3.076 against 2.987):
the label, not the notes, decided, and a climb on Q would drop the label to seem to travel further. The goal is a
reading from the notes alone. The two home triads differ in one note, the third; which third the song holds says which
triad is its home; the sixth and seventh are the rest of the scale's evidence. No constant. (The KEY is still given. It is the same question, not answered here.)
I first tried "the mode under which the path lies nearer home". It does not decide: a minor third over the home chord
costs 2 either way (one step and off the chord on the major ladder; two steps and on the chord on the minor), so a
minor tune without sixth or seventh ties. Not built.

NOT READ BY ME on any song for Q. The coding only was checked (equations_readmode_coding.py, expectation first).
MY EXPECTATIONS, before any reading:
  1. On every major song (the yardstick's, the solver's, the probes') Q is the same as under equations_join_mode.py to
     the last place: a diatonic major song never sounds the minor third.
  2. The minor nursery reads the same whether its mode is named or not, to the last place.
FALSE IF either fails.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
sys.path.insert(0, os.path.join(HERE, "join_rv", "equations"))
import equations as E
import held_mode as _mode

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.READ_MODE = 2
E.LISTENER = _mode.phi
Q = E.Q
P = E.Q
