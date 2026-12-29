"""one_state_stop_learned.py: when a stop is expected, for a listener told only that a breath has a longest length.
(29 Dec, 01:47 ET wake.  A check on ledger A29 (ii) and on research vectors' note of 01:46, not an idea page.)

THE QUESTION.  A29 (ii): "if a breath lasts at most T and u of it are gone with no stop, the chance of a stop at the
next beat, with nothing more to go by, is 1/(T - u).  It climbs to certainty."  Research vectors (01:46): that is the
shape of stops spread evenly over a breath; under A28's own law (one chance s of a stop at every beat, s held even)
the chance is 1/(u + 2) and FALLS until the breath is out; real breaths are nearer a hump; "which is right for a
listener is a fact about breaths."  Is it a fact that must be told?

THE ANSWER PUT TO THE COUNT.  It need not be told (as in C11, the chance of news).  Tell the listener only the cap T
(A23).  A line's length is one of 1..T.  Let the listener be fair among ALL ways lengths could fall (Krichevsky and
Trofimov's rule over T things; recalled, not re-read): after n lines, n_k of them of length k,
        chance the next line has length k   =  (n_k + 1/2) / (n + T/2),
        chance of a stop at beat u + 1, given u gone  =  (n_{u+1} + 1/2) / (lines longer than u  +  (T - u)/2).
Call this listener K.  By hand: with no line heard, K's chance is (1/2) / ((T - u)/2) = 1/(T - u): A29 (ii) exactly.
After lines have been heard the chance rises at the lengths the song has used: the hump, learned from the song.
Listener G is A28's law as research vectors reads it for stops: one chance s for every beat, held even, learned
across the song (Laplace: (stops + 1) / (beats + 2)), and forced to 1 at beat T.

FORECAST, written before the count is run (committed before the run; read once).  T = 12 beats.
  H1. With no line heard, K's chance of a stop after u beats is 1/(T - u) at every u.  (An identity; could fail only
      by my error.)
  H2. Eight lines, every one of 8 beats: K pays between 11 and 14 bits for the eight stops' places; G pays between
      34 and 40.
  H3. After those eight lines K's chance of a stop at beat 8 (seven gone) is above 0.75, and at beat 4 under 0.06.
  H4. Eight lines of lengths 1 3 2 7 1 4 2 5 (no habit): G pays LESS than K, by under 6 bits.
  H5. Over every possible eight lengths (all 75,582 tables of counts), what K pays above the best fixed law for those
      eight is never more than (T - 1)/2 * log2(8) + log2(T) = 20.1 bits, and the worst case is eight lines alike.
No song is opened.  Made-up line lengths only.

THE RESULT (run once, 29 Dec 01:49 ET, after the forecast was committed at a9f64685).  All five held.
  H1 true.  H2: K 12.68 bits, G 38.07.  H3: 0.81 at beat 8, 0.04 at beat 4 (K's chance beat by beat after the eight
  lines: 0.04 0.04 0.04 0.04 0.04 0.04 0.05 0.81 0.25 0.33 0.50 1.00).  H4: K 30.46, G 24.75 (G less by 5.71).
  H5: worst 12.68 bits, at eight lines alike; bound 20.08.
  Lines all of 8 beats: 32 lines K 22.1, G 143.4; 128 lines K 32.6, G 561.9 (G pays about 4.4 bits a line for ever).
  H1 to H3 and H5 I had worked by hand before the run, so only H4 was at risk.
  WEAK POINTS.  K needs T in beats, which is a number about people and a tempo.  K counts a line's length and knows
  nothing of which line it is (A28 knows the order and nothing of the length); a listener of both is not built.
  With no line heard K gives every place for the first stop the same whole price, log2(T): its chance of a stop
  "next" climbs, but it cannot say where the first line will end.  That is A29 (i) again, with the body let in.
"""
import itertools, math

T = 12


def K_hazard(counts, u):
    longer = sum(counts[k] for k in range(u + 1, T + 1))
    return (counts[u + 1] + 0.5) / (longer + (T - u) / 2)


def K_bits(lengths):
    counts = [0] * (T + 1); bits = 0.0
    for L in lengths:
        n = sum(counts); bits -= math.log2((counts[L] + 0.5) / (n + T / 2)); counts[L] += 1
    return bits, counts


def G_bits(lengths):
    stops = beats = 0; bits = 0.0
    for L in lengths:
        for u in range(L):
            p = 1.0 if u + 1 == T else (stops + 1) / (beats + 2)
            if u + 1 == L:
                bits -= math.log2(p); stops += 1
            else:
                bits -= math.log2(1 - p)
            beats += 1
    return bits


def compositions(n, parts):
    if parts == 1:
        yield (n,); return
    for i in range(n + 1):
        for rest in compositions(n - i, parts - 1):
            yield (i,) + rest


if __name__ == "__main__":
    empty = [0] * (T + 1)
    print("H1 no line heard, K's chance of a stop after u beats:",
          all(abs(K_hazard(empty, u) - 1 / (T - u)) < 1e-12 for u in range(T)))
    a = [8] * 8
    kb, counts = K_bits(a)
    print(f"H2 eight lines of 8: K {kb:.2f} bits, G {G_bits(a):.2f} bits")
    print(f"H3 after them: K's chance of a stop at beat 8: {K_hazard(counts, 7):.3f}; at beat 4: {K_hazard(counts, 3):.3f}")
    print("   K's chance at each beat:", " ".join(f"{K_hazard(counts, u):.2f}" for u in range(T)))
    d = [1, 3, 2, 7, 1, 4, 2, 5]
    print(f"H4 lengths {d}: K {K_bits(d)[0]:.2f} bits, G {G_bits(d):.2f} bits")
    worst = (-1, None)
    lg = math.lgamma
    for c in compositions(8, T):
        logk = sum(lg(x + 0.5) - lg(0.5) for x in c) - (lg(8 + T / 2) - lg(T / 2))
        logml = sum(x * math.log(x / 8) for x in c if x)
        r = (logml - logk) / math.log(2)
        if r > worst[0] + 1e-12: worst = (r, c)
    print(f"H5 worst that K pays above the best fixed law, eight lines: {worst[0]:.2f} bits at counts {worst[1]}; bound {(T - 1) / 2 * 3 + math.log2(T):.2f}")
    for n in (8, 32, 128):
        print(f"   {n} lines all of 8 beats: K {K_bits([8] * n)[0]:.1f} bits, G {G_bits([8] * n):.1f} bits")
