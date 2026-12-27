"""Exploration: the keyed beam (best PER per place of last line end and last figure end, then the best to B) against
the plain beam at 1024, on the cases that failed the doubling check."""
import io, contextlib, sys
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_instrument_nest as N
    from the_return_cents_noise import sing, flat
    from one_way_frame import song2, song6
    from closure_from_sound import render
cases = [("song 2", flat(sing(song2, 0, 1))), ("song 6", flat(sing(song6, 0, 1)))] + [(f"{p} {'m' if m else 'u'}", flat(sing(render(p, m), 0, 1))) for m in (True, False) for p in ("ABCA", "ABCD", "ABCDEFG")]
N.KEYED, N.PER = True, int(sys.argv[1]); B = int(sys.argv[2])
for name, n in cases:
    for bound in (None, 17.0):
        a = N.listen(n, bound, B=B); print(f"{name:10s} bound {str(bound):5s}: keyed PER {N.PER} B {B}: {a[2]:.4f} bits; lines {[x + 1 for x in a[0]]}", flush=True)
