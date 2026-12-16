"""Research vectors' NAMED floor (research-vectors a2e4351c, identity/named_floor_module.py) for floor_test.py.
My adapter: PASSES(song, world) = NAMED(song, extra=world) >= 0.5 (their PASS), world = the seeds the harness gives
(the copied seed is among them for a near copy). G and MOVES theirs. SCORE = NAMED (mark 5). Set RV_DIR to a folder
holding their identity/*.py unchanged (and ../code/m1_spacing_optimum.py); CLONE_TEST to this repo's clone_test.py."""
import os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("CLONE_TEST", os.path.join(here, "..", "clone_test.py"))
D = os.environ.get("RV_DIR", "/tmp/rv")
_s = importlib.util.spec_from_file_location("nf", os.path.join(D, "named_floor_module.py")); nf = importlib.util.module_from_spec(_s); _s.loader.exec_module(nf)
G = nf.G; MOVES = nf.MOVES
def PASSES(song, world): return nf.NAMED(song, tuple(world)) >= nf.FLOOR
def SCORE(song, world): return nf.NAMED(song, tuple(world))
