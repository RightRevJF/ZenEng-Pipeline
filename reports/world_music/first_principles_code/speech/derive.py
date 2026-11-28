"""Closed-form parts of the derivation (no sampling).  Run: python3 derive.py
1. Symmetry theorem: any phase potential that is a sum of even pulses
   V(phi) = -sum_n A_n g(n*phi), g even and 1-periodic, gives V(1/3) = V(2/3).
2. Level premiums: with sharp pulses and A_n = n**-gamma, the premium of the
   bar level over the beat level, divided by the premium of the beat level over
   the division level, is A_1/A_3 = 3**gamma in 3/4 and A_1/A_2 = 2**gamma in 6/8.
3. Early-entry logistic: q(D) = sigmoid(b0 + kappa * exp(-D^2 / (2 w^2))),
   w = 1/(2 f_theta), f_theta = 4.5 Hz  ->  w = 111 ms.  Half-way division D50 = w*sqrt(2 ln 2).
4. The implied tempo slope at 120 bpm 4/4 eighths, for comparison with the rock
   coefficient (0.0119 per BPM, Tan, Lustig & Temperley 2019) as a CHECK only.
5. Snap thresholds: geometric midpoints between available duration ratios.
6. Motor anticipation (NMA) and P-centre offsets against half a division.
"""
import numpy as np
from math import erf, sqrt, log, exp, cos, pi

print('1. symmetry: V(1/3) - V(2/3) for random even pulse banks')
rng = np.random.default_rng(1)
for _ in range(3):
    A = rng.random(6); kap = rng.random() * 8
    g = lambda x: np.exp(kap * (np.cos(2 * pi * x) - 1))
    V = lambda phi: -sum(A[k] * g((k + 1) * phi) for k in range(6))
    print('   ', round(V(1/3) - V(2/3), 12), ' (V(1/2) =', round(V(0.5), 3), ')')

print('2. level-premium ratio (bar premium / beat premium)')
for gamma in [0, 0.5, 1.0]:
    print(f'   gamma={gamma}: 3/4 -> {3**gamma:.2f}   6/8 -> {2**gamma:.2f}')

f_theta = 4.5
w = 1000 / (2 * f_theta)
D50 = w * sqrt(2 * log(2))
print(f'3. w = {w:.0f} ms ; half-way division D50 = {D50:.0f} ms')
def bpm_for(D_ms, per_beat):
    return 60000 / (D_ms * per_beat)
print(f'   3/4 or 4/4 eighths reach D50 at quarter = {bpm_for(D50, 2):.0f} bpm; sixteenths at {bpm_for(D50, 4):.0f} bpm')
print(f'   6/8 eighths reach D50 at dotted quarter = {bpm_for(D50, 3):.0f} bpm; sixteenths at {bpm_for(D50, 6):.0f} bpm')
print('   pulse factor exp(-D^2/2w^2) at song tempi:')
for lab, per, bpms in [('3/4 eighth', 2, [70, 100, 130, 160, 200]), ('6/8 eighth', 3, [50, 64, 90, 110, 130]),
                       ('6/8 sixteenth', 6, [50, 64, 90]), ('4/4 eighth', 2, [90, 120, 150]), ('4/4 sixteenth', 4, [90, 120, 150])]:
    vals = [(b, round(60000 / b / per), round(exp(-(60000 / b / per) ** 2 / (2 * w ** 2)), 3)) for b in bpms]
    print('   ', lab, vals)

print('4. implied d logit / d BPM at 4/4, 120 bpm, eighths, per unit kappa')
D = 60000 / 120 / 2; x = D ** 2 / (2 * w ** 2)
slope_per_kappa = exp(-x) * 2 * x / 120
print(f'   {slope_per_kappa:.5f} per unit kappa; kappa needed for 0.0119: {0.0119 / slope_per_kappa:.2f}')
kappa_base = (0.5 + 1.0) * (1 - (8 ** -0.5 + 0.5 * 3 ** -0.5) / (1 + 2 ** -0.5 + 4 ** -0.5 + 8 ** -0.5 + 0.5 * 3 ** -0.5)) / 0.3
print(f'   kappa of the simulation BASE weights (lam_O+lam_S)(1-a_div)/T = {kappa_base:.2f}')

print('5. snap thresholds r* = d_S/d_w natural below which short-long wins')
print(f'   binary beat (1:3 vs 1:1): r* = {1/sqrt(3):.3f};  ternary beat (1:2 vs 2:1): r* = 1.000;'
      f'  3/4 bar, S w across beats (1:2 vs 2:1): r* = 1.000')
print('   with unstressed ~140 ms (Fant et al.), a snap needs a stressed syllable under '
      f'{140/sqrt(3):.0f} ms in 4/4 but under 140 ms in 6/8 or 3/4')

print('6. P(notated early) from motor lead alone: mu = -40 ms, sigma = 40 ms')
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
for lab, D in [('eighth at 100 bpm (300 ms)', 300), ('eighth at 120 (250)', 250), ('sixteenth at 120 (125)', 125),
               ('6/8 sixteenth at 60 (167)', 167), ('6/8 eighth at 60 (333)', 333)]:
    print(f'   {lab}: {Phi((-D/2 + 40)/40):.3f}')
