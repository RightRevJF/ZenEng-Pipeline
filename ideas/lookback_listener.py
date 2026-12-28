"""Research vectors, for the maintainer's 07:02 ruling on LOOKBACK_without_tank.md (forecasts K1-K4 committed at
f5f4c661, before any count). BUILT ONLY; not run on the 22 cases or any forecast row before the ruling.
The listener that stands (doubt bounded by log2 N, pipe off: tank_listener.listen(pipe=False), which equals
doubt_bounded_listener) with one change: an end is heard at a gap when every reading held has a line end there (the
tune's last gap always); at each end heard, each held reading's cuts (figure or line ends) strictly between the previous
end heard and this one are re-decided, figure against line, all 2^k labellings, priced by the sequential price with the
rest of the reading kept, the cheapest kept. No constant: the stretch is between two ends the listener itself heard."""
import io, contextlib, math, itertools
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from doubt_bounded_listener import store_of, sign_counts, seq_cost
MAXK = 16   # a guard for run time only: a stretch with more cuts than this is not re-decided (reported)
def relabel(cls, sg, K, g, a, b):
    """re-decide the cuts of reading g strictly inside (a, b): figure (1) against line (2)"""
    cuts = [i for i in range(a + 1, b) if g[i]]
    if not cuts or len(cuts) > MAXK: return g, seq_cost(cls, sg, g, K), (len(cuts) > MAXK)
    best = (seq_cost(cls, sg, g, K), g)
    for lab in itertools.product((1, 2), repeat=len(cuts)):
        gg = list(g)
        for i, x in zip(cuts, lab): gg[i] = x
        gg = tuple(gg); c = seq_cost(cls, sg, gg, K)
        if c < best[0] - 1e-12: best = (c, gg)
    return best[1], best[0], False
def listen(notes, C=17.0, end_rule="strict"):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    held = [()]; most, forced, last_end, ends, guarded = 1, 0, -1, [], 0
    for t in range(1, n + 1):
        states = {}
        for g0 in held:
            for x in (0, 1, 2):
                g = g0 + (x,); lines, line, u = N.split(cls[:t], g)
                key = (store_of(lines, K), sign_counts(sg[:t], g), tuple(line), u)
                states.setdefault(key, []).append((seq_cost(cls[:t], sg[:t], g, K), g, N.open_bits(cls[:t], g, K)))
        groups = sorted(((-math.log2(sum(2 ** -(b - min(y[0] for y in v)) for b, g, ob in v)) + min(y[0] for y in v), v) for v in states.values()), key=lambda z: z[0])
        g2 = [(c, [w for w in v if w[2] <= C]) for c, v in groups]; g2 = [z for z in g2 if z[1]]
        if g2: groups = g2
        else:
            forced += 1; v2 = []
            for b, g, ob in groups[0][1]:
                if g[-1] == 0: g = g[:-1] + (1,); b = seq_cost(cls[:t], sg[:t], g, K); ob = N.open_bits(cls[:t], g, K)
                v2.append((b, g, ob))
            groups = [(groups[0][0], v2)]
        pm, run = [], -1e300
        for c, v in groups: run = max(run, max(w[2] for w in v)); pm.append(run)
        k = len(groups)
        while k > 1 and pm[k - 1] + math.log2(k) > C: k -= 1
        groups = groups[:k]; most = max(most, len(groups)); held = [g for c, v in groups for b, g, ob in v]
        # an end heard: every reading held has a line end at this gap (t - 1), or it is the tune's last gap
        e = t - 1
        if end_rule == "strict": heard = all(g[e] == 2 for g in held)
        else:   # the variant, declared before any count (maintainer 22:04): a line end is the likelier label at this gap
            wts = {}
            for c, v in groups:
                for b, g, ob in v: wts[g] = 2 ** -(b - groups[0][0])
            z = sum(wts.values()); heard = sum(w for g, w in wts.items() if g[e] == 2) > 0.5 * z
        if heard or t == n:
            h2 = []
            for g in held:
                if t == n: g = g[:-1] + (2,)
                gg, c, gd = relabel(cls[:t], sg[:t], K, g, last_end, e); guarded += gd; h2.append(gg)
            held = list(dict.fromkeys(h2)); ends.append(e); last_end = e
    fin = min((N.cost(cls, sg, g, K, final=True), g) for g in held)
    b, g = fin
    return dict(lines=[i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], figs=[i for i, x in enumerate(g[:-1]) if x == 1],
                bits=b, most=most, forced=forced, ends_heard=ends, guarded=guarded)
