"""Test songs' adapter: the formulas window's candidate equations_join_head.py (formulas 2b3a8780), run unchanged from
a copy at /tmp/fh/reports/formulas/code (research vectors' held_head.py inside it is byte-identical to their f6c19acc
copy at 90ba1423). Nothing is changed; this file only loads it for path_test.py and counterexamples.py."""
import sys, importlib.util
D = "/tmp/fh/reports/formulas/code"; sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("equations_join_head", D + "/equations_join_head.py")
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
P = Q = _m.Q
