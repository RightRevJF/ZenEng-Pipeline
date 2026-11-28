"""
Self-consistent metric weights for 3/4, 6/8 (and 4/4 as a check) from a critical-Hopf
oscillator bank.  OUR INFERENCE, assembled from published pieces (see notes file).

Model
-----
* A bar of n grid slots j = 0..n-1 (eighths; or beats in the "-beats" variants).
  Metric level L has period P_L slots; it is driven 1:1 by the bar pattern's Fourier
  component at harmonic h_L = n / P_L:
        C_L = | sum_j m_j exp(-2 pi i h_L j / n) |,   m_j = sigma_j + u/n
  sigma_j = share of stressed syllables on slot j; u = optional uniform unstressed filler.
* Critical Hopf (alpha=0, beta1=-1): steady-state amplitude r = (input)^(1/3).
* Tempo gain G(f) applied to the INPUT of each level (so it is compressed too):
        A_L = (G(f_L) * C_L)^(1/3)
  gain modes: flat (scale-free critical GrFNN), vnm_b (van Noorden & Moelants resonance
  curve, f0 = 125 BPM, damping b swept), loggauss (log-Gaussian, centre 600 ms, sd 1 octave;
  an assumption, no published width recovered).
  Mode "vnm_out_b" applies the curve OUTSIDE the cube root (A = G * C^(1/3)), for contrast.
* Expectancy  W_j = sum_L A_L * exp(kappa (cos(2 pi j / P_L) - 1))   (kappa = inf: dot count).
* Placement   sigma_j proportional to W_j.  Iterate to the fixed point.

Closed form (beats only, kappa = inf, n beats, bar gain ratio g = G_bar / G_beat):
        x^3 + n x^2 - g = 0,    x = A_bar / A_beat,    s1 = (1 + x) / (n + x)
  n = 2, g = 1 -> x = 1/phi = 0.618, s1 = 1/phi = 0.618
  n = 3, g = 1 -> x = 2 cos(2 pi / 9) - 1 = 0.532, s1 = 0.434

Run: python3 fixedpoint.py   -> prints tables, writes fixedpoint_results.json
"""
import json
import numpy as np

F0 = 125.0 / 60.0

METRES = {"3/4": ({"eighth": 1, "beat": 2, "bar": 6}, 6, 2),
          "6/8": ({"eighth": 1, "beat": 3, "bar": 6}, 6, 3),
          "4/4": ({"eighth": 1, "beat": 2, "half": 4, "bar": 8}, 8, 2),
          "3/4-beats": ({"beat": 1, "bar": 3}, 3, 1),
          "6/8-beats": ({"beat": 1, "bar": 2}, 2, 1),
          "4/4-beats": ({"beat": 1, "half": 2, "bar": 4}, 4, 1)}


def vnm(f, b=1.0, f0=F0):
    f = np.asarray(f, float)
    return 1.0 / np.sqrt((f0**2 - f**2)**2 + b * f**2) - 1.0 / np.sqrt(f0**4 + f**4)


def gain(f, mode):
    if mode == "flat":
        return 1.0
    if mode.startswith("vnm"):
        b = float(mode.split("_")[-1])
        peak = vnm(np.linspace(0.05, 10, 20000), b).max()
        return float(vnm(f, b) / peak)
    if mode == "loggauss":
        return float(np.exp(-(np.log2((1.0 / f) / 0.6))**2 / 2.0))
    raise ValueError(mode)


def solve(metre, beat_ms, mode="flat", kappa=np.inf, u=0.0, expo=1/3, iters=20000):
    levels, n, beat_slots = METRES[metre]
    j = np.arange(n)
    slot_s = beat_ms / 1000.0 / beat_slots
    sigma = np.ones(n) / n
    sigma[0] += 1e-3
    sigma /= sigma.sum()
    A = {}
    for _ in range(iters):
        m = sigma + u / n
        W = np.zeros(n)
        for name, P in levels.items():
            h = n // P
            C = abs(np.sum(m * np.exp(-2j * np.pi * h * j / n)))
            fL = 1.0 / (P * slot_s)
            G = gain(fL, mode)
            A[name] = (G * C)**expo if not mode.startswith("vnm_out") else G * C**expo
            if np.isinf(kappa):
                k = np.isclose(np.cos(2 * np.pi * j / P), 1.0).astype(float)
            else:
                k = np.exp(kappa * (np.cos(2 * np.pi * j / P) - 1.0))
            W += A[name] * k
        new = W / W.sum()
        if np.max(abs(new - sigma)) < 1e-13:
            sigma = new
            break
        sigma = 0.5 * sigma + 0.5 * new
    return sigma, dict(A)


