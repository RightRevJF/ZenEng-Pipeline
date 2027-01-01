"""Arithmetic behind IDEA_an_octave_of_room.md (body's response, 1 January 2027). Made-up rooms only; nobody's data."""
import random
random.seed(5)
def share(room, w, key, octave=True):
    ok = 0
    for low, W in room:
        if octave: ok += (key - low) % 12 <= W - w
        else: ok += low <= key and key + w <= low + W
    return ok / len(room)
def best(room, w, octave=True):
    return max(share(room, w, k, octave) for k in range(-30, 50))
bad = n = 0
for _ in range(3000):
    N = random.randint(3, 60); kind = random.random()
    if kind < .33: lows = [random.randint(0, 11) for _ in range(N)]
    elif kind < .66: lows = [round(random.gauss(0, 4)) for _ in range(N)]
    else: lows = [random.choice((0, 3, 7, 12, 14)) for _ in range(N)]
    room = [(l, random.randint(12, 30)) for l in lows]; w = random.randint(4, 24)
    claim = sum(min(1, max(0, (W - w + 1) / 12)) for _, W in room) / N
    n += 1; bad += best(room, w) < claim - 1e-12
print('F1 rooms', n, 'below the claim', bad)
even = [(l, 23) for l in range(12)]
print('F2 even spread, W 23:', [(w, {round(share(even, w, k), 3) for k in range(12)}, round(min(1, (23 - w + 1) / 12), 3)) for w in (9, 12, 14, 16, 18, 21)])
bun = [(round(random.gauss(0, 2)), 23) for _ in range(400)]
print('F3 bunched: w, best key, worst key, claim', [(w, round(best(bun, w), 2), round(min(share(bun, w, k) for k in range(12)), 2), round(min(1, (24 - w) / 12), 2)) for w in (9, 12, 14, 16, 18, 21)])
mix = [(round(random.gauss(0, 4)) + random.choice((0, 12)), 23) for _ in range(2000)]
print('F4 men and women an octave apart: w, best with the octave, best without', [(w, round(best(mix, w), 2), round(best(mix, w, False), 2)) for w in (5, 7, 10, 12, 16)])
print('F5 claim at W 23 for 9, 16, 18, 24:', [round(100 * max(0, min(1, (24 - w) / 12))) for w in (9, 16, 18, 24)], 'print: 98 84 75 50')
