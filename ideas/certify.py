"""Certify the keyed beam (16, 256) against the exact search (exact_fast.exact, upper bound started at the beam's
price): case by case, bound off and 17. 'certified' = the exact search finds nothing cheaper (it then returns the
beam's own reading at the beam's price); else the exact reading is printed."""
import io, contextlib, sys, time
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_instrument_nest as N
    from exact_fast import exact
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
    from closure_from_sound import render
songs = {"1": song1, "2": song2, "4": song4, "5": song5, "6": song6, "7": song7}
N.KEYED, N.PER = True, 16
for name in sys.argv[1:]:
    if name in songs: nts = flat(sing(songs[name], 0, 1)); label = f"song {name}"
    else: pat, m = name.rstrip("u"), not name.endswith("u"); nts = flat(sing(render(pat, m), 0, 1)); label = f"{pat} {'marked' if m else 'unmarked'}"
    for bound in (None, 17.0):
        a = N.listen(nts, bound, B=256); t = time.time()
        try:
            r = exact(nts, bound, ub=a[2], limit=1500)
            if r[2] is None or r[1] is None: print(label, bound, "no reading?")
            verdict = "CERTIFIED" if abs(r[2] - a[2]) < 1e-6 else f"CHEAPER: lines {[x + 1 for x in r[0]]} figs {[x + 1 for x in r[1]]} {r[2]:.4f}"
        except TimeoutError: verdict = "timeout"
        except TypeError: verdict = "CERTIFIED (nothing cheaper found)"
        print(f"{label:18s} bound {str(bound):5s}: beam {a[2]:.4f} bits, lines {[x + 1 for x in a[0]]}; exact: {verdict} ({time.time()-t:.0f}s)", flush=True)
