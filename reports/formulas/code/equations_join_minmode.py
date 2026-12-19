"""DROPPED (18 Dec 2026, test songs' reading of 18:55). A misreading no longer pays, but my first line failed: 0.195
of the made-up major songs read lower (they are not strictly on the scale, and the minor ladder reads their passing
notes otherwise); and it under-pays a true minor tune that dwells on its flat sixth (76th to 49th percentile), the
very risk named at the foot of this page. The mode stays given. What follows is as written before that reading.

A CANDIDATE, not the joined module (formulas window, 18 Dec 2026). Test songs' ask of 15:05: can the mode be read
so that misreading never pays?
The module of record (equations_join_nobar.py: the head-read listener, the bar stream out) with ONE change:
Q IS READ UNDER BOTH MODES AND THE LOWER READING COUNTS. Any label the song carries is ignored.

WHY. A rule that reads the mode from the notes (my rule 2, the whole scale) met its two lines at test songs' reading
and still failed the point: it read a major blues as minor and a harmonic-minor tune as major, and each misreading
RAISED Q. Any such rule can be leaned on by which degrees a song holds. The gain always comes the same way: under the
wrong ladder the song stands further from home, so it seems to travel more. So take the travel away instead of
guessing the mode: a song is credited only with what it earns under either frame the notes allow. Travel that exists
only under a mistaken frame is not travel. No constant, no rule to lean on; it costs two readings.
(Research vectors' minor-triad listener is left out, by their own word that it changes nothing on the thirteen and is
not a mend. With it a major song read as minor would cut its units differently, and a major song could move.)

NOT READ BY ME. Wiring only was checked, on one of the solver's songs. Test songs reads first.
MY EXPECTATIONS, before any reading:
  1. Every major song on its own scale reads the same as under the module of record, to the last place (on the minor
     ladder its notes fall on the same degrees).
  2. The minor nursery reads the same named or unnamed, and that reading is the LOWER of the two the module of record
     gives it (2.987, not 3.076).
  3. The major blues and the harmonic-minor tune each read the lower of their two readings, whatever they are named.
  4. On the engine's thirteen (the maintainer's, if he reads it): no song reads higher than under the module of
     record with its mode passed; the major eight are unchanged.
FALSE IF any song reads higher under this module than under the module of record with its true mode named. Then a
misreading still pays somewhere.
WHAT IT DOES NOT ANSWER: the key is still given. A song credited with the lower of two readings may be UNDER-paid
where the true frame is the one that reads higher; I do not know that this cannot happen.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_head as _head

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.READ_MODE = 3
E.LISTENER = _head.phi
Q = E.Q
P = E.Q
