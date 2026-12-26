"""Research vectors, 26 Dec (the maintainer's point of 15:04): can the sign be FOUND rather than told, by the limit?
Nothing is told about long notes or silences (n0 = 0). One limit: a NEW unit whose notes cost more than C_hold bits
cannot be held open, so it must be cut (C_hold = 17 bits, test songs' own rough figure of 26 Dec: four chunks at about
4.25 bits; not chosen here). Where a forced cut goes, when cuts cost the same, is broken by the next-note entropy of
entropy_check (a model that never sees a cut): the cut goes where the next note is least foretold, by a tie-break of
1e-3 bits per bit of entropy, too small to outweigh any real price. The signs are then learned from the cuts, as in
the_one_rule. Figure-level units as in the_one_rule3. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    from the_one_rule2 import weights_prior
    from entropy_check import entropies
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
K = 3; C_HOLD = 17.0; EPS = 1e-3
def best_cut6(sym, sg, ncl, nk, w, H):
    n = len(sym); bpn = math.log2(max(ncl, 2)) + math.log2(max(nk, 2))
    best = [(0.0, [], {}, {})] + [None] * n
    for i in range(1, n + 1):
        for s in range(0, i):
            if best[s] is None: continue
            c0, e0, lex, fig = best[s]; unit = tuple(sym[s:i]); N = sum(lex.values()); F = sum(fig.values())
            if unit in lex: cost = math.log2((N + 1) / lex[unit])
            else:
                lit = len(unit) * bpn; cost = math.log2(N + 1) + lit
                if len(unit) >= K and unit[:K] in fig: lit = (len(unit) - K) * bpn; cost = min(cost, math.log2(N + 1) + math.log2((F + 1) / fig[unit[:K]]) + lit)
                if lit > C_HOLD and len(unit) > 1: continue          # too much new to hold open: must be cut
            ev = sum(w[k] for k, v in sg[i - 1].items() if v) if i < n else 0.0
            tb = EPS * H[i - 1] if i - 1 < len(H) else 0.0
            tot = c0 + cost - ev - tb
            if best[i] is None or tot < best[i][0] - 1e-12:
                l2 = dict(lex); l2[unit] = l2.get(unit, 0) + 1; f2 = dict(fig)
                if len(unit) >= K: f2[unit[:K]] = f2.get(unit[:K], 0) + 1
                best[i] = (tot, e0 + [i - 1], l2, f2)
    return best[n]
def one_rule6(notes, limit=True):
    global C_HOLD
    keep = C_HOLD
    if not limit: C_HOLD = float("inf")
    try:
        n = len(notes); w = {"long": 0.0, "silence": 0.0}
        for t in range(2, n + 1):
            s2, g2, c2, k2 = R.features(notes[:t]); H = entropies(s2); out = best_cut6(s2, g2, c2, k2, w, H)
            w = weights_prior(g2, out[1][:-1], t, 0)
        sym, sg, ncl, nk = R.features(notes); out = best_cut6(sym, sg, ncl, nk, w, entropies(sym))
    finally:
        C_HOLD = keep
    return out[1], w
if __name__ == "__main__":
    print("nothing told (n0 = 0): without the limit / with the limit C_hold = 17 bits; ends shared with the_cut_after; learned weights")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = set(cut_after(nts)[0]); e0, w0 = one_rule6(nts, False); e1, w1 = one_rule6(nts, True)
        f = lambda e, w: f"{len(A & set(e))}/{len(A)} shared, {len(set(e) - A)} extra; long {w['long']:+.1f}, silence {w['silence']:+.1f}"
        print(f"song {name}: no limit {f(e0, w0)} | limit {[x + 1 for x in e1]} {f(e1, w1)}")
