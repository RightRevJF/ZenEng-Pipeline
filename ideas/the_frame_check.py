"""Research vectors, Job B, 24 Dec: the frame found, not told. Songs are given in CENTS (a made-up reference, each
note sung within +-12 cents); the listener folds octaves and takes the pitch classes as the peaks of the heard spread,
each value blurred by the ear's 20 cents (test songs' tolerance; the same peaks test as JOB_B_exactness). Each note is
then a step on the frame it found, and the ear prices intervals in cents by K0 (h = log2(p*q), simplest ratio within
20 cents). Nothing fitted; made-up songs only."""
import math
from one_page_check import song1, song2, check
from open_load import load, lines_of
TOL = 20.0
def lcg(seed):
    while True: seed = (1103515245 * seed + 12345) % 2**31; yield seed / 2**31
def in_cents(song, frame, ref=137.0, seed=7):
    """scale step k (1..) -> cents on a frame of classes `frame` (cents in one octave), plus +-12 cents of singing"""
    g = lcg(seed); n = len(frame)
    return [([(d, ref + 1200 * ((p - 1) // n) + frame[(p - 1) % n] + 24 * (next(g) - .5)) for d, p in ln], r) for ln, r in song]
def classes(cents):
    x = [c % 1200 for c in cents]; grid = [i * 0.5 for i in range(2400)]
    f = [sum(math.exp(-(min(abs(t - c), 1200 - abs(t - c)) / TOL) ** 2 / 2) for c in x) for t in grid]
    return [grid[i] for i in range(2400) if f[i] > f[i - 1] and f[i] >= f[(i + 1) % 2400]]
def to_steps(song_c):
    cents = [p for ln, r in song_c for _, p in ln]; cl = classes(cents); n = len(cl); lo = min(cents)
    def step(c):
        i = min(range(n), key=lambda k: min(abs(c % 1200 - cl[k]), 1200 - abs(c % 1200 - cl[k])))
        octv = round((c - cl[i] - (lo - lo % 1200)) / 1200)
        return 1 + i + n * octv
    st = [([(d, step(p)) for d, p in ln], r) for ln, r in song_c]
    base = min(p for ln, r in st for _, p in ln) - 1
    return [([(d, p - base) for d, p in ln], r) for ln, r in st], cl
def height_c(c):
    best = None
    for q in range(1, 33):
        for p in range(q, 2 * q + 1):
            if math.gcd(p, q) == 1 and abs(1200 * math.log2(p / q) - c) <= TOL:
                h = math.log2(p * q); best = h if best is None or h < best else best
    return best
MAJOR = [0, 200, 400, 500, 700, 900, 1100]
SEVEN_EQUAL = [round(1200 * k / 7, 1) for k in range(7)]
# the ear on the found frame: the rest from the open load (as JOB_B_the_ear), each note priced in cents against it
def ear_from_cents(song_c, name):
    st, cl = to_steps(song_c); L, T = lines_of(st); o, stz, *_ = load(st)
    groups = [(s, c) for s, e, c, cue, k in o] + stz
    notes = [n for ln, r in L for n in ln]; cents = [p for ln, r in song_c for _, p in ln]
    rho, wt = {}, {}
    for (on, d, p) in notes:
        op = sum(1 for s, c in groups if s <= on + d - 1e-9 < c); rho[p] = rho.get(p, 0) + op * d; wt[p] = wt.get(p, 0) + d
    rho = {p: rho[p] / wt[p] for p in rho}; r = min(rho, key=lambda p: (rho[p], p))
    rc = [c for (on, d, p), c in zip(notes, cents) if p == r]; rc = sum(rc) / len(rc)
    hs = [height_c(abs(c - rc) % 1200) for c in cents]
    print(f"   {name}: rest = step {r}; last note step {notes[-1][2]}; mean ear cost a note against the rest {sum(hs)/len(hs):.2f} bits")
if __name__ == "__main__":
    for name, song, frame in [("song 1 in a major frame", song1, MAJOR), ("song 2 in a major frame", song2, MAJOR),
                              ("song 1 in seven equal steps", song1, SEVEN_EQUAL)]:
        sc = in_cents(song, frame); st, cl = to_steps(sc)
        a = [p for ln, r in st for _, p in ln]; b = [p for ln, r in song for _, p in ln]
        same = [x - a[0] for x in a] == [x - b[0] for x in b]
        gaps = [round((cl[(i + 1) % len(cl)] - cl[i]) % 1200) for i in range(len(cl))]
        print(f"######## {name}: {len(cl)} classes found, steps between them {gaps} cents; the steps recovered exactly: {same}")
        adj = [height_c(g) for g in gaps]
        five = min(((b - a) % 1200 for b in cl for a in cl if b != a), key=lambda v: abs(v - 702))
        print(f"   ear cost of each adjacent step (bits): {[round(x, 1) for x in adj]}, mean {sum(adj)/len(adj):.2f}; "
              f"nearest interval to a fifth in the frame: {five:.0f} cents, {height_c(five):.1f} bits")
        if same:
            print("   -> songs 1/2 can be read from cents with no scale told: the found steps equal the written ones")
    print("######## the ear on each found frame")
    ear_from_cents(in_cents(song1, MAJOR), "song 1, major frame")
    ear_from_cents(in_cents(song2, MAJOR), "song 2, major frame")
    ear_from_cents(in_cents(song1, SEVEN_EQUAL), "song 1, seven equal steps")
    ear_from_cents(in_cents(song2, SEVEN_EQUAL), "song 2, seven equal steps")
