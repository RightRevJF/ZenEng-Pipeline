"""The count admitted by the maintainer at 23:05 (deep reading's forecast of 22:53): on test songs' twenty fresh unmarked
tunes (studies/math_checks_test_songs/fresh_tunes/tunes.json, rule at 4b1d8bda), run ONCE: the listener that stands
(tank_listener.listen, pipe off, no look-back) and the exact cheapest reading (c/exact_nest.c via exact_c.exact, bound 17,
no upper bound given). The forecast: where a line returns (tunes 1-10), all the exact reading's lines are among the
listener's stretches in at least 8 of 10; where none returns (11-20), in at most 5 of 10; it fails if the two counts are
within two of each other. A stretch of the listener is the span between two consecutive cuts of any kind (a figure) or
between two consecutive line ends (a line). Also reported, not forecast: the true lines (4, 8, 12, 16) among the
listener's stretches, and the bits each reading costs (crossings and bits lost, deep reading's better question)."""
import io, contextlib, json, sys
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    from exact_c import exact
    import one_listener_cut as M
    import one_listener_instrument_nest as N
D = json.load(open(sys.argv[1]))
def stretches(n, lines, figs):
    cuts = sorted(set(lines) | set(figs)); s = set()
    for seq in (cuts, sorted(set(lines))):
        a = 0
        for e in seq: s.add((a, e)); a = e + 1
    return s
def spans(ends):
    s, a = [], 0
    for e in sorted(ends): s.append((a, e)); a = e + 1
    return s
def crosses(a, b):
    return (a[0] < b[0] <= a[1] < b[1]) or (b[0] < a[0] <= b[1] < a[1])
ret = non = 0; tret = tnon = 0
for tu in D["tunes"]:
    notes = [tuple(x) for x in tu["notes"]]; n = len(notes)
    L = T.listen(notes, pipe=False); X = exact(notes, 17.0)
    st = stretches(n, L["lines"], L["figs"]); xl = spans(X[0]); tl = spans([3, 7, 11, 15])
    ok = all(s in st for s in xl); okt = all(s in st for s in tl)
    cr = sum(any(crosses(s, t) for t in xl) for s in st)
    if tu["tune"] <= 10: ret += ok; tret += okt
    else: non += ok; tnon += okt
    print(f"tune {tu['tune']:2d} {tu['pattern']}: listener lines {[x + 1 for x in L['lines']]} figs {[x + 1 for x in L['figs']]} {L['bits']:.2f} bits | "
          f"exact lines {[x + 1 for x in X[0]]} figs {[x + 1 for x in X[1]]} {X[2]:.2f} bits | exact lines among the listener's stretches: {ok}; "
          f"true lines: {okt}; listener stretches crossing an exact line: {cr}; bits lost {L['bits'] - X[2]:.2f}", flush=True)
print(f"\nFORECAST (deep reading 22:53): returning tunes {ret} of 10 (forecast at least 8); none returning {non} of 10 (forecast at most 5); "
      f"gap {ret - non} (fails if within two)")
print(f"not forecast: the true lines among the listener's stretches: returning {tret} of 10, none returning {tnon} of 10")
