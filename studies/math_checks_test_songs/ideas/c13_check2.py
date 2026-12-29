"""Test songs, 29 Dec: formulas named its eight lengths (03:39): 1 3 2 7 1 4 2 5. CLAIM, written before running,
on the same build as c13_check.py (unchanged): on these eight, the one-chance listener is cheaper than the
learned one by 5.7 bits, to the tenth, under either prior of c13_check.py."""
from c13_check import learned, one_chance
L = [1, 3, 2, 7, 1, 4, 2, 5]
a, b, c = learned(L), one_chance(L, 0.5), one_chance(L, 1.0)
print(f"{L}: learned {a:.2f}; one chance {b:.2f} (KT) / {c:.2f} (even); learned less one-chance: {a - b:+.2f} / {a - c:+.2f}")
