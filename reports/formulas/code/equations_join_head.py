"""ADOPTED 18 Dec 2026, 10:50 ET, AS THE JOINED MODULE OF RECORD (the join, second form). Research vectors checked
it; test songs read it first (09:52, their 757998ee): damage 0.89, F2 0.93, A1 0.68, T1 to T9, four clone marks of
five; P1 up on 7 and down on 3 of the 10 songs it changes (held.py: 1 and 9). Neither false-if is met. Of my own
expectations below, 1 failed as I worded it (0.35 of all twenty songs) and 3 failed (A3 0.97). The code is unchanged
from what was read. equations_join.py stays as the first join (7c6fc5e2). What follows is as written before the reading.

A CANDIDATE for the joined module, not the joined module (formulas window composing; research vectors' derivation
and listener; 18 Dec 2026). The join as frozen (equations_join.py at 7c6fc5e2) with ONE change: the listener is
research vectors' held_head.phi (their join/held_head.py, copied unchanged from their branch at f6c19acc) in place of
held.phi. A returning unit is still the same matter only at three quarters agreement over the whole; but how firmly it
is held is read on its first four notes, where a return is recognised. A change after the head then costs no
foresight. Their derivation: join/VARIATION.md. Their rule, frozen 05:50 before any reading:
join/RULE_variation_candidate.md (P1 to P3 and its false-if).

NOT READ BY ME. I gave my yes at 05:14. Test songs reads a candidate first.

MY OWN EXPECTATIONS, written before any reading, beside theirs:
  1. P1 (a step up on the highest note after the head, in every second hearing): Q rises on between 0.5 and 0.75 of
     the solver's songs. I expect it weaker than they do: the candidate stops CHARGING for the change, but nothing in
     Q yet PAYS for it except a slightly higher top.
  2. Damage stays within 0.03 of the join's 0.89; T1 to T9 keep; the clone test keeps four marks of five.
  3. Research vectors' A3 (a varied return marked down on 0.95 of songs) falls under 0.85.
FALSE IF damage falls under 0.85, or a clone mark is lost, or P1 is no better than under held.py (their own line).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_head as _head

E.CLOCK = 1
E.KNOWN = 1
E.LISTENER = _head.phi
Q = E.Q
P = E.Q
