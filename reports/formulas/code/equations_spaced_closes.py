"""equations_spaced_closes.py (formulas window, 23 Dec 2026). A CHECK OF A DERIVATION, not a candidate: nothing is
changed, no switch is added, the module of record (equations_join_nobar at be156c00) is read as it stands.
The derivation and the expectations are in NOTE_spaced_closes.md, committed before this was run.

Parts 1 and 2 read the module's own account() on bare two-level paths (heights 1 and 0).
Part 3 reads the module of record on bare songs of six one-note lines.
Part 4 reads the maintainer's three made-up tunes (studies/muse_checks/q_on_orders.py on luthier-v8-stage1; his
       notes, copied; no old song) scale by scale, in the two orders A B R A B R and A B A B R R, one section.
"""
import math
import numpy as np
import equations as E
import equations_join_nobar as M

p, H, g = E.P_WORTH, 4.0, E.SEEN
K = lambda x: 2.0 * H * (math.sqrt(x / H + 1.0) - 1.0)


def worth(Z, real, phi=None):
    return E.account(np.array(Z, float), None, p, real=np.array(real, float), H=H, phi=None if phi is None else np.array(phi, float))[0]


print("PART 1. Two closes spaced (1 1 0 1 1 0) against piled (1 1 1 1 0 0), lines of L seconds; the listener holds second hearings at phi")
print("   L (s)   law 2/rho^p   read, phi=0   read, phi=0.5   read, phi=1")
worst = 0.0
for L in (1.0, 2.0, 3.0, 3.46, 4.8, 8.0, 16.0, 32.0):
    law = 2.0 / (K(4 * L) / K(2 * L)) ** p
    row = []
    for ph in (0.0, 0.5, 1.0):
        ws = worth([1, 1, 0, 1, 1, 0], [L] * 6, [0, 0, 0, ph, ph, ph])
        wp = worth([1, 1, 1, 1, 0, 0], [L] * 6, [0, 0, ph, ph, 0, ph])
        row.append(ws / wp); worst = max(worst, abs(ws / wp - law))
    print("   %5.2f   %9.4f   %11.4f   %13.4f   %11.4f" % (L, law, *row))
lo, hi = 0.1, 50.0
for _ in range(80):
    mid = (lo + hi) / 2
    if 2.0 / (K(4 * mid) / K(2 * mid)) ** p < 1.0:
        lo = mid
    else:
        hi = mid
print("   largest difference between the law and any reading: %.2e" % worst)
print("   by the law, spaced overtakes piled where a line is %.2f s (a stay of %.2f s before the close)" % (lo, 2 * lo))

print()
print("PART 2. The two-level law on the one clock: n stays of tau seconds, home for tau/2 after each; T = 115.2 s, f = 2/3")
print("   tau (s)    n    law n K(tau)^p / (T f^(p/2))    read      K^p/tau, of its best")
T, f = 115.2, 2.0 / 3.0
best = max(K(t) ** p / t for t in np.linspace(0.5, 100, 20000))
worst2, rows = 0.0, []
for n in (48, 32, 16, 8, 4, 2, 1):
    tau = f * T / n
    Z, real = [1, 0] * n, [tau, tau / 2] * n
    w = worth(Z, real)
    c = float(sum(z * z * r for z, r in zip(Z, real)))
    q = (w / T) / (c / T) ** (p / 2)
    law = n * K(tau) ** p / (T * f ** (p / 2))
    worst2 = max(worst2, abs(q / law - 1))
    rows.append((q, tau))
    print("   %6.2f   %3d   %10.4f                      %8.4f   %.3f" % (tau, n, law, q, (K(tau) ** p / tau) / best))
print("   largest relative difference: %.2e;  the best stay on this grid: %.1f s;  in closed form 4H(p-1)/(2-p)^2 = %.2f s"
      % (worst2, max(rows)[1], 4 * H * (p - 1) / (2 - p) ** 2))
print("   the same closed form at other p:  " + "   ".join("p=%.1f: %.1f s" % (pp, 4 * H * (pp - 1) / (2 - pp) ** 2) for pp in (1.1, 1.2, 1.3, 1.4, 1.5)))


def bare(order, bpm):
    lines = {"A": [(8.0, 64)], "B": [(8.0, 64)], "R": [(8.0, 60)]}
    return {"key": 0, "beats": 4, "bpm": float(bpm), "sections": [{"kind": "V", "lines": [lines[x] for x in order]}]}


