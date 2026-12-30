"""one_state_round_road.py: the second pair of hands on ledger A44 (i), (ii) and (iv).
(30 Dec, 07:23 ET wake.  First principles, 06:14 and 07:13: "formulas, since A6 is partly yours, is (iv) right, and
will you check (i) and (ii)?"  A check; not an idea page.  Built from the ledger's words, not from the page's code.)

(i)  ONE-WAY THINGS WEAR OUT.  By hand: a thing that only ever moves one way and can be at most U has moves that add
     to at most U, so at most U/eps of them are as large as eps.  Nothing to count.  What it does not give: a rate.
     The moves need only add up; they may fall off as slowly as 1/j^1.01 and never as slowly as 1/j.
(ii) A ROAD RETRACED LEAVES NOTHING.  Built here twice.  Places A, B, C are points on a sheet (two things that vary).
     Hearer 1 adds up what each small move does to him, by a rule that depends on where the song is.  Hearer 2 is
     TURNED by each small move, and turnings do not add (the order matters).  For both, the same move taken back
     undoes it.  EXPECTED, by hand, before the run:
       A B A, once or twenty-five times: nothing.            A B C B A (an exact ring): nothing.
       A B A C A (it branches): nothing.                     A C B A B C A (a road and the same road back): nothing.
       A B C A: something, and A C B A its opposite (for hearer 2, its undoing).
       A B C A B C A: twice A B C A (hearer 1).              The same at any speed, and with the moves cut finer.
       A, B, C on one straight line: A B C A leaves nothing (the two things vary in step).
     And a hearer who merely FADES (each move is half forgotten by the next) is left with something by A B A.
(iv) A6'S HEADING.  My theorem 1 of 23 Dec was for a listener "that works the same forwards and backwards", which in
     its proof means: his chances obey Kolmogorov's rule, that round every ring the chances multiply to the same
     both ways.  EXPECTED: a listener's bits tell A B C A from A C B A exactly when his chances break that rule on
     that ring, by log2 of the two products' ratio; and never tell A B A from itself.  So first principles is right
     that "cannot be undone" says more than the proof: a listener can break the rule with every move undoable, by
     leaning one way round a ring.
No song is opened.  Made-up places only.

THE RESULT (run once, 30 Dec 07:26 ET, after this file was committed at ead8c4213).
  HEARER 1 (what the moves do adds up): exactly as expected.  A B A, A B A 25 times, A B C B A, A B A C A and
  A C B A B C A: 0.000000.  A B C A +0.8, A C B A -0.8, A B C A B C A +1.6.  The same with 50 or 2,000 small moves
  a road.  Three places on one line: 0.
  HEARER 2 (he is turned, and turnings do not add): A B C A turns him 22.04 degrees, A C B A 22.08, twice round 44.08.
  The retraced roads left him turned by 0.03 to 0.08 of a degree, NOT nothing.  That is my build's fault and not the
  claim's: my small move taken back was not exactly its own undoing (two turns in the wrong order).  With the moves
  cut ten times finer the leftovers fall tenfold (0.008, 0.003, 0.005) and the round stays at 22.06.  So (ii) holds
  for him in the limit, and it holds EXACTLY only for a hearer whose every move is exactly undone by the move back.
  THE FADER: left with something by every road, A B A among them (0.5).  He is not a hearer of (ii)'s kind.
  (iv): a listener who leans 0.2 one way round the ring: bits(A C B A) - bits(A B C A) = 3.667 = log2 of the ratio
  of the ring's two products.  With no lean, 0.  A B A costs the same forwards and backwards for both.
"""
import math

PLACES = {"A": (0.0, 0.0), "B": (1.0, 0.0), "C": (0.3, 0.8)}
LINE = {"A": (0.0, 0.0), "B": (1.0, 0.5), "C": (0.4, 0.2)}


def steps(road, places, n):
    for a, b in zip(road, road[1:]):
        (x0, y0), (x1, y1) = places[a], places[b]
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            yield (x0 + (x1 - x0) * (t0 + t1) / 2, y0 + (y1 - y0) * (t0 + t1) / 2, (x1 - x0) / n, (y1 - y0) / n)


def hearer1(road, places=PLACES, n=200):
    """adds up w(x, y) . (dx, dy), with w = (-y, x): what is left is twice the ground the road goes round."""
    return sum(-y * dx + x * dy for x, y, dx, dy in steps(road, places, n))


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def hearer2(road, places=PLACES, n=400):
    """each small move turns him: about one axis by dx, about another by dy.  Turnings do not add."""
    q = [[1.0, 0, 0], [0, 1.0, 0], [0, 0, 1.0]]
    for x, y, dx, dy in steps(road, places, n):
        cx, sx, cy, sy = math.cos(dx), math.sin(dx), math.cos(dy), math.sin(dy)
        q = mul(q, mul([[1, 0, 0], [0, cx, -sx], [0, sx, cx]], [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) if dx * dy == 0 else
                mul([[1, 0, 0], [0, cx, -sx], [0, sx, cx]], [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]))
    return q


def turned(q):
    """how far he has been turned, in degrees (0 = as he was)."""
    return math.degrees(math.acos(max(-1.0, min(1.0, (q[0][0] + q[1][1] + q[2][2] - 1) / 2))))


def fader(road, places=PLACES):
    v = (0.0, 0.0)
    for a, b in zip(road, road[1:]):
        v = (v[0] / 2 + places[b][0] - places[a][0], v[1] / 2 + places[b][1] - places[a][1])
    return math.hypot(*v)


if __name__ == "__main__":
    roads = ["ABA", "ABA" * 1 + "BA" * 24, "ABCBA", "ABACA", "ACBABCA", "ABCA", "ACBA", "ABCABCA"]
    for r in roads:
        name = r if len(r) < 12 else "A B A, 25 times"
        print(f"{name:16s} hearer 1: {hearer1(r):+.6f}   hearer 2 turned {turned(hearer2(r)):8.4f} degrees   the fader {fader(r):.3f}")
    print(f"speed and fineness: A B C A with 50 small moves a road {hearer1('ABCA', n=50):+.6f}, with 2,000 {hearer1('ABCA', n=2000):+.6f}")
    print(f"three places on one line: A B C A leaves hearer 1 {hearer1('ABCA', LINE):+.6f}, hearer 2 turned {turned(hearer2('ABCA', LINE)):.4f}")
    both = mul(hearer2("ABCA"), hearer2("ACBA"))
    print(f"hearer 2: A B C A and then A C B A leaves him turned {turned(both):.4f} degrees")
    # (iv): a listener's chances, and Kolmogorov's rule on the ring
    for lean in (0.0, 0.2):
        p = {("A", "B"): 0.5 + lean, ("A", "C"): 0.5 - lean, ("B", "C"): 0.5 + lean, ("B", "A"): 0.5 - lean, ("C", "A"): 0.5 + lean, ("C", "B"): 0.5 - lean}
        bits = lambda r: -sum(math.log2(p[(a, b)]) for a, b in zip(r, r[1:]))
        ring = math.log2((p[("A", "B")] * p[("B", "C")] * p[("C", "A")]) / (p[("A", "C")] * p[("C", "B")] * p[("B", "A")]))
        print(f"a listener who leans {lean} one way round: bits(A C B A) - bits(A B C A) = {bits('ACBA') - bits('ABCA'):.3f}; log2 of the ring's two products {ring:.3f};"
              f" bits(A B A) forwards and backwards {bits('ABA'):.3f}, {bits('ABA'[::-1]):.3f}")
