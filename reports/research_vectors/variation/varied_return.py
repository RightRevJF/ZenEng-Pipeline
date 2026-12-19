import sys, numpy as np
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code")
import equations as E
A, B, C = [0, 2, 4, 2], [4, 5, 7, 5], [2, 1, 0, 0]
def q(Ar, phi_ret):
    X = np.array(A + B + Ar + C, float); n = len(X)
    on = np.arange(n, dtype=float); dur = np.ones(n)
    lb = np.arange(0, 17, 4, dtype=float); sb = np.array([0., 8., 16.])
    phi = np.array([0.0] * 8 + [phi_ret] * 4 + [0.0] * 4)
    return E.core(on, dur, X, [("line", lb), ("section", sb)], H=4.0, phi=phi)
rows = [("no return (A's heights reordered, not held)", [2, 4, 0, 2], 0.0),
        ("literal return", A, 1.0)]
for where, k in (("head", 1), ("tail", 3)):
    for d in (+1, -1):
        Ar = list(A); Ar[k] += d
        rows.append((f"varied, {where} {'+1' if d > 0 else '-1'}", Ar, 0.75 if where == "head" else 1.0))
for name, Ar, ph in rows: print(f"{name:45s} {Ar}  phi {ph:.2f}  Q {q(Ar, ph):.4f}")
