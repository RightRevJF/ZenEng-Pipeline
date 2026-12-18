"""Test songs' adapter: the formulas window's candidate equations_join_nobar.py (formulas 3daf2bce, the module of record: NO_BAR with the mode), run unchanged from
a copy at /tmp/fm/reports/formulas/code. With NO_BAR off its equations.py gives the module of record (head) to 0.0 on 20
made-up songs (checked 11:1x). Nothing is changed; this file only loads it."""
import sys, importlib.util
D = "/tmp/fm/reports/formulas/code"; sys.path.insert(0, D)
_s = importlib.util.spec_from_file_location("equations_join_nobar", D + "/equations_join_nobar.py")
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
P = Q = _m.Q
