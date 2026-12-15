"""The bridge-only orders (FRAMEWORK v5 to v7): V C V C V C C fixed, the bridge at each of its eight places; CARRY at both fitted
sets, full and half credit for verse returns. Imports fw_section_orders.py's carry() unchanged."""
import os, sys
_here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(_here, "fw_section_orders.py")).read().split("orders = sorted")[0]
ns = {"__file__": os.path.join(_here, "fw_section_orders.py")}
exec(compile(src, "fw_section_orders.py", "exec"), ns)
base = "VCVCVCC"
for pos in range(len(base) + 1):
    o = base[:pos] + "B" + base[pos:]
    vals = [ns["carry"](o, P, cr) for P in ns["m1"].SETS.values() for cr in (1.0, 0.5)]
    print(o, " ".join(f"{v:.4f}" for v in vals))
