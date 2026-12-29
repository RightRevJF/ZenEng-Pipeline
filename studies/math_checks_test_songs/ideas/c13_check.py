"""Test songs, 29 Dec, early: formulas' ask (01:49) to check ledger C13 on my own build. RULE, committed before
running (built from the entry's words only; formulas' script not opened):
- Line lengths k in 1..T beats (T = 12). LEARNED listener: before each line, the length has chance
  (n_k + 1/2) / (n + T/2) (Krichevsky-Trofimov over the T lengths), n_k = earlier lines of length k. Asked beat by
  beat, the chance of a stop at beat u + 1 is then (n_{u+1} + 1/2) / (lines longer than u + (T - u)/2). Its price
  for a song is the sum of -log2 of the chances of the lengths heard.
- ONE-CHANCE listener: one unknown chance p of a stop at every beat, the same at every beat, p with the
  Krichevsky-Trofimov prior Beta(1/2, 1/2); a stop is forced at beat T. Price = -log2 of the chance of the whole
  run of stop / no stop. (Also printed with p held even, Beta(1, 1), since the entry does not say which.)
FORECASTS, written first: 0.81 and 0.04 for the two chances after eight lines of 8 beats; 12.7 bits for those
eight lines under the learned rule; 38.1 under the one-chance rule with one of the two priors; 33 and 562 at
128 lines. Not forecast: the 5.7 bits 'on eight lengths with no habit', since the entry does not say which
lengths; I print it for lengths 1..8 each once, and for a draw of eight lengths, even on 1..12, seed 20261229."""
from math import log2, lgamma, log
import random
T = 12

def learned(lengths):
    n = [0] * (T + 1); tot = 0.0; N = 0
    for k in lengths:
        tot += -log2((n[k] + 0.5) / (N + T / 2)); n[k] += 1; N += 1
    return tot

def hazard_after(lengths, u):
    n = [0] * (T + 1)
    for k in lengths: n[k] += 1
    longer = sum(1 for k in lengths if k > u)
    return (n[u + 1] + 0.5) / (longer + (T - u) / 2)

def one_chance(lengths, a):
    stops = 0; goes = 0
    for k in lengths:
        goes += k - 1
        if k < T: stops += 1
    lb = lgamma(stops + a) + lgamma(goes + a) - lgamma(stops + goes + 2 * a) - (2 * lgamma(a) - lgamma(2 * a))
    return -lb / log(2)

eight = [8] * 8
print(f"after eight lines of 8 beats: stop at beat 8: {hazard_after(eight, 7):.3f}; at beat 4: {hazard_after(eight, 3):.3f}")
print(f"eight lines of 8: learned {learned(eight):.1f}; one chance, Beta(1/2,1/2) {one_chance(eight, 0.5):.1f}, even {one_chance(eight, 1.0):.1f}")
l128 = [8] * 128
print(f"128 lines of 8: learned {learned(l128):.1f}; one chance, Beta(1/2,1/2) {one_chance(l128, 0.5):.1f}, even {one_chance(l128, 1.0):.1f}")
for name, L in [("lengths 1..8 once each", list(range(1, 9))),
                ("eight drawn even on 1..12, seed 20261229", (lambda r: [r.randint(1, 12) for _ in range(8)])(random.Random(20261229)))]:
    a, b, c = learned(L), one_chance(L, 0.5), one_chance(L, 1.0)
    print(f"{name} {L}: learned {a:.1f}; one chance {b:.1f} / {c:.1f}; learned less one-chance: {a - b:+.1f} / {a - c:+.1f}")

# FAULT DECLARED, 29 Dec 02:01: run 1 (c13_check.out_run1.txt) made a new generator for each draw, so all eight
# lengths were the same (11). That was not the rule. Mended to one generator for the eight; run again; both kept.
