import random
from demos import build, reverse
from arrivals import worth
SONGS = {"I IV V I x2": ["I", "IV", "V", "I"] * 2, "I vi ii V7 I IV V7 I": ["I", "vi", "ii", "V7", "I", "IV", "V7", "I"],
         "16 bars, cadences at 4, 8, 12, 16": ["I", "IV", "ii", "V7", "I", "vi", "IV", "V7", "I", "IV", "ii", "V7", "vi", "IV", "V7", "I"],
         "16 bars, one cadence at the end": ["I", "vi", "IV", "ii", "iii", "vi", "IV", "ii", "vi", "iii", "IV", "ii", "vi", "IV", "V7", "I"]}
LEAD = {"I": [64, 67, 72, 71], "IV": [65, 69, 72, 71], "V": [62, 67, 71, 74], "V7": [65, 67, 71, 74], "ii": [62, 65, 69, 71],
        "vi": [64, 69, 72, 71], "iii": [64, 67, 71, 74]}
def song(b): return build(b, melody=[LEAD[x] for x in b])
print("ARRIVAL WORTH (together; arrivals counted)   and backwards")
for k, b in SONGS.items(): print(f"  {k:36s}", worth(song(b)), "  backwards:", worth(reverse(song(b))))
rng = random.Random(7); names = list(LEAD)
print("\nDamage, 50 draws each: share of draws whose worth falls below the song's own (chords re-dealt; tune re-pitched)")
for k, b in SONGS.items():
    base = worth(song(b))[0]; lc = lm = 0
    for _ in range(50):
        lc += worth(song([rng.choice(names) for _ in b]))[0] < base
        s = song(b); s["mel"] = [(o, du, 60 + rng.choice([0, 2, 4, 5, 7, 9, 11])) for o, du, m in s["mel"]]
        lm += worth(s)[0] < base
    print(f"  {k:36s} chords {lc / 50:.2f}   tune {lm / 50:.2f}")
print("\nExact:", worth(song(SONGS['I IV V I x2'])), worth(build(SONGS['I IV V I x2'], shift=3, melody=[[m for m in LEAD[x]] for x in SONGS['I IV V I x2']])))
