"""one_state_height_on_the_account.py: where a high note is cheapest in a SONG, for every body: A26 joined to A30.
(29 Dec, 05:29 ET wake.  A proof with a count, joining two ledger entries; not an idea page.)

A26 (formulas; checked): within one line on one breath, a line costs no more than its reverse for every body iff a
count over (height, place) holds.  It read "how far the breath has run" as the note's place in the line.
A30 (deep reading; corrected by research vectors): the breath is an account.  Singing spends it, a rest of p pays
back i*p, it cannot be more than full.  So how far the breath has run when a note is sung is a number, the DEFICIT
d_t, fixed by the rhythm and the rests alone, and it carries across lines when a rest does not pay in full.

THE JOIN.  Put A30's deficit where A26 had the place in the line.  Assume only A23 as mended: singing height h at
deficit d costs c(h, d), and the extra cost of a higher note is no less at a greater deficit.  A tune's cost is the sum.

THEOREM.  Let two tunes have the same rhythm and rests (so the same deficits) and the same notes in another order.
Tune x costs no more than tune y FOR EVERY SUCH BODY if and only if, for every height a and every deficit e,
        (notes of x at height a or above, sung at deficit e or more)  <=  (the same count for y).
PROOF.  As A26's.  Cost(x) - cost(y) is linear in c.  What depends on height alone cancels (same notes), and what
depends on deficit alone cancels (same deficits).  What is left of c is a sum, with weights at or above nothing, of
corner costs [h >= a][d >= e] (Topkis, as research vectors noted under A26), and for one corner the difference is the
difference of the two counts.  A26 is the case of one line with no rest inside it, where the deficit is the place.
COROLLARY 1.  On a given rhythm, with given notes, the tunes that cost least for every body are exactly those that put
the notes in the opposite order to the deficits: the highest where the breath is fullest.
COROLLARY 2.  After a rest that pays in full, the next line may begin as high as the first began, at no cost.  After a
rest that does not, the same height is dearer in the next line: to stay cheapest the lines must fall, one to the next.
COROLLARY 3.  A song's top is cheapest, for every body, on the first note after a rest that has paid the account full.

THE COUNT.  Two lines of three notes, each note one unit of singing, on five heights (15,625 tunes).  Three rests
between the lines: one that pays in full (deficits 0 1 2 | 0 1 2), one that pays two of the three (0 1 2 | 1 2 3),
and none (0 1 2 | 3 4 5).

FORECAST, written before the count is run (committed before the run; read once).  All by hand, so what could fail
is my algebra.
  J1. Full rest: exchanging the two lines never changes the cost for any body (decided: 0 tunes).
  J2. No rest: exchanging the two lines is decided for every body in between 42% and 55% of tunes.
  J3. Rest that pays two of three: decided in 41.6% of tunes (exactly when one line is at least as high as the other
      note for note, and they differ).
  J4. The theorem: over 200 random bodies and 20,000 random pairs (a tune and a shuffle of it) on each rhythm, never a
      case where the count holds and x is dearer; and where the count fails, a corner body under which x is dearer.
  J5. Of the 360 orders of the notes 4 3 2 2 1 0, those cheapest for every body number 1 with no rest (4 3 2 2 1 0),
      4 with a full rest, 4 with the part rest.  With the part rest the second line begins on 3 or 2, never on the
      top; with the full rest two of the four begin the second line on the top itself.
No song is opened.  Made-up tunes only.

THE RESULT (run once, 29 Dec 05:32 ET, after the forecast was committed at 5bad3c290).  All five held.
  full rest (0 1 2 | 0 1 2): exchange of lines decided 0; all 15,625 the same.  Cheapest orders of 4 3 2 2 1 0, 4 of
     360: 3 2 0 | 4 2 1,  3 2 1 | 4 2 0,  4 2 0 | 3 2 1,  4 2 1 | 3 2 0.
  part rest (0 1 2 | 1 2 3): decided 6,500 (41.6%), same 125, depends 9,000.  Cheapest, 4 of 360: 4 2 1 | 3 2 0,
     4 2 2 | 3 1 0,  4 3 1 | 2 2 0,  4 3 2 | 2 1 0.
  no rest (0 1 2 | 3 4 5): decided 6,794 (43.5%), same 125, depends 8,706.  Cheapest, 1 of 360: 4 3 2 | 2 1 0.
  Theorem: never broken under 200 random bodies on 20,000 pairs a rhythm.
  SAID PLAINLY: the forecasts were by hand, so the count checks my algebra and the proof, not a guess.  And the second
  half of J4 checks nothing: where the count fails, the failing corner is itself the body, by construction.
"""
import itertools, random

