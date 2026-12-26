"""Count for BUILD_4_what_the_order_is_worth.md, section 4c: does the stopping mark go with the tune's length?

Made-up tunes only; no song is opened. Tunes of 32 bars (the four forms of the one made-up figure), read with sizes
2, 4, 8, 16 and 32 bars: 500 in any order, and 900 that are a 16-bar half, then a change of it, with one or two
bars of the second half replaced. For each budget of Paid, the tune that understands most with no crossing.
Run: python3 long_tunes_check.py     (about eight minutes)
"""
import random, statistics as st
import plain_listener_check as P
import understood_check as U

F = U.F; NM = U.NM; CHG = U.CHG

def read(bb):
    L1, r1 = P.run(bb); L2, r2 = P.run(bb, start=L1); Lu, ru = P.run(bb, start=L1.used_only())
    paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); newsu = sum(a[0] for a in ru); h = len(bb) // 2
    lu = [a[0] - b[0] for a, b in zip(r1, ru)]
    return dict(s="".join(NM[F.index(b)] for b in bb), paid=paid, und=paid - newsu, rote=newsu - news, und2=sum(lu[h:]), X=sum(a[5] for a in r1))

if __name__ == "__main__":
    P.SIZES = (32, 16, 8, 4, 2)
    rng = random.Random(31); rnd = [read([F[0]] + [F[rng.randrange(4)] for _ in range(31)]) for _ in range(500)]
    print("500 tunes of 32 bars in any order: Paid median %.1f, least %.1f; understood median %.1f; rote median %.1f" % (
          st.median(x['paid'] for x in rnd), min(x['paid'] for x in rnd), st.median(x['und'] for x in rnd), st.median(x['rote'] for x in rnd)))
    half = [F[NM.index(c)] for c in "GTGTBRGTBRGRGTBT"]          # the third song, as the first half
    dep = [read(half + [CHG[c](b) for b in half]) for c in range(4)]
    for _ in range(900):
        c = rng.randrange(4); bars = half + [CHG[c](b) for b in half]
        for p in rng.sample(range(16, 32), rng.choice((1, 2))):
            bars[p] = rng.choice([f for f in F if f != bars[p]])
        dep.append(read(bars))
    print("the four whole mirrors of the half: " + "; ".join("Paid %.1f, understood %.1f, late %.2f, crossings %d" % (x['paid'], x['und'], x['und2'], x['X']) for x in dep[:4]))
    from collections import Counter
    print("crossings among the departures:", sorted(Counter(x['X'] for x in dep).items()), "| among the random orders:", sorted(Counter(x['X'] for x in rnd).items()))
    for cap in (0, 99):
        allt = [x for x in rnd + dep if x['X'] <= cap]
        print("budget: tunes within it (departures; any order) | the tune that understands most, %s" % ("no crossing" if cap == 0 else "crossings allowed"))
        for B in (48, 52, 56, 60, 64, 68, 72, 76, 80, 90, 100):
            z = [x for x in allt if x['paid'] <= B]
            if not z: print("  %d: none" % B); continue
            u = max(z, key=lambda x: x['und']); l = max(z, key=lambda x: x['und2'])
            print("  %d: %d; %d | understood %.1f (Paid %.1f, rote %.1f, late %.2f, crossings %d) | most understood late %.2f (Paid %.1f, understood %.1f, rote %.1f, crossings %d)" % (
                  B, sum(x['paid'] <= B for x in dep), sum(x['paid'] <= B for x in rnd), u['und'], u['paid'], u['rote'], u['und2'], u['X'], l['und2'], l['paid'], l['und'], l['rote'], l['X']))
