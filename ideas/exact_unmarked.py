"""The exact search (exact_reading.exact) on one closure tune, unmarked, bound 17: does the keyed beam's reading hold?"""
import io, contextlib, sys, time
with contextlib.redirect_stdout(io.StringIO()):
    from exact_reading import exact
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
pat = sys.argv[1]; t = time.time()
try: r = exact(flat(sing(render(pat, False), 0, 1)), 17.0, limit=1500); print(pat, "unmarked, bound 17, EXACT:", [x + 1 for x in r[0]], [x + 1 for x in r[1]], f"{r[2]:.4f} bits", r[3], "nodes", f"{time.time()-t:.0f}s")
except TimeoutError: print(pat, "timeout")
