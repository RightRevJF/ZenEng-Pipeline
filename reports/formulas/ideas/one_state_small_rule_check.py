"""A check of "the small rule a song keeps" (first principles and learning progress, second
draft, 31 Dec 14:50 ET; the maintainer, 13:22: "formulas, research vectors: check the joint
page when it is in").  Research vectors has checked section 4 and section 2's law.  This file
checks what is left to me: section 2's figures against plain habits of MY choosing, and
section 5's line on my own count (C17).  Made-up deals of "echo" and "no echo" at seven joins,
and the page's own made-up song.

THE PAGE: the rule is "if a line stops short, the next opens as it opened; if not, some other
way".  Its proof, if always kept, is log2 C(J, k).  "By turns it proves nothing."  Of the 35
ways to lay four short stops among seven joins the regular one scores 0 and seven score the
whole 5.1.  Section 5: on formulas' count the song is below par.

BY HAND, before the run:
  The rule's proof is EXACT for the even-handed learner and not only by leading terms.  He who
  holds the rule bets on echoes with one count after short lines and another after full ones;
  he who holds nothing bets with one count for all.  Kept always, the ratio of their chances is
       Gamma(1/2)^2 Gamma(J + 1) / [Gamma(k + 1) Gamma(J - k + 1) pi]  =  C(J, k),
  for the pi's cancel.  So log2 C(7, 4) = 5.13 bits, whatever the order of the joins.

MY PLAIN HABITS (rivals that do not look at how the line stopped), each an even-handed learner:
  coin    one count for every join;
  turns   one count for the odd joins and one for the even;
  runs    one count after an echo and one after none ("echoes come in runs").
  net = the cheapest plain habit's cost - the rule's cost.  No price is charged to any habit.

FORECASTS (written 31 Dec 15:0x ET, before any run):
  F1  on the page's song (echoes at joins 1, 2, 6, 7): coin 8.68 bits, the rule 3.55, net 5.13;
      turns 9.41 and runs 9.00, so neither beats the coin and the whole 5.13 stands.
  F2  of the 35 deals, the whole 5.13 stands (the coin is the cheapest plain habit) in 5 to 15.
      The page says seven.
  F3  the deal by turns (echo, none, echo, none, ...) nets under 1 bit.
  F4  my count (C17's rule: cells tied if one is the other again, moved, upside down or
      backwards) on the page's song, openings and endings as its cells: below par.  By hand
      four families, the smallest of two: 4 x 2 = 8 against a par of 16.

RESULT (one run, 31 Dec 14:52 ET, at 5df397146, which is when the forecasts were written too:
"15:0x" above was a guess at the clock; F1, F3, F4 held; F2 FAILED and is not re-formed):
  F1 held: rule 3.55, coin 8.68, runs 9.00, turns 9.42 (I had 9.41 by hand); net 5.13 = log2 35.
  F2 FAILED: the whole 5.13 stands in 23 of the 35 deals, not in 5 to 15.  The page's seven
      comes from a larger book of plain habits than my three, and from charging each its
      price; with coin, turns and runs alone, two deals in three keep the whole proof.
  F3 held: by turns the net is 0.00 exactly.  "Turns" makes the very same bets as the rule.
  F4 held: families of 2, 4, 5 and 5 cells; 4 x 2 = 8 against par 16.
What it says:
  - Section 2's law is exact for the even-handed learner (the identity above), and "by turns
    it proves nothing" is exact.
  - HOW MANY deals keep the whole proof is not a property of the rule.  It is a property of
    the book of plain habits he is taken to hold: 7 in the page's book, 23 in mine.  That is
    the page's own breaking point 5, with a number on it.
  - Section 5's line on my count is right, by my own rule as well as by the page's argument.
"""
import itertools, math

def kt(bits):
    p, c = 1.0, [0, 0]
    for b in bits:
        p *= (c[b] + 0.5) / (c[0] + c[1] + 1); c[b] += 1
    return p
cost = lambda p: -math.log2(p)

def costs(echo):
    J = len(echo)
    rule = cost(kt([1] * sum(echo)) * kt([0] * (J - sum(echo))))   # always kept: echo exactly after short lines
    coin = cost(kt(echo))
    turns = cost(kt(echo[0::2]) * kt(echo[1::2]))
    runs = cost(0.5 * kt([echo[i] for i in range(1, J) if echo[i - 1]]) * kt([echo[i] for i in range(1, J) if not echo[i - 1]]))
    return rule, coin, turns, runs

def shape(c):
    iv = tuple(b - a for a, b in zip(c, c[1:]))
    return (len(c),) + min(iv, tuple(-x for x in iv), tuple(-x for x in reversed(iv)), tuple(reversed(iv)))

def main():
    song_echo = [1, 1, 0, 0, 0, 1, 1]
    r, c, t, u = costs(song_echo)
    print(f"F1 the page's song: rule {r:.2f}, coin {c:.2f}, turns {t:.2f}, runs {u:.2f}; net {min(c, t, u) - r:.2f}; log2 C(7,4) = {math.log2(35):.2f}")
    whole = 0; nets = []
    for pl in itertools.combinations(range(7), 4):
        e = [1 if j in pl else 0 for j in range(7)]
        r, c, t, u = costs(e); net = min(c, t, u) - r; nets.append((round(net, 2), "".join("Y" if x else "." for x in e)))
        whole += abs(net - math.log2(35)) < 1e-9
    print(f"F2 deals where the whole 5.13 stands: {whole} of 35; the page's song among them: {(5.13, 'YY...YY') in nets}")
    print("   lowest five nets:", sorted(nets)[:5])
    r, c, t, u = costs([1, 0, 1, 0, 1, 0, 1]); print(f"F3 by turns: rule {r:.2f}, coin {c:.2f}, turns {t:.2f}, runs {u:.2f}; net {min(c, t, u) - r:.2f}")
    lines = [((0, 2, 4), (3,)), ((0, 2, 4), (1,)), ((0, 2, 4), (5, 3, 1)), ((5, 4, 2), (1, 2, 0)),
             ((1, 3, 5), (4, 2, 3)), ((4, 2, 1), (2,)), ((4, 2, 1), (5,)), ((4, 2, 1), (3, 1, 0))]
    fam = {}
    for o, e in lines:
        for cell in (o, e): fam[shape(cell)] = fam.get(shape(cell), 0) + 1
    print(f"F4 families {sorted(fam.values())}: k = {len(fam)}, d = {min(fam.values())}, k x d = {len(fam) * min(fam.values())} against par {sum(fam.values())}")

if __name__ == "__main__":
    main()
