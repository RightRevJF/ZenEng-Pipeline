"""Made-up counterexamples for the attack on each EQUATIONS set (ORDER_the_equations; READING_critic section 5).
Test songs, 17 Dec 2026. Written before any set of EQUATIONS was read. Made-up songs only; no song opened.

Each probe is a song in path_test's form (sections of lines with chords; roots as scale degrees from home) and asks one
question of a quantity Q. `--measure module.py` prints Q for each probe and its percentile among 200 of path_test's
bar-aligned made-up songs, so an author can see at once where a plain or odd song lands. The probes are not judged by me:
whether a plain tune SHOULD score low is the writer's to rule. What each probe asks is stated with it.

  nursery      a plain stepwise tune, two-bar phrases, I-V / V-I cadences every phrase, A A B A, quarter notes.
               Asks: does a perfectly regular path of departures and returns top the scale?
  vamp         one chord (I) for the whole song, a pentatonic riff over it, verse and chorus in register only.
               Asks: does a song that never leaves home harmonically fall to the bottom? (many loved songs are vamps)
  two_chord    I and IV alternating every bar, the tune moving over them. Asks the same, less strictly.
  through      through-composed: no line or section returns, harmony wanders through the diatonic chords, ends home.
               Asks: is a song with no return read as worse than one with returns, or only differently?
  ends_away    the nursery song with its last chord and note moved to V. Asks: what one ending away costs.
  noise        a bar-aligned random walk with random diatonic chords. Asks: does noise sit below the plain songs?
  tempo_pair   the nursery song with "bpm" 60 and 180 (the notes identical). Asks: does Q change with tempo, and
               should it? (READING_critic: tempo marks earworms.)
  retro        the nursery song backwards (path_test.backwards). Asks: is the plain path's reverse worse?
  Round 2 (18 Dec 04:0x, written before any reading of them):
  waltz        the nursery's shape in 3/4. Asks: does a measure built on 4/4 grids read a plain waltz fairly?
  chorus_transposed  the chorus is the verse up a fourth, chords and all. Asks: is moved matter known matter? (it is
               to a listener; a measure that compares pitch above home will call it new)
  riff_one_note  one riff in every section, each section changing one note. Asks: does a song of one idea, varied,
               read as a loop (low) or as a song (high)?
  Round 3 (18 Dec 13:2x, written before any reading of them):
  loop         Grok's maximiser made a song: the tune alternates home and the fifth on every beat, the chords I and V
               every two beats, every line the same. Asks: does the home-far loop read low, as it should?
  nursery_minor  the nursery's degrees on the natural minor scale, "mode": "minor" given. Asks: does a named mode read
               a plain minor tune as the plain major one?
  nursery_minor_unnamed  the same notes with no mode named. Asks what naming the mode is worth.
  Round 4 (18 Dec 14:5x, written before any reading of them):
  blues_major  a major blues: I, IV and V, the tune leaning on the flat third and flat seventh (held two beats), the
               major third passing. Asks: does a mode read from the notes call a major blues minor?
  minor_leading  a minor tune, "mode": "minor" named, cadencing on its raised seventh (held two beats), the minor third
               and sixth passing. Asks: does a mode read from the notes call a harmonic-minor tune major?
  Round 5 (18 Dec 18:3x, written before any reading of them):
  minor_sixth  a minor tune, mode named, that dwells on its minor sixth and third over i, iv and v. On the major ladder
               the sixth falls on the fifth, near home. Asks: does "the lower of two readings" under-pay a true minor?
  Round 6 (18 Dec 23:5x, written before any reading of them):
  grouped_4    the nursery's notes and chords exactly, grouped as two sections of four lines (A A | B A) in place of four
               sections of two. Asks: does how lines are grouped into sections, the notes unchanged, move Q?
  strophic     the nursery's verse sung three times, the second and third with one note of each line split in two (new
               words), and the chorus once. Asks: is a verse sung again to new words held as the same matter?
"""
import sys, json, copy, random, importlib.util
import numpy as np
import clone_test as CT
import path_test as PT

KEY, B = 0, 4                       # C major, 4/4; every probe is in one key so transposition is not a factor
def m(deg): return CT._deg2midi(deg, KEY)
def line(degs, durs=None, chords=None):
    durs = durs or [1] * len(degs)
    return [(d, m(g)) for d, g in zip(durs, degs)], chords

