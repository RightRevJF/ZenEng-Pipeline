"""What JOURNEY and PULL do, on made-up 8-bar songs in 4/4. Each claim of PATH.md section 3 is shown here."""
import numpy as np
from expectation_path import song, read, state, levy, home
N = {"I": (0, ""), "ii": (2, "m"), "iii": (4, "m"), "IV": (5, ""), "V": (7, ""), "V7": (7, "7"), "vi": (9, "m")}
TONES = {"": (0, 4, 7, 12), "m": (0, 3, 7, 12), "7": (0, 4, 7, 10), "sus4": (0, 5, 7, 12)}

def build(bars, shift=0, offset=0.0, melody=None):
    mel, har = [], []
    for b, name in enumerate(bars):
        r, q = N[name]; t = offset + 4 * b
        har.append((t, 4, (r + shift) % 12, q))
        tones = melody[b] if melody else [60 + r + x if 60 + r + x < 72 else 48 + r + x for x in TONES[q]]
        for k, m in enumerate(tones): mel.append((t + k, 1, m + shift))
    return song(mel, har)

def reverse(s):
    end = max(o + d for o, d, _ in s["mel"])
    return song([(end - o - d, d, m) for o, d, m in s["mel"]], [(end - o - d, d, r, q) for o, d, r, q in s["har"]])

A = ["I", "IV", "V", "I", "I", "IV", "V", "I"]
if __name__ == "__main__":
    print("1. The same chords in another order (one 8-bar song each)")
    for name, bars in (("I IV V I, twice", A), ("I V IV I, twice", ["I", "V", "IV", "I"] * 2),
                       ("IV V I I, twice", ["IV", "V", "I", "I"] * 2), ("I I IV V, twice", ["I", "I", "IV", "V"] * 2)):
        print(f"   {name:18s}", read(build(bars)))
    print("   backwards (I IV V I twice, every event reversed in time):", read(reverse(build(A))))
    print("2. Exactness: transposed up a tone, and a bar of silence first")
    r0 = read(build(A)); print("   as written ", r0)
    print("   +2 semitones", read(build(A, shift=2)), " equal:", read(build(A, shift=2)) == r0)
    print("   a bar of rest", read(build(A, offset=4.0)), " equal:", read(build(A, offset=4.0)) == r0)
    print("3. The same tune, its harmony replaced")
    tune = [[60, 64, 67, 72], [60, 65, 69, 72], [59, 62, 67, 71], [60, 64, 67, 72]] * 2
    print("   I IV V I under it ", read(build(A, melody=tune)))
    print("   vi ii iii vi under it", read(build(["vi", "ii", "iii", "vi"] * 2, melody=tune)))
    print("4. The same number of returns home (bar 1, bar 8), journeys of different shape")
    print("   away by step  I ii iii IV V vi V I ", read(build(["I", "ii", "iii", "IV", "V", "vi", "V", "I"])))
    print("   away and back I V I V I V V7 I     ", read(build(["I", "V", "I", "V", "I", "V", "V7", "I"])))
    print("5. A suspension: the melody holds the 4th over the tonic chord, then falls to the 3rd (bars 7 to 8)")
    plain = [[60, 64, 67, 72], [60, 65, 69, 72], [59, 62, 67, 71], [60, 64, 67, 72], [60, 64, 67, 72], [60, 65, 69, 72], [59, 62, 65, 67], [64, 64, 67, 72]]
    susp = [r[:] for r in plain]; susp[7] = [65, 64, 67, 72]
    print("   resolved at once ", read(build(A[:6] + ["V7", "I"], melody=plain)))
    print("   suspended (F then E)", read(build(A[:6] + ["V7", "I"], melody=susp)))
    print("6. One journey away, of L bars, then home: JOURNEY, and JOURNEY per bar of the whole")
    for L in (1, 2, 3, 4, 6, 8, 12):
        bars = ["I", "I"] + (["vi", "IV", "ii", "V"] * 4)[:L] + ["I", "I"]
        j = read(build(bars))["JOURNEY"]; print(f"   L = {L:2d}: JOURNEY {j:7.3f}   per bar {j / len(bars):6.3f}")
