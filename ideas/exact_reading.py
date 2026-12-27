"""An exact search for the nest-joined instrument's cheapest reading (to certify the beam; test songs 09:38).
Branch and bound over whole lines: choose the next line's length and its figure cuts; the bound below any completion
is the joined price of the closed lines plus the sign bits of the gaps decided so far (both only grow as lines are
added: every line's chance and every learned sign's chance is at most 1, and the open part's price is >= 0).
The upper bound starts from the beam's reading. Under the bound of 17 bits, a line is admitted only if at every note
inside it the open figure's unexplained bits (open_bits, exactly as in listen) are <= 17; if no reading is admitted,
the search reports so (listen would then force a cut). The complete reading's price is cost(..., final=True), the
instrument's own. Returns the same (line ends, figure cuts, bits) as listen."""
import io, contextlib, math, sys, time
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from one_listener_units import nest_changes_chance
def exact(notes, bound=17.0, ub=None, limit=600):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    best = [ub if ub is not None else float("inf"), None]; t0 = time.time(); nodes = [0]
    def sign_bits(gaps):
        b = 0.0
        for k in ("long", "silence"):
            cnt = {1: [0, 0], 0: [0, 0]}
            for i, g in enumerate(gaps):
                e = 1 if (g == 2 or i == n - 1) else 0; x = sg[i][k]; a, m = cnt[e]; r = (a + 0.5) / (m + 1)
                b += -math.log2(r if x else 1 - r); cnt[e][0] += x; cnt[e][1] += 1
        return b
    def ok(gaps, a, b):
        if bound is None: return True
        return all(N.open_bits(cls[:t], gaps[:t], K) <= bound for t in range(a + 1, b + 1))
    def rec(gaps, lines):
        nodes[0] += 1
        if time.time() - t0 > limit: raise TimeoutError
        a = len(gaps)
        for ell in range(1, n - a + 1):
            for mask in range(2 ** (ell - 1)):
                seg = [1 if (mask >> j) & 1 else 0 for j in range(ell - 1)] + [2]
                g2 = gaps + seg
                if not ok(g2, a, a + ell): continue
                fl, f, s0 = [], [], a
                for i in range(a, a + ell):
                    if g2[i]: fl.append(tuple(cls[s0:i + 1])); s0 = i + 1
                l2 = lines + [tuple(fl)]
                p = nest_changes_chance(l2, K); lb = (-math.log2(p) if p > 0 else float("inf")) + sign_bits(g2)
                if lb >= best[0] - 1e-12: continue
                if a + ell == n:
                    c = N.cost(cls, sg, tuple(g2), K, final=True)
                    if c < best[0] - 1e-12: best[0], best[1] = c, tuple(g2)
                else: rec(g2, l2)
    rec([], [])
    g = best[1]
    if g is None: return None
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], [i for i, x in enumerate(g[:-1]) if x == 1], best[0], nodes[0]
if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        from the_return_cents_noise import sing, flat
        from closure_from_sound import render
    for m in (True, False):
        for pat in ("ABCA", "AAAA"):
            nts = flat(sing(render(pat, m), 0, 1))
            for bound in (None, 17.0):
                t = time.time()
                try: r = exact(nts, bound)
                except TimeoutError: r = "timeout"
                print(pat, m, bound, r if isinstance(r, str) else ([x + 1 for x in r[0]], [x + 1 for x in r[1]], round(r[2], 4), r[3]), f"{time.time() - t:.0f}s", flush=True)
