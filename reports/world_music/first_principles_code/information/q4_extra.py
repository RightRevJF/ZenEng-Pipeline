"""Q4 extras: (1) PIR-optimal stepwise chain against the number of pitches M
(range); (2) commonest-pitch share in whole-tune samples (48 and 96 notes)
for anchor gains A; (3) stationary shares. Rerun: python3 -I q4_extra.py"""
import numpy as np, json, importlib.util
spec = importlib.util.spec_from_file_location("q4", "/home/claude/fp_sims/information/q4_pitch_anchor.py")
q4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(q4)
out = {"M_sweep": [], "whole_tune": []}
for M in (3, 4, 5, 6, 7, 8, 9, 11, 13):
    best = None
    for tau in (0.25, 0.5, 1.0):
        for rho in (0.05, 0.2, 0.5):
            T, pis = q4.kernels(M, 1.0, tau, rho)
            th, x = q4.sample(T, pis, 16, 2000)
            B = q4.binding(T, pis, x)
            if best is None or B > best[0]:
                best = (B, tau, rho, pis[0].max(), np.abs(np.diff(x, axis=1)).mean())
    row = dict(M=M, B_per_note=round(best[0] / 16, 4), tau=best[1], rho=best[2],
               stationary_max=round(float(best[3]), 3), mean_step=round(float(best[4]), 2))
    out["M_sweep"].append(row); print(row)
for M in (5, 7):
    for A in (1, 1.5, 2, 3, 5):
        T, pis = q4.kernels(M, A, 0.5 if M == 7 else 0.25, 0.05 if M == 7 else 0.2)
        for n in (16, 32, 48, 96):
            th, x = q4.sample(T, pis, n, 3000)
            counts = np.stack([(x == m).sum(1) for m in range(M)], 1)
            top = counts.max(1) / n
            row = dict(M=M, A=A, n=n, anchor_stationary=round(float(np.mean([pis[t, t] for t in range(M)])), 3),
                       top_median=round(float(np.median(top)), 3), top_q25=round(float(np.percentile(top, 25)), 3),
                       top_q75=round(float(np.percentile(top, 75)), 3))
            if n <= 32:
                row["B_per_note"] = round(q4.binding(T, pis, x[:1500]) / n, 4)
            out["whole_tune"].append(row); print(row)
json.dump(out, open("/home/claude/fp_sims/information/q4_extra.json", "w"), indent=1)
