import sys, json, tempfile, os
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import held_lines_check as C, diag_held as D
for rr in (False, True):
    rows = D.diagnose(C.strophic(3, rr)); t = {}
    for s, n, nc, why in rows:
        if s > 0: t[why.split()[0]] = t.get(why.split()[0], 0) + 1
    print("rhythm re-set" if rr else "same rhythm", t)
