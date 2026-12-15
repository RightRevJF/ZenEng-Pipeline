import importlib.util, numpy as np
s = importlib.util.spec_from_file_location("m1", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m1_spacing_optimum.py")); m1 = importlib.util.module_from_spec(s); s.loader.exec_module(m1)
for name, P in m1.SETS.items():
    for D in (120.0, 180.0, 240.0):
        row = []
        for L in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0):
            best = max(((m1.activation_after(m1.even(n, D, L), D, 7, P), n) for n in range(1, int(D // L) + 1)), key=lambda x: x[0])
            row.append(f"L{L:>4.0f}:n*{best[1]:2d}")
        print(name, f"D{D:.0f}", " ".join(row))
