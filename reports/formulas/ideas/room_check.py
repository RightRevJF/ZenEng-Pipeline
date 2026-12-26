"""Count for BUILD_4_what_the_order_is_worth.md, section 4c: does the mark move with the listener's room?

Made-up tunes only; no song is opened. The 2,604 tunes of budget_frontier_check.py, read again by a listener with
room for 2, 3, 4 and 6 kinds of thing at each size. About five minutes.
Run: python3 room_check.py
"""
import itertools, random, sys
import plain_listener_check as P
import understood_check as U

F = U.F; NM = U.NM; CHG = U.CHG

def tunes():
    random.seed(11); out = []; seen = set()
    while len(seen) < 1500:
        idx = (0,) + tuple(random.randrange(4) for _ in range(15))
        if idx in seen: continue
        seen.add(idx); out.append([F[i] for i in idx])
    h = [F[NM.index(c)] for c in "GTGTBRGT"]
    for c in range(4):
        base = h + [CHG[c](b) for b in h]
        for k in (1, 2):
            for pos in itertools.combinations(range(8, 16), k):
                for alt in itertools.product(range(4), repeat=k):
                    if any(F[a] == base[p] for p, a in zip(pos, alt)): continue
                    bars = list(base)
                    for p, a in zip(pos, alt): bars[p] = F[a]
                    out.append(bars)
    return out

if __name__ == "__main__":
    T = tunes()
    for cap in (2, 3, 4, 6):
        P.CAP = cap; rs = [U.read(b) for b in T]; z = [x for x in rs if x['X'] == 0]
        print("== room for %d kinds at each size" % cap)
        rnd = rs[:1500]
        print("   the 1,500 tunes in any order: mean Paid %.1f, Learned %.1f = understood %.1f + rote %.1f" % (
              sum(x['paid'] for x in rnd) / 1500, sum(x['learned'] for x in rnd) / 1500, sum(x['und'] for x in rnd) / 1500, sum(x['rote'] for x in rnd) / 1500))
        top = max(z, key=lambda x: x['und'])
        print("   most understood, no crossing: %.1f (Paid %.1f, rote %.1f, %s)" % (top['und'], top['paid'], top['rote'], top['s']))
        for B in (28, 30, 32, 34, 36, 38, 40, 42, 44, 48):
            y = [x for x in z if x['paid'] <= B]
            if not y: continue
            b = max(y, key=lambda x: x['und2']); u = max(y, key=lambda x: x['und'])
            print("   budget %d: most understood late %.2f (Paid %.1f, understood %.1f, rote %.1f) | most understood in all %.1f (Paid %.1f, late %.2f, rote %.1f)" % (
                  B, b['und2'], b['paid'], b['und'], b['rote'], u['und'], u['paid'], u['und2'], u['rote']))
        sys.stdout.flush()
