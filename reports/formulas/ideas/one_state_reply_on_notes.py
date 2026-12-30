"""A51's reply on notes alone (the maintainer's order of 30 Dec 18:05 ET; made-up lines only).

"A51 on notes alone.  A made-up tune of three or four phrases with no words: does the measure
tell a phrase that answers from one that only follows, and does it pass the reversal test?
Research vectors' finding of 16:30 (that part (ii) rests on the chances and not on the
measure) is the thing to settle first."

THE P USED IS THE LEDGER'S OWN, with nothing added but one chance of saying a line again:
  - a line is six different heights in some order (the six notes of the wall); dear(x) = the
    number of pairs with the higher note sung later (A32);
  - P0(x | theta) = (1/2)^(theta*dear(x)) / Z(theta), Z the product of A36;
  - the hearer does not know theta and learns it from the lines (A46): even belief over
    theta = 0, 0.1, ..., 2.0;
  - line t > 1 is, with chance rho, one of the earlier lines sung again (each equally), and
    otherwise fresh from P0.  rho = 0 is A36 and A46 with nothing added.
reply to line i by x = log2[P(l_i | the others, x) / P(l_i | the others)];  ask(i) = -log2 P(l_i | the others).

LINES:  plain0 = 5 4 3 2 1 0 (dear 0); plain1 = 5 4 3 2 0 1; plain1b = 4 5 3 2 1 0;
        plain1c = 5 4 3 1 2 0; plain1d = 5 3 4 2 1 0 (dear 1 each);
        DEAR = 1 0 3 2 5 4 and DEAR2 = 2 1 0 3 4 5 (dear 12 each, different lines).
TUNES:  c1 = plain0, plain1, DEAR.   c2 = plain0, plain1, plain1c.   c3 = plain0, DEAR, DEAR.

FORECASTS (written 30 Dec 18:5x ET, before any run):
  F1  rho = 0, after c1: ask(DEAR) is between 15 and 25 bits.  DEAR2 (fresh, as dear, another
      line) replies to DEAR by at least 2 bits, and to each plain line by less than nothing.
      plain1b replies to DEAR by less than nothing.
  F2  rho = 0: DEAR sung again replies, term for term, exactly as DEAR2 does (to 1e-9).  The
      reply sees how dear x is and nothing else, so twins tie.
  F3  reversal, rho = 0: after c1 DEAR2 replies more than plain1d does (by the sum, and by the
      term of the line that asked most); after c2 plain1d replies more than DEAR2 (by both).
  F4  rho = 0.3, after c1: DEAR sung again gives DEAR back at least 90 in 100 of what it asked;
      the fresh DEAR2 gives it at most 50 in 100.
  F5  rho = 0.3, after c3 (DEAR already sung twice): DEAR a third time replies, in all, by at
      most a tenth of what the second singing gave DEAR in F4.
  F6  rho = 0: at every place of c1 and c2, plain0 is the line that would ask least of all 720.

RESULT: (to be written after the one run)
"""
import itertools, math

N = 6
LINES = list(itertools.permutations(range(N)))
def dear(x):
    return sum(1 for a in range(N) for b in range(a + 1, N) if x[b] > x[a])
DEAROF = {x: dear(x) for x in LINES}
THETAS = [k / 10 for k in range(21)]
def logZ(th):
    q = 0.5 ** th
    return sum(math.log2(sum(q ** m for m in range(j))) for j in range(1, N + 1))
LZ = [logZ(t) for t in THETAS]
P0 = [[2 ** (-(t * d) - LZ[k]) for d in range(16)] for k, t in enumerate(THETAS)]

def joint(seq, rho, prior):
    tot = 0.0
    for k, w in enumerate(prior):
        p = w
        for t, x in enumerate(seq):
            fresh = P0[k][DEAROF[x]]
            if t == 0: p *= fresh
            else: p *= rho * seq[:t].count(x) / t + (1 - rho) * fresh
        tot += p
    return tot

