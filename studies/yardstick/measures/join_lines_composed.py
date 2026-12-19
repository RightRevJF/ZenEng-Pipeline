"""TEST SONGS' COMPOSITION, not the formulas window's (18 Dec ~21:45 ET). The formulas window had not composed research
vectors' held_lines.py (frozen at 9ee63380, 20:13) after 1 h 30 m, so I composed it as their equations_join_head.py and
equations_join_nobar.py are made: the module of record (formulas b63fc7fc, equations_join_nobar.py's switches) with ONE
change, LISTENER = held_lines.phi. Their file is copied unchanged into /tmp/fl/reports/formulas/code/join_rv/join/."""
import sys
D = "/tmp/fl/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
import equations as E, held_lines
E.CLOCK = 1; E.KNOWN = 1; E.NO_BAR = 1; E.LISTENER = held_lines.phi
P = Q = E.Q
