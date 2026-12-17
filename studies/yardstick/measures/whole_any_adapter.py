"""The formulas window's floor of record, whole_any (formulas 7f1315a, code/identity_own_bound.py; IDENTITY 8.13: whole
in both, or pitch alone, or rhythm alone, 60 shuffles each), for floor_test.py. A NEW submission: the 18:38 reading of
whole_floor stands as read (fails (b) only). My adapter as whole_floor_adapter.py; SCORE = EXCESS of the "both" stream
(their note at 18:38: raw I is not compared across songs). G = stand-in floor; MOVES = the test's defaults.
Scaled down for time, said before the run: each PASSES is about 0.85 s (183 joins), so 20 seeds, 5 near copies a seed
(100), 100 fresh songs, 50 single moves a seed for room, a walk of 60 accepted moves (at most 600 tries), 200 fresh
songs for mark 4' (groups of at least 20 still counted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import own_and_bound_module as A
def PASSES(song, world): return A.OB.whole_any(A.to_lines(song), [A.to_lines(x) for x in world])["PASS"]
def SCORE(song, world): return A.OB.whole_floor(A.to_lines(song), [A.to_lines(x) for x in world])["EXCESS"]
N_SEEDS, N_COPIES, N_FRESH, N_ROOM, WALK, MAX_TRIES, N_FRESH4 = 20, 5, 100, 50, 60, 600, 200
