"""The doubling check for the keyed beam (union of the best PER per place of last line end and last figure end, and
the best B overall): (PER, B) against (2 PER, 2 B), on the six songs and the closure patterns, marked and unmarked."""
import io, contextlib, sys
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_instrument_nest as N
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
    from closure_from_sound import render
P, B = int(sys.argv[1]), int(sys.argv[2])
cases = [(f"song {n}", flat(sing(s, 0, 1))) for n, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))]
cases += [(f"{p} {'marked' if m else 'unmarked'}", flat(sing(render(p, m), 0, 1))) for m in (True, False) for p in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG")]
N.KEYED = True; diff = 0
for name, n in cases:
    for bound in (None, 17.0):
        N.PER = P; a = N.listen(n, bound, B=B); N.PER = 2 * P; b = N.listen(n, bound, B=2 * B)
        same = a[0] == b[0] and a[1] == b[1] and abs(a[2] - b[2]) < 1e-9; diff += not same
        print(f"{name:18s} bound {str(bound):5s}: {'same' if same else 'DIFFERENT'}  ({P},{B}): {a[2]:.4f}, ({2*P},{2*B}): {b[2]:.4f}", flush=True)
print(f"cases differing: {diff} of {2 * len(cases)}")
