"""The sixth certified marked pattern (A B C D E A, marked, 24 notes) for undo_count.py, finished apart because the
unbounded search ran long: the same split, with each exact search's upper bound started at a price known to be reachable
(the plain one at the certified 88.6681 bits; the constrained one at the small listener's own price, whose reading crosses
none of its own stretches). The answer is still exact (the bound only prunes readings dearer than one known)."""
import io, contextlib, os
os.environ["EXACT_EXE"] = "exact_nest"
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import exact_c
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
from undo_count import spans
nts = flat(sing(render("ABCDEA", True), 0, 1)); S = T.listen(nts, pipe=False); L = spans(S["lines"], S["figs"], len(nts))
X = exact_c.exact(nts, 17.0, ub=88.6681562); Y = exact_c.exact(nts, 17.0, ub=S["bits"], nocross=L)
g, a, u = S["bits"] - X[2], S["bits"] - Y[2], Y[2] - X[2]
print(f"  ABCDEA marked: gap {g:.2f} = ADD {a:.2f} + UNDO {u:.2f}")
