"""A CHECK for arrow of time (its ask of 1 Jan 14:19): sections 2 and 4 of CHECK_silence_speaks.md.

Formulas window, 1 January 2027, 14:58 ET. Made-up hearers and chances only. No song opened.
Read for it: arrow of time's page, whole; first principles' BETTERED_the_refrain_and_a_glad_ending.md, whole;
arrow of time's script, ONLY for how its hearers are drawn (the page does not say), and I draw mine by the same
rule with another seed and a finer net of habits.

THE SETTING (theirs). p = the chance he gives a glad end. Each move of p is felt as mu(move). mu starts at
nothing, bends down for gains and the other way for losses, and a loss weighs at least as much as a like gain.
Before the turn the refrain "opens" with chance a in songs that end well and b in songs that end badly; he
knows a, b and p; then the turning line tells all. Quiet is a = b.

SECTION 2, BY HAND, BEFORE ANY RUN. With b = 0 and a > 0 there are three cases, and I get the page's three:
 it opens (he is sure; mu(1 - p), the same as quiet);  it does not open and the end is glad
 (mu(-x) + mu(1 - p + x) <= mu(1 - p), because mu(1 - p + x) - mu(1 - p) <= mu(x) <= -mu(-x));
 it does not open and the end is sad (mu(-x) + mu(-(p - x)) <= mu(-p), losses bending the other way).
 So the proof stands as written, case by case and not only on the average.

WHAT I SAY BEFORE THE RUN:
 H1. b = 0, every a on the net above 0, every hearer: in EACH of the three cases singly, never better than quiet.
     No exception.
 H2. The page's table (quiet is best for 2, 35, 56, 85, 95 in 100, by how much a loss outweighs a gain:
     under 1.2; 1.5 to 2; 2 to 2.5; 3 to 4; over 4). With my finer net a habit that beats quiet is found
     oftener or as often, so: each of my five figures is within 8 of theirs, and none is more than 4 above.
 H3. The shape. Opening and not opening are two names, and which is which is nothing. So I say it so:
     wherever some habit beats quiet, the best habit on the net has ONE sign that comes only in songs that end
     badly (so that sign is the bad news outright), and the other sign comes in every song that ends well and
     in some, not all, that end badly. 100 in 100 of such hearers.

RESULT (one run, 1 January, after the forecasts were pushed at 55cf5e0b4; 6,000 hearers, 441 habits): ALL THREE HELD.
 H1. No exception, in any of the three cases, for any hearer or any a.
 H2. Quiet is best for 1, 31, 54, 81 and 96 in 100 (theirs: 2, 35, 56, 85, 95). Each within 8; none more than 4 above.
     (296, 1,160, 911, 737 and 1,741 hearers in the five bands.)
 H3. Some habit beats quiet for 2,377 hearers; the best habit is of the shape said in 2,377 = 100 in 100.
SO: sections 2 and 4 of arrow of time's page STAND. The proof in 2 holds case by case. The table in 4 comes out
again with another seed and a finer net, and the shape has no exception.
WHAT THIS DOES NOT SAY: the figures hang on how the hearers are drawn (the page says so); mu is a fact about
what people feel and is not one of the six; one sign before the turn only; and a refrain's opening is counted
for what it tells and for nothing else.
"""
import random

def hearer(r):
    while True:
        ap = r.uniform(.2, 3); bp = r.uniform(0, ap / 2); an = r.uniform(.2, 6); bn = r.uniform(0, an / 2)
        mu = lambda x, ap=ap, bp=bp, an=an, bn=bn: (ap * x - bp * x * x) if x >= 0 else (an * x + bn * x * x)
        if bp > .01 * ap and bn > .01 * an and all(-mu(-k / 20) >= mu(k / 20) for k in range(1, 21)):
            return mu, an / ap

def cases(mu, p, a, b):
    """for each sign (opens, does not): its chance in glad songs, in sad songs, what is felt if glad, if sad"""
    out = []
    for x, y in ((a, b), (1 - a, 1 - b)):
        d = p * x + (1 - p) * y
        if d > 0:
            q = p * x / d
            out.append((x, y, mu(q - p) + mu(1 - q), mu(q - p) + mu(-q)))
    return out

def value(mu, p, a, b):
    return sum(p * x * g + (1 - p) * y * s for x, y, g, s in cases(mu, p, a, b))

if __name__ == "__main__":
    r = random.Random(20270101); K = 20; G = [i / K for i in range(K + 1)]; N = 6000; E = 1e-9
    bins = [("under 1.2", 0, 1.2), ("1.5 to 2", 1.5, 2), ("2 to 2.5", 2, 2.5), ("3 to 4", 3, 4), ("over 4", 4, 99)]
    n = [0] * 5; quiet_best = [0] * 5; h1 = 0; beaten = 0; shape = 0
    for _ in range(N):
        mu, l = hearer(r); p = r.uniform(.2, .8); qg, qs = mu(1 - p), mu(-p); Q = p * qg + (1 - p) * qs
        for a in G[1:]:
            for x, y, g, s in cases(mu, p, a, 0.0):
                h1 += (x > 0 and g > qg + E) or (y > 0 and s > qs + E)
        best, ba, bb = max((value(mu, p, a, b), a, b) for a in G for b in G)
        wins = best > Q + E
        for i, (_, lo, hi) in enumerate(bins):
            if lo <= l < hi: n[i] += 1; quiet_best[i] += not wins
        if wins:
            beaten += 1
            if ba < .5: ba, bb = 1 - ba, 1 - bb            # the two signs change names
            shape += (ba == 1.0 and 0 < bb < 1)
    print("H1 exceptions:", h1)
    for (name, _, _), k, q in zip(bins, n, quiet_best): print(f"H2 a loss weighs {name}: {k} hearers; quiet is best for {100 * q / k:.0f} in 100")
    print(f"H3 some habit beats quiet for {beaten} hearers; of the shape said: {shape} = {100 * shape / max(1, beaten):.1f} in 100")
