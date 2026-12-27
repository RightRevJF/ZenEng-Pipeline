"""Research vectors, 26 Dec: how robust is the one rule (nothing told; exact ties broken where the next note is least
foretold; figure-level units; the_one_rule6 without the limit) against a singer's error and a drifting tempo, beside
the_cut_after? Each singing's ends are compared with that build's own clean ends: +-0..50 cents, 3 singings each; and
the three drifts of the_cut_after_tempo (sung in tune). Touches no gated file."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule6 as S
    from the_cut_after import cut_after
    from the_cut_after_tempo import DRIFTS, drifted
    from the_return_cents_noise import sing, flat, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
S.EPS = 1e-3
one = lambda n: S.one_rule6(n, False)[0]
print("singings giving the clean ends, of 3: the_cut_after / the one rule; then the three drifts (same ends?)")
print("song   " + "  ".join(f"+-{w:>2}c" for w in W) + "   | slowing  quickening  swell")
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base = flat(sing(s, 0, 1)); ba, bo = cut_after(base)[0], one(base); row = []
    for w in W:
        ka = ko = 0
        for seed in range(1, 4):
            n = flat(sing(s, w, seed)); ka += cut_after(n)[0] == ba; ko += one(n) == bo
        row.append(f"{ka}/{ko}  ")
    dr = []
    for k, f in DRIFTS.items():
        n = drifted(base, f); dr.append(f"{'ok' if cut_after(n)[0] == ba else 'X '}/{'ok' if one(n) == bo else 'X '}")
    print(f"{name:6s} " + "  ".join(row) + " | " + "     ".join(dr))
