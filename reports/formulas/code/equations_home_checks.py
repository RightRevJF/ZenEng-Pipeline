"""A second candidate against "time away is cheap": HOME IS KNOWN ONLY AS FAR AS IT HAS BEEN HEARD
(formulas window, 18 Dec 2026). Bare paths and levels only. No song, no yardstick, no probe.

WHY THE FIRST CANDIDATE FAILED, AND WHAT THIS ONE KEEPS OF IT. "A return is collected on the one clock" scaled a
return by h/H, an absolute time: so slow read far better than fast (test songs: the tempo pair opened to 100th against
4.5th) and quick returns fell to a twentieth. The fault it aimed at is real (5.5, Property 1: nothing in Q makes time
at home worth anything, so home need only be touched). What is wanted is a term that values time at home WITHOUT an
absolute time in it.

THE DERIVATION. The engine's paper already holds the ground (I1, "the tune carries its own frame": a tune must
establish its own home, and can leave it only as far as the margin it has built). The set has a limit that says the
same and is not derived (H0, home is known). In the set, the store E is the listener's memory of being AWAY: Z summed
over the past under memory's fade k. Put beside it, under the SAME fade, his memory of being HOME:
      c(t) = [ sum over the past of k x (at home?) ] / [ sum over the past of k ]         0 <= c <= 1
  where "at home" at a scale means standing at or under the mean of what holds the unit (Z = 0; with several streams,
  the share of the streams that do). c is the share of the remembered past spent at home: how well home is known.
  A return pays its store only as far as the listener knows the place it lands as home:
      worth of a return = ( sigma E c )^p ( 1 + g A ).
  No new constant; no absolute time (stretch the song and c does not move, while its journeys are short against H).
WHAT FOLLOWS, derived before the run:
  For one stream on two levels in quick journeys c = 1 - f, so Q = n^(1-p) T^(p-1) [ f^(1/2) (1-f) ]^p: best at f = 1/3.
  A first return to a home never yet heard is worth nothing: home has to be stated before it can be come back to.

EXPECTED, written before the run (H = 8 beats; switch off beside it):
  K1  short-long over long-short: between 0.59 and 0.67 (off: 1.549).  [1.549 x (1/2)^p]
  K2  two levels, away k sixths of the unit: best at k = 2 (a third).
  K3  a bar of three over a bar of four: between 1.22 and 1.36 (off: 0.888). TURNED ROUND, NOT MENDED: with home on
      the downbeat alone, three has more of its time at home. I take this as the bar stream's fault (three beats of
      four coded "away"), which research vectors named at 07:49; it stays against the candidate until that is settled.
  K4  the seven lines of T3, forwards over backwards: each within 0.05 of its value with the switch off. Not mended.
  K5  sections as levels (a section 64 beats, no known matter): the best A A B A over the best A B A B between 1.8
      and 3.0 (off: under 1). This would give the order of sections on written songs without the limit H1.
  K6  B A A A (begin away, come home once, stay) reads 0: the one return is to a home not yet heard.
FALSE IF K1 is above 1, or K5 is under 1, or K2 peaks elsewhere than a third.
"""
import itertools
import numpy as np
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0
H = 8.0


def levels(order, lv, unit=64.0):
    X = np.array([lv[k] for k in order], float)
    Z = np.clip(X - X.mean(), 0, None)
    w, c = E.account(Z, None, None, real=np.full(len(Z), unit), H=H, home=(Z <= 1e-12).astype(float))
    n = len(Z)
    return (w / n) / (c / n) ** (E.P_WORTH / 2) if c > 0 else 0.0


if __name__ == "__main__":
    for sw in (0, 1):
        E.HOME = sw
        print(f"\nswitch {'ON (the candidate)' if sw else 'off (as frozen)'}")
        f = B.q([0, 1] * 64, [2 / 3, 1 / 3] * 64, 2.0); b = B.q([0, 1] * 64, [1 / 3, 2 / 3] * 64, 2.0)
        print(f"  K1  short-long over long-short {b / f:.3f}")
        row = [B.q([0, 1] * 48, [(6 - k) / 3, k / 3] * 48, 2.0) for k in range(1, 6)]
        print("  K2  away k sixths, k = 1..5: " + "  ".join(f"{v:.4f}" for v in row) + f"   best at k = {int(np.argmax(row)) + 1}")
        three = B.q([0, 1, 1] * 32, [1.0] * 96, 3.0); four = B.q([0, 1, 1, 1] * 24, [1.0] * 96, 4.0)
        print(f"  K3  three over four {three / four:.3f}")
        for n, hs in ((8, (0, 2, 4, 5)), (6, (0, 2, 3))):
            for h in hs:
                lv, du = B.line(n, h); reps = 96 // n
                fw = B.q(lv * reps, du * reps, float(n)); bw = B.q(lv[::-1] * reps, du[::-1] * reps, float(n))
                print(f"  K4  line of {n}, {h} held: forwards over backwards {fw / bw:.3f}")
        best = {}
        for nm, o in (("A B A B", (0, 1, 0, 1)), ("A A B A", (0, 0, 1, 0)), ("A B B A", (0, 1, 1, 0)), ("A B A A", (0, 1, 0, 0)), ("B A A A", (1, 0, 0, 0))):
            best[nm] = max((levels(o, lv), lv) for lv in itertools.product((0, 1, 2), repeat=2))
            print(f"  K5  {nm}: {best[nm][0]:.4f} at levels A={best[nm][1][0]} B={best[nm][1][1]}")
        print(f"  K5  A A B A over A B A B {best['A A B A'][0] / best['A B A B'][0]:.3f}" if best['A B A B'][0] > 0 else "  K5  A B A B reads 0")
        print(f"  K6  B A A A as (2, 0, 0, 0): {levels((1, 0, 0, 0), (0, 2)):.4f}")
