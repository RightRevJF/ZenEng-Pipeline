"""
Beat-2 vs beat-3 (3/4) and weak-eighth ordering (6/8) when every level's expectancy peak
leads its beat by `lead_ms` (the phase advance of a driven oscillator whose natural
frequency is above the drive, or of a delay-coupled oscillator; see notes).

Same fixed-point machinery as fixedpoint.py, but the attentional pulse of level L is
        g_L(t) = exp(kappa (cos(2 pi (t + lead) / P_L) - 1))
i.e. it peaks `lead` seconds BEFORE each grid point of L.  With lead = 0 the model is
time-symmetric about the downbeat and beat 2 = beat 3 exactly (theorem: a symmetric kernel
on a symmetric grid gives mirror-equal weights).  A lead > 0 breaks the tie toward the
slot BEFORE each strong point.

Run: python3 asym.py   (writes asym_results.json)
"""
import json
import numpy as np
from fixedpoint import METRES, gain

def solve_lead(metre, beat_ms, lead_ms, kappa, mode="flat", iters=20000):
    levels, n, beat_slots = METRES[metre]
    j = np.arange(n)
    slot_s = beat_ms / 1000.0 / beat_slots
    t = j * slot_s
    sigma = np.ones(n) / n; sigma[0] += 1e-3; sigma /= sigma.sum()
    for _ in range(iters):
        W = np.zeros(n)
        for name, P in levels.items():
            h = n // P
            Cm = abs(np.sum(sigma * np.exp(-2j * np.pi * h * j / n)))
            PL = P * slot_s
            A = (gain(1 / PL, mode) * Cm) ** (1 / 3)
            W += A * np.exp(kappa * (np.cos(2 * np.pi * (t + lead_ms / 1000) / PL) - 1))
        new = W / W.sum()
        if np.max(abs(new - sigma)) < 1e-13:
            sigma = new; break
        sigma = 0.5 * sigma + 0.5 * new
    return sigma

def main():
    out = {}
    for metre in ["3/4", "6/8"]:
        for kappa in [4.0, 2.0]:
            for mode in ["flat", "loggauss"]:
                for T in [400, 600, 900]:
                    for lead in [0, 15, 30, 60]:
                        s = solve_lead(metre, T, lead, kappa, mode)
                        key = "%s|kappa=%s|%s|T=%d|lead=%d" % (metre, kappa, mode, T, lead)
                        out[key] = [round(float(v), 4) for v in s]
                        if metre == "3/4":
                            print(key, "b1=%.3f b2=%.3f b3=%.3f  &1=%.3f &2=%.3f &3=%.3f  b3-b2=%+.4f" %
                                  (s[0], s[2], s[4], s[1], s[3], s[5], s[4] - s[2]))
                        else:
                            order = "".join(str(i + 1) for i in np.argsort(-s))
                            print(key, " ".join("%.3f" % v for v in s), " rank:", order)
    with open("/home/claude/fp_sims/oscillators/asym_results.json", "w") as fh:
        json.dump(out, fh, indent=1)

if __name__ == "__main__":
    main()
