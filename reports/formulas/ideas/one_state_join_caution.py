"""one_state_join_caution.py: what in ledger A36 should not be carried into the join with A37 as it stands.
(29 Dec, 14:44 ET wake.  First principles, 13:57: "Formulas, is there anything in A36 you would not want carried into
a join?"  A check of my own entry against the join  bits = theta*E + log2 Z(theta) - C.  By hand, then counted.)

THE POINT.  A37's theorem is about a CHANCE: averaged over the songs it might as well have been, a listener who has
had C bits is right with chance at most (1/2)^(log2 W - C).  A36's equation is about ONE line's surprise.  Put
together carelessly they say "chance at most (1/2)^(theta*E + log2 Z - C)", and that is wrong twice over:
 (a) AVERAGED over the lines at their own chances, the best a listener with C bits can do is at most
         2^C * (the greatest chance of any line) = (1/2)^(log2 Z(theta) + theta*E_least - C),
     and E_least is 0 for the count of dear pairs.  The theta*E term is NOT in the bound.  Since Z(theta) <= W, the
     body makes the listener's task easier, not harder: it narrows what a song could have been.
 (b) For ONE line x, a listener who sings by drawing from what he believes (as in A14) is right with the chance
         P(x) / P(all the lines his C bits leave open),
     so what he lacks is  theta*E(x) + log2 Z(theta) - c(x),  where c(x) = -log2 P(what reached him) is the SURPRISE
     of what reached him, not the number of bits in it.  The two agree only at theta = 0 with cells of one size.

EXPECTED (by hand; these are identities, not guesses):
  N1. On all orders of four notes, for every theta tried and every way tried of telling him 1 or 2 bits: the best
      guesser's chance is never above 2^C * P_greatest, and it IS above (1/2)^(mean of theta*E + log2 Z - C) in some.
  N2. The drawing listener's chance for each line is exactly (1/2)^(theta*E(x) + log2 Z - c(x)).
No song is opened.  Made-up lines only.

THE RESULT (29 Dec 14:46 ET).  As expected.
  N1: 1,600 trials: the best guesser is never above 2^C * P_greatest; it is above the careless bound in 1,195 (nearly
      every trial with theta above nothing; never at theta = 0, where the two bounds are one).
  N2: the one-line identity holds to 7e-16.
  log2 Z for four notes: 4.58 bits at theta = 0 (which is log2 W), 2.30 at theta = 1, 1.12 at theta = 2.
"""
import itertools, math, random

N = 4


def dear(x):
    return sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])


if __name__ == "__main__":
    rng = random.Random(7)
    orders = list(itertools.permutations(range(N)))
    over_bound = over_naive = 0; worst2 = 0.0; trials = 0
    for theta in (0.0, 0.5, 1.0, 2.0):
        w = {x: 2.0 ** (-theta * dear(x)) for x in orders}
        Z = sum(w.values()); P = {x: w[x] / Z for x in orders}
        pmax = max(P.values()); meanE = sum(P[x] * dear(x) for x in orders)
        for C in (1, 2):
            for _ in range(200):
                cell = {x: rng.randrange(2 ** C) for x in orders}
                best = sum(max((P[x] for x in orders if cell[x] == c), default=0.0) for c in range(2 ** C))
                trials += 1
                over_bound += best > (2 ** C) * pmax + 1e-12
                over_naive += best > 0.5 ** (theta * meanE + math.log2(Z) - C) + 1e-12
                pc = {c: sum(P[x] for x in orders if cell[x] == c) for c in range(2 ** C)}
                for x in orders:
                    lack = theta * dear(x) + math.log2(Z) - (-math.log2(pc[cell[x]]))
                    worst2 = max(worst2, abs(P[x] / pc[cell[x]] - 0.5 ** lack))
    print(f"N1 {trials} trials: best guesser above 2^C * P_greatest: {over_bound}; above the careless bound: {over_naive}")
    print(f"N2 greatest miss of the one-line identity: {worst2:.1e}")
    for theta in (0.0, 1.0, 2.0):
        Z = sum(2.0 ** (-theta * dear(x)) for x in orders)
        print(f"   theta = {theta}: log2 Z = {math.log2(Z):.2f} bits (log2 W = {math.log2(len(orders)):.2f})")
