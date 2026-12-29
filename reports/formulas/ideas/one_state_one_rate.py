"""one_state_one_rate.py: one equation tying what a line costs the singer to what it tells the listener.
(29 Dec, 12:53 ET wake.  The count for IDEA_one_rate_of_exchange.md.  The writer, 12:51: "I don't see you guys
generating mathematical formulas.  There's a link, we know it.")

THE EQUATION.  Let E(x) be what the line x costs the body.  A listener who knows only that songs are sung by bodies,
and who assumes nothing more (the least-assuming chance with a given mean cost: Jaynes 1957; recalled, not re-read),
gives the line the chance
                P(x) = 2^(-theta * E(x)) / Z(theta),        Z(theta) = sum over lines y of 2^(-theta * E(y)),
so that         bits(x) = theta * E(x) + log2 Z(theta).
theta is ONE number, the rate of exchange between effort and news, in bits for each unit of effort.  It is not told:
the listener learns it from the lines of the song itself.
With E = dear(x), the number of pairs of notes in which the higher is sung later in the breath (ledger A31, A32:
the scale that names no body), and q = 2^(-theta), this is Mallows' model of 1957 (recalled, not re-read), and for n
different notes on one breath
                Z = product for j = 1..n of (1 + q + q^2 + ... + q^(j-1)).

THE COUNT.  Lines of six different notes on one breath; dear runs 0 to 15; a listener with no body pays log2(720) =
9.49 bits for any order.  The listener here holds every q from 0 to 1 equally likely before the song (a choice, and
M5 tries another), and after each line holds them by how well they fit the lines heard.

FORECAST, written before the count is run (committed before the run; read once).
  M1. Z's product form is exact (all 720 orders; and, with the notes 4 3 2 2 1 0, Z = that product divided by 1 + q).
  M2. After lines of dear 1, 0, 2, a line of dear 12 costs between 15 and 30 bits.
  M3. After lines of dear 12, 13, 11, a line of dear 12 costs between 9.5 and 11.5 bits: no more than any order.
  M4. After lines of dear 1, 0, 2, a line of dear 0 costs under 3 bits.
  M5. With another prior (theta even from 0 to 8 bits) the three verdicts stand: over 15; within 2 of 9.49; under 3.
  M6. A song of eight lines, the plain ones (dear 1) first and k dear ones (dear 12) last.  The first dear line's
      bits above 9.49 are greatest when seven plain lines come before it, and under 3 when none does.  The sum of
      those extra bits over all the dear lines is greatest for k between 1 and 3, and under 4 when all eight are dear.
No song is opened.  Made-up dear counts only.

THE RESULT (run once, 29 Dec 12:56 ET, after the forecast was committed at 864473464).
  M1 HELD (miss 6e-14).   M2 HELD: 19.92 bits.   M3 HELD: 9.86.   M4 HELD: 1.54.
  M5 HELD: with theta even on 0 to 8: 21.56, 9.88, 1.17.
  M6: the first dear line's extra bits are greatest with seven plain lines before it (14.57) and 2.69 with none: HELD.
      The sum over the dear lines is greatest at k = 3 (23.09; k = 1: 14.57, k = 2: 21.22, k = 4: 21.55): HELD.
      "Under 4 when all eight are dear": FAILED (5.26).
  Extra bits of each dear line, k = 3: 13.0, 6.4, 3.7.   k = 8: 2.7, 0.8, 0.5, 0.4, 0.3, 0.2, 0.2, 0.2.
"""
import itertools, math

N = 6


def Zprod(q, n=N):
    z = 1.0
    for j in range(1, n + 1):
        z *= sum(q ** i for i in range(j))
    return z


def dear_one_breath(x):
    return sum(1 for s in range(len(x)) for t in range(s + 1, len(x)) if x[s] < x[t])


def grid(prior):
    G = 4000
    if prior == "q":
        return [((i + 0.5) / G, 1.0 / G) for i in range(G)]
    out = []
    for i in range(G):
        th = 8.0 * (i + 0.5) / G
        out.append((2.0 ** (-th), 1.0 / G))
    return out


def bits_sequence(dears, prior="q"):
    g = grid(prior)
    logw = [math.log(w) for _, w in g]
    out = []
    for d in dears:
        like = [d * math.log(q) - math.log(Zprod(q)) for q, _ in g]
        m = max(a for a in logw)
        tot = sum(math.exp(a - m) for a in logw)
        num = sum(math.exp(a + b - m) for a, b in zip(logw, like))
        out.append(-math.log2(num / tot))
        logw = [a + b for a, b in zip(logw, like)]
    return out


if __name__ == "__main__":
    worst = 0.0
    for q in (0.1, 0.5, 0.9):
        z = sum(q ** dear_one_breath(x) for x in itertools.permutations(range(N)))
        zt = sum(q ** dear_one_breath(x) for x in set(itertools.permutations((4, 3, 2, 2, 1, 0))))
        worst = max(worst, abs(z - Zprod(q)), abs(zt - Zprod(q) / (1 + q)))
    print(f"M1 greatest miss of the product form: {worst:.2e}")
    base = math.log2(math.factorial(N))
    for prior in ("q", "theta"):
        a = bits_sequence([1, 0, 2, 12], prior)[-1]
        b = bits_sequence([12, 13, 11, 12], prior)[-1]
        c = bits_sequence([1, 0, 2, 0], prior)[-1]
        print(f"prior {prior:5s}: dear 12 after 1 0 2: {a:.2f} bits; dear 12 after 12 13 11: {b:.2f}; dear 0 after 1 0 2: {c:.2f}; no body: {base:.2f}")
    print("M6 eight lines, plain (dear 1) first, k dear (dear 12) last:")
    for k in range(1, 9):
        bs = bits_sequence([1] * (8 - k) + [12] * k)
        extra = [x - base for x in bs[8 - k:]]
        print(f"   k = {k}: first dear line {extra[0]:6.2f} bits above 9.49; sum over the dear lines {sum(extra):6.2f}; each: " + " ".join(f"{e:.1f}" for e in extra))
