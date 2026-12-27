"""Step 3 decimal check: one_listener_units (mine, from the page) against formulas' one_state_alphabets.py and
one_state_changes2.py (run from a read-only copy) on every tune they print: total bits, best cut, its chance, and
each gap's chance of a cut. Bound off, no signs."""
import itertools, math, sys, importlib.util
from one_listener_units import units_chance
def load(name):
    spec = importlib.util.spec_from_file_location(name, f"/tmp/fref/{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def mine(tune, K, alphabet, changes):
    rows = []
    for gaps in itertools.product((0, 1), repeat=len(tune) - 1):
        units, a = [], 0
        for i, g in enumerate(gaps):
            if g: units.append(tuple(tune[a:i + 1])); a = i + 1
        units.append(tuple(tune[a:])); rows.append((units_chance(units, K, alphabet, changes), gaps))
    z = sum(r[0] for r in rows); b = max(rows)
    return -math.log2(z), b[1], b[0] / z, [sum(r[0] for r in rows if r[1][i]) / z for i in range(len(tune) - 1)]
AL = load("one_state_alphabets"); CH = load("one_state_changes2")
worst = 0.0
alph_tunes = [[0, 1, 2, 0, 1, 2], [0, 1, 2, 1, 2, 3], [0, 2, 1, 3, 0, 4], [1, 2, 3, 2, 3, 4, 0], [0, 1, 0, 1, 2, 3]]
for tune in alph_tunes:
    for mode, mm in (("places", "places"), ("steps", "steps"), ("unit", "each")):
        z, best, ch = AL.table(tune, mode)
        mb, mbest, mch, _ = mine(tune, AL.K, mm, False)
        d = abs(-math.log2(z) - mb); worst = max(worst, d, abs(ch - mch))
        print(f"alphabets {mode:6s} {tune}: formulas {-math.log2(z):.6f} bits, best chance {ch:.6f} | mine {mb:.6f}, {mch:.6f}  (diff {d:.1e})")
ch_tunes = [[0, 1, 3, 0, 1, 3], [0, 1, 3, 1, 2, 4], [0, 1, 3, 3, 1, 0], [0, 1, 3, 4, 3, 1], [0, 1, 3, 1, 3, 4], [0, 1, 3, 0, 1, 4], [0, 1, 4, 2, 1, 3]]
for tune in ch_tunes:
    for changes in (False, True):
        full, best, ch, gap = CH.table(tune, changes)
        mb, mbest, mch, mgap = mine(tune, CH.K, "each", changes)
        d = max([abs(full - mb), abs(ch - mch)] + [abs(a - b) for a, b in zip(gap, mgap)]); worst = max(worst, d)
        print(f"changes {'on ' if changes else 'off'} {tune}: formulas {full:.6f} bits, gaps {' '.join(f'{x:.4f}' for x in gap)} | mine {mb:.6f}, {' '.join(f'{x:.4f}' for x in mgap)}  (max diff {d:.1e})")
print(f"WORST DIFFERENCE over every figure: {worst:.2e}")
