"""EQUATIONS.md part 4: the equations solved, so that the solution is a song (formulas window, 17 Dec 2026).
Made-up songs written BY the equations; nothing here is evidence about music. The record form is the path yardstick's.

The order of solution (EQUATIONS.md part 4):
  1 the home and the frame ..... key, bar, the sections and their lengths (given: the writer's or the lyric's)
  2 the returns ................. where the path comes home at each scale (every phrase, every section, the end) and how
                                  much each is worth: the strengths are the leading eigenvector of the returns' overlap
                                  matrix (MOTION Derivation 4), so later and larger returns come out stronger
  3 the field ................... T(t) = sum over returns still ahead of strength x k(time to go): how far from home the
                                  song should stand at each beat (the mirror of memory, summed)
  4 the parts ................... the slow part of T goes to the harmony (bar by bar), the quick part to the tune, the
                                  tune against the chord, and the place in the bar (MOTION Derivation 5)
  5 the notes ................... ANY chords and notes whose distances from home meet the field are a solution: drawn
                                  at random among them, by steps (the voice), ending at home. Sections of one kind are
                                  given the same field and the same notes (the hearings a listener needs to hold them).
Different seeds give different songs on one field; different frames give different fields.
"""
import math, random
import numpy as np
from motion_path import FIFTHS, SCALE, P, readings

BY_FIFTHS = {}
for deg, k in FIFTHS.items():
    BY_FIFTHS.setdefault(k, []).append(deg)


def field(frame, beats=4):
    """frame = list of (kind, bars). Returns T on a beat grid, scaled to its own top = 1, and the section starts."""
    starts, a = [], 0
    for kind, bars in frame:
        starts.append(a); a += bars * beats
    N = a
    rets = []                                                     # (left home, came home) for every journey, in beats
    for (kind, bars), s in zip(frame, starts):
        for ph in range(0, bars, 2):                              # a phrase is two bars
            rets.append((s + ph * beats, s + min(ph + 2, bars) * beats))
        rets.append((s, s + bars * beats))                        # the section
    rets.append((0, N))                                           # the song
    t = np.arange(N) + 0.5
    B = np.array([np.where((t > s) & (t < r), (r - t + 1.0) ** -0.5, 0.0) for s, r in rets])
    M = B @ B.T
    q = np.abs(np.linalg.eigh(M)[1][:, -1])
    T = q @ B
    return T / T.max(), starts, rets, q


def write(frame, seed, key=0, beats=4, top=7.0):
    rng = random.Random(seed)
    T, starts, rets, q = field(frame, beats)
    T = T * top                                                   # the cost limit sets how far the farthest point is
    made = {}
    sections = []
    for (kind, bars), s in zip(frame, starts):
        if kind in made:                                          # a section of a kind already written is sung again
            sections.append(made[kind]); continue
        lines, chords = [], []
        pitch_deg = rng.choice((0, 2, 4))                         # start on a tone of the home chord
        octave = 0
        for ph in range(0, bars, 2):
            ln, ch = [], []
            for b in range(2):
                bar0 = s + (ph + b) * beats
                target = float(T[bar0:bar0 + beats].mean())
                last_bar_of_song = (bar0 + beats >= len(T))
                # the harmony takes the slow part: half of the bar's field, in whole fifths, home at the very end
                hk = 0 if last_bar_of_song else min(4, int(round(0.5 * target)))
                root = rng.choice(BY_FIFTHS.get(hk, [0]))
                ch.append((beats, root))
                u = 0.0
                while u < beats - 1e-9:
                    d = rng.choice((0.5, 0.5, 1.0, 1.0, 1.0, 2.0))
                    d = min(d, beats - u)
                    here = float(T[min(len(T) - 1, bar0 + int(u))])
                    pos = u % beats
                    bar_l = 0 if pos < 1e-9 else 1 if abs(pos - round(pos)) < 1e-9 else 2
                    want = here - hk - bar_l                      # what is left for the tune and the tune against the chord
                    best, cands = None, []
                    for step in (-2, -1, 0, 1, 2):                # the voice moves by steps
                        dg = pitch_deg + step
                        deg7 = dg % 7
                        tune_l = min(deg7, 7 - deg7)
                        between = 0 if (deg7 - root) % 7 in (0, 2, 4) else 1
                        if abs(dg) > 6:                           # the voice's range
                            continue
                        cands.append((abs(tune_l + between - want) + 0.15 * abs(step) + rng.random() * 0.6, dg))
                    pitch_deg = min(cands)[1]
                    if last_bar_of_song and u + d >= beats - 1e-9:
                        pitch_deg = 7 * round(pitch_deg / 7)      # the last note is home
                    m = 60 + key + 12 * (pitch_deg // 7) + SCALE[pitch_deg % 7]
                    ln.append((d, m))
                    u += d
            lines.append(ln); chords.append(ch)
        sec = {"kind": kind, "lines": lines, "chords": chords}
        made[kind] = sec
        sections.append(sec)
    return {"key": key, "beats": beats, "sections": [dict(s) for s in sections]}


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/tmp/yard")
    import path_test as PT, clone_test as CT
    frames = {"V C V C B C": [("V", 8), ("C", 8), ("V", 8), ("C", 8), ("B", 4), ("C", 8)],
              "A A B A": [("A", 8), ("A", 8), ("B", 8), ("A", 8)],
              "V V C V C": [("V", 8), ("V", 8), ("C", 8), ("V", 8), ("C", 8)]}
    T, starts, rets, q = field(frames["V C V C B C"])
    print("The field for V C V C B C, bar by bar (0 to 9):")
    print("  " + " ".join(str(int(round(9 * T[i:i + 4].mean()))) for i in range(0, len(T), 4)))
    gen = [P(PT.GEN_H(70_000_000 + i)) for i in range(60)]
    print(f"\nThe quantity (motion_path.P) on 60 made-up songs of the yardstick's generator: mean {np.mean(gen):.3f}, sd {np.std(gen):.3f}")
    for nm, fr in frames.items():
        songs = [write(fr, 1000 + i, key=i % 5) for i in range(40)]
        vals = [P(s) for s in songs]
        back = [P(PT.backwards(s)) for s in songs]
        d = []
        for i in range(0, 40, 2):
            d.append(PT.DIST_H(PT.SHAPE_H(songs[i]), PT.SHAPE_H(songs[i + 1]))[0])
        print(f"  written by the equations, frame {nm:12s}: P mean {np.mean(vals):.3f} sd {np.std(vals):.3f};  the same songs backwards {np.mean(back):.3f};"
              f"  above the generator's mean on {np.mean(np.array(vals) > np.mean(gen)):.2f};  two songs of one frame stand {np.mean(d):.3f} apart")
    g = [PT.GEN_H(70_000_000 + i) for i in range(40)]
    print(f"  (two generator songs stand {np.mean([PT.DIST_H(PT.SHAPE_H(g[i]), PT.SHAPE_H(g[i + 1]))[0] for i in range(0, 40, 2)]):.3f} apart)")
    s = write(frames["V C V C B C"], 1003)
    print("\nOne written song, scale by scale:", {k: round(float(v), 3) for k, v in readings(s).items()})
