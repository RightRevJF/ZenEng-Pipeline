"""For the debate research vectors opened (19 Dec 10:11, "heard before, and changed"): is uptake the only lawful
witness that a change was chosen? A bare-path argument (formulas window, 19 Dec 2026). No song, no mark, no module.

MY SIDE OF THE DEBATE. Put the change in the OBJECT, not in Q: a stream "distance from what the listener expected",
phi x |change|, beside the other streams. Then the set's own law reads it with nothing added: a variation is a going
away from the expected course, and it is paid when the music comes back to that course. A second witness then exists
besides uptake, and it is SHAPE: a chosen variation leaves, stays and returns; a wrong note is a spike. For the same
store, effort is the same, but one return is worth S^p and four are worth 4 (S/4)^p = 4^(1-p) S^p; and a sustained
return can be seen coming where a spike cannot.

EXPECTED, written before the run (one stream, a unit of 16 beats heard six times, H = 8 beats):
  V1  four changes together (1 2 2 1 on beats 5 to 8) against the same four scattered (beats 2, 6, 10, 14):
      scattered reads between 0.35 and 0.70 of together.  [4^(1-p) = 0.66, less what foresight adds to the first]
  V2  every beat changed at random (0 to 2) reads under the four-together unit.
FALSE IF scattered reads at 0.9 or more of together: then shape is no witness and uptake stands alone.
"""
import numpy as np
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0

if __name__ == "__main__":
    tog = [0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0]
    sca = [0, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0]
    rng = np.random.default_rng(3)
    a = B.q(tog * 6, [1.0] * 96, 16.0); b = B.q(sca * 6, [1.0] * 96, 16.0)
    r = np.mean([B.q(list(rng.uniform(0, 2, 16)) * 6, [1.0] * 96, 16.0) for _ in range(20)])
    print(f"  four changes together {a:.4f}; the same four scattered {b:.4f} ({b / a:.2f} of together); every beat at random {r:.4f} ({r / a:.2f} of together)")
