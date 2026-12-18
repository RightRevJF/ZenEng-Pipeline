"""Checks of EQUATIONS version 2 (the return foreseen) on bare paths and on the solver's own songs.
Formulas window, 17 Dec 2026. Expectations: equations_v2_expected.txt, committed before any of these ran.
C. Every scale at once: the field against blind climbs (4 beats x 4 bars x 4 lines x 2 sections, 120 beats a minute).
D. What lowers Q on a bare grid of four scales.
E. The solver's songs: does it solve Q? (Not evidence FOR Q: test songs, EQUATIONS_CHECK, 19:51.)
G. The spectrum of the field and of written songs' paths.
S. The best journey at each scale, and the law of shares.
"""
import math, random, sys
import numpy as np
import equations as E

H = E.span()


def grid(beats, bars, lines, secs):
    N = beats * bars * lines * secs
    on, dur = np.arange(N, dtype=float), np.ones(N)
    sc = [("bar", np.arange(0, N + 1, beats, dtype=float)), ("line", np.arange(0, N + 1, beats * bars, dtype=float)),
          ("section", np.arange(0, N + 1, beats * bars * lines, dtype=float))]
    return N, on, dur, sc


def part_s():
    print("S. The best journey at each scale (0 to 9; the last unit is home), what it returns for its effort, and its share:")
    rows = [("beats in a bar (4)", 4, 1), ("bars in a line (4)", 4, 4), ("lines in a section (4)", 4, 16), ("sections in a song (4)", 4, 64),
            ("sections in a song (6)", 6, 64), ("beats in a bar (3)", 3, 1), ("lines in a section (2)", 2, 16)]
    e = 2 / (2 - E.P_WORTH)
    for nm, n, u in rows:
        z = E.best_shape(n, u)
        print(f"   {nm:24s} unit {u / H:5.3f} H   " + " ".join(str(int(round(9 * v))) for v in z) + f"   a = {E.rate(n, unit=u):.3f}")
    a = [E.rate(4, unit=u) for u in (1, 4, 16, 64)]
    print("   law of shares for 4 x 4 x 4 x 4: " + ", ".join(f"{x ** e / sum(y ** e for y in a):.2f}" for x in a) + f";  ceiling {sum(x ** e for x in a) ** (1 / e):.3f}")


