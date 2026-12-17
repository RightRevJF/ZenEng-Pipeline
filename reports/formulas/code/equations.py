"""EQUATIONS.md as code: the one quantity (Q), and the solver that writes a song by it (formulas window, 17 Dec 2026).
For the path yardstick: python3 path_test.py --measure <this file>  (it defines P = Q).
Made-up songs only. The ladders and the account are MOTION's (motion_path.py); what is new is said here.

THE QUANTITY Q (EQUATIONS.md part 2).
  account(Z): one store, conserved; a fall pays out its share; reading = sum of paid^p / (cost x memory)^(p/2), 0..1.
  Scales: a journey at one scale is one step of the next. The units are: the note; the bar; RHO bars; RHO^2 bars ...
  At each scale the path is read in that scale's units, and HOME IS WHERE THE LARGER JOURNEY STANDS: each unit's mean
  distance less the mean of the unit of the next scale that holds it (the top scale: less the song's mean). Only the
  stretches above that home are journeys.
  Q = the mean of the readings over the scales.
  NEW against motion_path.py: the scales step by RHO, not by 2 (with 2, no journey at any scale could be longer than
  one unit, so nothing could rise toward a return; found when the first solver's songs read BELOW random ones).
CONSTANTS: P_WORTH (how fast a return's worth grows; more than 1 is derived, the value is not known; 2 here);
  RHO = 4 (how many steps make a journey; EQUATIONS.md part 5 ties it to P_WORTH; not known; 4 here);
  the memory's exponent 0.5 and one-unit offset (borrowed).
"""
import math, random
import numpy as np
from motion_path import ladders, FIFTHS, SCALE

P_WORTH = 2.0
RHO = 4


def account(Z, dur=None, p=None):
    p = P_WORTH if p is None else p
    Z = np.asarray(Z, dtype=float)
    n = len(Z)
    if n < 3:
        return None
    dur = np.ones(n) if dur is None else np.asarray(dur, dtype=float)
    on = np.concatenate([[0.0], np.cumsum(dur)[:-1]])
    end = on + dur
    T = float(end[-1])
    Z = Z - Z.min()
    cost = float((Z * Z * dur).sum())
    if cost <= 0:
        return None
    kept = np.zeros(n); kept[0] = 1.0
    worth, j = 0.0, 1
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top, e = j - 1, j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1
            kept[j:e] = 1.0
            r = on[e]
            wk = 2.0 * (np.sqrt(r - on[:e] + 1.0) - np.sqrt(r - end[:e] + 1.0))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            worth += (held * share) ** p
            kept[:e] *= (1.0 - share)
            kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0
            j += 1
    return worth / (cost * math.log(T + 1.0)) ** (p / 2)


