"""Build check of merge_listener.py on made-up tunes on no forecast row (random lines E, F, G): where the bound never
binds (0 merges), it gives the same reading as doubt_bounded_listener (the M3 property, checked here only as a build
check on these tunes; M3 itself is counted after the reading)."""
import io, contextlib, random
with contextlib.redirect_stdout(io.StringIO()):
    import merge_listener as G
    import doubt_bounded_listener as D
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
random.seed(21)
for _ in range(5):
    pat = "".join(random.choice("EFG") for _ in range(random.randint(2, 3))); m = random.random() < 0.5
    nts = flat(sing(render(pat, m), 0, 1)); a = G.listen(nts); b = D.listen(nts)
    print(f"{pat:4s} {'marked' if m else 'unmarked'}: merges {a[5]}; same reading as least-probable-first: {a[0] == b[0] and a[1] == b[1]}; most held {a[3]} vs {b[3]}", flush=True)
