"""Quick checks of the second form of the quantity (equations.py), on bare paths, no songs (formulas window, 17 Dec).
A. One scale: which journey length does the account like, at several p? (Derivation 3 says: x/((1+x)ln(1+x)) = (2-p)/p.)
B. One scale: the nine paths of MOTION section 12 at p = 1.3 (they were ranked at p = 2).
C. Every scale at once: climb Q blindly on a bare grid (4 beats x 4 bars x 4 lines x 2 sections) and print what it finds,
   beside the field the solver builds (same journey at every scale, same size at every scale).
"""
import math, random, sys
import numpy as np
import equations as E
E.SEEN = 0.0          # these are the checks of version 1 (the store alone); version 2's are in equations_checks_v2.py


def rate(Z, p):
    w, c = E.account(Z, None, p)
    n = len(Z)
    return (w / n) / (c / n) ** (p / 2) if c > 0 else 0.0


def journey(D):
    """D units away rising as the mirror of memory, then one unit home"""
    return list((D - np.arange(D)) ** -0.5) + [0.0]


if __name__ == "__main__":
    print("A. worth a unit of time at a given effort, for a path made of equal journeys (D units away, one home):")
    print("   p     " + "  ".join(f"D={D:<3d}" for D in (1, 2, 3, 4, 5, 6, 8, 12, 16, 32)) + "   best D by the formula")
    for p in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0):
        row = []
        for D in (1, 2, 3, 4, 5, 6, 8, 12, 16, 32):
            Z = np.array(journey(D) * (960 // (D + 1)))
            row.append(rate(Z, p))
        print(f"   {p:.1f}   " + "  ".join(f"{x:5.3f}" for x in row) + (f"   {E.away_for(p):.1f}" if p < 2 else "   none (ever longer)"))
    n = 32
    t = np.arange(n)
    paths = {"mirror of memory": (n - t) ** -0.5 * (t < n - 1),
             "ramp": t * (t < n - 1) / n,
             "plateau": 1.0 * ((t > 0) & (t < n - 1)),
             "late top (0.8)": np.where(t < 26, t / 26, (n - 1 - t) / 5.0).clip(0),
             "arch": np.sin(np.pi * t / (n - 1)),
             "leap out, step home": (n - 1 - t) / n,
             "three rising arches": np.concatenate([a * np.sin(np.pi * np.arange(k) / (k - 1)) for a, k in ((0.5, 11), (0.75, 11), (1.0, 10))]),
             "eight journeys of 4": np.array(journey(3) * 8),
             "comb": 1.0 * (t % 2 == 1) * (t < n - 1)}
    print("\nB. one scale, 32 units, the reading (worth a unit over effort a unit to the p/2):")
    print("   path                      p=1.3    p=2.0")
    for nm, Z in paths.items():
        print(f"   {nm:24s}  {rate(np.asarray(Z, float), 1.3):6.3f}   {rate(np.asarray(Z, float), 2.0):6.3f}")

    # C. every scale at once
    beats, bars, lines, secs = 4, 4, 4, 2
    N = beats * bars * lines * secs
    on, dur = np.arange(N, dtype=float), np.ones(N)
    scales = [("bar", np.arange(0, N + 1, beats, dtype=float)), ("line", np.arange(0, N + 1, beats * bars, dtype=float)),
              ("section", np.arange(0, N + 1, beats * bars * lines, dtype=float))]

    def show(X, tag):
        q, parts = E.core(on, dur, X, scales, detail=True)
        Xs = (X - X.min()) / max(X.max() - X.min(), 1e-9)
        print(f"   {tag}: Q {q:.3f};  share of the worth by scale " + ", ".join(f"{k} {v[0] / max(sum(x[0] for x in parts.values()), 1e-9):.2f}" for k, v in parts.items())
              + ";  share of the effort " + ", ".join(f"{v[1] / max(sum(x[1] for x in parts.values()), 1e-9):.2f}" for v in parts.values()))
        print("      bars (0-9): " + " | ".join(" ".join(str(int(round(9 * Xs[b * beats:(b + 1) * beats].mean()))) for b in range(l * bars, (l + 1) * bars)) for l in range(lines * secs)))
        print("      beats of the first four bars: " + " | ".join(" ".join(str(int(round(9 * v))) for v in Xs[b * beats:(b + 1) * beats]) for b in range(4)))

    print("\nC. every scale at once, on a bare grid of", N, "beats:")
    F = E.field_grid(beats, bars, lines, secs)
    show(F, "the solver's field")
    for seed in (1, 2, 3):
        rng = random.Random(seed)
        X = np.array([rng.random() for _ in range(N)])
        q = E.core(on, dur, X, scales)
        for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30000):
            Y = X.copy()
            k = rng.randrange(N)
            if rng.random() < 0.3:                                # move a whole bar or line
                w = rng.choice((beats, beats * bars))
                a = (k // w) * w
                Y[a:a + w] = np.clip(Y[a:a + w] + rng.gauss(0, 0.15), 0, 1)
            else:
                Y[k] = min(1.0, max(0.0, Y[k] + rng.gauss(0, 0.2)))
            q2 = E.core(on, dur, Y, scales)
            if q2 >= q:
                X, q = Y, q2
        show(X, f"blind climb, seed {seed}")
    rng = random.Random(9)
    X = F.copy(); q = E.core(on, dur, X, scales)
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30000):
        Y = X.copy(); k = rng.randrange(N)
        Y[k] = min(1.0, max(0.0, Y[k] + rng.gauss(0, 0.1)))
        q2 = E.core(on, dur, Y, scales)
        if q2 >= q:
            X, q = Y, q2
    show(X, "climbed on from the solver's field")


def part_d():
    """D. What lowers Q, on the bare grid: the field with one thing taken away at a time."""
    beats, bars, lines, secs = 4, 4, 4, 4
    N = beats * bars * lines * secs
    on, dur = np.arange(N, dtype=float), np.ones(N)
    scales = [("bar", np.arange(0, N + 1, beats, dtype=float)), ("line", np.arange(0, N + 1, beats * bars, dtype=float)),
              ("section", np.arange(0, N + 1, beats * bars * lines, dtype=float))]
    J = E.journey
    def build(note=1, bar=1, line=1, sec=1, flip=False, shape=None):
        j = (lambda n, hl=True: J(n, hl)[::-1].copy()) if flip else (lambda n, hl=True: J(n, hl))
        if shape == "arch":
            j = lambda n, hl=True: (lambda a: a / np.sqrt((np.clip(a, 0, None) ** 2).mean()) * E.rate(n) ** (1 / (2 - E.P_WORTH)))(np.sin(np.pi * (np.arange(n) + 0.5) / n) - np.sin(np.pi * (np.arange(n) + 0.5) / n).mean())
        T = note * np.tile(j(beats, False), N // beats)
        T = T + bar * np.repeat(np.tile(j(bars), lines * secs), beats)
        T = T + line * np.repeat(np.tile(j(lines), secs), beats * bars)
        T = T + sec * np.repeat(j(secs), beats * bars * lines)
        return T - T.min()
    rng = random.Random(4)
    rows = [("the field: a journey at every scale, alike in size, each rising to its return", build()),
            ("no journey of sections (the song as a whole goes nowhere)", build(sec=0)),
            ("no journey of lines within the section", build(line=0)),
            ("no journey of bars within the line", build(bar=0)),
            ("journeys only inside the bar (nothing above the bar)", build(bar=0, line=0, sec=0)),
            ("journeys only of sections (nothing below)", build(note=0, bar=0, line=0)),
            ("the sections' journey three times the size of the others", build(sec=3)),
            ("the journeys inside the bar a third the size of the others", build(note=1 / 3)),
            ("every journey an even arch (top in the middle) instead of a rise to the return", build(shape="arch")),
            ("the field walked backwards", build()[::-1].copy()),
            ("the same values in a random order of beats", np.array(rng.sample(list(build()), N))),
            ("the same values, the bars in a random order", np.concatenate([build()[b * beats:(b + 1) * beats] for b in rng.sample(range(N // beats), N // beats)]))]
    top = E.core(on, dur, rows[0][1], scales)
    print("\nD. What lowers Q, on a bare grid of 4 beats x 4 bars x 4 lines x 4 sections (Q; share of the field's Q):")
    for nm, X in rows:
        q = E.core(on, dur, X, scales)
        print(f"   {q:5.3f}  {q / top:4.2f}   {nm}")


def part_e():
    """E. Songs the solver writes: does damage lower Q? how far apart do two of them stand?"""
    sys.path.append("/tmp/yard")
    import path_test as PT
    rng = random.Random(11)
    songs = [E.write(o, 3000 + i, key=i % 5) for i in range(20) for o in ("AABA", "ABABCB")]
    gen = [PT.GEN_H(70_000_000 + i) for i in range(40)]
    print("\nE. Songs the solver writes (40), against the yardstick generator's songs (40):")
    for which in (("pitch",), ("length",), ("chord",), ("pitch", "length", "chord")):
        lw = np.mean([E.Q(PT.damage(s, rng, which)) < E.Q(s) for s in songs])
        lg = np.mean([E.Q(PT.damage(s, rng, which)) < E.Q(s) for s in gen])
        print(f"   the yardstick's gross damage to {'+'.join(which):20s} lowers Q on {lw:.2f} of the written songs, {lg:.2f} of the generator's")
    for nm, f in (("sections shuffled", PT.shuffle_sections), ("lines shuffled inside sections", PT.shuffle_lines)):
        r = [(f(s, rng), s) for s in songs]
        print(f"   {nm:32s} lowers Q on {np.mean([E.Q(a) < E.Q(s) for a, s in r if a is not None]):.2f} of the written songs")
    print(f"   walked backwards                 lowers Q on {np.mean([E.Q(PT.backwards(s)) < E.Q(s) for s in songs]):.2f} of the written songs")
    d = lambda a, b: PT.DIST_H(PT.SHAPE_H(a), PT.SHAPE_H(b))[0]
    same = np.mean([d(songs[i], songs[i + 2]) for i in range(0, 36, 4)])
    print(f"   two written songs of one order stand {same:.3f} apart by the yardstick's shape; two generator songs {np.mean([d(gen[i], gen[i + 1]) for i in range(0, 40, 2)]):.3f}")
    parts = np.array([PT.DIST_H(PT.SHAPE_H(songs[i]), PT.SHAPE_H(songs[i + 2]))[1] for i in range(0, 36, 4)]).mean(0)
    partg = np.array([PT.DIST_H(PT.SHAPE_H(gen[i]), PT.SHAPE_H(gen[i + 1]))[1] for i in range(0, 40, 2)]).mean(0)
    print("   part by part (written / generator): " + ", ".join(f"{n} {a:.2f}/{b:.2f}" for n, a, b in zip(PT.PART_NAMES_H, parts, partg)))


def part_f():
    """F. How many units to a journey, when the song's length is given? The law of shares gives the ceiling
    Q_max = (sum over scales of a(n)^(2/(2-p)))^((2-p)/2) = a(n) x (number of scales)^((2-p)/2), and a song of T beats
    holds ln T / ln n scales of n units. So n is best where a(n) / (ln n)^((2-p)/2) is greatest."""
    print("\nF. a(n) / (ln n)^((2-p)/2): what a journey of n units (n - 1 away, one home) is worth once the number of scales")
    print("   that fit a song of given length is counted:")
    print("   p      " + "  ".join(f"n={n:<2d} " for n in (2, 3, 4, 5, 6, 8, 12, 16)))
    for p in (1.1, 1.2, 1.3, 1.4, 1.5, 1.7):
        print(f"   {p:.1f}   " + "  ".join(f"{E.rate(n, p) / math.log(n) ** ((2 - p) / 2):5.3f}" for n in (2, 3, 4, 5, 6, 8, 12, 16)))
    print("   The same, read directly on bare grids of one length (4096 units), a journey of n units at every scale (p = 1.3):")
    for n, depth in ((2, 12), (4, 6), (8, 4), (16, 3), (64, 2)):
        N = n ** depth
        on, dur = np.arange(N, dtype=float), np.ones(N)
        scales = [(f"s{k}", np.arange(0, N + 1, n ** k, dtype=float)) for k in range(1, depth)]
        X = np.zeros(N)
        for k in range(depth):
            X = X + np.repeat(np.tile(E.journey(n), N // n ** (k + 1)), n ** k)
        q = E.core(on, dur, X, scales)
        print(f"      n = {n:2d}, {depth:2d} scales: Q {q:.3f};   the law of shares says {E.rate(n) * depth ** ((2 - E.P_WORTH) / 2):.3f}")



def part_g():
    """G. The spectrum of the path, and how closely written notes follow the field."""
    sys.path.append("/tmp/yard")
    import path_test as PT

    def slope(x):
        x = np.asarray(x, float) - np.mean(x)
        P = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x))
        bands, lo = [], 1
        while lo < len(f) - 1:
            hi = min(2 * lo, len(f)); bands.append((np.mean(f[lo:hi]), np.mean(P[lo:hi]))); lo = hi
        b = np.array(bands)
        return np.polyfit(np.log(b[:, 0]), np.log(b[:, 1]), 1)[0]

    def beat_path(song):
        on, dur, X, _ = E.path(song)
        out = np.zeros(int(dur.sum()))
        for o, d, x in zip(on, dur, X.sum(1) if X.ndim == 2 else X):          # the sum of the streams
            out[int(o):min(len(out), int(math.ceil(o + d - 1e-9)))] = x
        return out

    w = [slope(beat_path(E.write("ABABCB", 4000 + i))) for i in range(20)]
    g = [slope(beat_path(PT.GEN_H(70_000_000 + i))) for i in range(40)]
    rng = np.random.default_rng(0)
    print("\nG. The slope of the path's spectrum by octave bands (1/f would be -1; white noise 0):")
    print(f"   the solver's field, 256 beats: {slope(E.field_grid(4, 4, 4, 4)):.2f};  written songs' paths: {np.mean(w):.2f} (sd {np.std(w):.2f});"
          f"  the generator's songs: {np.mean(g):.2f} (sd {np.std(g):.2f});  white noise: {np.mean([slope(rng.normal(size=256)) for _ in range(50)]):.2f}")
    cs = []
    F = E.section_field()
    Fg = E.grounded(F, F, float(F.max()))
    for seed in range(20):
        cs.append(np.corrcoef(beat_path(E.write("A", 5000 + seed))[:len(F)], Fg)[0, 1])
    print(f"   written notes against the field on its ground, beat by beat, one section, 20 songs: correlation {np.mean(cs):.2f} (sd {np.std(cs):.2f})")



def part_h():
    """H. The streams: the breadth law on a bare grid (4 x 4 x 4 x 4)."""
    N = 256
    on, dur = np.arange(N, dtype=float), np.ones(N)
    sc = [("bar", np.arange(0, N + 1, 4.0)), ("line", np.arange(0, N + 1, 16.0)), ("section", np.arange(0, N + 1, 64.0))]
    F = E.field_grid(4, 4, 4, 4)
    one = E.core(on, dur, F, sc)
    print("\nH. The streams, on a bare grid of 256 beats (Q; the breadth law says L^(p/2) x one stream for L streams in step):")
    print(f"   one stream: {one:.3f}")
    for L in (2, 3, 4):
        print(f"   {L} streams in step, alike in size: {E.core(on, dur, np.tile(F[:, None] / L, (1, L)), sc):.3f};  the law says {L ** (E.P_WORTH / 2) * one:.3f}")
    print(f"   two streams in step, one four times the other: {E.core(on, dur, np.column_stack([0.8 * F, 0.2 * F]), sc):.3f}")
    print("   two streams alike, the second late by one beat: %.3f;  by one bar: %.3f;  by one line: %.3f" % tuple(E.core(on, dur, np.column_stack([F / 2, np.roll(F, k) / 2]), sc) for k in (1, 4, 16)))
    A = np.tile(E.journey(4, False), 64) + np.repeat(np.tile(E.journey(4), 16), 4)
    B = np.repeat(np.tile(E.journey(4), 4), 16) + np.repeat(E.journey(4), 64)
    print(f"   two streams, one carrying the journeys of beats and bars, the other those of lines and sections: {E.core(on, dur, np.column_stack([A, B]), sc):.3f}")


if __name__ == "__main__":
    part_d(); part_e(); part_f(); part_g(); part_h()
