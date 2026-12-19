"""DROPPED (18 Dec 2026). False by research vectors' own line at test songs' reading (A1 0.57), and it changed
nothing on the engine's 75, 76, 79: their verses keep their notes and change their rhythm, which is a fault of the
listener's CUTTING, not of its matching. What follows is as written before that reading.

A CANDIDATE listener, not the joined module (formulas window composing; research vectors' file; 18 Dec 2026).
The module of record (equations_join_nobar.py) with ONE change: the listener is research vectors' held_align.phi (their
join/held_align.py, copied unchanged from their branch at 2a57a520) in place of held_head.phi. Two units are the same
matter by ALIGNMENT, which allows notes put in and left out (the longest common run of pitch and root, over the longer
length; three quarters as before), so a verse sung again to new words, with a note split or merged, is still held.
Their finding: on the engine's verse-only songs the present listener holds almost nothing (the maintainer's
EXPLAIN.txt: 75's verses held 0.00). Their lines: false if damage falls under 0.85 or A1 under 0.6.
My yes: the listener exists to read repeated matter, and a strophic song is the plainest case of it.

NOT READ BY ME. Test songs reads first; then the maintainer on the verse-only songs.
MY EXPECTATIONS, before any reading:
  1. T1 to T9 keep; the clone test keeps four marks of five; damage 0.85 or more.
  2. I do not call A1. It stands at 0.60 under the module of record, on the line.
  3. On the engine's 76 and 79 ("lines reversed inside a verse read higher") I do not call it either, and say why:
     if the cause is that nothing of a verse was held, they turn; if the cause is the verse's own shape (its highest
     line late, which Q's arrow reads better turned round), they do not. The second is a prediction I have put to the
     maintainer separately, before this is read.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_align as _align

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.LISTENER = _align.phi
Q = E.Q
P = E.Q
