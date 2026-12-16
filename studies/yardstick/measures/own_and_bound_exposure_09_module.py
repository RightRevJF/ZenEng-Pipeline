"""own_and_bound (formulas 23a475e) pushed under the formulas window's figure-scale give-back, exposure() at 23a475e:
G(song) = stand-in floor AND exposure(lines, world)["G"] >= 0.9 x the seed's own, world = the other 39 seeds.
My coding of their 8.9 into the clone test, 500 x 50, written before any run."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import own_and_bound_module as A
from own_and_bound_module import MAKE_I, MOVES, STEPS, CANDIDATES, N_SEEDS
REL = float("0.9")
def MAKE_G(i, seeds):
    world = [A.to_lines(x) for j, x in enumerate(seeds) if j != i]
    floor = REL * A.OB.exposure(A.to_lines(seeds[i]), world)["G"]
    return lambda s: A.CT.default_G(s) and A.OB.exposure(A.to_lines(s), world)["G"] >= floor - 1e-12
