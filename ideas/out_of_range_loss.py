"""Where the one-step mass below 1 goes: with every form kept inside the K classes (K large against the tune), the
sum over next class and label should be exactly 1."""
import random
from nest_sequential import seq_chance
random.seed(5); sums = []
for _ in range(100):
    K = 40; n = random.randint(2, 8); cls = [18 + random.randrange(4) for _ in range(n)]
    if random.random() < 0.5: cls = (cls[: n // 2] * 3)[:n]
    g = tuple(random.choice((0, 0, 1, 2)) for _ in range(n)); base = seq_chance(cls, g, K)
    sums.append(sum(seq_chance(cls + [c], g + (x,), K) for c in range(K) for x in (0, 1, 2)) / base)
print(f"K = 40, tunes in the middle: one-step sums min {min(sums):.12f}, max {max(sums):.12f}")
