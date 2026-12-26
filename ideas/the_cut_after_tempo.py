"""Research vectors, 25 Dec: does "long against the found beat" hold when the tempo drifts? Songs 1-7 are sung in tune
(+-12 cents) with every length and rest stretched by a tempo that drifts over the song. The drifts are a steady
slowing from 0.9 to 1.1 of the beat (+-10%), a steady quickening from 1.1 to 0.9, and one slow swell 1 -> 1.1 -> 1 ->
0.9 -> 1. Each is read by the_cut_after and compared with the steady-tempo ends. Touches no wrapper, runs on no instrument."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
DRIFTS = {
    "slowing 0.9->1.1": lambda x: 0.9 + 0.2 * x,
    "quickening 1.1->0.9": lambda x: 1.1 - 0.2 * x,
    "swell +-10%": lambda x: 1 + 0.1 * math.sin(2 * math.pi * x),
}
def drifted(notes, f):
    n = len(notes); return [(d * f(i / max(n - 1, 1)), c, r * f(i / max(n - 1, 1))) for i, (d, c, r) in enumerate(notes)]
print("ends found under a drifting tempo, against the steady tempo (lines found; same ends?; ends revised)")
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base = flat(sing(s, 0, 1)); e0, _, _ = cut_after(base); out = []
    for k, f in DRIFTS.items():
        e, why, rev = cut_after(drifted(base, f))
        out.append(f"{k}: {len(e)} lines, {'same' if e == e0 else 'DIFFERENT'}, {rev} revised")
    print(f"song {name} (steady {len(e0)} lines): " + "; ".join(out))
