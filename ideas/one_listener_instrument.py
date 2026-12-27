"""Research vectors, 27 Dec, step 3 row 1: the one listener from SOUND, at one level of units (the nest joins when
formulas confirms the joined price). Sound only: onsets, lengths and cents.
- the notes are heard as (class, kind): the tracked beat with its level carried open, running-mean classes
  (one_listener_cut.features_open); K = the classes heard, the unit price of one_listener_units (both alphabets held for
  each unit, the changes) on the class sequence, a note's length kind entering as a sign;
- each reading is a set of cuts; its cost is -log2 of: units_chance(complete units), times the open unit's chance of
  going on (a stored unit beginning this way, or a new one), times its two signs (long note, silence), LEARNED within
  the reading (Beta(1/2, 1/2), nothing told);
- THE BOUND (as ruled 07:03 and worded by test songs 08:34): max over the readings held of Open <= C_hold = 17 bits,
  Pending outside it. Open = the open unit's notes at log2 K + 1 bits each, unless a stored unit begins this way. A
  reading whose own Open is over 17 is given up, least probable first; if none would be left, the cheapest is kept
  with a forced cut (recorded). Off for decimal checks (bound=None).
- a beam of B readings (64) after each note.
Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from one_listener_units import units_chance
def parts(sym, gaps):
    units, a = [], 0
    for i in range(len(gaps) - 1):
        if gaps[i]: units.append(tuple(sym[a:i + 1])); a = i + 1
    return units, tuple(sym[a:len(gaps)])
def reading_cost(cls, sg, gaps, K):
    units, u = parts(cls, gaps)
    if gaps[-1]: units = units + [u]; u = ()
    p = units_chance(units, K) if units else 1.0
    if u:
        store = {}
        for x in units: store[x] = store.get(x, 0) + 1
        n = len(units)
        p *= sum(c for s, c in store.items() if len(s) > len(u) and s[:len(u)] == u) / (n + 1) + K ** -len(u) * 0.5 ** len(u) / (n + 1)
    b = -math.log2(p) if p > 0 else float("inf")
    for k in ("long", "silence"):
        cnt = {1: [0, 0], 0: [0, 0]}
        for i, g in enumerate(gaps):
            x = sg[i][k]; a, m = cnt[g]; q = (a + 0.5) / (m + 1); b += -math.log2(q if x else 1 - q); cnt[g][0] += x; cnt[g][1] += 1
    return b
def open_bits(cls, gaps, K):
    units, u = parts(cls, gaps)
    if gaps[-1] or not u: return 0.0
    if any(len(x) >= len(u) and x[:len(u)] == u for x in set(units)): return 0.0
    return len(u) * (math.log2(K) + 1)
def listen(notes, bound=17.0, B=64):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]
    sg = [{"long": g["long"], "silence": g["silence"]} for g in sg]; K = max(2, ncl)
    beam, forced, rows = [()], [], []
    for t in range(1, len(cls) + 1):
        cand = [g + (x,) for g in beam for x in (0, 1)]
        scored = sorted((reading_cost(cls[:t], sg[:t], g, K), g) for g in cand)
        if bound is not None:
            kept = [(b, g) for b, g in scored if open_bits(cls[:t], g, K) <= bound]
            if not kept: kept = [scored[0]]; forced.append(t)
            scored = kept
        scored = scored[:B]; beam = [g for b, g in scored]
        z = sum(2.0 ** -b for b, g in scored)
        pend = -sum((2.0 ** -b / z) * math.log2(2.0 ** -b / z) for b, g in scored if 2.0 ** -b > 0)
        rows.append((t, max(open_bits(cls[:t], g, K) for g in beam), pend))
    ends = [(b, g) for b, g in scored if g[-1] == 1]
    b, g = min(ends) if ends else min(scored)
    return [i for i, x in enumerate(g) if x], b, forced, rows
if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        from the_return_cents_noise import sing, flat
        from one_way_frame import song1, song2, song4, song5, song6, song7
    print("the one listener from sound (one level; both alphabets; the changes; learned signs, nothing told; beam 64)")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = set(M.cut(nts)[0])
        for bound in (None, 17.0):
            e, b, forced, rows = listen(nts, bound)
            print(f"song {name}, bound {bound}: {[x + 1 for x in e]} ({len(A & set(e))}/{len(A)} of the module's, +{len(set(e) - A)}; {b:.1f} bits; "
                  f"forced cuts at {forced}; max Open held {max(r[1] for r in rows):.1f} bits)")