def _blocks(ev, size, nb):
    acc = np.zeros(nb)
    for row in ev:
        a, e, x = row[0], row[0] + row[1], sum(row[2:])
        while a < e - 1e-12:
            b = int(a // size)
            if b >= nb:
                break
            step = min(e, (b + 1) * size) - a
            acc[b] += x * step
            a += step
    return acc / size


def readings(song, rho=None):
    rho = RHO if rho is None else rho
    ev = ladders(song)
    out = {}
    if len(ev) < 3:
        return out
    bar = float(song["beats"])
    T = ev[-1][0] + ev[-1][1]
    nbar = int(T // bar)
    if nbar < 4:
        return out
    units, u = [1], rho
    while nbar // u >= 4:
        units.append(u); u *= rho
    means = {u: _blocks(ev, u * bar, nbar // u) for u in units}
    song_mean = float(sum(sum(r[2:]) * r[1] for r in ev) / T)
    z, dur = [], []
    for row in ev:                                               # the notes, against the bar they lie in
        k = int(row[0] // bar)
        if k < nbar:
            z.append(max(sum(row[2:]) - means[1][k], 0.0)); dur.append(row[1])
    r = account(z, dur)
    if r is not None:
        out["notes"] = r
    for i, u in enumerate(units):
        Y = means[u]
        if i + 1 < len(units):
            parent = np.repeat(means[units[i + 1]], rho)[:len(Y)]
            Y = Y[:len(parent)]
        else:
            parent = np.full(len(Y), song_mean)
        r = account(np.clip(Y - parent, 0.0, None))
        if r is not None:
            out[f"{u} bar"] = r
    return out


def Q(song):
    r = readings(song)
    return float(np.mean(list(r.values()))) if r else 0.0


P = Q


# ------------------------------------------------------------------ the solver (EQUATIONS.md part 4)
BY_FIFTHS = {}
for _deg, _k in FIFTHS.items():
    BY_FIFTHS.setdefault(_k, []).append(_deg)


def _journey(n, home_last=True):
    """one journey over n units of which one is home: the others rise toward the return as the mirror of memory.
    (What the quantity itself asks for: found by climbing it blindly, equations_best_field.py. My first field put
    the farthest unit last and the fall in the NEXT journey; its songs read below random ones.)"""
    away = (n - 1 - np.arange(n - 1)) ** -0.5
    r = np.concatenate([away, [0.0]]) if home_last else np.concatenate([[0.0], away])
    return (r - r.mean()) / r.std()


def field(nbars, beats=4, rho=None):
    """how far from home the song should stand at every beat: the same journey at every scale, each riding on the next.
    In the bar the first beat is home (the bar's own ladder says so); at every larger scale the last unit is home,
    so that the song ends at home at every scale at once."""
    rho = RHO if rho is None else rho
    N = nbars * beats
    T = np.tile(_journey(beats, home_last=False), nbars).astype(float)
    u = 1
    while u * rho <= nbars and nbars // (u * rho) >= 2:
        T += np.repeat(np.tile(_journey(rho), nbars // (u * rho) + 1), u * beats)[:N]
        u *= rho
    top = int(math.ceil(nbars / u))
    if top >= 3:
        T += np.repeat(_journey(top), u * beats)[:N]
    T -= T.min()
    T[-1] = 0.0
    return T / T.max()


def write(frame, seed, key=0, beats=4, far=7.0):
    """frame = [(kind, bars), ...]. Sections of one kind are sung to the same notes (a listener needs the hearings),
    so each kind is written once, to the mean of the field over the places it stands."""
    rng = random.Random(seed)
    nbars = sum(b for _, b in frame)
    T = field(nbars, beats) * far                                # the cost limit sets how far the farthest point is
    starts, a = {}, 0
    for kind, bars in frame:
        starts.setdefault(kind, []).append(a); a += bars * beats
    made, sections, a = {}, [], 0
    for idx, (kind, bars) in enumerate(frame):
        last = idx == len(frame) - 1
        if kind in made and not last:
            sections.append(made[kind]); a += bars * beats; continue
        tgt = np.mean([T[s:s + bars * beats] for s in starts[kind]], axis=0) if not last else T[a:a + bars * beats]
        lines, chords = [], []
        pitch = rng.choice((0, 2, 4))
        for ph in range(0, bars, 2):
            ln, ch = [], []
            for b in range(min(2, bars - ph)):
                o = (ph + b) * beats
                end_of_song = last and o + beats >= bars * beats
                hk = 0 if end_of_song else min(4, int(round(0.45 * float(tgt[o:o + beats].mean()))))
                root = rng.choice(BY_FIFTHS.get(hk, [0]))
                ch.append((beats, root))
                u = 0.0
                while u < beats - 1e-9:
                    d = min(rng.choice((0.5, 0.5, 1.0, 1.0, 1.0, 2.0)), beats - u)
                    pos = u % beats
                    bar_l = 0 if pos < 1e-9 else 1 if abs(pos - round(pos)) < 1e-9 else 2
                    want = float(tgt[min(len(tgt) - 1, o + int(u))]) - hk - bar_l
                    cands = []
                    for step in (-2, -1, 0, 1, 2):               # the voice moves by steps, within its range
                        dg = pitch + step
                        if abs(dg) > 6:
                            continue
                        d7 = dg % 7
                        cands.append((abs(min(d7, 7 - d7) + (0 if (d7 - root) % 7 in (0, 2, 4) else 1) - want) + 0.15 * abs(step) + 0.6 * rng.random(), dg))
                    pitch = min(cands)[1]
                    if end_of_song and u + d >= beats - 1e-9:
                        pitch = 7 * round(pitch / 7)             # the last note is home
                    ln.append((d, 60 + key + 12 * (pitch // 7) + SCALE[pitch % 7]))
                    u += d
            lines.append(ln); chords.append(ch)
        sec = {"kind": kind, "lines": lines, "chords": chords}
        made.setdefault(kind, sec)
        sections.append(sec)
        a += bars * beats
    return {"key": key, "beats": beats, "sections": [dict(s) for s in sections]}


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/tmp/yard")
    import path_test as PT
    frames = {"V C V C B C (48 bars)": [("V", 8), ("C", 8), ("V", 8), ("C", 8), ("B", 8), ("C", 8)],
              "A A B A (32 bars)": [("A", 8), ("A", 8), ("B", 8), ("A", 8)],
              "through-written (32 bars)": [("s1", 8), ("s2", 8), ("s3", 8), ("s4", 8)]}
    T = field(32)
    print("The field for 32 bars, bar by bar (0 to 9):  " + " ".join(str(int(round(9 * T[i:i + 4].mean()))) for i in range(0, len(T), 4)))
    gen = [PT.GEN_H(70_000_000 + i) for i in range(60)]
    gq = [Q(s) for s in gen]
    gb = [Q(PT.backwards(s)) for s in gen]
    print(f"\nQ on 60 songs of the yardstick's generator: mean {np.mean(gq):.3f}, sd {np.std(gq):.3f};  the same songs backwards {np.mean(gb):.3f}")
    for nm, fr in frames.items():
        songs = [write(fr, 1000 + i, key=i % 5) for i in range(40)]
        v = np.array([Q(s) for s in songs]); bk = np.array([Q(PT.backwards(s)) for s in songs])
        d = [PT.DIST_H(PT.SHAPE_H(songs[i]), PT.SHAPE_H(songs[i + 1]))[0] for i in range(0, 40, 2)]
        print(f"  written by the equations, {nm:26s}: Q mean {v.mean():.3f} sd {v.std():.3f};  above the generator's mean on {np.mean(v > np.mean(gq)):.2f};"
              f"  lower when walked backwards on {np.mean(bk < v):.2f} (mean {bk.mean():.3f});  two songs of one frame stand {np.mean(d):.3f} apart")
    print(f"  (two generator songs stand {np.mean([PT.DIST_H(PT.SHAPE_H(gen[i]), PT.SHAPE_H(gen[i + 1]))[0] for i in range(0, 40, 2)]):.3f} apart)")
    s = write(frames["through-written (32 bars)"], 1003)
    print("\nOne written song, scale by scale:", {k: round(float(x), 3) for k, x in readings(s).items()})