H, N = 5, 6
RESTS = {"full rest": (0, 1, 2, 0, 1, 2), "part rest": (0, 1, 2, 1, 2, 3), "no rest": (0, 1, 2, 3, 4, 5)}


def deficits(line_lengths, pays, cap=10 ** 9):
    """A30's account in units of one note: each note spends 1; the rest after line j pays pays[j]; never above full."""
    d, out = 0, []
    for j, n in enumerate(line_lengths):
        for _ in range(n):
            out.append(d); d += 1
        if j < len(pays): d = max(0, d - pays[j])
    return tuple(out)


def count(x, d, a, e):
    return sum(1 for h, dd in zip(x, d) if h >= a and dd >= e)


def no_dearer(x, y, d):
    return all(count(x, d, a, e) <= count(y, d, a, e) for a in range(1, H) for e in sorted(set(d))[1:])


def random_body(rng, D):
    f = sorted(rng.random() * 3 for _ in range(H)); g = [rng.random() * 3 for _ in range(D)]
    mu = [[rng.random() ** 3 for _ in range(D)] for _ in range(H)]
    return [[f[h] + g[e] + sum(mu[a][b] for a in range(1, h + 1) for b in range(1, e + 1)) for e in range(D)] for h in range(H)]


def cost(x, d, c):
    return sum(c[h][e] for h, e in zip(x, d))


if __name__ == "__main__":
    assert deficits((3, 3), (3,)) == RESTS["full rest"] and deficits((3, 3), (2,)) == RESTS["part rest"] and deficits((3, 3), (0,)) == RESTS["no rest"]
    rng = random.Random(20261229)
    for name, d in RESTS.items():
        D = max(d) + 1
        bodies = [random_body(rng, D) for _ in range(200)]
        dec = same = dep = 0
        for x in itertools.product(range(H), repeat=N):
            y = x[3:] + x[:3]
            a, b = no_dearer(x, y, d), no_dearer(y, x, d)
            if a and b: same += 1
            elif a or b: dec += 1
            else: dep += 1
        bad1 = bad2 = 0
        for _ in range(20000):
            x = tuple(rng.randrange(H) for _ in range(N)); y = list(x); rng.shuffle(y); y = tuple(y)
            if no_dearer(x, y, d):
                bad1 += any(cost(x, d, c) > cost(y, d, c) + 1e-9 for c in bodies)
            else:
                found = any(count(x, d, a, e) > count(y, d, a, e) for a in range(1, H) for e in sorted(set(d))[1:])
                bad2 += not found
        notes = (4, 3, 2, 2, 1, 0)
        orders = sorted(set(itertools.permutations(notes)))
        least = [x for x in orders if all(no_dearer(x, y, d) for y in orders)]
        print(f"{name:9s} deficits {d}: exchange of lines decided {dec} ({100 * dec / H ** N:.1f}%), same {same}, depends {dep};"
              f" theorem broken {bad1}, no corner found {bad2}")
        print(f"          cheapest orders of 4 3 2 2 1 0 ({len(least)} of {len(orders)}):", "  ".join(" ".join(map(str, x[:3])) + " | " + " ".join(map(str, x[3:])) for x in least))
