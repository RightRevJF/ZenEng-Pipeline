from demos import build, N
from moving_home import worth
import demos
# extend the chord names with the dominant key's chords and a lift
demos.N.update({"V/V": (2, ""), "I(G)": (7, ""), "D7(G)": (2, "7"), "I(D)": (2, ""), "IV(D)": (7, ""), "V7(D)": (9, "7"), "V(D)": (9, "")})
LEAD = {"I": [64, 67, 72, 71], "IV": [65, 69, 72, 71], "V7": [65, 67, 71, 74], "ii": [62, 65, 69, 71], "vi": [64, 69, 72, 71],
        "D7(G)": [66, 69, 72, 66], "I(G)": [67, 71, 74, 71], "V/V": [66, 69, 74, 66],
        "V7(D)": [67, 69, 73, 76], "I(D)": [66, 69, 74, 73], "IV(D)": [67, 71, 74, 73], "V(D)": [64, 69, 73, 76]}
def song(b): return build(b, melody=[LEAD[x] for x in b])
home8 = ["I", "IV", "V7", "I", "vi", "ii", "V7", "I"]
CASES = {
    "8 bars in C, cadences at 4 and 8": home8,
    "to G and back: C .. D7 G .. G7 C": ["I", "IV", "V7", "I", "D7(G)", "I(G)", "D7(G)", "I(G)", "ii", "V7", "I", "I"],
    "the same chords, G section not prepared": ["I", "IV", "V7", "I", "I(G)", "D7(G)", "I(G)", "D7(G)", "ii", "V7", "I", "I"],
    "lift to D, prepared by its V7 (A7)": home8 + ["V7(D)", "I(D)", "IV(D)", "V7(D)", "I(D)"],
    "lift to D, abrupt (no A7)": home8 + ["I(D)", "IV(D)", "V7(D)", "I(D)", "I(D)"],
}
if __name__ == "__main__":
    for k, b in CASES.items():
        v, rows = worth(song(b), detail=True)
        print(f"{k:42s} worth {v:6.3f}   arrivals (beat, home, doubt, pull): {rows}")
