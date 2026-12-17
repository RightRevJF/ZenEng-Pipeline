import random, numpy as np
from demos import build, reverse, N
from directed import read
import expectation_path as EP
SONGS = {"I IV V I x2": ["I", "IV", "V", "I"] * 2, "I vi IV V x2": ["I", "vi", "IV", "V7"] * 2 + [],
         "I vi ii V7 I ...": ["I", "vi", "ii", "V7", "I", "IV", "V7", "I"], "I IV ii V7 | I vi IV V7 | ... I": ["I", "IV", "ii", "V7", "I", "vi", "IV", "V7", "I", "IV", "ii", "V7", "vi", "IV", "V7", "I"]}
print("The pull back, on made-up songs: RETURN (mean of parts; all parts together)")
for k, b in SONGS.items():
    print(f"  {k:34s}", read(build(b)), "  backwards:", read(reverse(build(b))))
print("\nDamage: the same songs with their chords re-dealt at random (30 draws each), and with every melody note")
print("re-pitched at random within the scale. Share of draws in which RETURN (together) falls below the song's own:")
rng = random.Random(7)
names = ["I", "ii", "iii", "IV", "V", "vi", "V7"]
for k, b in SONGS.items():
    base = read(build(b))["RETURN together"]; low_c = low_m = 0
    for _ in range(30):
        bb = [rng.choice(names) for _ in b]
        low_c += read(build(bb))["RETURN together"] < base
        s = build(b); s["mel"] = [(o, d, 60 + rng.choice([0, 2, 4, 5, 7, 9, 11])) for o, d, m in s["mel"]]
        low_m += read(s)["RETURN together"] < base
    print(f"  {k:34s} chords re-dealt: {low_c / 30:.2f}   melody re-pitched: {low_m / 30:.2f}")
print("\nExact: transposed and a bar of silence (first song)")
s0 = build(SONGS["I IV V I x2"]); print("  ", read(s0), read(build(SONGS["I IV V I x2"], shift=5)), read(build(SONGS["I IV V I x2"], offset=4.0)))
