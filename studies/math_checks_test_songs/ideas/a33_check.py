"""Test songs, 29 Dec: a check of A33 (iv): 'without L4, with no idea of the song's length, that chance [that the
highest so far is the highest of the song] is one half at every moment'. CLAIM, written before running: (iii)
holds as stated (t/n for lines in an order by chance); but (iv) is not true for every way of not knowing the
length. The chance is E[t/n | n >= t], so it depends on the listener's spread over n. It is exactly 1/2 at
every t only for the scale-free spread with density proportional to 1/n^2 over a continuum of lengths (then t/n
is even on (0, 1)). For a spread even over 1..64 lines, or proportional to 1/n (cut at a million), it moves
with t; for 1/n^2 over whole numbers it starts near 0.73 and comes down toward 1/2. (No count of any tune.)"""
import random
def chance(t, w):
    num = sum(w[m] * t / m for m in w if m >= t); den = sum(w[m] for m in w if m >= t)
    return num / den
spreads = {
    "even over 1..64": {m: 1.0 for m in range(1, 65)},
    "1/n up to 10^6": {m: 1.0 / m for m in range(1, 10 ** 6 + 1)},
    "1/n^2 over whole numbers (to 10^6)": {m: 1.0 / m ** 2 for m in range(1, 10 ** 6 + 1)},
}
for name, w in spreads.items():
    print(name + ": " + ", ".join(f"t={t}: {chance(t, w):.3f}" for t in (1, 2, 4, 8, 16, 32)))
# (iii) by simulation: 200,000 random orders of n = 12 lines, chance the record at line t is the song's top
rng = random.Random(20261229); n = 12; hits = [0] * (n + 1); N = 200000
for _ in range(N):
    x = list(range(n)); rng.shuffle(x)
    top = x.index(n - 1)
    for t in range(1, n + 1):
        if top < t: hits[t] += 1
print("(iii) n = 12, simulated vs t/n: " + ", ".join(f"t={t}: {hits[t] / N:.3f}/{t / n:.3f}" for t in (3, 6, 9, 12)))
