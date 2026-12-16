"""The formulas window's join as a floor (formulas 33ab031 / 20f505b, whole_floor in code/identity_own_bound.py;
IDENTITY_STEP0.md section 8) for floor_test.py. My adapter: songs to lines as in own_and_bound_module.py; world = the
seeds the harness gives. G = the stand-in floor (they name none for the floor reading). MOVES: the test's defaults
(their step 0 section 8 names the random walk's moves as the test's). SCORE = their I (mark 5)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import own_and_bound_module as A
def PASSES(song, world): return A.OB.whole_floor(A.to_lines(song), [A.to_lines(x) for x in world])["PASS"]
def SCORE(song, world): return A.OB.own_and_bound(A.to_lines(song), [A.to_lines(x) for x in world])["I"]
WALK = 150   # scaled down for time (each PASSES is 21 joins, about 0.1 s), to the formulas window's own 150 random moves; said
