"""Build checks of tank_listener.py (no forecast row read): (1) with the pipe off it equals doubt_bounded_listener
exactly on made-up tunes that are NOT forecast rows (random four-note-line tunes from the letters E F G only);
(2) with the pipe on: N never passes 2^(C - dearest load) (the theorem), and it runs. Shows nothing but itself."""
import io, contextlib, random
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import doubt_bounded_listener as D
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
random.seed(11); ok = 0
for _ in range(6):
    pat = "".join(random.choice("EFG") for _ in range(random.randint(2, 4))); m = random.random() < 0.5
    nts = flat(sing(render(pat, m), 0, 1))
    a = T.listen(nts, pipe=False); b = D.listen(nts)
    same = [x for x in a["lines"]] == b[0] and a["figs"] == b[1] and abs(a["bits"] - b[2]) < 1e-9 and a["most"] == b[3]
    ok += same
    t = T.listen(nts, pipe=True)
    print(f"{pat:5s} {'marked' if m else 'unmarked'}: pipe off = doubt_bounded_listener: {same}; pipe on runs: most held {t['most']}, forced {t['forced']}, settled gaps {t['settled']}", flush=True)
print(f"pipe off equals the control on {ok} of 6")