def song(sections, bpm=100):
    s = {"key": KEY, "beats": B, "bpm": bpm, "sections": []}
    for kind, lines in sections:
        s["sections"].append({"kind": kind, "lines": [l for l, _ in lines], "chords": [c for _, c in lines]})
    return s

def nursery():
    a1 = line([0, 1, 2, 0, 2, 3, 4, 4], chords=[(4, 0), (4, 4)])      # I | V (open)
    a2 = line([4, 3, 2, 1, 2, 1, 0, 0], chords=[(4, 4), (4, 0)])      # V | I (close)
    b1 = line([4, 5, 4, 3, 2, 3, 4, 4], chords=[(4, 3), (4, 0)])      # IV | I
    b2 = line([5, 4, 3, 2, 1, 2, 1, 1], chords=[(4, 3), (4, 4)])      # IV | V
    A = ("V", [a1, a2]); Bs = ("C", [b1, b2])
    return song([A, copy.deepcopy(A), Bs, copy.deepcopy(A)])

def vamp():
    pent = [0, 1, 2, 4, 5]
    riff = line([0, 2, 4, 2, 5, 4, 2, 0], chords=[(4, 0), (4, 0)])
    riff2 = line([4, 5, 7, 5, 4, 2, 4, 4], chords=[(4, 0), (4, 0)])
    hi = line([7, 7, 5, 4, 5, 4, 2, 0], chords=[(4, 0), (4, 0)])
    V = ("V", [riff, riff2]); C = ("C", [hi, hi])
    return song([V, C, copy.deepcopy(V), C, C])

def two_chord():
    l1 = line([0, 2, 4, 2, 3, 5, 3, 1], chords=[(4, 0), (4, 3)])
    l2 = line([2, 4, 2, 0, 3, 1, 0, 0], chords=[(4, 0), (4, 3)])
    l3 = line([4, 4, 5, 4, 5, 5, 3, 1], chords=[(4, 0), (4, 3)])
    V = ("V", [l1, l2]); C = ("C", [l3, l2])
    return song([V, C, copy.deepcopy(V), C])

def through(seed=5):
    rng = random.Random(seed); secs = []
    for k, kind in enumerate("VCBVC"):
        lines = []
        for j in range(2):
            degs = CT._walk(rng, 8, rng.randint(0, 6), -3, 10)
            r1, r2 = rng.randrange(7), rng.randrange(7)
            lines.append(line(degs, chords=[(4, r1), (4, r2)]))
        secs.append((kind + str(k), lines))     # every section its own kind: nothing returns
    s = song(secs)
    last = s["sections"][-1]; last["lines"][-1][-1] = (1, m(0)); last["chords"][-1][-1] = (4, 0)
    return s

def ends_away():
    s = nursery(); last = s["sections"][-1]
    last["lines"][-1][-1] = (1, m(4)); last["lines"][-1][-2] = (1, m(4)); last["chords"][-1][-1] = (4, 4)
    return s

def noise(seed=9):
    rng = random.Random(seed); secs = []
    for kind in "VCVC":
        lines = []
        for j in range(2):
            degs = [rng.randint(-3, 10) for _ in range(8)]
            lines.append(line(degs, chords=[(4, rng.randrange(7)), (4, rng.randrange(7))]))
        secs.append((kind, lines))
    return song(secs)

# ---- round 2 probes (18 Dec 04:0x, written before any reading of them on any set) ----
def waltz():
    """the nursery's shape in 3/4: lines of two bars of three beats"""
    def l(degs, ch): return [(d, m(g)) for d, g in zip([1] * 6, degs)], ch
    a1 = l([0, 1, 2, 2, 3, 4], [(3, 0), (3, 4)]); a2 = l([4, 3, 2, 1, 1, 0], [(3, 4), (3, 0)])
    b1 = l([4, 5, 4, 3, 2, 4], [(3, 3), (3, 0)]); b2 = l([5, 4, 3, 2, 1, 1], [(3, 3), (3, 4)])
    s = {"key": KEY, "beats": 3, "bpm": 100, "sections": []}
    for kind, lines in [("V", [a1, a2]), ("V", [a1, a2]), ("C", [b1, b2]), ("V", [a1, a2])]:
        s["sections"].append({"kind": kind, "lines": [copy.deepcopy(x) for x, _ in lines], "chords": [copy.deepcopy(c) for _, c in lines]})
    return s

