"""For the maintainer's 00:06 rulings 5 and 6: the second twenty fresh tunes (tunes_2.json, seed 20261229), run ONCE,
after deep reading's and formulas' forecasts are both committed. Three listeners: the exact cheapest reading (c/exact_nest.c,
bound 17, nothing from any beam), the listener that stands (tank_listener pipe off), and the standing listener with
"the return makes the cut" (return_cut_listener). For each:
 (a) RETURN EDGES: the borders after notes 4, 8, 12 that are edges of the line that came back (A B C A: 4, 12;
     A B C B: 4, 8, 12; A B C C: 8, 12): the share at which it cuts (any cut: a figure's or a line's end);
 (b) ONCE-HEARD BORDERS: the borders after 4, 8, 12 between two lines each heard once (A B C A: 8; A B C B: none;
     A B C C: 4; and every one of 4, 8, 12 in A B C D): the share at which it cuts; beside it, the share of all other gaps
     (not 4, 8, 12, not the last) at which it cuts, as the chance it is compared with;
 (c) WHOLE IN BOTH PLACES: returning tunes where the returned line is cut at both its edges in both its places;
 (d) LOSS: bits above the exact reading (the middle one on returning tunes)."""
import io, contextlib, json, sys, statistics
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import return_cut_listener as R
    from exact_c import exact
D = json.load(open(sys.argv[1]))
EDGES = {"ABCA": [4, 12], "ABCB": [4, 8, 12], "ABCC": [8, 12], "ABCD": []}
ONCE = {"ABCA": [8], "ABCB": [], "ABCC": [4], "ABCD": [4, 8, 12]}
WHOLE = {"ABCA": [(0, 4), (12, 16)], "ABCB": [(4, 8), (12, 16)], "ABCC": [(8, 12), (12, 16)]}
acc = {k: dict(edge=[0, 0], once=[0, 0], other=[0, 0], whole=0, loss=[]) for k in ("exact", "standing", "return-cut")}
for tu in D["tunes"]:
    notes = [tuple(x) for x in tu["notes"]]; pat = tu["pattern"]; n = len(notes)
    X = exact(notes, 17.0); S = T.listen(notes, pipe=False); Rc = R.listen(notes)
    res = {"exact": (set(X[0][:-1]) | set(X[1]), X[2]), "standing": (set(S["lines"][:-1]) | set(S["figs"]), S["bits"]),
           "return-cut": (set(Rc["lines"][:-1]) | set(Rc["figs"]), Rc["bits"])}
    row = f"tune {tu['tune']:2d} {pat}:"
    for k, (cuts, bits) in res.items():
        c1 = {i + 1 for i in cuts}; a = acc[k]
        for e in EDGES[pat]: a["edge"][0] += e in c1; a["edge"][1] += 1
        for e in ONCE[pat]: a["once"][0] += e in c1; a["once"][1] += 1
        for g in range(1, n):
            if g not in (4, 8, 12): a["other"][0] += g in c1; a["other"][1] += 1
        if pat in WHOLE and all((s == 0 or s in c1) and (e == n or e in c1) for s, e in WHOLE[pat]): a["whole"] += 1
        if pat != "ABCD" and k != "exact": a["loss"].append(bits - X[2])
        row += f" | {k}: cuts {sorted(c1)} {bits:.2f}"
    print(row, flush=True)
print()
for k, a in acc.items():
    sh = lambda v: f"{v[0]}/{v[1]} = {100 * v[0] / v[1]:.0f}%" if v[1] else "-"
    ml = f"; middle loss on returning tunes {statistics.median(a['loss']):.2f} bits" if a["loss"] else ""
    print(f"{k:10s}: (a) return edges cut {sh(a['edge'])}; (b) once-heard borders cut {sh(a['once'])}, other gaps {sh(a['other'])}; "
          f"(c) returned line whole in both places in {a['whole']} of 10{ml}")
