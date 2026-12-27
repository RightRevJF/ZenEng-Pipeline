"""Research vectors, 27 Dec, step 3: the instrument from sound with the NEST joined (lines of figures, the changes at
both levels: one_listener_units.nest_changes_chance, matched to formulas' reference to 1.1e-16). Each gap: no cut,
a figure's end, or a line's end. A reading's cost: the joined price of its closed lines; for the open line, its
closed figures priced as a new line's would be, then the open figure going on (a stored figure beginning this way, or
new); the two signs learned within the reading at LINE ends (test songs 09:06: the sign ends lines), nothing told.
The bound: the open figure's notes not explained by a stored figure, at log2 K + 1 bits each, may not pass 17 bits
(max over readings held; Pending outside); so the bound can force only figure cuts. Beam B (128; 32 lost ABCDEFG to search, 27 Dec) after each note.
Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from one_listener_units import nest_changes_chance, given
def split(cls, gaps):
    lines, line, a = [], [], 0
    for i, g in enumerate(gaps):
        if g: line.append(tuple(cls[a:i + 1])); a = i + 1
        if g == 2: lines.append(tuple(line)); line = []
    return lines, line, tuple(cls[a:len(gaps)])
def cost(cls, sg, gaps, K, final=False):
    lines, line, u = split(cls, gaps)
    if final:
        if u: line = line + [u]
        if line: lines = lines + [tuple(line)]
        line, u = [], ()
    p = nest_changes_chance(lines, K) if lines else 1.0
    figs = {}
    for ln in lines:
        for f in ln: figs[f] = figs.get(f, 0) + 1
    F = sum(figs.values()); q = 1.0 / (len(lines) + 1)
    for f in line:
        q *= (figs.get(f, 0) + K ** -len(f) * 0.5 ** len(f)) / (F + 1) * 0.5; figs[f] = figs.get(f, 0) + 1; F += 1
    if u:
        q *= (sum(c for s, c in figs.items() if len(s) > len(u) and s[:len(u)] == u) + K ** -len(u) * 0.5 ** len(u)) / (F + 1)
    if line or u: p *= q
    b = -math.log2(p) if p > 0 else float("inf")
    for k in ("long", "silence"):
        cnt = {1: [0, 0], 0: [0, 0]}
        for i, g in enumerate(gaps):
            e = 1 if (g == 2 or (final and i == len(gaps) - 1)) else 0
            x = sg[i][k]; a, m = cnt[e]; r = (a + 0.5) / (m + 1); b += -math.log2(r if x else 1 - r); cnt[e][0] += x; cnt[e][1] += 1
    return b
def open_bits(cls, gaps, K):
    lines, line, u = split(cls, gaps)
    if not u or gaps[-1]: return 0.0
    figs = set(f for ln in lines for f in ln) | set(line)
    return 0.0 if any(len(f) >= len(u) and f[:len(u)] == u for f in figs) else len(u) * (math.log2(K) + 1)
KEYED, PER = False, 4
FORCED = []
def listen(notes, bound=17.0, B=128):
    sym, sg, ncl, nk = M.features_open(notes); cls = [c for c, k in sym]; K = max(2, ncl); beam = [()]
    for t in range(1, len(cls) + 1):
        cand = [g + (x,) for g in beam for x in (0, 1, 2)]
        sc = sorted((cost(cls[:t], sg[:t], g, K), g) for g in cand)
        if bound is not None:
            kept = [(b, g) for b, g in sc if open_bits(cls[:t], g, K) <= bound]
            if not kept: FORCED.append(t)
            sc = kept or sc[:1]
        if KEYED:
            # keep the best few for each place of the last line end and of the last figure end, then fill to B
            seen, keep = {}, []
            for b, g in sc:
                le = max([i for i, x in enumerate(g) if x == 2], default=-1); fe = max([i for i, x in enumerate(g) if x], default=-1)
                k = (le, fe)
                if seen.get(k, 0) < PER: seen[k] = seen.get(k, 0) + 1; keep.append(g)
            ks = set(keep); beam = keep + [g for b, g in sc[:B] if g not in ks]
        else:
            beam = [g for b, g in sc[:B]]
    fin = sorted((cost(cls, sg, g, K, final=True), g) for g in beam)
    b, g = fin[0]
    return [i for i, x in enumerate(g[:-1]) if x == 2] + [len(g) - 1], [i for i, x in enumerate(g[:-1]) if x == 1], b
if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        from the_return_cents_noise import sing, flat
        from one_way_frame import song4
    nts = flat(sing(song4, 0, 1)); A = set(M.cut(nts)[0])
    print("song 4 with the nest joined (line ends and figure cuts counted apart); the module's ends:", sorted(x + 1 for x in A))
    for bound in (None, 17.0):
        L, Fc, b = listen(nts, bound)
        print(f"  bound {bound}: line ends {[x + 1 for x in L]} ({len(A & set(L))}/{len(A)} of the module's, +{len(set(L) - A)}); figure cuts {[x + 1 for x in Fc]}; {b:.1f} bits")
