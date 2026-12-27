"""All 48 cases (six made-up songs, 18 closure tunes; bound off and 17): the exact reading (c/exact_nest.c, its upper
bound started at the keyed beam (16, 256)'s price, so it returns either the beam's reading, proved cheapest, or a
cheaper one; re-priced in Python) beside the beam."""
import io, contextlib, sys, time
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from exact_c import exact
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
    from closure_from_sound import render
cases = [(f"song {n}", flat(sing(s, 0, 1))) for n, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))]
cases += [(f"{p} {'marked' if m else 'unmarked'}", flat(sing(render(p, m), 0, 1))) for m in (True, False) for p in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG")]
only = sys.argv[1:]
N.KEYED, N.PER = True, 16
for name, nts in cases:
    if only and not any(name.startswith(o) for o in only): continue
    A = set(M.cut(nts)[0]) if name.startswith("song") else None
    for bound in (None, 17.0):
        a = N.listen(nts, bound, B=256); t = time.time()
        try: r = exact(nts, bound, ub=a[2], timeout=1800); ex = f"EXACT {r[2]:.4f} bits, lines {[x + 1 for x in r[0]]}, figs {[x + 1 for x in r[1]]} ({r[3]} nodes, {time.time()-t:.0f}s)"
        except Exception as e: r = None; ex = f"exact not finished ({type(e).__name__})"
        same = r is not None and abs(r[2] - a[2]) < 1e-6 and r[0] == a[0] and r[1] == a[1]
        extra = f"; module ends {len(A & set(r[0]))}/{len(A)}, +{len(set(r[0]) - A)}" if (A is not None and r is not None) else ""
        print(f"{name:18s} bound {str(bound):5s}: {ex}{extra} | beam {a[2]:.4f} {'= exact' if same else 'DIFFERS'}", flush=True)
