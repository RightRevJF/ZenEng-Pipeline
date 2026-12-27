"""(Since 12:4x ET: the chances of the readings held are the DRAFT sequential price, nest_sequential.seq_chance, with
the learned signs; the old prefix price was improper, prefix_properness.txt.)
Research vectors, 27 Dec: the page with doubt bounded (test songs' replacement of 11:31, d406e4d5, and mine of
DOUBT_BOUNDED_research_vectors.md, which agree on log2 N; test songs' giving-up rule, the least probable first, is
used, and the oldest-first rule of my file is given as a switch). Built on the nest-joined instrument's own price:
each reading held is a labelling of the gaps so far, priced by one_listener_instrument_nest.cost (closed lines at the
joined price, the open line as it would be priced new, the learned signs). Its chance is 2^-cost, renormalised over
the readings held. Readings with the same future (same figure store, line store, sign counts, open line and open
figure: the store is rebuilt with nest_step) are merged and counted once in N; their chances add.
At each note: every reading held goes on three ways; the ruled Open bound gives up any reading whose Open is over
17 (a forced cut, counted, if none would be left); then, while max Open + log2 N > 17, the least probable merged
state is given up (if one is left and its Open alone is over 17, the ruled Open bound acts: a forced cut, counted).
At the end the likeliest held reading is the one of least final cost (cost(final=True)).
Nothing here is a search setting: N is the listener's own."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from one_listener_units import nest_step, NEST_START
    from nest_sequential import seq_chance
PRICE = "sequential"   # or "prefix": the instrument's old prefix price (improper, kept to show the difference)
def seq_cost(cls, sg, g, K):
    p = seq_chance(cls, g, K); b = -math.log2(p) if p > 0 else float("inf")
    for k in ("long", "silence"):
        cnt = {1: [0, 0], 0: [0, 0]}
        for i, x in enumerate(g):
            e = 1 if x == 2 else 0; v = sg[i][k]; a, m = cnt[e]; r = (a + 0.5) / (m + 1); b += -math.log2(r if v else 1 - r); cnt[e][0] += v; cnt[e][1] += 1
    return b
_st = {}
def store_of(lines, K):
    key = (tuple(lines), K)
    if key not in _st:
        st = NEST_START
        for ln in lines: st = nest_step(st, ln, K)[0]
        f, F, l, L = st; _st[key] = (frozenset(f.items()), frozenset(l.items()))
    return _st[key]
def sign_counts(sg, gaps):
    out = []
    for k in ("long", "silence"):
        c = {1: [0, 0], 0: [0, 0]}
        for i, g in enumerate(gaps):
            e = 1 if g == 2 else 0; c[e][0] += sg[i][k]; c[e][1] += 1
        out.append((tuple(c[0]), tuple(c[1])))
    return tuple(out)
def listen(notes, C=17.0, rule="least"):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); n = len(cls)
    held = [()]; most, forced, lost_at = 1, 0, {}
    for t in range(1, n + 1):
        cand = [g + (x,) for g in held for x in (0, 1, 2)]
        states = {}
        for g in cand:
            lines, line, u = N.split(cls[:t], g)
            key = (store_of(lines, K), sign_counts(sg[:t], g), tuple(line), u)
            b = (seq_cost(cls[:t], sg[:t], g, K) if PRICE == "sequential" else N.cost(cls[:t], sg[:t], g, K)); ob = N.open_bits(cls[:t], g, K)
            states.setdefault(key, []).append((b, g, ob))
        groups = [(-math.log2(sum(2 ** -(b - min(x[0] for x in v)) for b, g, ob in v)) + min(x[0] for x in v), v) for v in states.values()]
        groups.sort(key=lambda z: z[0])
        # the Open bound as ruled acts first: a reading over 17 is given up, unless none would be left
        g2 = [(c, [w for w in v if w[2] <= C]) for c, v in groups]; g2 = [z for z in g2 if z[1]]
        if g2: groups = g2
        else:   # every reading's Open is over 17: keep one state and cut its open notes off as a figure (forced)
            forced += 1; v2 = []
            for b, g, ob in groups[0][1]:
                if g[-1] == 0:
                    g = g[:-1] + (1,); b = (seq_cost(cls[:t], sg[:t], g, K) if PRICE == "sequential" else N.cost(cls[:t], sg[:t], g, K)); ob = N.open_bits(cls[:t], g, K)
                v2.append((b, g, ob))
            groups = [(groups[0][0], v2)]
        def load(gs): return max(ob for c, v in gs for b, g, ob in v) + math.log2(len(gs))
        while len(groups) > 1 and load(groups) > C:
            if rule == "least": groups.pop()
            else:  # the oldest doubt first: settle the oldest gap on which the held readings differ, at its likelier value
                gl = [g for c, v in groups for b, g, ob in v]
                i = next(i for i in range(t) if len(set(g[i] for g in gl)) > 1)
                mass = {}
                for c, v in groups:
                    for b, g, ob in v: mass[g[i]] = mass.get(g[i], 0) + 2 ** -(b - groups[0][0])
                keep = max(mass, key=lambda x: mass[x])
                groups = [(c, [w for w in v if w[1][i] == keep]) for c, v in groups]; groups = [z for z in groups if z[1]]
        most = max(most, len(groups)); held = [g for c, v in groups for b, g, ob in v]
    fin = min((N.cost(cls, sg, g, K, final=True), g) for g in held)
    b, g = fin
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [len(g) - 1], [i for i, x in enumerate(g[:-1]) if x == 1], b, most, forced
