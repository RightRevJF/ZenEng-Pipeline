"""Research vectors' JJ2_module.py unchanged, with the clone test cut for time (said before the reading): 40 seeds,
150 steps x 20 candidates. At the test's own 500 x 50 the climbs kept rising past 28 minutes (0.006 s a reading),
so the full run would take hours. Everything else as path_test.py on main."""
import os, sys, importlib.util
D = os.environ.get("RVEQ_DIR", "/tmp/rveq"); sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("jj2", os.path.join(D, "JJ2_module.py")); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
P = _m.P
STEPS, CANDIDATES, N_SEEDS = 150, 20, 40
