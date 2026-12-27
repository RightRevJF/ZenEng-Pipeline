"""Is the joined instrument's prefix price a proper sequential measure? For a reading g of the notes so far, sum over
every next class c and next gap label x of 2^-(cost(notes+c, g+x) - cost(notes, g)), with the next note's signs as
heard. A proper predictive price gives 1 (at most 1 if some mass is held back). Made-up tunes only."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
nts = flat(sing(render("ABCA", True), 0, 1)); sym, sg, ncl, nk = M.features_open(nts); cls = [c for c, k in sym]; K = max(2, ncl)
true = tuple(2 if (i + 1) % 4 == 0 else (1 if (i + 1) % 2 == 0 else 0) for i in range(16))
for t in (1, 2, 3, 4, 5, 7, 8, 12, 13, 15):
    g = true[:t]; base = N.cost(cls[:t], sg[:t], g, K); tot = 0.0
    for c in range(K):
        for x in (0, 1, 2):
            tot += 2 ** -(N.cost(cls[:t] + [c], sg[:t + 1], g + (x,), K) - base)
    print(f"after {t:2d} notes (reading as written): sum over next class and label = {tot:.4f}")
