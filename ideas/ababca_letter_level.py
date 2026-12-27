"""Maintainer 12:03, ruling 6: A B A C A at the letter level (formulas' one_state_closure_load.run: one level, every
reading held, the bound as ruled), with the controls that ask whether an early return of A uses up its privilege:
the last A of A B A C A returns after one new line (C), as the A of A B A does; and A B A C D A against A B C D A."""
import sys, importlib.util, io, contextlib
sys.path.insert(0, "/tmp/fref")
spec = importlib.util.spec_from_file_location("CL", "/tmp/fref/one_state_closure_load.py"); CL = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(CL)
for pat in ("ABA", "ABACA", "ABCA", "ABCDA", "ABACDA", "ABCBA", "AACA"):
    for CH in (None, 17.0):
        L = [x[2] for x in CL.run(pat, CH)]
        print(f"{pat:7s} bound {str(CH):5s}: load {' '.join(f'{x:.2f}' for x in L)}; falls {' '.join(f'{L[i-1]-L[i]:+.2f}' for i in range(1, len(L)))}")
