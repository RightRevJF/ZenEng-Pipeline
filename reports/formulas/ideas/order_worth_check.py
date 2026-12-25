"""Counts for BUILD_4_what_the_order_is_worth.md.

Made-up tunes only (sixteen bars, the four forms of one made-up figure). No song is opened.
  order worth at size z  =  the mean Paid of the tune with its z-bar units put in random order, less its own Paid
It is zero for a loop, and zero on the average for a tune in random order (a random order is one of its own shuffles).
Run: python3 order_worth_check.py     (about three minutes)
"""
import random, statistics as st
import plain_listener_check as P
import understood_check as U

F = U.F; NM = U.NM

def bars(s): return [F[NM.index(c)] for c in s]
def paid(s): return sum(a[0] for a in P.run(bars(s))[1])
def shuffled(s, z, rng):
    parts = [s[i:i + z] for i in range(0, len(s), z)]; rng.shuffle(parts); return "".join(parts)
def worth(s, z, n=200, seed=1):
    rng = random.Random(seed); xs = [paid(shuffled(s, z, rng)) for _ in range(n)]
    return st.mean(xs) - paid(s), st.pstdev(xs) / n ** 0.5

def wins(s, second=False):
    """the maintainer's game on the plain listener: 1 where the bar that came was the listener's best guess
    (shared among equal best guesses), bar by bar; bar 1 of a first hearing is no bet"""
    bb = bars(s); Ls = P.run(bb)[0].copy() if second else P.L(); out = []
    for i in range(len(bb)):
        v = {}
        for _, vv in Ls.predict(bb, i):
            for y, c in vv.items(): v[y] = v.get(y, 0) + c
        if i > 0 or second:
            if not v: out.append(1.0 / (len(Ls.known) + 1) if bb[i] in Ls.known else 0.0)
            else:
                m = max(v.values()); top = [y for y, c in v.items() if c == m]
                out.append(1.0 / len(top) if bb[i] in top else 0.0)
        Ls.hear(bb, i)
    return out

TUNES = (("a loop", "G" * 16), ("perfectly nested", "GGGGTTTTBBBBRRRR"), ("first song", "GTGTBRGTBRBRGTGG"),
         ("first song ending on C", "GTGTBRGTBRBRGTBR"), ("second song", "GTGTBRGTGTTTBRGT"))

if __name__ == "__main__":
    print("order worth (bits), with the standard error of the mean over 200 shuffles")
    for name, s in TUNES:
        w = [worth(s, z) for z in (1, 2, 4)]
        print("%-24s Paid %.2f | bars %+.1f (%.1f) | lines %+.1f (%.1f) | quarters %+.1f (%.1f)" % (
              name, paid(s), w[0][0], w[0][1], w[1][0], w[1][1], w[2][0], w[2][1]))
    # one named shuffle of the first song, bar by bar, for the page
    rng = random.Random(1); sh = shuffled("GTGTBRGTBRBRGTGG", 1, rng); r = P.run(bars(sh))[1]
    print("one shuffle of the first song:", sh, "paid by bar:", " ".join("%.2f" % a[0] for a in r), "total %.2f" % sum(a[0] for a in r))
    # tunes in random order
    random.seed(21); ws = []
    for _ in range(60):
        s = "G" + "".join(random.choice(NM) for _ in range(15)); ws.append(worth(s, 1, n=60, seed=3)[0])
    print("60 tunes in random order: order worth of bars: mean %+.2f, from %+.1f to %+.1f, standard deviation %.1f" % (
          st.mean(ws), min(ws), max(ws), st.pstdev(ws)))
    # understood in the second half, against the tune's own shuffles
    print("understood in the second half, own value and the mean of 40 bar-shuffles:")
    for name, s in TUNES:
        rng = random.Random(1); own = U.read(bars(s)); sh = [U.read(bars(shuffled(s, 1, rng))) for _ in range(40)]
        print("%-24s %.2f against %.2f; understood %.2f against %.2f; rote %.2f against %.2f" % (
              name, own['und2'], st.mean(r['und2'] for r in sh), own['und'], st.mean(r['und'] for r in sh), own['rote'], st.mean(r['rote'] for r in sh)))
    # the maintainer's game (their ONE_PAGE, line 4: learning is fastest at about 84 wins in 100)
    print("win rate of the listener's best guess: first hearing (first half, second half); second hearing")
    for name, s in TUNES:
        w = wins(s); w2 = wins(s, True)
        print("%-24s %.2f (%.2f, %.2f); %.2f" % (name, st.mean(w), st.mean(w[:7]), st.mean(w[7:]), st.mean(w2)))
    random.seed(21); g = [st.mean(wins("G" + "".join(random.choice(NM) for _ in range(15)))) for _ in range(300)]
    print("300 tunes in random order: mean %.2f, from %.2f to %.2f" % (st.mean(g), min(g), max(g)))
    # the third song (section 4b)
    s3 = "GTGTBRGTBRGRGTBT"; own = U.read(bars(s3)); w = [worth(s3, z) for z in (1, 2, 4)]
    print("third song %s: Paid %.2f, Learned %.2f = understood %.2f + rote %.2f, understood in the second half %.2f, residue %.2f, last step %+.2f, crossings %d" % (
          s3, own['paid'], own['learned'], own['und'], own['rote'], own['und2'], own['res'], own['step'], own['X']))
    print("   order worth: bars %+.1f, lines %+.1f, quarters %+.1f; best guess right %.2f, second hearing %.2f" % (
          w[0][0], w[1][0], w[2][0], st.mean(wins(s3)), st.mean(wins(s3, True))))