print()
print("PART 3. Through the module of record: six lines of one long note each (A and B on the third degree, R on home), one section")
print("   line (s)   law 2/rho^p   Q spaced   Q piled   read ratio")
for bpm in (200, 100, 50, 25):
    L = 8 * 60.0 / bpm
    try:
        qs, qp = M.Q(bare("ABRABR", bpm)), M.Q(bare("ABABRR", bpm))
        print("   %6.2f   %9.4f   %9.4f   %8.4f   %8.4f" % (L, 2.0 / (K(4 * L) / K(2 * L)) ** p, qs, qp, qs / qp if qp else float("nan")))
    except Exception as ex:                                            # said, not hidden
        print("   %6.2f   the module could not read this bare song: %s: %s" % (L, type(ex).__name__, ex))


def Ln(pairs):
    return [(float(d), m) for d, m in pairs]


TUNES = {                                                              # the maintainer's, 23 Dec, copied as written
    "one": dict(A=(Ln([(1, 60), (1, 62), (1, 64), (1, 67), (2, 69), (2, 67)]), [(4, 0), (4, 3)]),
                B=(Ln([(1, 64), (1, 65), (1, 67), (1, 69), (2, 71), (2, 62)]), [(4, 5), (4, 4)]),
                R=(Ln([(1, 67), (1, 65), (1, 64), (1, 62), (4, 60)]), [(4, 4), (4, 0)])),
    "two": dict(A=(Ln([(2, 64), (1, 62), (1, 64), (2, 67), (2, 65)]), [(4, 0), (4, 1)]),
                B=(Ln([(1, 69), (1, 67), (1, 65), (1, 64), (3, 62), (1, None)]), [(4, 3), (4, 4)]),
                R=(Ln([(1, 62), (1, 64), (2, 65), (1, 62), (3, 60)]), [(2, 1), (2, 4), (4, 0)])),
    "three": dict(A=(Ln([(.5, 60), (.5, 60), (1, 64), (1, 67), (1, 72), (2, 71), (2, 67)]), [(4, 0), (4, 4)]),
                  B=(Ln([(1, 69), (1, 69), (1, 67), (1, 64), (2, 65), (2, 67)]), [(4, 3), (4, 4)]),
                  R=(Ln([(1, 72), (1, 71), (1, 69), (1, 67), (1, 64), (1, 62), (2, 60)]), [(4, 3), (2, 4), (2, 0)])),
}


def song(t, order):
    return {"key": 0, "beats": 4, "bpm": 100.0,
            "sections": [{"kind": "V", "lines": [TUNES[t][x][0] for x in order], "chords": [TUNES[t][x][1] for x in order]}]}


def line_Z(s):
    """each line's height at the line scale as the account takes it: the streams' [line mean - song mean]+, summed"""
    on, dur, X, scales = E.path(s)
    b = dict(scales)["line"]
    X = np.asarray(X, float)
    sm = (X * np.asarray(dur)[:, None]).sum(0) / float(np.sum(dur))
    m = np.stack([E._unit_means(on, dur, X[:, l], b) for l in range(X.shape[1])], 1)
    return np.clip(m - sm, 0, None).sum(1)


print()
print("PART 4. The maintainer's three made-up tunes, one section, scale by scale (worth, effort)")
for t in TUNES:
    out = {}
    for order in ("ABRABR", "ABABRR"):
        q, parts = M.Q(song(t, order), detail=True)
        out[order] = (q, parts, line_Z(song(t, order)))
    (qs, ps, zs), (qp, pp_, zp) = out["ABRABR"], out["ABABRR"]
    hA, hB, hR = zs[0], zs[1], zs[2]
    print("   tune %-5s  Q verse order %.4f   piled %.4f   ratio %.3f" % (t, qs, qp, qs / qp))
    for k in ps:
        print("      scale %-8s verse order: worth %9.3f effort %9.3f | piled: worth %9.3f effort %9.3f | worth ratio %s"
              % (k, ps[k][0], ps[k][1], pp_[k][0], pp_[k][1], "%.3f" % (ps[k][0] / pp_[k][0]) if pp_[k][0] else "-"))
    print("      line heights at the line scale: A %.3f  B %.3f  R %.3f   unevenness |A-B|/max(A,B) = %.2f"
          % (hA, hB, hR, abs(hA - hB) / max(hA, hB) if max(hA, hB) > 0 else 0.0))
    print("      verse order's line heights in order: " + " ".join("%.2f" % z for z in zs) + "   piled: " + " ".join("%.2f" % z for z in zp))