def summ(metre, s, A):
    if metre == "3/4":
        on = s[0] + s[2] + s[4]
        d = dict(b1=s[0], b2=s[2], b3=s[4], off=1 - on, b1_of_on=s[0] / on)
    elif metre == "6/8":
        d = dict(s1=s[0], s2=s[1], s3=s[2], s4=s[3], s5=s[4], s6=s[5],
                 s1_of_beats=s[0] / (s[0] + s[3]))
    elif metre == "4/4":
        on = s[0] + s[2] + s[4] + s[6]
        d = dict(b1=s[0], b2=s[2], b3=s[4], b4=s[6], off=1 - on, b1_of_on=s[0] / on,
                 b1_over_b2=s[0] / s[2], b1_over_b3=s[0] / s[4])
    else:
        d = {"pos%d" % (i + 1): v for i, v in enumerate(s)}
    d.update({"A_" + k: v for k, v in A.items()})
    return {k: round(float(v), 4) for k, v in d.items()}


def closed_form(n, g):
    roots = np.roots([1, n, 0, -g])
    x = float(max(r.real for r in roots if abs(r.imag) < 1e-9 and r.real > 0))
    return x, (1 + x) / (n + x)


def main():
    out = {"closed_form": {}, "runs": {}}
    print("Closed form x^3 + n x^2 - g = 0, s1 = (1+x)/(n+x):")
    for n in [2, 3, 4]:
        for g in [0.25, 0.5, 1.0, 1.5, 2.0]:
            x, s1 = closed_form(n, g)
            out["closed_form"]["n=%d,g=%.2f" % (n, g)] = (round(x, 4), round(s1, 4))
            print("  n=%d g=%.2f  x=A_bar/A_beat=%.4f  s1=%.4f" % (n, g, x, s1))
    print("  check n=2: 1/phi = %.4f ; n=3: 2cos(2pi/9)-1 = %.4f" %
          (2 / (1 + 5**0.5), 2 * np.cos(2 * np.pi / 9) - 1))
    s, A = solve("4/4-beats", 600)
    print("  4/4 beats-only (beat, half, bar), flat:", summ("4/4-beats", s, A))

    tempi = [300, 400, 500, 600, 700, 800, 1000, 1200]
    modes = ["flat", "loggauss", "vnm_1.0", "vnm_4.0", "vnm_out_1.0"]
    for metre in ["3/4", "6/8", "4/4", "3/4-beats", "6/8-beats"]:
        print("\n==== %s ====" % metre)
        for mode in modes:
            for u in [0.0, 1.0]:
                key = "%s|%s|u=%s" % (metre, mode, u)
                out["runs"][key] = {}
                print("--", mode, "u=%s" % u)
                for T in tempi:
                    s, A = solve(metre, T, mode=mode, u=u)
                    row = summ(metre, s, A)
                    out["runs"][key][T] = row
                    if mode == "flat" and T != 600:
                        continue
                    print("  T=%5d " % T + " ".join("%s=%.3f" % kv for kv in row.items()))
    print("\n== kappa sensitivity (loggauss, 600 ms, u=0) ==")
    for metre in ["3/4", "6/8"]:
        for kappa in [np.inf, 8.0, 4.0, 2.0]:
            s, A = solve(metre, 600, mode="loggauss", kappa=kappa)
            row = summ(metre, s, A)
            out["runs"]["%s|loggauss|kappa=%s" % (metre, kappa)] = row
            print(" ", metre, "kappa=%s" % kappa, row)
    with open("/home/claude/fp_sims/oscillators/fixedpoint_results.json", "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
