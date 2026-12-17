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

def probes():
    n = nursery()
    return {"nursery": n, "vamp": vamp(), "two_chord": two_chord(), "through": through(), "ends_away": ends_away(),
            "noise": noise(), "tempo_60": {**copy.deepcopy(n), "bpm": 60}, "tempo_180": {**copy.deepcopy(n), "bpm": 180},
            "retro": PT.backwards(n)}

def selfcheck():
    ok = True
    for name, s in probes().items():
        for sec in s["sections"]:
            for ln, ch in zip(sec["lines"], sec["chords"]):
                if abs(sum(d for d, _ in ln) - sum(d for d, _ in ch)) > 1e-9: print("misaligned", name); ok = False
                if abs(sum(d for d, _ in ln) % B) > 1e-9: print("not whole bars", name); ok = False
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
