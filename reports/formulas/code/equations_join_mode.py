"""A CANDIDATE listener, not the joined module (formulas window composing; research vectors' file; 18 Dec 2026).
The module of record (equations_join_nobar.py) with ONE change: the listener is research vectors' held_mode.phi (their
join/held_mode.py, copied unchanged from their branch at 81fea77c) in place of held_head.phi. A lengthened note closes
a unit on the home triad of the song's own mode: the minor triad where the song says minor.
Their own line: false if a major song's reading changes at all.
NOT READ BY ME. Test songs reads first; then the maintainer on the thirteen.
MY EXPECTATION, before any reading: on every song with no mode or a major mode, Q is the same as under the module of
record to the last place. I do not call whether the engine's 72 or 77 turn.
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
E.LISTENER = _mode.phi
Q = E.Q
P = E.Q
