"""Worked example for p1h.py: PR09's GROUP_SPAN as a measure.py. Reproduces pr09_places (of record) exactly:
    python3 p1h.py --reproduce pr09_places p1h_example_pr09.py   (lv8 at 803a4bb6): 7 of 11, writer6 2 of 6."""
import pr09p as RD
CHANNELS = ("GROUP_SPAN", "GROUP_SPAN_P2")
def cost(R, bars0, sec, fname):
    A = RD.analyse(fname, R)
    return {c: RD.place_cost(A, bars0, c) for c in CHANNELS}
