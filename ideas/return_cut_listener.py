"""Research vectors, 28 Dec: deep reading's "the return makes the cut" (IDEA_the_return_makes_the_cut.md, deep-reading at
1469f317; admitted as a named change by the maintainer 00:06, point 6), built on the listener that stands (doubt bounded
by log2 N, pipe off; the same loop as lookback_listener without look-back). BUILT before the forecasts on tunes_2.json;
not run on tunes_2.json until deep reading's and formulas' forecasts are both committed.
The rule, as the page words it:
- after each note, the longest stretch of m notes (by class) ending at this note that is also, whole, among the notes
  heard before it began (the store keeps the notes) is followed;
- when the match stops growing (the next note does not extend it, or the tune ends), price "cut both places" against
  "leave it": cut both places is the cheaper by about p*m - 3*log2(N + 1) bits, p the page's bits for an unexplained note
  (log2 K + 1), N the units (figures) held in the likeliest reading. If that is above 0:
  in every reading held, a cut (a figure's end, unless a line's end is there) is put before and after the earlier
  occurrence and before and after the stretch now heard; the readings are priced again (the sequential price) and merged.
No constant: both sides are the page's own prices."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from doubt_bounded_listener import store_of, sign_counts, seq_cost
def longest_match(cls, t):
    """the longest m such that cls[t-m:t] occurs whole in cls[:t-m]; returns (m, j) with j the earlier start (latest)"""
    best = (0, None)
    for m in range(1, t // 2 + 1):
        s = cls[t - m:t]; found = None
        for j in range(t - 2 * m, -1, -1):
            if cls[j:j + m] == s: found = j; break
        if found is None: break
        best = (m, found)
    return best
def listen(notes, C=17.0, rule=True):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    p = math.log2(K) + 1
    held = [()]; most, forced, made = 1, 0, []
    run = (0, None, 0)   # the match being followed: (m notes, earlier start j, ending after note rt)
    def apply(held, rm, rj, rt):
        """cut before and after the earlier occurrence [rj, rj+rm) and the stretch now heard [rt-rm, rt)"""
        idx = [rj - 1, rj + rm - 1, rt - rm - 1, rt - 1]; out = []
        for g in held:
            gg = list(g)
            for i in idx:
                if 0 <= i < len(gg) and gg[i] == 0: gg[i] = 1
            out.append(tuple(gg))
        return list(dict.fromkeys(out))
    def maybe_apply(held, t):
        rm, rj, rt = run
        if rm <= 0: return held
        best = min(held, key=lambda g: seq_cost(cls[:t], sg[:t], g, K))
        nunits = sum(1 for x in best[:rt] if x) + 1
        if p * rm - 3 * math.log2(nunits + 1) > 0:
            made.append((rj + 1, rj + rm, rt - rm + 1, rt)); return apply(held, rm, rj, rt)
        return held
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
        pm, rmax = [], -1e300
        for c, v in groups: rmax = max(rmax, max(w[2] for w in v)); pm.append(rmax)
        k = len(groups)
        while k > 1 and pm[k - 1] + math.log2(k) > C: k -= 1
        groups = groups[:k]; most = max(most, len(groups)); held = [g for c, v in groups for b, g, ob in v]
        if not rule: continue
        m, j = longest_match(cls, t)
        if m > 0 and run[0] > 0 and m == run[0] + 1 and j == run[1]: run = (m, j, t)   # the match grows
        else:
            held = maybe_apply(held, t)          # the followed match stopped growing: price it, cut if cheaper
            run = (m, j, t) if m > 0 else (0, None, 0)
    if rule: held = maybe_apply(held, n)
    fin = min((N.cost(cls, sg, g, K, final=True), g) for g in held)
    b, g = fin
    return dict(lines=[i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], figs=[i for i, x in enumerate(g[:-1]) if x == 1],
                bits=b, most=most, forced=forced, made=made)
