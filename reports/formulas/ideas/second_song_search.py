"""Counts for BUILD_2_what_the_conditions_buy.md (formulas window, rule 17: deepen Job B).

Made-up tunes only: sixteen bars, each bar one of the four forms of one made-up figure (G = 1 2 4 3; T turned over;
B backwards; R both). It opens no song and reads no corpus. It reads each tune with the plain listener of
plain_listener_check.py and counts how many meet the conditions of BUILD_the_ledger. About ten minutes on two cores.
Run: python3 second_song_search.py
"""
import itertools, random, statistics as st
import plain_listener_check as P

G = (1, 2, 4, 3); F = [G, P.T(G), P.Bk(G), P.TB(G)]; NM = "GTBR"; CHG = [P.E, P.T, P.Bk, P.TB]

def v2(n):
    k = 0
    while n % 2 == 0 and k < 6: n //= 2; k += 1
    return k

def rest(bars):
    """IDEA_where_it_rests: the place that leaves least open, how clearly, and whether the tune stops on it."""
    notes = [p for b in bars for p in b]; tot = {1: 0, 2: 0, 3: 0, 4: 0}
    for i, x in enumerate(notes): tot[x] += 6 - v2(i + 1)
    rho = {k: v / 16 for k, v in tot.items()}; r = min(rho, key=rho.get)
    return r, 321 / 64 - rho[r], notes[-1] == r

def read(bars):
    L1, r1 = P.run(bars); L2, r2 = P.run(bars, start=L1)
    lam = [a[0] - b[0] for a, b in zip(r1, r2)]; tot = [a[7] + a[8] for a in r1]; r, k, on = rest(bars)
    return dict(s="".join(NM[F.index(b)] for b in bars), paid=sum(a[0] for a in r1), learned=sum(lam), late=sum(lam[8:]),
                step=tot[-1] - tot[-2], residue=tot[-1] - L1.held(True)[0], X=sum(a[5] for a in r1), rest=r, kappa=k, on=on)

def say(name, out):
    print("== %s: %d tunes" % (name, len(out)))
    print("   no crossing %d; last step not above zero %d; both %d" % (sum(r['X'] == 0 for r in out), sum(r['step'] <= 0 for r in out),
          sum(r['X'] == 0 and r['step'] <= 0 for r in out)))
    print("   Learned median %.1f (least %.1f, most %.1f); in the second half median %.2f (most %.2f); residue median %.1f" % (
          st.median(r['learned'] for r in out), min(r['learned'] for r in out), max(r['learned'] for r in out),
          st.median(r['late'] for r in out), max(r['late'] for r in out), st.median(r['residue'] for r in out)))

if __name__ == "__main__":
    # 1. nested: a quarter, a change of it, then a change of the half
    out = []
    for q in itertools.product(range(4), repeat=3):
        Q = [F[0]] + [F[i] for i in q]
        for c1 in range(4):
            h = Q + [CHG[c1](b) for b in Q]
            for c2 in range(4): out.append(read(h + [CHG[c2](b) for b in h]))
    say("nested by change", out)
    print("   the tunes with no crossing all cost:", {(round(r['paid'], 2), round(r['learned'], 2)) for r in out if r['X'] == 0})
    # 2. a free first half, then a change of it
    random.seed(5); out = []; seen = set()
    while len(seen) < 1534:
        idx = (0,) + tuple(random.randrange(4) for _ in range(7))
        if idx in seen: continue
        seen.add(idx); h = [F[i] for i in idx]
        for c in range(4): out.append(read(h + [CHG[c](b) for b in h]))
    say("second half a change of the first", out)
    print("   the tunes with no crossing all cost:", {(round(r['paid'], 2), round(r['learned'], 2)) for r in out if r['X'] == 0})
    # 3. any order
    random.seed(11); out = []; seen = set()
    while len(seen) < 7028:
        idx = (0,) + tuple(random.randrange(4) for _ in range(15))
        if idx in seen: continue
        seen.add(idx); out.append(read([F[i] for i in idx]))
    say("any order of the four forms", out)
    best = -9
    print("   the most learned in the second half for a given residue:")
    for r in sorted(out, key=lambda r: (r['residue'], -r['late'])):
        if r['late'] > best + 0.05:
            best = r['late']; print("     residue %5.1f  second half %5.2f  %s" % (r['residue'], r['late'], r['s']))
    # 4. the first song's first half and its change, with one or two bars of the second half replaced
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
    say("one or two planned departures in the second half", out)
    r = max((r for r in out if r['X'] == 0), key=lambda r: r['late'] / r['residue'])
    print("   most second-half learning per bit of residue, with no crossing:", r['s'], "second half %.2f residue %.2f rest %d (%.2f) stops on it: %s" % (
          r['late'], r['residue'], r['rest'], r['kappa'], r['on']))
