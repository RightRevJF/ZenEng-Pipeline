"""Deep reading's forecast on kept border pitches (admitted by the maintainer 04:10, point 4): on test songs'
tunes_border.json (rule at 03e52874, seed 20261230), run ONCE: the exact cheapest reading (c/exact_nest.c, bound 17, nothing
from any beam). The forecast: the exact reading cuts at the true borders (after notes 4, 8, 12) no more often than at other
gaps, within 15 points; it fails if the page finds them. Other gaps: every gap but 4, 8, 12 and the last. A cut is any
cut (a figure's end or a line's end)."""
import io, contextlib, json, sys, os
os.environ["EXACT_EXE"] = "exact_nest"
with contextlib.redirect_stdout(io.StringIO()):
    import exact_c
D = json.load(open(sys.argv[1])); b = [0, 0]; o = [0, 0]; lb = [0, 0]
for tu in D["tunes"]:
    notes = [tuple(x) for x in tu["notes"]]; n = len(notes); X = exact_c.exact(notes, 17.0)
    cuts = {i + 1 for i in X[0][:-1]} | {i + 1 for i in X[1]}; lines = {i + 1 for i in X[0][:-1]}
    for g in range(1, n):
        if g in (4, 8, 12): b[0] += g in cuts; b[1] += 1; lb[0] += g in lines; lb[1] += 1
        else: o[0] += g in cuts; o[1] += 1
    print(f"tune {tu['tune']:2d}: exact lines {[i + 1 for i in X[0]]} figs {[i + 1 for i in X[1]]} {X[2]:.2f} bits", flush=True)
pb, po = 100 * b[0] / b[1], 100 * o[0] / o[1]
print(f"\ntrue borders cut {b[0]}/{b[1]} = {pb:.0f}%; other gaps cut {o[0]}/{o[1]} = {po:.0f}%; difference {pb - po:+.0f} points")
print(f"(line ends at the true borders: {lb[0]}/{lb[1]})")
print(f"FORECAST (no more often than elsewhere, within 15 points): {'HOLDS' if pb - po <= 15 else 'FAILS'}")
