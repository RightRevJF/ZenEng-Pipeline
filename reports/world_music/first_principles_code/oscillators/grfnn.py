"""
Time-domain gradient-frequency bank of canonical (critical Hopf) oscillators driven by
3/4 and 6/8 pulse patterns.  OUR SIMULATION of the published canonical model:

  dz_i/dt = f_i * [ z_i (alpha + 2 pi i + beta1 |z_i|^2 + eps beta2 |z_i|^4 / (1 - eps |z_i|^2))
                    + c * P(eps, x(t)) * A(eps, conj z_i) ]
  P(eps, x) = x / (1 - sqrt(eps) x),   A(eps, zbar) = 1 / (1 - sqrt(eps) zbar)

(Large, Almonte & Velasco 2010; Large, Herrera & Velasco 2015; Kim & Large 2019 parameter
set for the critical Hopf regime: alpha = 0, beta1 = -0.5, beta2 = -1, eps = 1.)  The full
expansion of P*A contains every resonant monomial x^k zbar^(m-1), weighted eps^((k+m-2)/2),
so harmonic and subharmonic locking arise without being wired in.

Experiments
  E1  isochronous equal pulses: amplitude response of the bank at f/3, f/2, f, 2f, 3f
  E2  3/4 bar (three beats, downbeat accent): expectancy (mean field just before each beat)
      and the locked phase of the bar-rate oscillators, over beat periods 300..1200 ms
  E3  6/8 bar (six eighths, accents on 1 and 4): expectancy at each eighth

Run: python3 grfnn.py [E1|E2|E3|all]     (writes grfnn_results.json; ~1-3 min total)
"""
import json
import sys
import numpy as np

ALPHA, BETA1, BETA2, EPS = 0.0, -0.5, -1.0, 1.0
C = 1.0
FMIN, FMAX, NOSC = 0.125, 8.0, 193     # 6 octaves, 32 per octave
DT = 0.001
PULSE_MS = 25.0
AMP = 0.25                               # peak input amplitude for an accent of 1.0
FREQS = FMIN * 2 ** np.linspace(0, np.log2(FMAX / FMIN), NOSC)
SQE = np.sqrt(EPS)


def rhs(z, x):
    a2 = np.abs(z) ** 2
    lin = z * (ALPHA + 2j * np.pi + BETA1 * a2 + EPS * BETA2 * a2 ** 2 / (1 - EPS * a2))
    drive = C * (x / (1 - SQE * x)) * (1.0 / (1 - SQE * np.conj(z)))
    return FREQS * (lin + drive)


def stimulus(onsets_s, accents, total_s):
    n = int(total_s / DT)
    x = np.zeros(n)
    w = int(PULSE_MS / 1000 / DT)
    shape = np.sin(np.pi * np.arange(w) / w)  # half-sine pulse
    for t, a in zip(onsets_s, accents):
        i = int(round(t / DT))
        if i + w < n:
            x[i:i + w] += AMP * a * shape
    return x


def run(x, record_idx=None, settle_frac=0.5):
    z = np.full(NOSC, 1e-3 + 0j)
    n = len(x)
    start = int(n * settle_frac)
    amp_acc = np.zeros(NOSC)
    cnt = 0
    rec = {}
    rec_set = set(record_idx) if record_idx is not None else set()
    for k in range(n - 1):
        xk, xk1 = x[k], x[k + 1]
        xm = 0.5 * (xk + xk1)
        k1 = rhs(z, xk)
        k2 = rhs(z + 0.5 * DT * k1, xm)
        k3 = rhs(z + 0.5 * DT * k2, xm)
        k4 = rhs(z + DT * k3, xk1)
        z = z + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if k >= start:
            amp_acc += np.abs(z)
            cnt += 1
        if k in rec_set:
            rec[k] = z.copy()
    return amp_acc / cnt, rec


def nearest(f):
    return int(np.argmin(abs(np.log2(FREQS / f))))


def bar_pattern(metre, beat_ms, accents, nbars):
    if metre == "3/4":
        slot = beat_ms / 1000.0          # one slot per beat
        nslot = 3
    else:                                # 6/8: eighth slots, beat = dotted quarter
        slot = beat_ms / 1000.0 / 3
        nslot = 6
    bar = slot * nslot
    on, ac = [], []
    for b in range(nbars):
        for j in range(nslot):
            if accents[j] > 0:
                on.append(b * bar + j * slot)
                ac.append(accents[j])
    return np.array(on), np.array(ac), slot, nslot, bar


