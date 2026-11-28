"""
Anticipation (early arrival) from oscillator physics.  OUR INFERENCE / OUR SIMULATION.

Part A  Phase-lead ceiling.  A 1:1 locked phase oscillator (Adler / circle-map limit):
            dphi/dt = dw - K sin(phi)   ->   locked lead phi* = arcsin(dw / K),  |phi*| <= pi/2
        So a locked oscillator can lead its drive by at most a quarter of its own cycle, and
        only at the edge of its Arnold tongue.  We tabulate what phase lead a notated
        one-division-early arrival would require at each metric level.

Part B  Cost of a notated anticipation by level.  An accent moved from slot t0 to t0 - d
        changes level L's drive projection by A_L [cos(2 pi t0/P_L) - cos(2 pi (t0 - d)/P_L)].
        Summed over levels = loss of metric drive.  A_L from fixedpoint.py (log-Gaussian gain,
        beat 600 ms, dot-count placement).

Part C  How many anticipations a beat oscillator tolerates.  If a fraction rho of a level's
        events arrive early by phase theta, its effective drive phasor is
            D(rho) = (1 + B - rho) + rho e^{-i theta}     (B = accompaniment drive on the beat)
        Critical-Hopf amplitude ~ |D|^p (p = 1/3); the perceived beat is pulled by arg D and
        flips to the early position when rho > (1 + B)/2.  A tension objective
            J(rho) = rho * |D(rho)|^p     (syncopations weighted by the strength of the
                                           expectation they violate)
        gives, for theta = pi, rho* = (1 + B) / (2 (1 + p)).
        Numerical check: one critical-Hopf oscillator at the beat rate, driven by pulses of
        which a random fraction rho are moved one division early.

Run: python3 anticip.py   (writes anticip_results.json; ~1 min)
"""
import json
import numpy as np
from fixedpoint import solve

out = {}

# ---------- Part A
print("Part A: phase lead needed for a one-division-early arrival")
rows = []
for metre, levels in [("3/4", [("beat", 2), ("bar", 6)]), ("6/8", [("beat", 3), ("bar", 6)]),
                      ("4/4", [("beat", 2), ("half", 4), ("bar", 8)])]:
    for lname, P in levels:
        phase_deg = 360.0 / P          # one eighth-slot early, as phase of level L
        need = np.sin(np.radians(phase_deg)) if phase_deg <= 90 else None
        rows.append(dict(metre=metre, level=lname, phase_deg=phase_deg,
                         possible_as_locked_lead=phase_deg < 90,
                         dw_over_K_needed=None if need is None else round(float(need), 3)))
        print("  %s %-5s eighth-early = %5.1f deg  %s" % (metre, lname, phase_deg,
              "dw/K = %.2f" % need if need is not None else "beyond the 90 deg ceiling"))
    # quarter / dotted-quarter early at the bar level
for metre, d, P, lab in [("3/4", 2, 6, "quarter early, bar level"), ("6/8", 3, 6, "dotted quarter early, bar level")]:
    ph = 360.0 * d / P
    rows.append(dict(metre=metre, level=lab, phase_deg=ph, possible_as_locked_lead=ph < 90))
    print("  %s %s = %.0f deg" % (metre, lab, ph))
out["A"] = rows

# ---------- Part B
print("\nPart B: drive lost by a notated anticipation (A_L from fixed point, loggauss, 600 ms)")
B = {}
LEV = {"3/4": {"eighth": 1, "beat": 2, "bar": 6}, "6/8": {"eighth": 1, "beat": 3, "bar": 6},
       "4/4": {"eighth": 1, "beat": 2, "half": 4, "bar": 8}}
for metre in ["3/4", "6/8", "4/4"]:
    s, A = solve(metre, 600, mode="loggauss")
    tot = sum(A.values())
    targets = {"3/4": {"beat1": 0, "beat2": 2, "beat3": 4},
               "6/8": {"slot1": 0, "slot4": 3},
               "4/4": {"beat1": 0, "beat2": 2, "beat3": 4, "beat4": 6}}[metre]
    shifts = {"3/4": {"eighth": 1, "quarter": 2}, "6/8": {"eighth": 1, "quarter(2 eighths)": 2, "dotted quarter": 3},
              "4/4": {"eighth": 1, "quarter": 2}}[metre]
    B[metre] = {}
    for tname, t0 in targets.items():
        for sname, d in shifts.items():
            loss = sum(A[L] * (np.cos(2 * np.pi * t0 / P) - np.cos(2 * np.pi * (t0 - d) / P))
                       for L, P in LEV[metre].items())
            B[metre]["%s by %s" % (tname, sname)] = round(float(loss / tot), 3)
    print(" ", metre, "A_L:", {k: round(v, 3) for k, v in A.items()})
    for k, v in B[metre].items():
        print("    %-32s loss = %.3f of total level amplitude" % (k, v))
