"""Test songs 09:38: the beam is a constant of the instrument. Check at B = 128 and B = 256 that the best reading is
the same (same line ends, same figure cuts, same bits) on the six made-up songs and the closure patterns, marked and
unmarked, bound off and 17."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from one_listener_instrument_nest import listen
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
    from closure_from_sound import render
cases = [(f"song {n}", flat(sing(s, 0, 1))) for n, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))]
for marked in (True, False):
    for pat in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG"):
        cases.append((f"{pat} {'marked' if marked else 'unmarked'}", flat(sing(render(pat, marked), 0, 1))))
import sys
BA, BB = int(sys.argv[1]), int(sys.argv[2])
diff = 0
import itertools
for name, n in cases:
    for bound in (None, 17.0):
        a, b = listen(n, bound, B=BA), listen(n, bound, B=BB)
        same = a[0] == b[0] and a[1] == b[1] and abs(a[2] - b[2]) < 1e-9; diff += not same
        print(f"{name:18s} bound {str(bound):5s}: {'same' if same else 'DIFFERENT'}  {BA}: {a[2]:.4f} bits, {BB}: {b[2]:.4f} bits", flush=True)
print(f"cases differing: {diff} of {2 * len(cases)}")
