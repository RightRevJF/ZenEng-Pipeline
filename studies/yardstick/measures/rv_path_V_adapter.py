"""Research vectors' PATH value (PATH.md section 6, research-vectors ea840543, path/expectation_path.py unchanged), set on
path_test.py by test songs. MY adapter, written before any reading:
  P(song) = sum over the three scales of JOURNEY (2, 8, 32 beats; equal weights, as PATH.md says) + the three PULLs.
  Song form: melody (onset, length, midi) from the sounding notes; chords (onset, length, root pitch class, quality) with
  the diatonic triad's quality (I, IV, V major; ii, iii, vi minor; vii read as minor, their table having no diminished).
  END has no stated threshold, so it is not used as a floor; its share of songs ending near home is printed by hand.
  Their metre profile is 4/4 only, so G keeps songs of four beats (and the stand-in floor). Rests are skipped.
  Clone test scaled for time, said: 20 seeds, 50 steps x 8 candidates (about 0.08 s a reading).
Set RVP_DIR to a folder holding expectation_path.py copied unchanged from research-vectors ea840543."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import path_test as PT
_s = importlib.util.spec_from_file_location("ep", os.path.join(os.environ.get("RVP_DIR", "/tmp/rvp"), "expectation_path.py"))
EP = importlib.util.module_from_spec(_s); _s.loader.exec_module(EP)
QUAL = {0: "", 1: "m", 2: "m", 3: "", 4: "", 5: "m", 6: "m"}

def to_theirs(song):
    mel, har, t = [], [], 0.0; key = song["key"]
    for sec in song["sections"]:
        for ln, chs in zip(sec["lines"], sec["chords"]):
            u = 0.0
            for d, m in ln:
                if m is not None: mel.append((t + u, d, m))
                u += d
            v = 0.0
            for d, r in chs:
                if r is not None: har.append((t + v, d, (key + PT.SCALE[r]) % 12, QUAL[r]))
                v += d
            t += u
    return EP.song(mel, har, song["beats"])

def read_all(song): return EP.read(to_theirs(song))
def P(song):
    r = read_all(song)
    return float(sum(r["JOURNEY by scale"]) + r["PULL mel-har"] + r["PULL har-rhy"] + r["PULL mel-rhy"])
def G(song): return song["beats"] == 4 and PT.G_path(song)
STEPS, CANDIDATES, N_SEEDS = 50, 8, 20
