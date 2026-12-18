"""Test songs' adapter: Grok's equations_grok.py (grok-math 3bfe2a6f), run unchanged from a copy at /tmp/gk. Its own P
and G are passed to path_test.py (G is Grok's floor) and its P to counterexamples.py."""
import importlib.util
_s = importlib.util.spec_from_file_location("equations_grok", "/tmp/gk/equations_grok.py")
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
P = _m.P; G = _m.G
