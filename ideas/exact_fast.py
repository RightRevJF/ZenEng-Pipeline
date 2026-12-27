"""The exact search of exact_reading.py made incremental: each node prices one line (nest_step) and its gaps' signs
(the learned-sign counts carried along), instead of re-pricing the whole reading. Same lower bound, same answer.
Self-check: nest_step's product equals nest_changes_chance on random readings; and the answers equal exact_reading's
certified ones."""
import io, contextlib, math, sys, time, random
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    import one_listener_units as U
    from one_listener_units import nest_changes_chance, nest_step, NEST_START
import functools
_g = U.given
U.given = functools.lru_cache(maxsize=None)(lambda u, s, K, alphabet='each', changes=True: _g(u, s, K, alphabet, changes))
def exact(notes, bound=17.0, limit=3000, ub=None):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    best = [ub + 1e-9 if ub is not None else float("inf"), None]; t0 = time.time(); nodes = [0]
    def sign_add(cnts, i, e):
        b = 0.0; out = {}
        for k in ("long", "silence"):
            c = {0: list(cnts[k][0]), 1: list(cnts[k][1])}; x = sg[i][k]; a, m = c[e]; r = (a + 0.5) / (m + 1)
            b += -math.log2(r if x else 1 - r); c[e][0] += x; c[e][1] += 1; out[k] = c
        return out, b
    LB1 = math.log2(K) + 1
    def rec(gaps, state, bits, cnts, figset):
        nodes[0] += 1
        if time.time() - t0 > limit: raise TimeoutError
        a = len(gaps)
        for ell in range(1, n - a + 1):
            # signs for this line's gaps do not depend on its figure cuts: price them once per length
            c2, sb = cnts, 0.0
            for i in range(a, a + ell):
                c2, b = sign_add(c2, i, 1 if (i == a + ell - 1) else 0); sb += b
            if bits + sb >= best[0] - 1e-12: continue
            for mask in range(2 ** (ell - 1)):
                seg = [1 if (mask >> j) & 1 else 0 for j in range(ell - 1)] + [2]; g2 = gaps + seg
                if bound is not None:
                    # open_bits, as in the instrument: at note t the open figure is the notes since the last cut; it is
                    # unexplained unless some figure already closed in this reading begins with it.
                    fs, s0, good = set(figset), a, True
                    for t in range(a + 1, a + ell + 1):
                        if g2[t - 1]:
                            fs.add(tuple(cls[s0:t])); s0 = t; continue
                        u = tuple(cls[s0:t])
                        if not any(len(f) >= len(u) and f[:len(u)] == u for f in fs) and len(u) * LB1 > bound: good = False; break
                    if not good: continue
                fl, s0 = [], a
                for i in range(a, a + ell):
                    if g2[i]: fl.append(tuple(cls[s0:i + 1])); s0 = i + 1
                st2, pl = nest_step(state, tuple(fl), K)
                if pl <= 0: continue
                b2 = bits + sb - math.log2(pl)
                if b2 >= best[0] - 1e-12: continue
                if a + ell == n:
                    c = N.cost(cls, sg, tuple(g2), K, final=True)
                    if c < best[0] - 1e-12: best[0], best[1] = c, tuple(g2)
                else: rec(g2, st2, b2, c2, figset | set(fl))
    z = {0: [0, 0], 1: [0, 0]}
    rec([], NEST_START, 0.0, {"long": z, "silence": {0: [0, 0], 1: [0, 0]}}, frozenset())
    g = best[1]
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], [i for i, x in enumerate(g[:-1]) if x == 1], best[0], nodes[0]
if __name__ == "__main__":
    random.seed(1); worst = 0.0
    for _ in range(300):
        K = random.randint(2, 6); lines = [tuple(tuple(random.randrange(K) for _ in range(random.randint(1, 3))) for _ in range(random.randint(1, 3))) for _ in range(random.randint(1, 5))]
        if random.random() < 0.5 and len(lines) > 1: lines[-1] = lines[0]
        st, p = NEST_START, 1.0
        for ln in lines: st, q = nest_step(st, ln, K); p *= q
        worst = max(worst, abs(math.log2(p) - math.log2(nest_changes_chance(lines, K))))
    print(f"nest_step product against nest_changes_chance, 300 random readings: worst {worst:.1e} bits", flush=True)
    with contextlib.redirect_stdout(io.StringIO()):
        from the_return_cents_noise import sing, flat
        from closure_from_sound import render
    for pat, m in (("ABCA", True), ("ABCA", False), ("ABCD", False)):
        t = time.time(); r = exact(flat(sing(render(pat, m), 0, 1)), 17.0)
        print(pat, "marked" if m else "unmarked", [x + 1 for x in r[0]], [x + 1 for x in r[1]], f"{r[2]:.4f}", r[3], f"{time.time()-t:.0f}s", flush=True)
