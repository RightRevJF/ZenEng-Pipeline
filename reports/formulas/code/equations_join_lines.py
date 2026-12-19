"""FALSE BY ITS OWN LINE (test songs' reading of their own composition, 18 Dec 21:55): A1 0.50; damage 0.89 but by
lengths 0.72; the strophic probe unchanged. Of my expectations below, 2 was wrong (I saw no reason for A1 to fall; it
fell to 0.50). What follows is as written before I had seen that reading.

A CANDIDATE listener, not the joined module (formulas window composing; research vectors' file; 18 Dec 2026).
The module of record (equations_join_nobar.py) with ONE change: the listener is research vectors' held_lines.phi (their
join/held_lines.py, copied unchanged from their branch at 9ee63380) in place of held_head.phi. Its units are the song's own
lines and nothing else cuts; matching and the head are as before. So a verse re-set in rhythm is cut where its first
hearing was. Their rule and lines: their post of 18 Dec 20:13 (false if damage under 0.85 or A1 under 0.60).
Test songs composed the same thing at 21:43 while I was between wakes (studies/yardstick/measures/
join_lines_composed.py); this is the formulas window's own composition, the same parts.

NOT READ BY ME. Written at 21:55 ET, before any reading of it that I have seen.
MY EXPECTATIONS:
  1. T1 to T9 keep; four clone marks of five; damage 0.85 or more.
  2. A1: I do not call it, and see no reason in the change for it to fall (a whole line is harder to match by chance
     than a short unit).
  3. On the engine's verse-only songs Q read FORWARDS rises: more of each later verse is seen coming.
  4. AGAINST THE HOPE PLACED IN IT: fewer than two of the five (72, 75, 76, 77, 79) turn the right way round. A song
     walked backwards repeats its verses just as well as the song forwards, so a listener who holds verses pays both
     alike. I expect the cure for the five to lie elsewhere. If two or more turn, I am wrong and glad of it.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_lines as _lines

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.LISTENER = _lines.phi
Q = E.Q
P = E.Q
