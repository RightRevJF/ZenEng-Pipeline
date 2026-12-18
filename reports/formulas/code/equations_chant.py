"""A counterexample against my own set: a song of rhythm alone (formulas window, 17 Dec 2026).
Read first under the sum form (equations_chant_output_sum.txt: 0.875, above random songs at 0.76), then under the
streams-apart form that answers it (equations_chant_output.txt).
Q reads only the SUM of the ladders. So a chant on the home note over the home chord, whose rhythm alone makes the
journeys (the bar ladder: 0 on the first beat, 1 on a beat, 2 between beats), should read as high as a song with a
tune and chords. Built here to see. One note, one chord; 4 beats x 4 bars x 4 lines x 4 sections; each bar takes
one of six rhythms, plainer or more off the beat, as the field of bars, lines and sections asks.
"""
import numpy as np
import equations as E

PATTERNS = [[4.0], [2.0, 2.0], [1.0, 1.0, 1.0, 1.0], [1.0, 0.5, 0.5, 1.0, 0.5, 0.5], [0.5] * 8, [0.5, 1.0, 1.0, 1.0, 0.5]]


def rung_mean(pat):
    u, tot = 0.0, 0.0
    for d in pat:
        tot += d * (0 if u < 1e-9 else 1 if abs(u - round(u)) < 1e-9 else 2); u += d
    return tot / 4.0


def chant(sections=4):
    means = np.array([rung_mean(p) for p in PATTERNS])
    F = np.tile(E.journey(4), 4 * sections) + np.repeat(np.tile(E.journey(4), sections), 4) + np.repeat(E.journey(sections), 16)
    F = (F - F.min()) / (F.max() - F.min()) * means.max()
    secs = []
    for s in range(sections):
        lines, chords = [], []
        for l in range(4):
            ln = []
            for b in range(4):
                pat = PATTERNS[int(np.argmin(np.abs(means - F[(s * 4 + l) * 4 + b])))]
                ln += [(d, 60) for d in pat]
            lines.append(ln); chords.append([(16.0, 0)])
        secs.append({"kind": "ABCDEFGH"[s], "lines": lines, "chords": chords})
    return {"key": 0, "beats": 4, "sections": secs}


if __name__ == "__main__":
    s = chant()
    q, parts = E.Q(s, detail=True)
    tw = sum(v[0] for v in parts.values()); tc = sum(v[1] for v in parts.values())
    print(f"The chant (one note, one chord, rhythm alone): Q {q:.3f};  share of the worth " + ", ".join(f"{k} {v[0] / tw:.2f}" for k, v in parts.items())
          + ";  of the effort " + ", ".join(f"{v[1] / tc:.2f}" for v in parts.values()))
    w = [E.Q(E.write("ABAB", 100 + i)) for i in range(20)]
    import sys; sys.path.append("/tmp/yard"); import path_test as PT
    g = [E.Q(PT.GEN_H(70_000_000 + i)) for i in range(60)]
    print(f"Songs the solver writes (A B A B, 20): Q {np.mean(w):.3f} (sd {np.std(w):.3f}).   The yardstick's random songs: {np.mean(g):.3f} (sd {np.std(g):.3f}).")
    print("first line of the chant, note lengths: " + " | ".join(" ".join(str(d) for d, _ in s["sections"][0]["lines"][0][i:j]) for i, j in ((0, 99),)))
