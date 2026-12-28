"""Speed change only (27 Dec, for judging research's part B): tank_listener.py with the load cached and the running max
must give exactly what it gave before (the copy in /tmp/tank_before_speed.py), pipe on and off, on made-up tunes on no
forecast row (random lines E, F, G, marked and unmarked, up to 56 notes)."""
import io, contextlib, random, time, importlib.util, sys
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as NEW
    spec = importlib.util.spec_from_file_location("OLD", "/tmp/tank_before_speed.py"); OLD = importlib.util.module_from_spec(spec); spec.loader.exec_module(OLD)
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7); ok = 0; tot = 0
for L in (3, 5, 8, 14):
    pat = "".join(random.choice("EFG") for _ in range(L)); m = random.random() < 0.5; nts = flat(sing(render(pat, m), 0, 1))
    for pipe in (False, True):
        t0 = time.time(); a = OLD.listen(nts, 0.3, pipe=pipe); t1 = time.time(); b = NEW.listen(nts, 0.3, pipe=pipe); t2 = time.time()
        same = a == b; ok += same; tot += 1
        print(f"{len(nts):2d} notes, pipe {'on ' if pipe else 'off'}: identical {same}; before {t1-t0:.1f}s, after {t2-t1:.1f}s", flush=True)
print(f"identical on {ok} of {tot}")
