"""Section 4 of PATH.md: at a fixed length (16 bars), which shape of journey does each time scale favour?"""
from demos import build
from expectation_path import read
FORMS = {
    "saw: home and away every bar": ["I", "V"] * 8,
    "one long journey": ["I"] + ["vi", "IV", "ii", "V", "iii", "vi", "ii"] * 2 + ["I"],
    "two journeys of six": ["I", "vi", "IV", "ii", "V", "vi", "V7", "I"] * 2,
    "nested: home phrase, far phrase, approach, home": ["I", "IV", "V", "I", "vi", "ii", "vi", "ii", "IV", "V", "IV", "V", "I", "IV", "V7", "I"],
    "the same 16 chords, phrases in another order": ["vi", "ii", "vi", "ii", "I", "IV", "V", "I", "I", "IV", "V7", "I", "IV", "V", "IV", "V"],
}
print(f"{'form (16 bars)':50s} {'2 beats':>8s} {'8 beats':>8s} {'32 beats':>9s} {'sum':>7s}")
for k, bars in FORMS.items():
    r = read(build(bars))["JOURNEY by scale"]
    print(f"{k:50s} {r[0]:8.3f} {r[1]:8.3f} {r[2]:9.3f} {sum(r):7.3f}")
