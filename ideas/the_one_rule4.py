"""Research vectors, 26 Dec (ORDER_one_listener): the one rule of the_one_rule3 (told sign prior n0 = 1; figure-level
units) with formulas' moved figure. A new line whose opening figure has the same INTERVALS (in classes heard, as
snapped) and length kinds as a known opening, but starts elsewhere, is priced as a pointer to that figure plus its
place, log2((F + 1) / count) + log2(classes heard), plus its other notes. An exact return is priced as before, with
no place to pay. Every other price as before. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    from the_one_rule2 import weights_prior
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
K = 3
shape = lambda f: (tuple(b[0] - a[0] for a, b in zip(f, f[1:])), tuple(x[1] for x in f))
def best_cut4(sym, sg, ncl, nk, w):
    n = len(sym); bpn = math.log2(max(ncl, 2)) + math.log2(max(nk, 2)); place = math.log2(max(ncl, 2))
    best = [(0.0, [], {}, {}, {})] + [None] * n
    for i in range(1, n + 1):
        for s in range(0, i):
            if best[s] is None: continue
            c0, e0, lex, fig, shp = best[s]; unit = tuple(sym[s:i]); N = sum(lex.values()); F = sum(fig.values())
            if unit in lex: cost = math.log2((N + 1) / lex[unit])
            else:
                cost = math.log2(N + 1) + len(unit) * bpn
                if len(unit) >= K:
                    op = unit[:K]; rest = (len(unit) - K) * bpn
                    if op in fig: cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / fig[op]) + rest)
                    elif shape(op) in shp: cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / shp[shape(op)]) + place + rest)
            ev = sum(w[k] for k, v in sg[i - 1].items() if v) if i < n else 0.0
            tot = c0 + cost - ev
            if best[i] is None or tot < best[i][0] - 1e-12:
                l2 = dict(lex); l2[unit] = l2.get(unit, 0) + 1; f2 = dict(fig); s2 = dict(shp)
                if len(unit) >= K: f2[unit[:K]] = f2.get(unit[:K], 0) + 1; s2[shape(unit[:K])] = s2.get(shape(unit[:K]), 0) + 1
                best[i] = (tot, e0 + [i - 1], l2, f2, s2)
    return best[n]
def one_rule4(notes, n0=1):
    n = len(notes); w = weights_prior([], [], 0, n0)
    for t in range(2, n + 1):
        s2, g2, c2, k2 = R.features(notes[:t]); out = best_cut4(s2, g2, c2, k2, w); w = weights_prior(g2, out[1][:-1], t, n0)
    sym, sg, ncl, nk = R.features(notes); out = best_cut4(sym, sg, ncl, nk, w); return out[1], w, out[0]
if __name__ == "__main__":
    print("ends (1-based): the_cut_after / the one rule with figures and the moved figure")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = cut_after(nts)[0]; e, w, c = one_rule4(nts)
        print(f"song {name}: after {[x + 1 for x in A]}; moved {[x + 1 for x in e]} ({len(set(A) & set(e))}/{len(A)} shared, {len(set(e) - set(A))} extra; {c:.1f} bits; long {w['long']:+.1f}, silence {w['silence']:+.1f})")
