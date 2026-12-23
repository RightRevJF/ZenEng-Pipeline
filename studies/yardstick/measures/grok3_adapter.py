"""Test songs' adapter: Grok's residual-store equations_grok.py (grok-math aca78e63, the corrected module), run unchanged from a copy at
/tmp/gk3. Its own P and G are passed to path_test.py, and its P to counterexamples.py."""
import importlib.util
_s = importlib.util.spec_from_file_location("equations_grok3", "/tmp/gk3/equations_grok.py")
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
P = _m.P; G = _m.G
