"""Test songs' adapter: the join as frozen (CLOCK 1, KNOWN 1, LISTENER held.phi) with the hook PULL set to research
vectors' pull_rv.pull (their engine_shapes/pull_rv.py at 90ba1423, unchanged), on the formulas window's equations.py at
2b3a8780 (every switch off, its equations_join.py gives the frozen join's Q to 0.0 on 20 made-up songs, checked 09:3x)."""
import sys
D = "/tmp/fh/reports/formulas/code"; sys.path.insert(0, D); sys.path.insert(0, D + "/join_rv/join")
import equations as E, held, pull_rv
E.CLOCK = 1; E.KNOWN = 1; E.LISTENER = held.phi; E.PULL = pull_rv.pull
P = Q = E.Q