def part_c(iters=20000):
    beats, bars, lines, secs = 4, 4, 4, 2
    N, on, dur, sc = grid(beats, bars, lines, secs)

    def show(X, tag):
        q, parts = E.core(on, dur, X, sc, detail=True, H=H)
        tc = sum(v[1] for v in parts.values())
        Xs = (X - X.min()) / max(X.max() - X.min(), 1e-9)
        print(f"   {tag}: Q {q:.3f};  share of the effort " + ", ".join(f"{k} {v[1] / tc:.2f}" for k, v in parts.items()))
        print("      bars (0-9): " + " | ".join(" ".join(str(int(round(9 * Xs[b * beats:(b + 1) * beats].mean()))) for b in range(l * bars, (l + 1) * bars)) for l in range(lines * secs)))
        print("      beats of the first four bars: " + " | ".join(" ".join(str(int(round(9 * v))) for v in Xs[b * beats:(b + 1) * beats]) for b in range(4)))

    def climb(X, seed, sd):
        rng = random.Random(seed); q = E.core(on, dur, X, sc, H=H)
        for _ in range(iters):
            Y = X.copy(); k = rng.randrange(N)
            if rng.random() < 0.3:
                w = rng.choice((beats, beats * bars)); a0 = (k // w) * w
                Y[a0:a0 + w] = np.clip(Y[a0:a0 + w] + rng.gauss(0, sd), 0, 1)
            else:
                Y[k] = min(1.0, max(0.0, Y[k] + rng.gauss(0, sd)))
            q2 = E.core(on, dur, Y, sc, H=H)
            if q2 >= q:
                X, q = Y, q2
        return X
    print(f"\nC. Every scale at once, on a bare grid of {N} beats:")
    e = 2 / (2 - E.P_WORTH); a = [E.rate(4, unit=1), E.rate(4, unit=4), E.rate(4, unit=16), E.rate(2, unit=64)]
    print("   the law of shares says: " + ", ".join(f"{x ** e / sum(y ** e for y in a):.2f}" for x in a) + f";  ceiling {sum(x ** e for x in a) ** (1 / e):.3f}")
    F = E.field_grid(beats, bars, lines, secs); show(F, "the solver's field")
    for seed in (1, 2, 3):
        rng = random.Random(seed)
        show(climb(np.array([rng.random() for _ in range(N)]), seed, 0.15), f"blind climb from a random start, seed {seed}")
    show(climb(F.copy(), 9, 0.08), "climbed on from the solver's field")


def part_d():
    beats, bars, lines, secs = 4, 4, 4, 4
    N, on, dur, sc = grid(beats, bars, lines, secs)
    units = (1, beats, beats * bars, beats * bars * lines)

    def build(w=(1, 1, 1, 1), flip=False, v1=False):
        def j(n, u, hl=True):
            r = E.journey(n, hl, unit=u, H=H, s=0.0 if v1 else None)
            return r[::-1].copy() if flip else r
        T = w[0] * np.tile(j(beats, units[0], False), N // beats)
        T = T + w[1] * np.repeat(np.tile(j(bars, units[1]), lines * secs), beats)
        T = T + w[2] * np.repeat(np.tile(j(lines, units[2]), secs), beats * bars)
        T = T + w[3] * np.repeat(j(secs, units[3]), beats * bars * lines)
        return T - T.min()
    rng = random.Random(4)
    base = build()
    rows = [("the field: each scale's best journey, sized by the law of shares", base),
            ("version 1's field (a slow rise and a return at once, at every scale, alike in size)", build(v1=True)),
            ("no journey of sections", build((1, 1, 1, 0))), ("no journey of lines within the section", build((1, 1, 0, 1))),
            ("no journey of bars within the line", build((1, 0, 1, 1))), ("no journey inside the bar", build((0, 1, 1, 1))),
            ("journeys only inside the bar", build((1, 0, 0, 0))), ("journeys only of sections", build((0, 0, 0, 1))),
            ("every scale's journey turned round in time", build(flip=True)),
            ("the field walked backwards", base[::-1].copy()),
            ("the same values, the bars in a random order", np.concatenate([base[b * beats:(b + 1) * beats] for b in rng.sample(range(N // beats), N // beats)])),
            ("the same values in a random order of beats", np.array(rng.sample(list(base), N)))]
    top = E.core(on, dur, rows[0][1], sc, H=H)
    print("\nD. What lowers Q, on a bare grid of 4 beats x 4 bars x 4 lines x 4 sections (Q; share of the field's Q):")
    for nm, X in rows:
        q = E.core(on, dur, X, sc, H=H)
        print(f"   {q:5.3f}  {q / top:4.2f}   {nm}")
    for bpm in (60, 120, 180):
        Hb = E.SPAN_SEC * bpm / 60
        print(f"   the same field heard at {bpm} beats a minute: Q {E.core(on, dur, base, sc, H=Hb):.3f};  the field solved for that tempo: {E.core(on, dur, E.field_grid(beats, bars, lines, secs, bpm=bpm), sc, H=Hb):.3f}")


def part_e():
    sys.path.append("/tmp/yard")
    import path_test as PT
    rng = random.Random(11)
    songs = [E.write(o, 3000 + i, key=i % 5) for i in range(20) for o in ("AABA", "ABABCB")]
    gen = [PT.GEN_H(70_000_000 + i) for i in range(40)]
    gq = np.array([E.Q(s) for s in gen]); wq = np.array([E.Q(s) for s in songs])
    print("\nE. Does the solver solve Q? Songs it writes (40), against the yardstick generator's (40). NOT evidence for Q.")
    print(f"   Q: written {wq.mean():.3f} (sd {wq.std():.3f}); generator {gq.mean():.3f} (sd {gq.std():.3f})")
    for which in (("pitch",), ("length",), ("chord",), ("pitch", "length", "chord")):
        print(f"   gross damage to {'+'.join(which):20s} lowers Q on {np.mean([E.Q(PT.damage(s, rng, which)) < E.Q(s) for s in songs]):.2f} of the written songs, {np.mean([E.Q(PT.damage(s, rng, which)) < E.Q(s) for s in gen]):.2f} of the generator's")
    for nm, f in (("sections shuffled", PT.shuffle_sections), ("lines shuffled inside sections", PT.shuffle_lines)):
        r = [(f(s, rng), s) for s in songs]
        print(f"   {nm:32s} lowers Q on {np.mean([E.Q(a) < E.Q(s) for a, s in r if a is not None]):.2f} of the written songs")
    print(f"   walked backwards                 lowers Q on {np.mean([E.Q(PT.backwards(s)) < E.Q(s) for s in songs]):.2f} of the written songs, {np.mean([E.Q(PT.backwards(s)) < E.Q(s) for s in gen]):.2f} of the generator's")
    d = lambda a, b: PT.DIST_H(PT.SHAPE_H(a), PT.SHAPE_H(b))[0]
    print(f"   two written songs of one order stand {np.mean([d(songs[i], songs[i + 2]) for i in range(0, 36, 4)]):.3f} apart; two generator songs {np.mean([d(gen[i], gen[i + 1]) for i in range(0, 40, 2)]):.3f}")
    return songs, gen


def part_g(songs, gen):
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
        for o, d, x in zip(on, dur, X.sum(1)):
            out[int(o):min(len(out), int(math.ceil(o + d - 1e-9)))] = x
        return out
    w = [slope(beat_path(s)) for s in songs]; g = [slope(beat_path(s)) for s in gen]
    print("\nG. The slope of the path's spectrum by octave bands (1/f would be -1; white noise 0):")
    print(f"   the solver's field, 256 beats: {slope(E.field_grid(4, 4, 4, 4)):.2f};  written songs' paths: {np.mean(w):.2f} (sd {np.std(w):.2f});  the generator's songs: {np.mean(g):.2f} (sd {np.std(g):.2f})")
    F = E.section_field(); Fg = E.grounded(F, F, float(F.max()))
    cs = [np.corrcoef(beat_path(E.write("A", 5000 + seed))[:len(F)], Fg)[0, 1] for seed in range(20)]
    print(f"   written notes against the field on its ground, beat by beat, one section, 20 songs: correlation {np.mean(cs):.2f} (sd {np.std(cs):.2f})")


if __name__ == "__main__":
    part_s(); part_c(int(sys.argv[1]) if len(sys.argv) > 1 else 20000); part_d(); part_g(*part_e())
