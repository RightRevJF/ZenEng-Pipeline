"""Test songs' adapter: the formulas window's candidate equations_arrow.py (formulas 8b332e9b), run unchanged from
a copy at /tmp/fa2/reports/formulas/code. It gives A(song) and the record's Q as P."""
import sys, importlib.util
D = "/tmp/fa2/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
_s = importlib.util.spec_from_file_location("equations_arrow", D + "/equations_arrow.py")
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
A = _m.A; P = Q = _m.Q
