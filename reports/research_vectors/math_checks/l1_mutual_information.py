"""FORMULAS v4, L1 step 3: under Shannon's measure, does a finite number of places maximise what a note carries?
N places evenly round the octave (12/N semitones apart), Gaussian pitch noise sigma, each note read as the nearest place.
Mutual information = log2 N - H(error offset). Made-up values only."""
from math import erf, sqrt, log2
def Phi(x): return 0.5 * (1 + erf(x / sqrt(2)))
for s in (0.3, 0.5, 0.9):
    out = []
    for N in (3, 5, 7, 9, 12, 17, 24, 48):
        d = 12 / N; H = 0.0
        for k in range(-N // 2, N // 2 + 1):
            p = Phi((k + 0.5) * d / s) - Phi((k - 0.5) * d / s)
            if p > 1e-15: H -= p * log2(p)
        out.append(f"N{N}:{log2(N) - H:.2f}")
    print(f"sigma {s}:", " ".join(out))
