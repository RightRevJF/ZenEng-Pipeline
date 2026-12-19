import sys, numpy as np
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code")
import equations as E
T = 128
for L in (2, 4, 8, 16, 32, 64):
    X = np.zeros(T); X[16:16 + L] = 1.0
    on = np.arange(T, dtype=float); dur = np.ones(T)
    q = E.core(on, dur, X, [("line", np.arange(0, T + 1, 8, dtype=float)), ("section", np.arange(0, T + 1, 64, dtype=float))], H=4.0)
    print(f"L {L:3d} s: Q {q:.4f}")
