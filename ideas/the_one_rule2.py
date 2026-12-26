"""Research vectors, 26 Dec (ORDER_one_listener): the one rule of the_one_rule.py with the first of its two needs, a
STATED starting prior on the signs. The listener starts as if it had already heard n0 group ends fall on a long note,
and n0 on a silence (pseudo-counts added to the learned half counts), and it revises them by what it hears. The prior
is the expectation that a long note or a silence ends a group (GTTM's grouping rules; Pearce et al. 2010: rests are
the most reliable cue). n0 is NOT chosen here to make the ends agree: the whole sweep n0 = 0, 1, 2, 4 is reported, so
that what the rule needs can be seen. The second need (units of units) is not yet built. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def weights_prior(sg, cuts, n, n0):
    ends = set(cuts); ne = len(ends) + n0; nn = n - len(ends); w = {}
    for k in ("long", "silence"):
        a = sum(1 for i in range(n) if sg[i][k] and i in ends) + n0; b = sum(1 for i in range(n) if sg[i][k] and i not in ends)
        w[k] = 0.0 if a + b == 0 else math.log2(((a + .5) / (ne + 1)) / ((b + .5) / (nn + 1)))
    return w
def one_rule_prior(notes, n0):
    n = len(notes); w = weights_prior([{}] * 0, [], 0, n0) if n0 else {"long": 0.0, "silence": 0.0}; first = {}
    for t in range(2, n + 1):
        s2, g2, c2, k2 = R.features(notes[:t]); cost, ends, lex = R.best_cut(s2, g2, c2, k2, w)
        for e in ends[:-1]: first.setdefault(e, t)
        w = weights_prior(g2, ends[:-1], t, n0)
    sym, sg, ncl, nk = R.features(notes); cost, ends, lex = R.best_cut(sym, sg, ncl, nk, w)
    return ends, w, sorted(set(list(first) + [n - 1]))
if __name__ == "__main__":
    print("lines found, shared with the_cut_after's ends, and the learned weights at the end (bits), by the prior's strength n0")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = set(cut_after(nts)[0]); row = []
        for n0 in (0, 1, 2, 4):
            e, w, ec = one_rule_prior(nts, n0); O = set(e)
            row.append(f"n0 {n0}: {len(O)} lines ({len(A & O)}/{len(A)} shared, {len(O - A)} extra; long {w['long']:+.1f}, silence {w['silence']:+.1f})")
        print(f"song {name} ({len(A)} lines): " + "; ".join(row))