out["B"] = B

# ---------- Part C analytic
print("\nPart C: tension optimum rho* (theta = pi closed form, others numeric, capped at flip)")
C = {}
for p in [1 / 3, 1.0]:
    for Bacc in [0.0, 0.5, 1.0]:
        for theta_name, theta in [("half-beat (3/4, 4/4 eighth)", np.pi),
                                  ("third-beat (6/8 eighth)", 2 * np.pi / 3),
                                  ("sixth-bar (bar level, eighth)", np.pi / 3)]:
            rho = np.linspace(0, 1, 100001)
            D = (1 + Bacc - rho) + rho * np.exp(-1j * theta)
            flip = (1 + Bacc) / 2
            ok = rho <= min(flip, 1.0)
            J = rho * np.abs(D) ** p
            r_star = float(rho[ok][np.argmax(J[ok])])
            C["p=%.2f|B=%.1f|%s" % (p, Bacc, theta_name)] = round(r_star, 3)
            print("  p=%.2f B=%.1f %-30s rho* = %.3f (flip at %.2f)" % (p, Bacc, theta_name, r_star, min(flip, 1)))
out["C_analytic"] = C

# ---------- Part C simulation (single critical Hopf oscillator at the beat rate)
def hopf_run(T, rho, theta_frac, nbeats=400, seed=1, amp=0.25, dt=0.001):
    rng = np.random.default_rng(seed)
    f = 1 / T
    n = int(nbeats * T / dt)
    x = np.zeros(n)
    w = 25
    sh = np.sin(np.pi * np.arange(w) / w)
    early = rng.random(nbeats) < rho
    for b in range(nbeats):
        t = b * T - (theta_frac * T if early[b] else 0.0)
        i = int(round(t / dt))
        if 0 <= i and i + w < n:
            x[i:i + w] += amp * sh
    z = 1e-3 + 0j
    acc = []
    for k in range(n - 1):
        def r(zz, xx):
            a2 = abs(zz) ** 2
            return f * (zz * (2j * np.pi - 0.5 * a2 - a2 ** 2 / (1 - a2)) + (xx / (1 - xx)) / (1 - np.conj(zz)))
        xm = 0.5 * (x[k] + x[k + 1])
        k1 = r(z, x[k]); k2 = r(z + 0.5 * dt * k1, xm); k3 = r(z + 0.5 * dt * k2, xm); k4 = r(z + dt * k3, x[k + 1])
        z = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if k > n // 2:
            acc.append(z * np.exp(-2j * np.pi * f * (k * dt)))
    acc = np.array(acc)
    return float(np.mean(np.abs(acc))), float(np.angle(np.mean(acc)))

print("\nPart C simulation: critical Hopf at beat 600 ms, early by half a beat (3/4 eighth)")
sim = {}
T = 0.6
base_amp, base_ph = hopf_run(T, 0.0, 0.5, nbeats=150)
for rho in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
    a, ph = hopf_run(T, rho, 0.5, nbeats=150)
    pred = abs(1 - 2 * rho) ** (1 / 3)
    sim[rho] = dict(amp_rel=round(a / base_amp, 3), pred_cuberoot=round(pred, 3),
                    phase_shift_deg=round(float(np.degrees(np.angle(np.exp(1j * (ph - base_ph))))), 1))
    print("  rho=%.1f amp/amp0 = %.3f (|1-2rho|^(1/3) = %.3f)  phase shift = %+.1f deg" %
          (rho, a / base_amp, pred, sim[rho]["phase_shift_deg"]))
out["C_sim_halfbeat"] = sim
print("\nPart C simulation: early by a third of the beat (6/8 eighth)")
sim2 = {}
for rho in [0.0, 0.2, 0.4, 0.5, 0.6]:
    a, ph = hopf_run(T, rho, 1 / 3, nbeats=150)
    Dm = (1 - rho) + rho * np.exp(-2j * np.pi / 3)
    sim2[rho] = dict(amp_rel=round(a / base_amp, 3), pred=round(float(abs(Dm) ** (1 / 3)), 3),
                     phase_shift_deg=round(float(np.degrees(np.angle(np.exp(1j * (ph - base_ph))))), 1),
                     pred_phase_deg=round(float(np.degrees(np.angle(Dm))), 1))
    print("  rho=%.1f amp/amp0 = %.3f (pred %.3f) phase %+.1f deg (pred %+.1f)" %
          (rho, a / base_amp, sim2[rho]["pred"], sim2[rho]["phase_shift_deg"], sim2[rho]["pred_phase_deg"]))
out["C_sim_thirdbeat"] = sim2

with open("/home/claude/fp_sims/oscillators/anticip_results.json", "w") as fh:
    json.dump(out, fh, indent=1, default=str)
