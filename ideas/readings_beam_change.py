"""Research vectors, 27 Dec, EXPLORATION before step 3 (not the instrument piece, which will be matched to formulas'
one_state_changes2.py from 08:00): does the page's one-part change mend song 5 in the learned-sign readings? As
readings_beam.py, plus: a new unit of 3 or more notes that equals a unit met before in all but one note may be priced as
that unit with one part changed: log2((N + 1) / count) + 3 + log2(len) + log2(K), if cheaper than new. Signs learned
in each reading, nothing told (n0 = 0). Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import readings_beam as RB, one_listener_cut as M
    from the_return_cents_noise import sing, flat
def unit_price(u, store, n, K):
    if u in store: return math.log2((n + 1) / store[u])
    best = math.log2(n + 1) + len(u) * (math.log2(K) + 1)
    if len(u) >= 3:
        for s, c in store.items():
            if len(s) == len(u) and sum(a != b for a, b in zip(s, u)) == 1:
                best = min(best, math.log2((n + 1) / c) + 3 + math.log2(len(u)) + math.log2(K))
    return best
def price(sym, gaps, K, signs, n0):
    t = len(gaps); store, n, b, a = {}, 0, 0.0, 0
    for i in range(t):
        if gaps[i]:
            u = tuple(sym[a:i + 1]); b += unit_price(u, store, n, K); store[u] = store.get(u, 0) + 1; n += 1; a = i + 1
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
RB.price = price
if __name__ == "__main__":
    for name, s in (("4", RB.song4), ("5", RB.song5), ("1", RB.song1), ("2", RB.song2), ("6", RB.song6)):
        nts = flat(sing(s, 0, 1)); sym, sg, ncl, nk = M.features_open(nts); K = len(set(sym)); A = set(M.cut(nts)[0])
        e, b = RB.beam_readings(sym, sg, K, 0.0, 64)
        print(f"song {name}: with the one-part change {[x + 1 for x in e]} ({len(A & set(e))}/{len(A)}, +{len(set(e) - A)}; {b:.1f} bits); module {sorted(x + 1 for x in A)}")
