"""Research vectors, 27 Dec: the predictive merge of MERGE_RULE_research_vectors.md (written before any count), as a
rival to doubt_bounded_listener's "least probable first", for the count M1 to M3 assigned by the maintainer at 16:07 to
be made AFTER tonight's reading. Built only; not run on the 22 certified cases or any forecast row before then.
The same listener (sequential price, learned signs, log2 N + max Open <= 17, the ruled Open bound first), except what is
given up: while over, the two merged states whose forecasts of the next note (class and label together, from the
sequential price; signs aside) are closest by Jensen-Shannon divergence are merged: the less likely one's chance is
added to the likelier one's representative reading, and it is gone. No threshold: the bound sets how many, nearness
only which; horizon one note."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from doubt_bounded_listener import store_of, sign_counts, seq_cost
    from nest_sequential import seq_chance
def forecast(cls, g, K):
    base = seq_chance(cls, g, K); v = [seq_chance(cls + [c], g + (x,), K) / base for c in range(K) for x in (0, 1, 2)]
    z = sum(v); return [p / z for p in v]
def js(p, q):
    def kl(a, b): return sum(x * math.log2(x / y) for x, y in zip(a, b) if x > 0)
    m = [(x + y) / 2 for x, y in zip(p, q)]; return 0.5 * kl(p, m) + 0.5 * kl(q, m)
def listen(notes, C=17.0):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    held = [((), 0.0)]; most, forced, merges = 1, 0, 0
    for t in range(1, n + 1):
        states = {}
        for g0, _ in held:
            for x in (0, 1, 2):
                g = g0 + (x,); lines, line, u = N.split(cls[:t], g)
                key = (store_of(lines, K), sign_counts(sg[:t], g), tuple(line), u)
                states.setdefault(key, []).append([seq_cost(cls[:t], sg[:t], g, K), g, N.open_bits(cls[:t], g, K)])
        # carry merged-in mass: a held reading's cost may be below its own price (mass added by a merge); the extension
        # keeps that excess: cost(g + x) = own price(g + x) - (own price(g) - held cost(g))
        excess = {g0: seq_cost(cls[:t - 1], sg[:t - 1], g0, K) - b0 for g0, b0 in held} if t > 1 else {(): 0.0}
        for v in states.values():
            for w in v: w[0] -= excess.get(w[1][:-1], 0.0)
        groups = [[-math.log2(sum(2 ** -(w[0] - min(y[0] for y in v)) for w in v)) + min(y[0] for y in v), v] for v in states.values()]
        groups.sort(key=lambda z: z[0])
        g2 = [[c, [w for w in v if w[2] <= C]] for c, v in groups]; g2 = [z for z in g2 if z[1]]
        if g2: groups = g2
        else:
            forced += 1; v2 = []
            for b, g, ob in groups[0][1]:
                if g[-1] == 0: g = g[:-1] + (1,); b = seq_cost(cls[:t], sg[:t], g, K) - excess.get(g[:-1], 0.0); ob = N.open_bits(cls[:t], g, K)
                v2.append([b, g, ob])
            groups = [[groups[0][0], v2]]
        def load(gs): return max(w[2] for c, v in gs for w in v) + math.log2(len(gs))
        if len(groups) > 1 and load(groups) > C:
            fc = [forecast(cls[:t], min(v, key=lambda w: w[0])[1], K) for c, v in groups]
            while len(groups) > 1 and load(groups) > C:
                bi, bj, bd = 0, 1, float("inf")
                for i in range(len(groups)):
                    for j in range(i + 1, len(groups)):
                        d = js(fc[i], fc[j])
                        if d < bd: bi, bj, bd = i, j, d
                keep, gone = (bi, bj) if groups[bi][0] <= groups[bj][0] else (bj, bi)
                rep = min(groups[keep][1], key=lambda w: w[0])
                rep[0] = -math.log2(2 ** -rep[0] + 2 ** -groups[gone][0])
                groups[keep][0] = -math.log2(2 ** -groups[keep][0] + 2 ** -groups[gone][0])
                del groups[gone]; del fc[gone]; merges += 1
        most = max(most, len(groups)); held = [(w[1], w[0]) for c, v in groups for w in v]
    fin = min((N.cost(cls, sg, g, K, final=True), g) for g, b in held)
    b, g = fin
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [len(g) - 1], [i for i, x in enumerate(g[:-1]) if x == 1], b, most, forced, merges