def cond(seq, i, rho, prior):
    den = sum(joint(seq[:i] + (y,) + seq[i + 1:], rho, prior) for y in LINES)
    return joint(seq, rho, prior) / den

def reply(c, x, rho, prior):
    return [math.log2(cond(c + (x,), i, rho, prior) / cond(c, i, rho, prior)) for i in range(len(c))]
def ask(c, i, rho, prior):
    return -math.log2(cond(c, i, rho, prior))

p0 = (5, 4, 3, 2, 1, 0); p1 = (5, 4, 3, 2, 0, 1); p1b = (4, 5, 3, 2, 1, 0)
p1c = (5, 4, 3, 1, 2, 0); p1d = (5, 3, 4, 2, 1, 0)
D = (1, 0, 3, 2, 5, 4); D2 = (2, 1, 0, 3, 4, 5)
assert [DEAROF[x] for x in (p0, p1, p1b, p1c, p1d, D, D2)] == [0, 1, 1, 1, 1, 12, 12]
c1 = (p0, p1, D); c2 = (p0, p1, p1c); c3 = (p0, D, D)
EVEN = [1 / 21] * 21

def r(v): return [round(a, 2) for a in v]

def main():
    pr = EVEN
    a = ask(c1, 2, 0, pr)
    rD2 = reply(c1, D2, 0, pr); rpl = reply(c1, p1b, 0, pr); rD = reply(c1, D, 0, pr)
    print(f"F1 ask(DEAR) = {a:.2f}; DEAR2 replies {r(rD2)}; plain1b replies {r(rpl)}")
    print(f"F2 worst |DEAR again - DEAR2| = {max(abs(u - v) for u, v in zip(rD, rD2)):.1e}")
    for name, prior in (("even", EVEN),
                        ("leaning low", [2 ** (-t) / sum(2 ** (-s) for s in THETAS) for t in THETAS])):
        a1 = [ask(c1, i, 0, prior) for i in range(3)]; a2 = [ask(c2, i, 0, prior) for i in range(3)]
        m1 = a1.index(max(a1)); m2 = a2.index(max(a2))
        x1 = reply(c1, D2, 0, prior); y1 = reply(c1, p1d, 0, prior)
        x2 = reply(c2, D2, 0, prior); y2 = reply(c2, p1d, 0, prior)
        print(f"F3 ({name}) after c1: DEAR2 sum {sum(x1):.2f}, term {x1[m1]:.2f}; plain1d sum {sum(y1):.2f}, term {y1[m1]:.2f}"
              f" | after c2: DEAR2 sum {sum(x2):.2f}, term {x2[m2]:.2f}; plain1d sum {sum(y2):.2f}, term {y2[m2]:.2f}")
    a3 = ask(c1, 2, 0.3, pr)
    again = reply(c1, D, 0.3, pr); fresh = reply(c1, D2, 0.3, pr)
    print(f"F4 rho 0.3: ask(DEAR) = {a3:.2f}; DEAR again replies {r(again)} ({100 * again[2] / a3:.0f} in 100);"
          f" DEAR2 replies {r(fresh)} ({100 * fresh[2] / a3:.0f} in 100)")
    third = reply(c3, D, 0.3, pr)
    print(f"F5 rho 0.3 after c3: a third DEAR replies {r(third)}, in all {sum(third):.2f}"
          f" (the second singing gave {again[2]:.2f})")
    ok = True
    for c in (c1, c2):
        for i in range(3):
            js = {y: joint(c[:i] + (y,) + c[i + 1:], 0, pr) for y in LINES}
            ok &= max(js, key=js.get) == p0
    print(f"F6 plain0 asks least at every place: {ok}")
    for rho in (0.1, 0.6, 0.9):
        aa = ask(c1, 2, rho, pr)
        print(f"   rho {rho}: ask {aa:.2f}; again {reply(c1, D, rho, pr)[2]:.2f}; fresh {reply(c1, D2, rho, pr)[2]:.2f};"
              f" third in all {sum(reply(c3, D, rho, pr)):.2f}")

if __name__ == "__main__":
    main()