def expectancy(metre, beat_ms, accents, nbars=48, lead_ms=10.0, bar_band=0.15):
    on, ac, slot, nslot, bar = bar_pattern(metre, beat_ms, accents, nbars)
    total = nbars * bar
    x = stimulus(on, ac, total)
    # record state just before each slot in the second half
    idx = []
    first = nbars // 2
    for b in range(first, nbars - 1):
        for j in range(nslot):
            idx.append(int(round((b * bar + j * slot - lead_ms / 1000) / DT)))
    amp, rec = run(x, idx)
    keys = sorted(rec)
    M = np.zeros(nslot)
    for n_, k in enumerate(keys):
        M[n_ % nslot] += np.real(rec[k]).sum()
    M /= len(keys) / nslot
    # locked phase of the bar-rate sub-bank at the downbeat (positive = peak before onset)
    fb = 1.0 / bar
    band = np.where(abs(np.log2(FREQS / fb)) < bar_band)[0]
    ph = []
    for n_, k in enumerate(keys):
        if n_ % nslot == 0:
            zz = rec[k][band]
            # phase advanced to the onset time (lead_ms later): add 2 pi f lead
            ph.append(np.angle(np.sum(zz * np.exp(2j * np.pi * FREQS[band] * lead_ms / 1000))))
    ph = np.angle(np.mean(np.exp(1j * np.array(ph))))
    lead_ms_bar = ph / (2 * np.pi) * bar * 1000   # +: bar oscillators peak this many ms before downbeat
    return M, amp, lead_ms_bar


def E1():
    out = {}
    for T in [400, 600, 900]:
        nb = int(60 / (T / 1000))
        on = np.arange(nb) * T / 1000
        x = stimulus(on, np.ones(nb), nb * T / 1000)
        amp, _ = run(x)
        f = 1000.0 / T
        row = {}
        for name, r in [("f/3", 1 / 3), ("f/2", 1 / 2), ("2f/3", 2 / 3), ("f", 1), ("3f/2", 1.5), ("2f", 2), ("3f", 3)]:
            i = nearest(f * r)
            row[name] = round(float(amp[i]), 4)
        # local maxima check: is there a peak near f/3 and f/2?
        row["max_amp"] = round(float(amp.max()), 4)
        out[T] = row
        print("E1 T=%d ms" % T, row)
    return out


def E2():
    out = {}
    for T in [300, 450, 600, 800, 1000, 1200]:
        res = {}
        for label, acc in [("accent_1.0_0.5_0.5", [1.0, 0.5, 0.5]), ("accent_1.0_0.8_0.8", [1.0, 0.8, 0.8])]:
            M, amp, lead = expectancy("3/4", T, acc)
            Mn = (M - M.min())
            res[label] = {"M_beat1": round(float(M[0]), 4), "M_beat2": round(float(M[1]), 4),
                          "M_beat3": round(float(M[2]), 4),
                          "beat3_minus_beat2": round(float(M[2] - M[1]), 4),
                          "bar_osc_lead_ms": round(float(lead), 1)}
        out[T] = res
        print("E2 T=%d" % T, res)
    return out


def E3():
    out = {}
    for T in [450, 600, 900, 1200]:
        res = {}
        for label, acc in [("1.0,0.5,0.5,0.8,0.5,0.5", [1.0, 0.5, 0.5, 0.8, 0.5, 0.5])]:
            M, amp, lead = expectancy("6/8", T, acc)
            res[label] = {"M": [round(float(v), 4) for v in M], "bar_osc_lead_ms": round(float(lead), 1)}
        out[T] = res
        print("E3 T=%d" % T, res)
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    results = {}
    try:
        with open("/home/claude/fp_sims/oscillators/grfnn_results.json") as fh:
            results = json.load(fh)
    except FileNotFoundError:
        pass
    if which in ("E1", "all"):
        results["E1"] = E1()
    if which in ("E2", "all"):
        results["E2"] = E2()
    if which in ("E3", "all"):
        results["E3"] = E3()
    with open("/home/claude/fp_sims/oscillators/grfnn_results.json", "w") as fh:
        json.dump(results, fh, indent=1)
