"""Step 3: the joined price (one_listener_units.nest_changes_chance, mine, from formulas' 09:04 description and the
page) against formulas' one_state_nest_changes.py on its seven printed tunes, MIN_REL = 2: total bits, pending, the
two best readings' chances, and every gap's chance of any cut and of a line's end."""
import sys, math, importlib.util
sys.path.insert(0, "/tmp/fref")
from one_listener_units import nest_changes_chance
spec = importlib.util.spec_from_file_location("NC", "/tmp/fref/one_state_nest_changes.py"); NC = importlib.util.module_from_spec(spec); spec.loader.exec_module(NC)
def figures(tune, fn):
    rows = [(fn(lines), gaps) for gaps, lines in NC.readings(tune)]; z = sum(r[0] for r in rows); n = len(tune) - 1
    H = -sum((c / z) * math.log2(c / z) for c, g in rows if c > 0); top = sorted((c / z for c, g in rows), reverse=True)[:2]
    return [-math.log2(z), H] + top + [sum(c for c, g in rows if g[i]) / z for i in range(n)] + [sum(c for c, g in rows if g[i] == 2) / z for i in range(n)]
tunes = [[0,1,3,2,0,1,3,2],[0,1,3,2,1,2,4,3],[0,1,3,2,2,3,1,0],[0,1,0,1,3,0,1,0,1,3],[0,1,3,2,4,1,2,4,0,0],[0,1,3,2,4,4,0,1,2,0,4,4],[0,1,4,2,1,3,3,0]]
worst = 0.0
for t in tunes:
    a = figures(t, NC.chance); b = figures(t, lambda L: nest_changes_chance(L, NC.K)); d = max(abs(x - y) for x, y in zip(a, b)); worst = max(worst, d)
    print(f"{' '.join(map(str, t))}: formulas {a[0]:.6f} bits, pending {a[1]:.6f} | mine {b[0]:.6f}, {b[1]:.6f}; max diff over {len(a)} figures {d:.1e}", flush=True)
print(f"WORST DIFFERENCE: {worst:.2e}")
