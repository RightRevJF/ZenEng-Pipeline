"""Judging research, 14 Dec 2026: rechecking I1 after test songs' repair (I1 and i1_frame.py on main : page at ea1daa98, code at 82155d4a).

Usage: python3 -I i1_recheck.py <path to i1_frame.py as committed on main>
Made-up tunes only; no song is read. Each case prints the lock L (0-based note index), the flips
and the margins M under I1's mended rule (no lock before the 4th note; a flip is a run of 4 or more
notes with M <= 0 after the lock).
"""
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("i1", sys.argv[1])
i1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i1)

CASES = [
    ("four tonics, declared C major", [0, 0, 0, 0], 0, "major"),
    ("four tonics, declared C minor", [0, 0, 0, 0], 0, "minor"),
    ("C G C G (no third), declared C major", [0, 7, 0, 7], 0, "major"),
    ("C G C G (no third), declared C minor", [0, 7, 0, 7], 0, "minor"),
    ("C G C G G C G C then Eb, declared C minor", [0, 7, 0, 7, 7, 0, 7, 0, 3], 0, "minor"),
    ("four tonics then F A F A, declared C major", [0, 0, 0, 0, 5, 9, 5, 9], 0, "major"),
    ("four tonics then F A F A F A, declared C major", [0, 0, 0, 0, 5, 9, 5, 9, 5, 9], 0, "major"),
]

for name, pcs, t, m in CASES:
    rd = i1.region_reading([(60 + p, 1.0) for p in pcs], t, m)
    print(f"{name}: L = {rd['L']}, FLIPS = {rd['FLIPS']}, M = {[round(x, 4) for x in rd['M']]}")
print("N_MIN =", i1.N_MIN)
