"""Build check (no record read): run_traced's first five outputs equal formulas' run() on formulas' own made-up patterns,
with the bound off and on, LOG_N off and on."""
import io, contextlib, importlib.util, sys, os, hashlib
FM = sys.argv[1]; sys.path.insert(0, FM); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from closure_traced import run_traced
def load():
    spec = importlib.util.spec_from_file_location("CL", os.path.join(FM, "one_state_closure_load.py")); m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    return m
bad = 0; n = 0
for logn in (False, True):
    CL = load(); CL.LOG_N = logn
    for CH in (None, 17.0):
        for pat in ('ABCA', 'ABCB', 'ABCC', 'ABCD', 'AAAA', 'ABCDA', 'ABCDEA', 'ABCDEFA', 'ABCDEFG', 'ABCADEFD', 'ABACDC', 'ABACA', 'ABCDEFGH'):
            a = CL.run(pat, CH); b = run_traced(CL, pat, CH); n += 1
            same = len(a) == len(b) and all(all((abs(x - y) < 1e-12) if isinstance(x, float) else x == y for x, y in zip(r1, r2[:5])) for r1, r2 in zip(a, b))
            bad += not same
            if pat in ('ABCA', 'ABCD') and CH: print(f"LOG_N {logn} CH {CH} {pat}: load {[round(r[2], 2) for r in b]} cut chance {[round(r[5], 3) for r in b]}")
print(f"{n} runs, {bad} differ from run()")
