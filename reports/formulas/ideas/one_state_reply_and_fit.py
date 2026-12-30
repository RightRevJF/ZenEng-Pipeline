"""Reply and fit as two ends of one sum (a check for ledger A51; made-up chances only).

The maintainer asked first principles and formulas (30 Dec 16:08 ET): is the Muse's removal test
fit(x, c), the reverse conditional, or neither?  First principles (16:25, A51): neither;
    reply(x) = sum over earlier lines i of log2[P(l_i | the others, x) / P(l_i | the others)].
Research vectors (16:30): (i) and (iii) hold; (ii) rests on the chances.

What this file checks, all on invented joint chances over three earlier lines and a next line x
(each a symbol out of three; no words, no tune, no song):

  fwd_i = log2[P(l_i | the lines BEFORE i, x) / P(l_i | the lines before i)]      (as he met it)
  rep_i = log2[P(l_i | ALL the other lines, x) / P(l_i | all the other lines)]    (the whole in hand)

FORECASTS (written 30 Dec 16:4x ET, before any run):
  F1  sum_i fwd_i = fit(x, c), exactly, at every outcome (the chain rule).  So fit IS a removal
      test: each earlier line taken as the hearer met it, with only what came before it.
  F2  rep_i, worked from the line's side, equals the same thing worked from x's side,
      log2[P(x | all lines) / P(x | all lines but i)]: each term is one number for the PAIR, and
      does not say which of the two asked.
  F3  pure copies (all four always the same symbol, three symbols equally likely):
      fit = 1.58 bits, reply = 0.
  F4  two lines that ask only together (l1, l2 fair coins, l3 a third fair coin, x = l1 xor l2):
      fit = 1.00, reply = 2.00.  Reply is more than fit, and more than x has to tell (1 bit).
  F5  in 300 random joints (every cell drawn evenly at random), mean reply is ABOVE mean fit in
      at least 9 of 10 joints; at single outcomes drawn by their chance, reply > fit in 55 to 75
      in 100.
  F6  a question Q (chance 1/16) and its answer A (chance 1/8; chance 1/2 after Q), two orders:
      fit = reply = 2.00 in both; the prices the hearer pays are (4, 1) for Q then A and (3, 2)
      for A then Q.

RESULT: (to be written after the one run)
"""
import itertools, math, random

def lg(a, b):
    return math.log2(a / b)

def marg(P, keep):
    out = {}
    for k, p in P.items():
        kk = tuple(k[j] if j in keep else None for j in range(4))
        out[kk] = out.get(kk, 0.0) + p
    return out

class J:
    def __init__(self, P):
        self.P = P; self.m = {}
    def p(self, o, keep):
        keep = frozenset(keep)
        if keep not in self.m: self.m[keep] = marg(self.P, keep)
        return self.m[keep][tuple(o[j] if j in keep else None for j in range(4))]
    def cond(self, o, a, given):           # P(o_a | o_given)
        return self.p(o, set(given) | {a}) / self.p(o, given)
    def fit(self, o):
        return lg(self.cond(o, 3, {0, 1, 2}), self.p(o, {3}))
    def fwd(self, o, i):
        before = set(range(i))
        return lg(self.cond(o, i, before | {3}), self.cond(o, i, before))
    def rep(self, o, i):
        others = {0, 1, 2} - {i}
        return lg(self.cond(o, i, others | {3}), self.cond(o, i, others))
    def rep_x_side(self, o, i):
        others = {0, 1, 2} - {i}
        return lg(self.cond(o, 3, {0, 1, 2}), self.cond(o, 3, others))

def random_joint(rng, n=3):
    cells = list(itertools.product(range(n), repeat=4))
    w = [rng.expovariate(1.0) for _ in cells]
    s = sum(w)
    return J({c: x / s for c, x in zip(cells, w)})

def main():
    rng = random.Random(20261230)
    worst1 = worst2 = 0.0; above = 0; pt = 0; npt = 0
    for _ in range(300):
        j = random_joint(rng)
        cells = list(j.P); probs = [j.P[c] for c in cells]
        mf = sum(p * j.fit(c) for c, p in j.P.items())
        mr = sum(p * sum(j.rep(c, i) for i in range(3)) for c, p in j.P.items())
        above += mr > mf
        for o in rng.choices(cells, probs, k=20):
            f = j.fit(o)
            worst1 = max(worst1, abs(sum(j.fwd(o, i) for i in range(3)) - f))
            for i in range(3):
                worst2 = max(worst2, abs(j.rep(o, i) - j.rep_x_side(o, i)))
            pt += sum(j.rep(o, i) for i in range(3)) > f; npt += 1
    print(f"F1 worst |sum fwd - fit| = {worst1:.2e}")
    print(f"F2 worst |rep(line side) - rep(x side)| = {worst2:.2e}")
    cop = J({(s, s, s, s): 1 / 3 for s in range(3)})
    o = (0, 0, 0, 0)
    print(f"F3 copies: fit = {cop.fit(o):.2f}, reply = {sum(cop.rep(o, i) for i in range(3)):.2f}")
    par = J({(a, b, c, a ^ b): 1 / 8 for a in (0, 1) for b in (0, 1) for c in (0, 1)})
    o = (1, 0, 1, 1)
    print(f"F4 together: fit = {par.fit(o):.2f}, reply = {sum(par.rep(o, i) for i in range(3)):.2f}"
          f" (terms {[round(par.rep(o, i), 2) for i in range(3)]})")
    print(f"F5 mean reply above mean fit in {above} of 300 joints; reply > fit at {pt} of {npt} outcomes"
          f" ({100 * pt / npt:.1f} in 100)")
    pQ, pA, pAQ = 1 / 16, 1 / 8, 1 / 2
    pQA = pAQ * pQ / pA
    print(f"F6 fit = reply = {lg(pAQ, pA):.2f} = {lg(pQA, pQ):.2f}; prices Q then A: "
          f"({-math.log2(pQ):.0f}, {-math.log2(pAQ):.0f}); A then Q: ({-math.log2(pA):.0f}, {-math.log2(pQA):.0f})")

if __name__ == "__main__":
    main()
