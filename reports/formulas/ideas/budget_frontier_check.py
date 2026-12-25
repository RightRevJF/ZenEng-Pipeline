"""Counts for BUILD_4_what_the_order_is_worth.md, section 4c: one aim under one budget.

Made-up tunes only; no song is opened. The same 2,604 tunes as understood_check.py (1,500 in any order, seed 11;
1,104 planned departures from the first song's first half). For each budget of Paid over the whole tune, the most
that any tune within the budget understands in its second half, with no crossing. About four minutes.
Run: python3 budget_frontier_check.py
"""
import itertools, random, statistics as st
import understood_check as U

F = U.F; NM = U.NM; CHG = U.CHG

if __name__ == "__main__":
    random.seed(11); rnd = []; seen = set()
    while len(seen) < 1500:
        idx = (0,) + tuple(random.randrange(4) for _ in range(15))
        if idx in seen: continue
        seen.add(idx); rnd.append(U.read([F[i] for i in idx]))
    dep = []; h = [F[NM.index(c)] for c in "GTGTBRGT"]
    for c in range(4):
        base = h + [CHG[c](b) for b in h]
        for k in (1, 2):
            for pos in itertools.combinations(range(8, 16), k):
                for alt in itertools.product(range(4), repeat=k):
                    if any(F[a] == base[p] for p, a in zip(pos, alt)): continue
                    bars = list(base)
                    for p, a in zip(pos, alt): bars[p] = F[a]
                    dep.append(U.read(bars))
    allt = {x['s']: x for x in dep + rnd}
    print("%d tunes; tunes in any order: Paid median %.1f, least %.1f" % (len(allt), st.median(x['paid'] for x in rnd), min(x['paid'] for x in rnd)))
    print("budget: tunes within it (planned departures; any order) | most understood in the second half with no crossing")
    for B in (28, 30, 32, 34, 36, 38, 40, 42, 44, 48):
        z = [x for x in allt.values() if x['paid'] <= B and x['X'] == 0]
        b = max(z, key=lambda x: x['und2'])
        print("  %d: %d; %d | %.2f  (%s: Paid %.1f, understood %.1f, rote %.1f, residue %.1f)" % (
              B, sum(x['paid'] <= B for x in dep), sum(x['paid'] <= B for x in rnd), b['und2'], b['s'], b['paid'], b['und'], b['rote'], b['res']))
