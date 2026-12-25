"""Research vectors, 25 Dec: how far off the singer may be before the return by intervals in cents breaks.
Each song is sung in a major frame with every note off by up to +-w cents (w = 0, 12, 20, 30, 40, 50), ten singings
each; the ends are compared with the noiseless ends. Steps on the whole-tune frame are read the same way, for a match.
Touches no wrapper."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_cents import cut_with_return_cents, ends_of
    from the_return import cut_with_return
    from the_frame_check import lcg, to_steps, MAJOR
    from one_way_frame import song1, song2, song4, song5, song6, song7
def sing(song, w, seed, ref=137.0):
    g = lcg(seed); n = len(MAJOR)
    return [([(d, ref + 1200 * ((p - 1) // n) + MAJOR[(p - 1) % n] + 2 * w * (next(g) - .5)) for d, p in ln], r) for ln, r in song]
flat = lambda sc: [(d, c, r if j == len(ln) - 1 else 0.0) for ln, r in sc for j, (d, c) in enumerate(ln)]
def steps_ends(sc):
    whole, _ = to_steps(sc); w = [(d, p, r if j == len(ln) - 1 else 0.0) for ln, r in whole for j, (d, p) in enumerate(ln)]
    return ends_of(cut_with_return(w)[0])
W = (0, 12, 20, 30, 40, 50)
print("songs agreeing with the noiseless ends, of 10 singings each: cents / steps")
print("song   " + "  ".join(f"+-{w:>2}c " for w in W))
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base_c = cut_with_return_cents(flat(sing(s, 0, 1)))[0]; base_s = steps_ends(sing(s, 0, 1)); row = []
    for w in W:
        kc = ks = 0
        for seed in range(1, 11):
            sc = sing(s, w, seed)
            kc += cut_with_return_cents(flat(sc))[0] == base_c
            try: ks += steps_ends(sc) == base_s
            except Exception: pass
        row.append(f"{kc:>2}/{ks:<2}  ")
    print(f"{name:6s} " + " ".join(row))
