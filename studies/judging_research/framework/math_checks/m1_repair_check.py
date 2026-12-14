"""Judging research, 14 Dec 2026: check of M1's repaired massing clause (research-vectors a58618f3).
No song is read. Uses research vectors' own code: argv[1] = folder holding m1_spacing_optimum.py and
m1_where_massing_costs.py from origin/research-vectors (the latter's import path pointed at that folder)."""
import importlib.util, itertools, math, sys, warnings
warnings.filterwarnings("ignore")
def load(name):
    s = importlib.util.spec_from_file_location(name, f"{sys.argv[1]}/{name}.py")
    mod = importlib.util.module_from_spec(s); s.loader.exec_module(mod); return mod
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    w = load("m1_where_massing_costs")        # prints its own table on import; silenced
m = w.m

def row(n, P):
    mb = w.best_with(n, P)
    ms = [w.best_with(n, P, k) for k in range(n - 1)]
    strength = [math.exp(x - mb) - 1 for x in ms]
    pb = m.recall(mb, P)
    p = [m.recall(x, P) / pb - 1 for x in ms]
    return pb, strength, p

print("A. the repair's table, in the page's unit (strength, e^m) and in the law's unit (RETAIN7 = p)")
for name, P in m.SETS.items():
    for n in (4, 6, 8):
        pb, st, p = row(n, P)
        print(f"  {name:8s} n {n} (p at optimum {pb:.3f}): strength " + " ".join(f"{x*100:+.1f}" for x in st)
              + "  |  RETAIN7 " + " ".join(f"{x*100:+.1f}" for x in p))

print("B. corners of the page's sweep (a 0.10/0.25, c 0.1/0.5, h 0.01/0.1; s, tau of the first set), n 4 and 8")
worst_single, mono_fail, last_cost, first_largest = 0, 0, [], 0
cells = 0
for a, c, h, n in itertools.product((0.10, 0.25), (0.1, 0.5), (0.01, 0.1), (4, 8)):
    P = dict(a=a, c=c, h=h, s=0.252, tau=-0.669)
    pb, st, p = row(n, P)
    cells += 1
    worst_single = min(worst_single, min(st))
    first_largest += min(st) == st[0]
    last_cost.append((st[-1], p[-1], a, c, h, n))
    mono_fail += any(st[i] < st[i - 1] - 0.001 for i in range(1, len(st)))
    print(f"  a {a} c {c} h {h} n {n}: strength first {st[0]*100:+.1f} last {st[-1]*100:+.1f} | RETAIN7 first {p[0]*100:+.1f} last {p[-1]*100:+.1f}")
print(f"  {cells} cells: the first pair costs most in {first_largest}; cost rises toward the start (no later pair "
      f"costing more than an earlier by over 0.1 point) fails in {mono_fail}; the largest single-pair cost "
      f"in strength {worst_single*100:+.1f}%; the last pair's cost in strength ranges "
      f"{min(x[0] for x in last_cost)*100:+.1f}% to {max(x[0] for x in last_cost)*100:+.1f}%")