def chorus_transposed():
    """the chorus is the verse moved up a fourth (three scale degrees), its chords moved with it"""
    v1 = line([0, 1, 2, 0, 2, 3, 4, 4], chords=[(4, 0), (4, 4)]); v2 = line([4, 3, 2, 1, 2, 1, 0, 0], chords=[(4, 4), (4, 0)])
    up = lambda L: ([(d, m(_deg(mm) + 3)) for d, mm in L[0]], [(d, (r + 3) % 7) for d, r in L[1]])
    c1, c2 = up(v1), up(v2)
    return song([("V", [v1, v2]), ("C", [c1, c2]), ("V", [copy.deepcopy(v1), copy.deepcopy(v2)]), ("C", [c1, c2]), ("V", [v1, v2])])

def _deg(midi):
    pc = (midi - 60 - KEY); octv, r = divmod(pc, 12)
    return octv * 7 + max(i for i, v in enumerate(CT.SCALE) if v <= r)

def riff_one_note():
    """one two-bar riff over I and V, sung in every section; each section changes one note of it"""
    base = [0, 2, 4, 2, 4, 3, 1, 0]
    secs = []
    for k, (pos, step) in enumerate([(None, 0), (3, 1), (5, -1), (None, 0), (6, 1)]):
        degs = list(base)
        if pos is not None: degs[pos] += step
        l1 = line(degs, chords=[(4, 0), (4, 4)])
        secs.append(("V" if k % 2 == 0 else "C", [l1, copy.deepcopy(l1)]))
    return song(secs)

def metre_pair(beats):
    """the same notes and chords, read with a bar of 3 or of 4 (18 Dec 05:3x, a control for the waltz probe: only the bar
    grid differs). Lines of twelve quarter notes (whole bars in both), chords every six beats."""
    a = [0, 1, 2, 0, 2, 3, 4, 4, 3, 2, 1, 2]; b = [4, 3, 2, 1, 2, 1, 0, 1, 2, 1, 0, 0]
    c = [4, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 2]
    L = lambda degs, ch: ([(1, m(g)) for g in degs], ch)
    A = ("V", [L(a, [(6, 0), (6, 4)]), L(b, [(6, 4), (6, 0)])]); C = ("C", [L(c, [(6, 3), (6, 4)]), L(b, [(6, 4), (6, 0)])])
    s = {"key": KEY, "beats": beats, "bpm": 100, "sections": []}
    for kind, lines in [A, A, C, A]:
        s["sections"].append({"kind": kind, "lines": [copy.deepcopy(x) for x, _ in lines], "chords": [copy.deepcopy(y) for _, y in lines]})
    return s

SCALE_MINOR = [0, 2, 3, 5, 7, 8, 10]
def loop():
    l = line([0, 4] * 4, chords=[(2, 0), (2, 4), (2, 0), (2, 4)])
    return song([("V", [l, copy.deepcopy(l)]), ("C", [copy.deepcopy(l), copy.deepcopy(l)]),
                 ("V", [copy.deepcopy(l), copy.deepcopy(l)]), ("C", [copy.deepcopy(l), copy.deepcopy(l)])])

