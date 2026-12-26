"""Research vectors, 26 Dec (ORDER_one_listener; THE_ONE_STATE question 1): units of units down to the figure. The one
rule of the_one_rule2 (sign prior n0 = 1, told: long notes and silences are what ends look like), with one change in
the price of a NEW line. If its opening figure (its first K = 3 notes, as (class, kind)) is the opening of a line
already on the path, the line is priced as a pointer to that figure, log2((F + 1) / count), with F the figures so
far, plus its remaining notes at the note price, instead of every note at the note price. So a cut just before a
returning figure is cheap, and the return needs no sign of its own (counted once, in the cost). Every other price is
as before. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    from the_one_rule2 import weights_prior
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
K = 3
def best_cut3(sym, sg, ncl, nk, w, figures=True):
    n = len(sym); bpn = math.log2(max(ncl, 2)) + math.log2(max(nk, 2))
    best = [(0.0, [], {}, {})] + [None] * n
    for i in range(1, n + 1):
        for s in range(0, i):
            if best[s] is None: continue
            c0, e0, lex, fig = best[s]; unit = tuple(sym[s:i]); N = sum(lex.values()); F = sum(fig.values())
            if unit in lex: cost = math.log2((N + 1) / lex[unit])
            else:
                cost = math.log2(N + 1) + len(unit) * bpn
                op = unit[:K]
                if figures and len(unit) >= K and op in fig:
                    cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / fig[op]) + (len(unit) - K) * bpn)
            ev = sum(w[k] for k, v in sg[i - 1].items() if v) if i < n else 0.0
            tot = c0 + cost - ev
            if best[i] is None or tot < best[i][0] - 1e-12:
                l2 = dict(lex); l2[unit] = l2.get(unit, 0) + 1; f2 = dict(fig)
                if len(unit) >= K: f2[unit[:K]] = f2.get(unit[:K], 0) + 1
                best[i] = (tot, e0 + [i - 1], l2, f2)
    return best[n]
def one_rule3(notes, n0=1, figures=True):
    n = len(notes); w = {"long": 0.0, "silence": 0.0}
    if n0: w = weights_prior([], [], 0, n0)
    for t in range(2, n + 1):
        s2, g2, c2, k2 = R.features(notes[:t]); cost, ends, lex, fig = best_cut3(s2, g2, c2, k2, w, figures)
        w = weights_prior(g2, ends[:-1], t, n0)
    sym, sg, ncl, nk = R.features(notes); cost, ends, lex, fig = best_cut3(sym, sg, ncl, nk, w, figures)
    return ends, w, cost
if __name__ == "__main__":
    print("ends (1-based): the_cut_after / one rule with sign prior (no figures) / with figure-level units too")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = cut_after(nts)[0]; e2, _, c2 = one_rule3(nts, 1, False); e3, w, c3 = one_rule3(nts, 1, True)
        sh = lambda e: f"{len(set(A) & set(e))}/{len(A)} shared, {len(set(e) - set(A))} extra"
        print(f"song {name}: after {[x + 1 for x in A]}\n   prior only {[x + 1 for x in e2]} ({sh(e2)}; {c2:.1f} bits)\n   + figures  {[x + 1 for x in e3]} ({sh(e3)}; {c3:.1f} bits; long {w['long']:+.1f}, silence {w['silence']:+.1f})")
