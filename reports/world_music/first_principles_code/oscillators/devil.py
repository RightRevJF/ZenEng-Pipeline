"""
Mode-locking plateaus ("devil's staircase") in a SUPERCRITICAL canonical-oscillator bank
(spontaneously oscillating, as a motor-like layer) driven by pulse trains.

Supercritical Hopf, alpha (argv1, default 0.1), beta1 = -1, beta2 = 0, eps = 1, input gain C (argv2, default 3).
(Kim & Large 2019 used alpha = 0.9, beta1 = beta2 = -3, c = 3 with sinusoidal input; with our
 25 ms pulses that set barely locks, so a weaker limit cycle is used.)
For each oscillator we measure its mean frequency over the second half of the run and call
it locked to ratio k:m (oscillator : stimulus-beat) if within 0.5% of (k/m)*f_beat.
The width of each plateau (octaves of natural frequency that lock) is a direct measure of
the Arnold-tongue width at this forcing.

Conditions (beat period 600 ms unless stated):
  iso      : isochronous equal beats
  waltz    : 3/4 accents 1.0, 0.6, 0.6 on the three beats
  six8     : 6/8 eighths (200 ms) accents 1.0 .5 .5 .8 .5 .5

Run: python3 devil.py [alpha] [C]   (writes devil_results_a<alpha>_c<C>.json; ~20 s)
"""
import json
import numpy as np

import sys
ALPHA = float(sys.argv[1]) if len(sys.argv) > 1 else 0.1
BETA1, BETA2, EPS = -1.0, 0.0, 1.0
C = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
NOSC = 241
FREQS = 0.2 * 2 ** np.linspace(0, np.log2(8.0 / 0.2), NOSC)
DT = 0.001
AMP = 0.25
PULSE_MS = 25.0


def rhs(z, x):
    a2 = np.abs(z) ** 2
    lin = z * (ALPHA + 2j * np.pi + BETA1 * a2 + EPS * BETA2 * a2 ** 2 / (1 - EPS * a2))
    drive = C * (x / (1 - x)) * (1.0 / (1 - np.conj(z)))
    return FREQS * (lin + drive)


def stim(onsets, accents, total):
    n = int(total / DT)
    x = np.zeros(n)
    w = int(PULSE_MS / 1000 / DT)
    sh = np.sin(np.pi * np.arange(w) / w)
    for t, a in zip(onsets, accents):
        i = int(round(t / DT))
        if i + w < n:
            x[i:i + w] += AMP * a * sh
    return x


def mean_freq(x):
    z = np.full(NOSC, 0.3 + 0j)
    n = len(x)
    start = n // 2
    ph0 = None
    for k in range(n - 1):
        xm = 0.5 * (x[k] + x[k + 1])
        k1 = rhs(z, x[k]); k2 = rhs(z + 0.5 * DT * k1, xm)
        k3 = rhs(z + 0.5 * DT * k2, xm); k4 = rhs(z + DT * k3, x[k + 1])
        znew = z + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if k == start:
            unwrapped = np.zeros(NOSC)
            prev = np.angle(znew)
        elif k > start:
            cur = np.angle(znew)
            d = np.angle(np.exp(1j * (cur - prev)))
            unwrapped += d
            prev = cur
        z = znew
    dur = (n - 1 - start - 1) * DT
    return unwrapped / (2 * np.pi * dur)


RATIOS = [(1, 4), (1, 3), (1, 2), (2, 3), (1, 1), (3, 2), (2, 1), (3, 1)]


def plateaus(fm, fbeat):
    out = {}
    dlog = np.log2(FREQS[1] / FREQS[0])
    for k, m in RATIOS:
        target = fbeat * k / m
        locked = np.abs(fm / target - 1) < 0.005
        out["%d:%d" % (k, m)] = {"n_locked": int(locked.sum()),
                                 "width_octaves": round(float(locked.sum() * dlog), 3)}
    return out


def main():
    res = {}
    T = 0.6
    nb = 100
    conds = {
        "iso": ([i * T for i in range(nb)], [1.0] * nb),
        "waltz": ([i * T for i in range(nb)], [1.0 if i % 3 == 0 else 0.6 for i in range(nb)]),
        "six8": ([i * T / 3 for i in range(nb * 3)],
                 [[1.0, .5, .5, .8, .5, .5][i % 6] for i in range(nb * 3)]),
    }
    for name, (on, ac) in conds.items():
        total = nb * T
        fm = mean_freq(stim(on, ac, total))
        res[name] = plateaus(fm, 1 / T)
        print(name, res[name])
    with open("/home/claude/fp_sims/oscillators/devil_results_a%s_c%s.json" % (ALPHA, C), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
