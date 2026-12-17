"""Research vectors' P2, ARRIVAL WORTH (PATH.md section 11; research-vectors f6732e6a, path/arrivals.py and its imports
unchanged), on path_test.py. My adapter: P = arrivals.worth(to_theirs(song))[0], to_theirs as in rv_path_V_adapter.py.
Songs of four beats (their metre). Their expectations are in P2_arrival_module.py's head; mine in PATH_CHECK.md.
Clone test settings stated in PATH_CHECK.md before the run."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = os.environ.get("RVP_DIR", "/tmp/rvp"); sys.path.insert(0, D)
import rv_path_V_adapter as V
import arrivals as AR
def P(song): return float(AR.worth(V.to_theirs(song))[0])
G = V.G
STEPS, CANDIDATES, N_SEEDS = 150, 20, 40