def in_minor(s, named):
    out = copy.deepcopy(s)
    for sec in out["sections"]:
        new = []
        for ln in sec["lines"]:
            row = []
            for d, mm in ln:
                if mm is None: row.append((d, mm)); continue
                off = mm - 60 - KEY; deg = 7 * (off // 12) + CT.SCALE.index(off % 12)
                row.append((d, 60 + KEY + 12 * (deg // 7) + SCALE_MINOR[deg % 7]))
            new.append(row)
        sec["lines"] = new
    if named: out["mode"] = "minor"
    return out

def lineM(pairs, chords):
    return [(d, 60 + KEY + st) for d, st in pairs], chords

def blues_major():
    a = lineM([(1, 0), (2, 3), (1, 4), (2, 7), (2, 10)], [(4, 0), (4, 0)])
    b = lineM([(1, 5), (2, 3), (1, 0), (2, 10), (2, 7)], [(4, 3), (4, 0)])
    c = lineM([(2, 7), (1, 10), (1, 7), (2, 3), (1, 4), (1, 0)], [(4, 4), (4, 0)])
    return song([("V", [a, b]), ("C", [c, b]), ("V", [copy.deepcopy(a), copy.deepcopy(b)]), ("C", [copy.deepcopy(c), copy.deepcopy(b)])])

def minor_leading():
    a = lineM([(1, 0), (1, 2), (1, 3), (1, 5), (2, 7), (2, 11)], [(4, 0), (4, 4)])
    b = lineM([(1, 8), (1, 7), (1, 5), (1, 3), (2, 2), (2, 0)], [(4, 3), (4, 0)])
    c = lineM([(1, 7), (1, 8), (2, 11), (1, 12), (1, 11), (2, 11)], [(4, 5), (4, 4)])
    s = song([("V", [a, b]), ("C", [c, b]), ("V", [copy.deepcopy(a), copy.deepcopy(b)]), ("C", [copy.deepcopy(c), copy.deepcopy(b)])])
    s["mode"] = "minor"; return s

def minor_sixth():
    a = lineM([(1, 0), (1, 3), (2, 8), (1, 7), (1, 8), (2, 3)], [(4, 0), (4, 3)])
    b = lineM([(1, 5), (1, 3), (2, 8), (1, 7), (1, 3), (2, 0)], [(4, 3), (4, 0)])
    c = lineM([(2, 8), (1, 7), (1, 5), (2, 3), (2, 8)], [(4, 3), (4, 4)])
    s = song([("V", [a, b]), ("C", [c, b]), ("V", [copy.deepcopy(a), copy.deepcopy(b)]), ("C", [copy.deepcopy(c), copy.deepcopy(b)])])
    s["mode"] = "minor"; return s

def strophic():
    a1 = line([0, 1, 2, 0, 2, 3, 4, 4], chords=[(4, 0), (4, 4)]); a2 = line([4, 3, 2, 1, 2, 1, 0, 0], chords=[(4, 4), (4, 0)])
    b1 = line([4, 5, 4, 3, 2, 3, 4, 4], chords=[(4, 3), (4, 0)]); b2 = line([5, 4, 3, 2, 1, 2, 1, 1], chords=[(4, 3), (4, 4)])
    def split(l, k):
        notes, ch = copy.deepcopy(l); d, mm = notes[k]; return notes[:k] + [(d / 2, mm), (d / 2, mm)] + notes[k + 1:], ch
    return song([("V", [a1, a2]), ("V", [split(a1, 2), split(a2, 4)]), ("C", [b1, b2]), ("V", [split(a1, 5), split(a2, 1)])])

def grouped_4():
    n = nursery(); secs = n["sections"]
    def join(a, b, kind): return {"kind": kind, "lines": copy.deepcopy(a["lines"] + b["lines"]), "chords": copy.deepcopy(a["chords"] + b["chords"])}
    out = copy.deepcopy(n); out["sections"] = [join(secs[0], secs[1], "V"), join(secs[2], secs[3], "C")]; return out

def probes():
    n = nursery()
    return {"nursery": n, "vamp": vamp(), "two_chord": two_chord(), "through": through(), "ends_away": ends_away(),
            "noise": noise(), "tempo_60": {**copy.deepcopy(n), "bpm": 60}, "tempo_180": {**copy.deepcopy(n), "bpm": 180},
            "retro": PT.backwards(n), "waltz": waltz(), "chorus_transposed": chorus_transposed(), "riff_one_note": riff_one_note(),
            "metre_3": metre_pair(3), "metre_4": metre_pair(4),
            "loop": loop(), "nursery_minor": in_minor(n, True), "nursery_minor_unnamed": in_minor(n, False),
            "blues_major": blues_major(), "minor_leading": minor_leading(),
            "minor_sixth": minor_sixth(), "strophic": strophic(), "grouped_4": grouped_4()}

def selfcheck():
    ok = True
    for name, s in probes().items():
        for sec in s["sections"]:
            for ln, ch in zip(sec["lines"], sec["chords"]):
                if abs(sum(d for d, _ in ln) - sum(d for d, _ in ch)) > 1e-9: print("misaligned", name); ok = False
                if abs(sum(d for d, _ in ln) % s["beats"]) > 1e-9: print("not whole bars", name); ok = False
    print("probes well formed" if ok else "probe fault"); return ok

def read(P, G=None, n_ref=200):
    ref = PT.songs(n_ref); rv = np.array([P(x) for x in ref]); out = {}
    for name, s in probes().items():
        v = float(P(s)); out[name] = {"Q": v, "percentile_among_made_up": float(np.mean(rv < v) * 100)}
    print(json.dumps(out, indent=1)); return out

if __name__ == "__main__":
    if sys.argv[1:2] == ["--selfcheck"]: selfcheck()
    elif sys.argv[1:2] == ["--measure"]:
        spec = importlib.util.spec_from_file_location("q", sys.argv[2]); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        read(mod.P)
