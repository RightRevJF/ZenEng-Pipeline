"""Checks of the draft sequential price (nest_sequential.seq_chance):
(a) it agrees with the joined price on every complete reading (prefix ending in a line's end) = nest_changes_chance;
(b) properness: for random made-up prefixes and readings, sum over the next class and the next label of
    seq_chance(next) / seq_chance(now) is at most 1 (less only by forms that leave the K classes);
(c) the completions to length T (every next note and label) carry no more mass than the prefix itself (brute force)."""
import random, math, itertools
from nest_sequential import seq_chance
from one_listener_units import nest_changes_chance
from nest_sequential import split
random.seed(3); worst_a = 0.0; sums = []
for _ in range(200):
    K = random.randint(2, 5); n = random.randint(2, 9); cls = [random.randrange(K) for _ in range(n)]
    if random.random() < 0.5: cls = (cls[: n // 2] * 3)[:n]
    g = tuple(random.choice((0, 0, 1, 2)) for _ in range(n - 1)) + (2,)
    worst_a = max(worst_a, abs(math.log2(seq_chance(cls, g, K)) - math.log2(nest_changes_chance(split(cls, g)[0], K))))
    gp_ = g[:-1]; base = seq_chance(cls[:-1], gp_, K)
    s = sum(seq_chance(cls[:-1] + [c], gp_ + (x,), K) for c in range(K) for x in (0, 1, 2)) / base
    sums.append(s)
print(f"(a) complete readings, against nest_changes_chance: worst {worst_a:.1e} bits")
print(f"(b) one step on: sum over next class and label, 200 random prefixes: min {min(sums):.6f}, max {max(sums):.6f}")
worst_c = 0.0
for _ in range(25):
    K = random.randint(2, 3); t = random.randint(1, 3); T = t + random.randint(1, 3)
    cls0 = [random.randrange(K) for _ in range(t)]; g0 = tuple(random.choice((0, 1, 2)) for _ in range(t))
    tot = 0.0
    for rest in itertools.product(range(K), repeat=T - t):
        for lab in itertools.product((0, 1, 2), repeat=T - t - 1):
            tot += seq_chance(cls0 + list(rest), g0 + lab + (2,), K)
    # the prefix's mass splits into: lines ending by note T, and lines still going on at T; add the going-on ones
    for rest in itertools.product(range(K), repeat=T - t):
        for lab in itertools.product((0, 1, 2), repeat=T - t - 1):
            for last in (0, 1):
                tot += seq_chance(cls0 + list(rest), g0 + lab + (last,), K)
    worst_c = max(worst_c, tot / seq_chance(cls0, g0, K))
print(f"(c) mass of every completion to length T over the prefix's own chance (25 short prefixes): at most {worst_c:.6f} (must be <= 1; less by forms leaving the K classes)")
