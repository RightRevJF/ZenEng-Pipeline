"""Research vectors, 26 Dec: both alphabets held FOR EACH FIGURE (formulas' "held for each unit", third draft), on my
songs. A new line whose opening figure matches a known opening's shape in steps OR in cents intervals is priced as a
pointer, plus its place, plus one bit for which alphabet it was read in. An exact return pays no place and no alphabet
bit. Otherwise as the_one_rule4 (told sign prior n0 = 1). Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    import the_one_rule4 as R4
    from the_one_rule5 import cents_shape_factory
    from the_one_rule2 import weights_prior
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
K = 3
def best_cut7(sym, sg, ncl, nk, w, cshape):
    n = len(sym); bpn = math.log2(max(ncl, 2)) + math.log2(max(nk, 2)); place = math.log2(max(ncl, 2))
    sshape = R4.shape; best = [(0.0, [], {}, {}, {}, {})] + [None] * n
    for i in range(1, n + 1):
        for s in range(0, i):
            if best[s] is None: continue
            c0, e0, lex, fig, ss, cs = best[s]; unit = tuple(sym[s:i]); N = sum(lex.values()); F = sum(fig.values())
            if unit in lex: cost = math.log2((N + 1) / lex[unit])
            else:
                cost = math.log2(N + 1) + len(unit) * bpn
                if len(unit) >= K:
                    op = unit[:K]; rest = (len(unit) - K) * bpn
                    if op in fig: cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / fig[op]) + rest)
                    else:
                        for table, key in ((ss, sshape(op)), (cs, cshape(op))):
                            if key in table: cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / table[key]) + place + 1.0 + rest)
            ev = sum(w[k] for k, v in sg[i - 1].items() if v) if i < n else 0.0
            tot = c0 + cost - ev
            if best[i] is None or tot < best[i][0] - 1e-12:
                l2 = dict(lex); l2[unit] = l2.get(unit, 0) + 1; f2, s2, c2 = dict(fig), dict(ss), dict(cs)
                if len(unit) >= K:
                    o = unit[:K]; f2[o] = f2.get(o, 0) + 1; s2[sshape(o)] = s2.get(sshape(o), 0) + 1; c2[cshape(o)] = c2.get(cshape(o), 0) + 1
                best[i] = (tot, e0 + [i - 1], l2, f2, s2, c2)
    return best[n]
def one_rule7(notes, n0=1):
    n = len(notes); w = weights_prior([], [], 0, n0)
    for t in range(2, n + 1):
        s2, g2, c2, k2 = R.features(notes[:t]); out = best_cut7(s2, g2, c2, k2, w, cents_shape_factory(notes[:t])); w = weights_prior(g2, out[1][:-1], t, n0)
    sym, sg, ncl, nk = R.features(notes); out = best_cut7(sym, sg, ncl, nk, w, cents_shape_factory(notes)); return out[1], out[0]
if __name__ == "__main__":
    print("both alphabets held for each figure: ends, shared with the_cut_after, bits")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = set(cut_after(nts)[0]); e, c = one_rule7(nts)
        print(f"song {name}: {[x + 1 for x in e]} ({len(A & set(e))}/{len(A)} shared, {len(set(e) - A)} extra; {c:.1f} bits)")
