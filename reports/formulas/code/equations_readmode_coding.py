"""The coding only of "the mode read from the notes" (formulas window, 18 Dec 2026). No Q is read.

RULE 1 (the third alone) FAILED its expectation: 199 of the 200 made-up songs read major, not 200. One song (number
76) touches both thirds in passing, 2.0 beats against 1.5 in about a hundred, and was read minor on that. The made-up
songs are not strictly on the scale, which I had assumed. Rule 1 is dropped, read by no one.
RULE 2, written before its run: the whole scale decides. A song is minor if it dwells longer on the minor third,
sixth and seventh above home together than on the major three together. Still no constant.
  EXPECTED of rule 2: all 200 made-up songs major; all 20 solver songs major; the minor nursery minor, named or not;
  the major nursery major. FALSE IF any is otherwise; then I stop and say the mode cannot yet be read by a rule this
  simple.
What follows is the header as first written, for rule 1.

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
    for rule in (1, 2):
        E.READ_MODE = rule
        print(f"rule {rule}: made-up songs read minor:", sum(E.read_mode(s) == "minor" for s in PT.songs(200)), "of 200;",
              "solver's:", sum(E.read_mode(E.write(o, sd)) == "minor" for o in ("ABAB", "AABA") for sd in range(1, 11)), "of 20;",
              "; ".join(f"{nm} says {s.get('mode')!r}, notes say {E.read_mode(s) or 'major'}" for nm, s in CE.probes().items() if nm.startswith("nursery")))
    sys.exit()
    print("made-up songs read minor:", sum(E.read_mode(s) == "minor" for s in PT.songs(200)), "of 200")
    E.NO_BAR = 1
    print("solver's songs read minor:", sum(E.read_mode(E.write(o, sd)) == "minor" for o in ("ABAB", "AABA") for sd in range(1, 11)), "of 20")
    for nm in ("nursery", "nursery_minor", "nursery_minor_unnamed"):
        s = getattr(CE, nm)()
        print(f"{nm}: the song says {s.get('mode')!r}; the notes say {E.read_mode(s) or 'major'}")
