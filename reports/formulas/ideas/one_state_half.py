"""one_state_half.py: "half is not a choice", checked (27 Dec; deep reading 22:53, research vectors' proof 22:55; the
maintainer's ruling of 23:05, point 4: formulas to check the proof and move the half from told to derived).

A reading is a tree: its stretches (figures, and lines made of figures) lie inside one another or apart; no two cross.
chance(S) = the chances of the readings that contain the stretch S, summed.  Settle S when chance(S) > mark.

THE PROOF, checked by hand: if chance(S1) > 1/2 and chance(S2) > 1/2, the two sets of readings overlap (their chances sum
to more than 1), so one reading holds both, so they do not cross.  Hence everything settled above 1/2 is one tree.  And
1/2 is the least such mark: two readings of even chance, one holding S1 and the other a stretch that crosses it.

THE COUNT below could fail: random sets of readings of 8 notes at two levels, random chances.
  1. Above 1/2, do two settled stretches ever cross?                                   (the proof says never)
  2. At lower marks, how often do they?                                               (the proof says: it can happen)
  3. Is the settled tree always one of the readings held, or inside one?             (the proof does NOT say so)
  4. Settling GAPS above 1/2 (what the page's section 5 and the builds do): how often does that put up a stretch to
     which the listener gives less than half?  And is every settled stretch's pair of ends a pair of settled gaps?
No song is opened.
"""
import random


def reading(rng, n):
    """Random two-level cutting of n notes: figure ends, and a subset of them as line ends.  Returns its stretches and gaps."""
    figs = sorted(set(i for i in range(1, n) if rng.random() < 0.4) | {n})
    lines = sorted(set(e for e in figs[:-1] if rng.random() < 0.4) | {n})
    st = set()
    for ends in (figs, lines):
        a = 1
        for e in ends:
            st.add((a, e)); a = e + 1
    return frozenset(st), frozenset(figs[:-1]), frozenset(lines[:-1])


def crosses(a, b):
    return (a[0] < b[0] <= a[1] < b[1]) or (b[0] < a[0] <= b[1] < a[1])


if __name__ == "__main__":
    rng = random.Random(20261227)
    n, trials = 8, 20000
    crossed = {0.5: 0, 0.45: 0, 0.4: 0, 1 / 3: 0}
    not_in_one = gap_false = ends_not_gaps = with_settled = 0
    for _ in range(trials):
        k = rng.randrange(2, 6)
        R = [reading(rng, n) for _ in range(k)]
        w = [rng.random() for _ in range(k)]
        z = sum(w); w = [x / z for x in w]
        ch = {}
        for (st, _, _), x in zip(R, w):
            for s in st:
                ch[s] = ch.get(s, 0.0) + x
        for mark in crossed:
            S = [s for s, c in ch.items() if c > mark + 1e-12]
            crossed[mark] += any(crosses(a, b) for a in S for b in S)
        S = [s for s, c in ch.items() if c > 0.5 + 1e-12]
        with_settled += bool(S)
        not_in_one += not any(all(s in st for s in S) for st, _, _ in R)
        gch = {}
        for (_, figs, _), x in zip(R, w):
            for g in figs:
                gch[g] = gch.get(g, 0.0) + x
        G = sorted(g for g, c in gch.items() if c > 0.5 + 1e-12)
        a, built = 1, []
        for e in G + [n]:
            built.append((a, e)); a = e + 1
        gap_false += any(ch.get(s, 0.0) <= 0.5 + 1e-12 for s in built if s != (1, n))
        for (a, e) in S:                         # a settled figure-or-line: are its two ends settled gaps (or the tune's edges)?
            ends_not_gaps += not ((a == 1 or (a - 1) in G) and (e == n or e in G))
    print("%d random sets of two to five readings of %d notes" % (trials, n))
    for mark, c in crossed.items():
        print("   mark %.3f: two settled stretches cross in %d sets" % (mark, c))
    print("   above 1/2, the settled tree is not inside any one reading held: %d sets" % not_in_one)
    print("   settling gaps above 1/2 puts up a stretch to which the listener gives half or less: %d sets" % gap_false)
    print("   a settled stretch with an end that is not a settled gap: %d" % ends_not_gaps)
