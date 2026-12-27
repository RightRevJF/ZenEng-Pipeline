"""Research vectors, 27 Dec: does the posterior over readings find songs 1 and 5's line ends with nothing told about
the signs? The readings of one_listener_readings.py on my songs, kept by a beam (the cheapest B readings after each
note; B = 64, and 256 to see whether the beam matters). Prices are THE_ONE_STATE's section 1: a unit met before
count/(N+1); a new unit 1/(N+1), then each note 1/K and 1/2 for goes on / ends; K = the symbols heard (class x kind,
from one_listener_cut's open-beat features). Two signs, each LEARNED within each reading, one-way, from its own past:
long note and silence, a Beta(1/2, 1/2) prior at ends and inside apart, plus n0 imagined ends on each (n0 = 0:
nothing told). The best reading at the end is compared with one_listener_cut's ends (which used the told prior or the
tie rule). Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def price(sym, gaps, K, signs, n0):
    t = len(gaps); store, n, b, a = {}, 0, 0.0, 0
    for i in range(t):
        if gaps[i] or i == t - 1 and gaps[i]:
            u = tuple(sym[a:i + 1])
            b += math.log2((n + 1) / store[u]) if u in store else math.log2(n + 1) + len(u) * (math.log2(K) + 1)
            store[u] = store.get(u, 0) + 1; n += 1; a = i + 1
    if not gaps[-1]:
        u = tuple(sym[a:t])
        on = sum(c for s, c in store.items() if len(s) > len(u) and s[:len(u)] == u) / (n + 1) + (1 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
        b += -math.log2(on)
    for k in ("long", "silence"):
        cnt = {1: [0, 0], 0: [0, 0]}
        for i in range(t):
            g = gaps[i]; x = signs[i][k]; a1, m = cnt[g]; e = n0 if g == 1 else 0.0
            p = (a1 + 0.5 + e) / (m + 1 + e); b += -math.log2(p if x else 1 - p); cnt[g][0] += x; cnt[g][1] += 1
    return b
def beam_readings(sym, signs, K, n0, B):
    beam = [((), 0.0)]
    for t in range(1, len(sym) + 1):
        cand = [(g + (x,),) for g, _ in beam for x in (0, 1)]
        scored = sorted(((price(sym[:t], g, K, signs[:t], n0), g) for (g,) in cand))
        beam = [(g, b) for b, g in scored[:B]]
    ends = [(b, g) for g, b in beam if g[-1] == 1]
    b, g = min(ends)
    return [i for i, x in enumerate(g) if x], b
if __name__ == "__main__":
    print("best reading's ends (1-based), shared with one_listener_cut's; signs learned in each reading")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); sym, sg, ncl, nk = M.features_open(nts); K = len(set(sym)); A = set(M.cut(nts)[0]); row = []
        for n0, B in ((0.0, 64), (1.0, 64), (0.0, 256)):
            e, b = beam_readings(sym, sg, K, n0, B)
            row.append(f"n0 {n0:g}, B {B}: {[x + 1 for x in e]} ({len(A & set(e))}/{len(A)}, +{len(set(e) - A)}; {b:.1f} bits)")
        print(f"song {name} (module: {sorted(x + 1 for x in A)}):\n    " + "\n    ".join(row))
