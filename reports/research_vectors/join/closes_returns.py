import sys
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import path_test as PT
from motion_path import ladders
from JJ_module import _tokens, _units
import numpy as np
tot = {k: 0 for k in ["C_le", "C_le_full", "C_le_fall", "C_in", "C_in_full", "C_in_fall", "R_in", "R_in_C", "R_le", "R_le_C"]}
for seed in range(1, 101):
    s = PT.GEN_H(seed)
    notes, beats = _tokens(s); us = _units(notes, beats)
    lad = ladders(s); X = np.array([sum(r[2:6]) for r in lad]); n = len(X)
    assert n == len(notes), (n, len(notes))
    close = set(); i = -1
    for u in us: i += len(u); close.add(i)
    le = {k for k, nt in enumerate(notes) if nt.get("line_end")}
    full = {k for k in range(1, n) if X[k] == 0 and X[k-1] > 0}
    fall = {k for k in range(1, n) if X[k] < X[k-1] and (k + 1 >= n or X[k] <= X[k+1])}
    for k in close:
        if k in le: tot["C_le"] += 1; tot["C_le_full"] += k in full; tot["C_le_fall"] += k in fall
        else: tot["C_in"] += 1; tot["C_in_full"] += k in full; tot["C_in_fall"] += k in fall
    for k in full:
        if k in le: tot["R_le"] += 1; tot["R_le_C"] += k in close
        else: tot["R_in"] += 1; tot["R_in_C"] += k in close
f = lambda a, b: f"{tot[a]}/{tot[b]} = {tot[a]/max(tot[b],1):.2f}"
print("line ends:    closes that are full returns", f("C_le_full","C_le"), "; that end a fall", f("C_le_fall","C_le"))
print("inside lines: closes that are full returns", f("C_in_full","C_in"), "; that end a fall", f("C_in_fall","C_in"))
print("full returns inside lines that are closes", f("R_in_C","R_in"), "; at line ends", f("R_le_C","R_le"))
