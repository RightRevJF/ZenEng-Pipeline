"""Counts for BUILD_2_what_the_conditions_buy.md, fact 5: what is learned, split into understood and rote.

Made-up tunes only (sixteen bars, the four forms of one made-up figure). No song is opened. About four minutes.
  understood = Paid, less what a second hearing costs a listener that kept only the things which foretold rightly
               at least once in the first hearing (with the parts those things are made of)
  rote       = what the rest of its memory spares it on top of that;   Learned = understood + rote
Run: python3 understood_check.py
"""
import itertools, random, statistics as st
import plain_listener_check as P

G = (1, 2, 4, 3); F = [G, P.T(G), P.Bk(G), P.TB(G)]; NM = "GTBR"; CHG = [P.E, P.T, P.Bk, P.TB]

def read(bb):
    L1, r1 = P.run(bb); L2, r2 = P.run(bb, start=L1); Lu, ru = P.run(bb, start=L1.used_only())
    paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); newsu = sum(a[0] for a in ru)
    lu = [a[0] - b[0] for a, b in zip(r1, ru)]; tot = [a[7] + a[8] for a in r1]
    return dict(s="".join(NM[F.index(b)] for b in bb), paid=paid, learned=paid - news, und=paid - newsu, rote=newsu - news,
                und2=sum(lu[8:]), res=tot[-1] - L1.held(True)[0], step=tot[-1] - tot[-2], X=sum(a[5] for a in r1))

if __name__ == "__main__":
    for name, s in (("first song", "GTGTBRGTBRBRGTGG"), ("first song ending on A", "GTGTBRGTBRBRGTGT"), ("first song ending on C", "GTGTBRGTBRBRGTBR"),
                    ("second song", "GTGTBRGTGTTTBRGT"), ("loop", "G" * 16), ("nested", "GGGGTTTTBBBBRRRR")):
        r = read([F[NM.index(c)] for c in s])
        print("%-24s Learned %.2f = understood %.2f + rote %.2f; understood in the second half %.2f; residue %.2f" % (
              name, r['learned'], r['und'], r['rote'], r['und2'], r['res']))
    random.seed(11); rs = []; seen = set()
    while len(seen) < 1500:
        idx = (0,) + tuple(random.randrange(4) for _ in range(15))
        if idx in seen: continue
        seen.add(idx); rs.append(read([F[i] for i in idx]))
    print("1,500 tunes in any order: Learned median %.1f = understood %.1f + rote %.1f; understood from %.1f to %.1f; "
          "in the second half median %.2f, most %.2f; tunes with rote below zero: %d" % (
          st.median(r['learned'] for r in rs), st.median(r['und'] for r in rs), st.median(r['rote'] for r in rs), min(r['und'] for r in rs),
          max(r['und'] for r in rs), st.median(r['und2'] for r in rs), max(r['und2'] for r in rs), sum(r['rote'] < -1e-9 for r in rs)))
    print("   share understood above the loop's 15.44: %.3f; share above the second song's 2.95 in the second half: %.3f" % (
          sum(r['und'] > 15.44 for r in rs) / 1500, sum(r['und2'] > 2.95 for r in rs) / 1500))
    b = max((r for r in rs if r['X'] == 0), key=lambda r: r['und'])
    print("   most understood with no crossing:", b['s'], "understood %.2f, second half %.2f, rote %.2f, residue %.1f" % (b['und'], b['und2'], b['rote'], b['res']))
    out = []; h = [F[NM.index(c)] for c in "GTGTBRGT"]
    for c in range(4):
        base = h + [CHG[c](b) for b in h]
        for k in (1, 2):
            for pos in itertools.combinations(range(8, 16), k):
                for alt in itertools.product(range(4), repeat=k):
                    if any(F[a] == base[p] for p, a in zip(pos, alt)): continue
                    bars = list(base)
                    for p, a in zip(pos, alt): bars[p] = F[a]
                    out.append(read(bars))
    b = max(out, key=lambda r: r['und2'])
    print("1,104 planned departures: understood in the second half median %.2f, most %.2f (%s: understood %.2f, rote %.2f, residue %.1f)" % (
          st.median(r['und2'] for r in out), b['und2'], b['s'], b['und'], b['rote'], b['res']))
