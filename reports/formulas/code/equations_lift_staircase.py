"""Research vectors' attack on NOTE_key_lift.md (19 Dec 05:32): is a staircase of lifts a pump?
A derivation and its arithmetic on a bare stream (formulas window, 19 Dec 2026). No song, no mark.

THE ATTACK. If home is where the remembered past has been, a lift that stays is brought home by time alone, and lifts
stack. So "lift and wait, lift and wait" is paid at every step. If Q rises with the number of lifts, an engine writing
by it learns the endless rising modulation.

THE DERIVATION, in the set's own terms, for one stream: the distance of the present key from the remembered home.
n equal lifts of size d, a time tau apart, in a song of length T. After the j-th lift every earlier stretch i stands
(j - i) d away, weighted by its share of memory. Memory's mean age under the fade of exponent -1/2 is t/3, so on a
steady staircase the distance from remembered home GROWS like d t / (3 tau): the song runs away from its listener
faster than he can follow. Between lifts the distance falls only by the share the newest stretch has won,
about sqrt(tau / t). Then, to leading order,
      worth of the falls  W ~ T^(p+1) tau^(p/2 - 1),      effort  C ~ T^3 / tau^2,
      Q ~ W / C^(p/2) ~ T^(1 - p/2) tau^(3p/2 - 1)  =  n^-(3p/2 - 1) at a fixed length:   n^-0.95 for p = 1.3.
  Effort is squared distance and the staircase piles distance up; each step's payable share shrinks. NOT a pump.
  With no lift there is no journey in this stream and Q is 0. So Q should peak at a small number of lifts.

EXPECTED, written before the run (T = 180 s, a point a second, H = 4 s, lifts equally spaced):
  L1  Q is highest at n = 1 or n = 2.
  L2  from n = 3 on Q falls as n grows, and Q(8)/Q(4) lies between 0.4 and 0.65 (the law gives 2^-0.95 = 0.52).
  L3  one lift alone: Q is highest for a lift BEFORE the midpoint (between 0.2 and 0.5 of the song).
FALSE IF Q at n = 6 or more exceeds Q at n = 1: then the object is a pump and the note needs a cost it lacks.
"""
import math
import numpy as np
import equations as E

E.CLOCK = 1
H, T = 4.0, 180


def K(x):
    return 2 * H * (np.sqrt(np.maximum(x, 0.0) / H + 1) - 1)


def distance(lifts):
    """distance of the present key from the remembered home, second by second (lift size 1)"""
    t = np.arange(T) + 0.5
    edges = [0.0] + list(lifts) + [float(T)]
    Z = np.zeros(T)
    for a in range(T):
        now = sum(t[a] >= x for x in lifts)                      # which stair we stand on
        tot = K(t[a])
        z = 0.0
        for i in range(now + 1):                                 # each stretch already heard
            lo, hi = edges[i], min(edges[i + 1], t[a])
            share = (K(t[a] - lo) - K(t[a] - hi)) / tot
            z += share * (now - i)
        Z[a] = z
    return Z


def q(lifts):
    Z = distance(lifts)
    w, c = E.account(Z, None, None, real=np.ones(T), H=H)
    return (w / T) / (c / T) ** (E.P_WORTH / 2) if c > 0 else 0.0


if __name__ == "__main__":
    vals = {}
    for n in range(0, 9):
        lifts = [T * (j + 1) / (n + 1) for j in range(n)]
        vals[n] = q(lifts)
        print(f"  {n} lifts, equally spaced: Q {vals[n]:.4f}" + (f"   distance from remembered home at the end {distance(lifts)[-1]:.2f} lifts" if n else ""))
    print(f"  L2: Q(8)/Q(4) = {vals[8] / vals[4]:.3f}   (the law: {2 ** -(1.5 * E.P_WORTH - 1):.3f})")
    row = [(f, q([T * f])) for f in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)]
    print("  L3: one lift at a share of the song: " + "  ".join(f"{f:.1f}: {v:.4f}" for f, v in row) + f"   best at {max(row, key=lambda r: r[1])[0]:.1f}")
