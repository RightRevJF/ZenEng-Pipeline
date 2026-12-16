"""The same adapter as own_and_bound_module.py, with the stand-in floor only (no MARGIN2 floor): the formulas window's
"alone" case, whose result they wrote before any run (IDENTITY_STEP0.md section 5: mark 4 fails on form). 500 x 50."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from own_and_bound_module import MAKE_I, MOVES, STEPS, CANDIDATES, N_SEEDS
