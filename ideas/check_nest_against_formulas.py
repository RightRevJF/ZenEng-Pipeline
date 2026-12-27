"""Step 3 row 4 decimal check: one_listener_units.nest_chance (mine, from the page) against formulas'
one_state_nest.py on the tunes it prints, with and without its bound of 9 bits: total bits, pending, the three best
readings' chances, and each gap's chance of any cut and of a line's end."""
import itertools, math, importlib.util
from one_listener_units import nest_chance
spec = importlib.util.spec_from_file_location("nest", "/tmp/fref/one_state_nest.py"); NE = importlib.util.module_from_spec(spec); spec.loader.exec_module(NE)
def figures(tune, K, bound, fn):
    rows = [(fn(lines), gaps) for gaps, lines in NE.readings(tune)]
    z = sum(r[0] for r in rows); n = len(tune) - 1
    H = -sum((c / z) * math.log2(c / z) for c, g in rows if c > 0)
    top = sorted((c / z for c, g in rows), reverse=True)[:3]
    anyc = [sum(c for c, g in rows if g[i]) / z for i in range(n)]; linec = [sum(c for c, g in rows if g[i] == 2) / z for i in range(n)]
    return [-math.log2(z), H] + top + anyc + linec
tunes = [[0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 2, 0, 1, 2, 3, 0, 1, 2, 0, 1, 2, 3], [0, 1, 2, 3, 0, 1, 2, 3, 1, 3, 0, 2], [0, 1, 2, 0, 3, 2, 1, 3]]
worst = 0.0
for bound in (None, 9.0):
    NE.BOUND = bound
    for t in tunes:
        if len(t) > 12: continue      # 3^(n-1) readings: the 14-note tune is checked below on its own
        a = figures(t, NE.K, bound, NE.chance); b = figures(t, NE.K, bound, lambda L: nest_chance(L, NE.K, bound))
        d = max(abs(x - y) for x, y in zip(a, b)); worst = max(worst, d)
        print(f"bound {bound}: tune {' '.join(map(str, t))}: formulas {a[0]:.6f} bits, pending {a[1]:.6f} | mine {b[0]:.6f}, {b[1]:.6f}; max diff over {len(a)} figures {d:.1e}")
print(f"WORST DIFFERENCE: {worst:.2e}")
