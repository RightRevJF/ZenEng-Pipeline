"""one_state_kept_not_summed.py: a check of first principles' section 9 (is the printed sign the climb or the ending?),
and my candidate fact for the wall: what a hearer keeps of a line is not its sum.
(29 Dec, 22:08 ET wake.  A check of another window's figures with one thing added; not an idea page.)

FIRST PRINCIPLES, 22:06 (ledger A43 (vii)): if glad means only that effort comes cheap, the sign is a multiple of
E(x); the printed form (weight of place) x (height of note) does almost as well (96 parts in 100 at four notes); twins
cost the same, so "a sign parts the twins only by as much as it is not effort": 3 or 4 parts in 100 if it is the
climb, 59 in 100 at six notes if it is the ending by itself.

WHAT I ADD, by hand.  Give each note its own share of the line's effort: c_t = the number of EARLIER notes that are
LOWER than it (each dear pair is charged to its later, higher note).  Then the line's effort is the sum of the c_t.
  THE IDENTITY: for a line of different notes, c of the LAST note is the last note's own height (its rank among the
  line's notes), since every other note is earlier.  So "the line ends high" and "the line's effort ends high" are
  one statement, for every order of the same notes.
  THE CANDIDATE FACT (about people, not about music): what is kept of a stretch of experience is not its sum; it is
  nearer its peak and its end (Kahneman and others 1993, recalled; for music, Rozin, Rozin and Goldberg 2004, and
  Schafer, Zimmermann and Sedlmeier 2014, abstracts and search excerpts only; the evidence in music is MIXED, see the
  post).  If so, effort KEPT differs between twins though effort SUMMED cannot, and no new dictionary is needed for
  the ending: it is the body's sign, remembered as people remember.
  It does not say which twin is the BETTER.  It says which twin is KEPT AS the dearer.

EXPECTED (first principles' figures, not forecasts of mine): 0.96 at four notes; 3 or 4 in 100; 59 in 100 at six.
FORECAST OF MINE, written before the count: (K1) the identity holds on every order of 4 to 7 notes; (K2) of the 101
lines of six notes with 7 dear pairs, the end alone parts between 80 and 86 in 100 of the pairs, and the peak of c
with the end together between 88 and 95.
No song is opened.  Made-up lines only.

THE RESULT (run once, 29 Dec 22:10 ET, after the forecast was committed at ec6d12851).
  First principles' figures are reproduced: (place x height) against E: 0.962, 0.960, 0.961, 0.962 for 4 to 7 notes;
  between twins, the climb: 2.8, 3.4, 3.5, 3.5 in 100; the ending: 41.4, 51.5, 58.5, 63.7 in 100.
  K1 HELD: the identity on every order of 4 to 7 notes.
  K2 HELD: of the 101 lines of dear 7, the end parts 83.0 in 100 of the pairs (6 classes); the peak of c alone 66.5
  (4 classes); peak and end together 89.9 (13 classes).
"""
import itertools


def dear(x):
    return sum(1 for s in range(len(x)) for t in range(s + 1, len(x)) if x[s] < x[t])


def stream(x):
    return [sum(1 for s in range(t) if x[s] < x[t]) for t in range(len(x))]


def var(v):
    m = sum(v) / len(v)
    return sum((a - m) ** 2 for a in v) / len(v)


def between_twins_share(orders, sign):
    """Share of the sign's spread that lies between lines of the same effort."""
    groups = {}
    for x in orders:
        groups.setdefault(dear(x), []).append(sign(x))
    within = sum(len(g) * var(g) for g in groups.values()) / len(orders)
    return within / var([sign(x) for x in orders])


def r2(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    cov = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    return cov * cov / (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))


if __name__ == "__main__":
    for n in (4, 5, 6, 7):
        orders = list(itertools.permutations(range(n)))
        climb = lambda x: sum(t * h for t, h in enumerate(x))
        ending = lambda x: x[-1]
        ident = all(stream(x)[-1] == x[-1] and sum(stream(x)) == dear(x) for x in orders)
        print(f"n = {n}: identity {ident};  (place x height) against E: {r2([climb(x) for x in orders], [dear(x) for x in orders]):.3f};"
              f"  between twins: the climb {100 * between_twins_share(orders, climb):.1f} in 100, the ending {100 * between_twins_share(orders, ending):.1f} in 100")
    B = [x for x in itertools.permutations(range(6)) if dear(x) == 7]
    def parted(key):
        cl = {}
        for x in B: cl[key(x)] = cl.get(key(x), 0) + 1
        return len(cl), 1 - sum(v * (v - 1) for v in cl.values()) / (len(B) * (len(B) - 1))
    for name, key in (("the end", lambda x: x[-1]), ("the peak of c", lambda x: max(stream(x))), ("peak and end", lambda x: (max(stream(x)), x[-1]))):
        k, p = parted(key)
        print(f"the {len(B)} lines of dear 7: {name}: {k} classes, parts {100 * p:.1f} in 100 of the pairs")
