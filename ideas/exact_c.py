"""Python side of c/exact_nest.c: features from sound as the instrument takes them, the exact search in C, and the
answer re-priced by the instrument's own cost(final=True) in Python (must agree to 1e-9)."""
import io, contextlib, subprocess, os
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
EXE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "c", os.environ.get("EXACT_EXE", "exact_nest2"))
def exact(notes, bound=17.0, ub=None, timeout=3000, nocross=None):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    inp = f"{n} {K} {-1 if bound is None else bound} {ub if ub else -1}\n" + " ".join(map(str, cls)) + "\n" + " ".join(f"{int(bool(sg[i]['long']))} {int(bool(sg[i]['silence']))}" for i in range(n)) + "\n" + (f"{len(nocross)} " + " ".join(f"{a} {b}" for a, b in nocross) + "\n" if nocross else "0\n")
    out = subprocess.run([EXE], input=inp, capture_output=True, text=True, timeout=timeout).stdout.split("\n")
    bits = float(out[0]); g = tuple(int(x) for x in out[1].split()); nodes = int(out[2])
    py = N.cost(cls, sg, g, K, final=True)
    assert abs(py - bits) < 1e-9, (py, bits)
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], [i for i, x in enumerate(g[:-1]) if x == 1], bits, nodes
