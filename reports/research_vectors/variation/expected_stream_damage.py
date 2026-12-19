import sys, numpy as np
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code")
import equations as E
A, B, C = [0, 2, 4, 2], [4, 5, 7, 5], [2, 1, 0, 0]
def q(Ar, phi_ret, D=None):
    tune = np.array(A + B + Ar + C, float); n = len(tune)
    X = tune[:, None] if D is None else np.column_stack([tune, D])
    on = np.arange(n, dtype=float); dur = np.ones(n)
    phi = np.array([0.0] * 8 + [phi_ret] * 4 + [0.0] * 4)
    return E.core(on, dur, X, [("line", np.arange(0, 17, 4, dtype=float)), ("section", np.array([0., 8., 16.]))], H=4.0, phi=phi)
lit = q(A, 1.0); print(f"literal {lit:.4f}")
up = above_rec = above_d = 0
for k in range(4):
    for d in (+1, -1):
        Ar = list(A); Ar[k] += d; D = np.zeros(16); D[8 + k] = 0.75 * abs(d)
        r, w = q(Ar, 0.75), q(Ar, 0.75, D); up += w > r; above_rec += r > lit; above_d += w > lit
        print(f"note {k+1} {d:+d}: record {r:.4f}  with D {w:.4f}  {'up' if w > r else 'down'}")
print(f"D raises Q on {up}/8; above literal: record {above_rec}/8, with D {above_d}/8")
