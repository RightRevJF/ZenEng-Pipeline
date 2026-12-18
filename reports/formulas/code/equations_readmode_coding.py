"""The coding only of "the mode read from the notes" (formulas window, 18 Dec 2026). No Q is read.
EXPECTED, written before the run: all 200 of the yardstick's made-up songs read major; all 20 of the solver's songs
read major; test songs' minor nursery reads minor, named or not; their major nursery reads major.
FALSE IF any of these is otherwise.
"""
import sys
sys.path.append("/tmp/yard")
import path_test as PT
import counterexamples as CE
import equations as E

if __name__ == "__main__":
    print("made-up songs read minor:", sum(E.read_mode(s) == "minor" for s in PT.songs(200)), "of 200")
    E.NO_BAR = 1
    print("solver's songs read minor:", sum(E.read_mode(E.write(o, sd)) == "minor" for o in ("ABAB", "AABA") for sd in range(1, 11)), "of 20")
    for nm in ("nursery", "nursery_minor", "nursery_minor_unnamed"):
        s = getattr(CE, nm)()
        print(f"{nm}: the song says {s.get('mode')!r}; the notes say {E.read_mode(s) or 'major'}")
